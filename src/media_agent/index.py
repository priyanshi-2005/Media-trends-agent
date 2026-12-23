"""Step 2 of the offline pipeline: chunks -> a frozen, versioned snapshot.

A snapshot folder holds everything needed to answer questions:
  reports.json     the approved catalogue rows
  chunks.jsonl     every searchable passage with report + page
  fts.sqlite       keyword index (SQLite FTS5, ranks with BM25)
  embeddings.npy   one vector per chunk, same order as chunks.jsonl, made by the
                   open-source embedding model in config/settings.yaml
  manifest.json    hashes of all of the above + the embedding model, so a run can
                   prove exactly which data produced an answer.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
from pathlib import Path

import numpy as np

from .config import canonical_json, sha256, snapshot_dir
from .corpus import chunk_report, find_source_file, load_catalogue
from .schemas import Chunk, Report


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_snapshot(name: str, embedder=None, catalogue_path: Path | None = None,
                   raw_dir: Path | None = None, out_root: Path | None = None) -> dict:
    from . import corpus

    reports = load_catalogue(catalogue_path or corpus.CATALOGUE)
    chunks: list[Chunk] = []
    missing = []
    for rep in reports:
        src = find_source_file(rep.report_id, raw_dir or corpus.RAW_DIR)
        if not src:
            missing.append(rep.report_id)
            continue
        chunks.extend(chunk_report(rep, src))
    chunks.sort(key=lambda c: (c.report_id, c.page, c.chunk_id))

    out = (out_root / name) if out_root else snapshot_dir(name)
    out.mkdir(parents=True, exist_ok=True)
    (out / "reports.json").write_text(
        json.dumps([r.model_dump() for r in reports], ensure_ascii=False, indent=1), encoding="utf-8")
    with open(out / "chunks.jsonl", "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(canonical_json(c.model_dump()) + "\n")

    fts = out / "fts.sqlite"
    fts.unlink(missing_ok=True)
    db = sqlite3.connect(fts)
    db.execute("CREATE VIRTUAL TABLE chunks USING fts5(chunk_id UNINDEXED, text, "
               "tokenize='unicode61 remove_diacritics 0')")
    db.executemany("INSERT INTO chunks VALUES (?,?)", [(c.chunk_id, c.text) for c in chunks])
    db.commit()
    db.close()

    (out / "embeddings.npy").unlink(missing_ok=True)      # vectors of an older build don't match these chunks
    emb_info, vecs = None, None
    if embedder is not None and chunks:
        try:
            vecs = embedder.embed([c.text for c in chunks], input_type="passage")
        except Exception as e:   # model could not be loaded: the keyword index still works
            print(f"WARNING: built without meaning search, build again later ({type(e).__name__}: {e})", file=sys.stderr)
    if vecs is not None:
        vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True).clip(min=1e-12)
        np.save(out / "embeddings.npy", vecs.astype(np.float16))
        emb_info = {**embedder.id, "dimensions": int(vecs.shape[1]),
                    "embeddings.npy": sha256_file(out / "embeddings.npy")}

    manifest = {
        "snapshot": name,
        "reports": len(reports),
        "chunks": len(chunks),
        "missing_sources": missing,
        "embeddings": emb_info,
        "hashes": {
            "reports.json": sha256((out / "reports.json").read_text(encoding="utf-8")),
            "chunks.jsonl": sha256((out / "chunks.jsonl").read_text(encoding="utf-8")),
        },
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    return manifest


class Snapshot:
    """Read-only view of one snapshot, loaded once per process."""

    def __init__(self, path: Path):
        self.path = path
        self.manifest = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
        self.reports = {r["report_id"]: Report(**r)
                        for r in json.loads((path / "reports.json").read_text(encoding="utf-8"))}
        with open(path / "chunks.jsonl", encoding="utf-8") as f:
            self.chunks = [Chunk(**json.loads(line)) for line in f if line.strip()]
        self.by_id = {c.chunk_id: c for c in self.chunks}
        self.row_of = {c.chunk_id: i for i, c in enumerate(self.chunks)}
        emb = path / "embeddings.npy"
        self.embeddings = np.load(emb).astype(np.float32) if emb.exists() else None
        self.embedding_model = self.manifest.get("embeddings")    # which model made the vectors
        self.db = sqlite3.connect(path / "fts.sqlite", check_same_thread=False)

    @property
    def id(self) -> str:
        return f'{self.manifest["snapshot"]}@{self.manifest["hashes"]["chunks.jsonl"][:12]}'
