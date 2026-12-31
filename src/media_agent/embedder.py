"""Meaning search that runs inside the app: two open-source multilingual embedding models.

The models are ONNX files from Hugging Face: multilingual-e5-small, and the same model after
fine-tuning on questions about this library. They run on the CPU with onnxruntime, so they
need no API key, cost nothing per question and keep working when an online service is down.

Everything that identifies the models (repository, exact revision, file hashes) is pinned in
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


def _download(repo: str, file: str, revision: str, sha256: str) -> Path:
    from huggingface_hub import hf_hub_download

    path = Path(hf_hub_download(repo, file, revision=revision))
    if _file_sha256(path) != sha256:
        raise RuntimeError(f"{file} from {repo} does not match the pinned hash")
    return path


class _Model:
    """One embedding model. cfg is the embedding part of the settings, model one entry of its models."""

    def __init__(self, cfg: dict, model: dict, tokenizer):
        import onnxruntime as ort

        self.cfg = c = cfg
        self.tokenizer = tokenizer
        model_file = _download(model["repo"], model["model_file"], model["revision"], model["model_sha256"])
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = c.get("threads", 2)
        opts.inter_op_num_threads = 1
        # int8 models can lose precision on x86 processors without VNNI; this keeps results the same
        opts.add_session_config_entry("session.x64quantprecision", "1")
        self.session = ort.InferenceSession(str(model_file), opts, providers=["CPUExecutionProvider"])
        self.inputs = {i.name for i in self.session.get_inputs()}
        self._lock = threading.Lock()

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


class LocalEmbedder:
    """Turns text into vectors with all models of the settings. Load once per process, then call embed().

    The vectors of the models stand side by side in one long vector, each multiplied by the square root of
    its weight. So the dot product of two long vectors is the weighted average of the models' similarities."""

    def __init__(self, cfg: dict | None = None):
        self.cfg = c = cfg or settings()["embedding"]
        tokenizer = self._tokenizer(c)       # the models share it, which saves about 250 MB of memory
        self.models = [_Model(c, m, tokenizer) for m in c["models"]]

    @staticmethod
    def _tokenizer(c: dict):
        from tokenizers import Tokenizer

        tokenizer = Tokenizer.from_file(str(_download(
            c["tokenizer_repo"], c["tokenizer_file"], c["tokenizer_revision"], c["tokenizer_sha256"])))
        tokenizer.enable_truncation(c.get("max_tokens", 512))
        return tokenizer

    @property
    def id(self) -> dict:
        """What the snapshot manifest and the run fingerprint record about the models."""
        return model_id(self.cfg)

    def embed(self, texts: list[str], input_type: str) -> np.ndarray:
        """input_type is "query" for questions and "passage" for report text. Returns unit vectors."""
        parts = [model.embed(texts, input_type) * np.float32(m["weight"] ** 0.5)
                 for model, m in zip(self.models, self.cfg["models"])]
        return np.concatenate(parts, axis=1)


def model_id(cfg: dict | None = None) -> dict:
    c = cfg or settings()["embedding"]
    each = {k: [m[k] for m in c["models"]] for k in ("repo", "revision", "model_file", "model_sha256")}
    return {"model": " + ".join(each["repo"]), "revision": " + ".join(each["revision"]),
            "file": " + ".join(each["model_file"]), "sha256": " + ".join(each["model_sha256"]),
            "weights": [m["weight"] for m in c["models"]], "dimensions": c["dimensions"] * len(c["models"])}


_shared: LocalEmbedder | None = None
_shared_lock = threading.Lock()


def shared_embedder() -> LocalEmbedder:
    """One set of models per process: loading them takes a few seconds and about 700 MB of memory."""
    global _shared
    with _shared_lock:
        if _shared is None:
            _shared = LocalEmbedder()
        return _shared
