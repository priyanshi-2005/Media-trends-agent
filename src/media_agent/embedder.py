"""Meaning search that runs inside the app: an open-source multilingual embedding model.

The model is an ONNX file from Hugging Face. It runs on the CPU with onnxruntime, so it
needs no API key, costs nothing per question and keeps working when an online service is down.

Everything that identifies the model (repository, exact revision, file hashes) is pinned in
config/settings.yaml. The files are checked against those hashes after download, so every
install uses exactly the same model.
"""
from __future__ import annotations

import hashlib
import threading
from pathlib import Path

import numpy as np

from .config import settings


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


class LocalEmbedder:
    """Turns text into vectors. Load once per process, then call embed()."""

    def __init__(self, cfg: dict | None = None):
        import onnxruntime as ort
        from huggingface_hub import hf_hub_download
        from tokenizers import Tokenizer

        self.cfg = cfg or settings()["embedding"]
        c = self.cfg
        paths = {}
        for role in ("model_file", "tokenizer_file"):
            where = "tokenizer_" if role == "tokenizer_file" and "tokenizer_repo" in c else ""
            repo = c[where + "repo"]
            p = Path(hf_hub_download(repo, c[role], revision=c[where + "revision"]))
            want = c[role.replace("_file", "_sha256")]
            if _file_sha256(p) != want:
                raise RuntimeError(f"{c[role]} from {repo} does not match the pinned hash")
            paths[role] = p

        opts = ort.SessionOptions()
        opts.intra_op_num_threads = c.get("threads", 2)
        opts.inter_op_num_threads = 1
        # int8 models can lose precision on x86 processors without VNNI; this keeps results the same
        opts.add_session_config_entry("session.x64quantprecision", "1")
        self.session = ort.InferenceSession(str(paths["model_file"]), opts, providers=["CPUExecutionProvider"])
        self.inputs = {i.name for i in self.session.get_inputs()}
        self.tokenizer = Tokenizer.from_file(str(paths["tokenizer_file"]))
        self.tokenizer.enable_truncation(c.get("max_tokens", 512))
        self._lock = threading.Lock()

    @property
    def id(self) -> dict:
        """What the snapshot manifest and the run fingerprint record about this model."""
        return model_id(self.cfg)

    def embed(self, texts: list[str], input_type: str) -> np.ndarray:
        """input_type is "query" for questions and "passage" for report text. Returns unit vectors."""
        prefix = self.cfg["query_prefix"] if input_type == "query" else self.cfg["passage_prefix"]
        texts = [prefix + t for t in texts]
        batch = self.cfg.get("batch_size", 16)
        out = np.zeros((len(texts), self.cfg["dimensions"]), np.float32)
        order = sorted(range(len(texts)), key=lambda i: (len(texts[i]), i))      # texts of similar length together
        for start in range(0, len(texts), batch):
            rows = order[start:start + batch]
            out[rows] = self._run([texts[i] for i in rows])
        return out

    def _run(self, texts: list[str]) -> np.ndarray:
        enc = self.tokenizer.encode_batch(texts)
        width = max(len(e.ids) for e in enc)
        ids = np.zeros((len(enc), width), dtype=np.int64)
        mask = np.zeros_like(ids)
        for row, e in enumerate(enc):
            ids[row, :len(e.ids)] = e.ids
            mask[row, :len(e.ids)] = 1
        feed = {"input_ids": ids, "attention_mask": mask}
        if "token_type_ids" in self.inputs:
            feed["token_type_ids"] = np.zeros_like(ids)
        with self._lock:
            hidden = self.session.run(["last_hidden_state"], feed)[0]
        if self.cfg["pooling"] == "cls":
            vec = hidden[:, 0]
        else:   # mean of the real tokens, padding left out
            vec = (hidden * mask[..., None]).sum(axis=1) / mask.sum(axis=1, keepdims=True)
        vec = vec / np.linalg.norm(vec, axis=1, keepdims=True).clip(min=1e-12)
        return vec.astype(np.float32)


def model_id(cfg: dict | None = None) -> dict:
    c = cfg or settings()["embedding"]
    return {"model": c["repo"], "revision": c["revision"], "file": c["model_file"],
            "sha256": c["model_sha256"], "dimensions": c["dimensions"]}


_shared: LocalEmbedder | None = None
_shared_lock = threading.Lock()


def shared_embedder() -> LocalEmbedder:
    """One model per process: loading it takes a few seconds and about 500 MB of memory."""
    global _shared
    with _shared_lock:
        if _shared is None:
            _shared = LocalEmbedder()
        return _shared
