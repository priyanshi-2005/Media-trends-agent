"""Step 2 of the offline pipeline: chunks -> a frozen, versioned snapshot.

A snapshot folder holds everything needed to answer questions:
  reports.json     the approved catalogue rows
  chunks.jsonl     every searchable passage with report + page
  fts.sqlite       keyword index (SQLite FTS5, ranks with BM25, "film" also finds "films")
  embeddings.npy   one vector per chunk, same order as chunks.jsonl, made by the
                   open-source embedding model in config/settings.yaml
  pieces.npy       one vector per shorter piece of a chunk (see pieces.py)
  piece_rows.npy   which chunk each piece belongs to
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
from .corpus import chunk_report, corrected, find_source_file, join_short_pages, load_catalogue
from .pieces import heading_of, search_pieces
from .schemas import Chunk, Report


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _unit(vecs: np.ndarray) -> np.ndarray:
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True).clip(min=1e-12)


def _file_key(rep: Report) -> tuple[str, str, str, str]:
    return rep.report_id, rep.url, rep.file_url, rep.pages


def _passages_of_last_build(folder: Path) -> dict[tuple, list[Chunk]]:
    """Passages of the library that this build replaces, by report file. Some sites refuse
    automated downloads on some days, and a report must not disappear because of that."""
    if not (folder / "reports.json").exists() or not (folder / "chunks.jsonl").exists():
        return {}
    reports = {r["report_id"]: Report(**r) for r in json.loads((folder / "reports.json").read_text(encoding="utf-8"))}
    out: dict[tuple, list[Chunk]] = {}
    with open(folder / "chunks.jsonl", encoding="utf-8") as f:
        for line in f:
            c = Chunk(**json.loads(line))
            out.setdefault(_file_key(reports[c.report_id]), []).append(c)
    return out


def build_snapshot(name: str, embedder=None, catalogue_path: Path | None = None,
                   raw_dir: Path | None = None, out_root: Path | None = None) -> dict:
    from . import corpus

    out = (out_root / name) if out_root else snapshot_dir(name)
    out.mkdir(parents=True, exist_ok=True)
    before = _passages_of_last_build(out)

    reports = load_catalogue(catalogue_path or corpus.CATALOGUE)
    chunks: list[Chunk] = []
    missing, kept = [], []
    for rep in reports:
        src = find_source_file(rep.report_id, raw_dir or corpus.RAW_DIR)
        if src:
            chunks.extend(chunk_report(rep, src))
        elif _file_key(rep) in before:     # the site refused the download today: the same file was read before
            chunks.extend(join_short_pages(before[_file_key(rep)], rep.title))
            kept.append(rep.report_id)
        else:
            missing.append(rep.report_id)
    chunks = sorted(corrected(chunks), key=lambda c: (c.report_id, c.page, c.chunk_id))

    (out / "reports.json").write_text(
        json.dumps([r.model_dump() for r in reports], ensure_ascii=False, indent=1), encoding="utf-8")
    with open(out / "chunks.jsonl", "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(canonical_json(c.model_dump()) + "\n")

    fts = out / "fts.sqlite"
    fts.unlink(missing_ok=True)
    db = sqlite3.connect(fts)
    db.execute("CREATE VIRTUAL TABLE chunks USING fts5(chunk_id UNINDEXED, text, "
               "tokenize='porter unicode61 remove_diacritics 0')")
    db.executemany("INSERT INTO chunks VALUES (?,?)", [(c.chunk_id, c.text) for c in chunks])
    db.commit()
    db.close()

    vector_files = ("embeddings.npy", "pieces.npy", "piece_rows.npy")
    for name_ in vector_files:         # vectors of an older build don't match these chunks
        (out / name_).unlink(missing_ok=True)
    emb_info, vecs, pieces = None, None, None
    if embedder is not None and chunks:
        rows, texts = search_pieces(chunks, {r.report_id: r for r in reports})
        try:
            vecs = _unit(embedder.embed([c.text for c in chunks], input_type="passage"))
            pieces = _unit(embedder.embed(texts, input_type="passage"))
        except Exception as e:   # model could not be loaded: the keyword index still works
            print(f"WARNING: built without meaning search, build again later ({type(e).__name__}: {e})", file=sys.stderr)
    if vecs is not None and pieces is not None:
        np.save(out / "embeddings.npy", vecs.astype(np.float16))
        np.save(out / "pieces.npy", pieces.astype(np.float16))
        np.save(out / "piece_rows.npy", np.array(rows, dtype=np.int32))
        emb_info = {**embedder.id, "dimensions": int(vecs.shape[1]), "pieces": len(rows),
                    **{f: sha256_file(out / f) for f in vector_files}}

    manifest = {
        "snapshot": name,
        "reports": len(reports),
        "chunks": len(chunks),
        "missing_sources": missing,
        "kept_from_last_build": kept,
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
        # Which list a passage is a part of, and the parts of each list in order. Parts of one list are on the
        # same page under the same heading, or were joined from pages with one title each.
        self.list_of: dict[str, tuple] = {}
        self.parts_of_list: dict[tuple, list[str]] = {}
        for c in sorted(self.chunks, key=lambda c: (c.report_id, c.page, int(c.chunk_id.rsplit(":", 1)[1]))):
            key = (c.report_id, "joined") if c.page_to else (c.report_id, c.page, heading_of(c.text))
            self.list_of[c.chunk_id] = key
            self.parts_of_list.setdefault(key, []).append(c.chunk_id)
        self.row_of = {c.chunk_id: i for i, c in enumerate(self.chunks)}
        emb = path / "embeddings.npy"
        self.embeddings = np.load(emb).astype(np.float32) if emb.exists() else None
        pieces = path / "pieces.npy"
        self.pieces = np.load(pieces).astype(np.float32) if pieces.exists() else None
        self.piece_rows = np.load(path / "piece_rows.npy") if pieces.exists() else None
        self.embedding_model = self.manifest.get("embeddings")    # which model made the vectors
        self.db = sqlite3.connect(path / "fts.sqlite", check_same_thread=False)

    def similarity(self, qvec: np.ndarray) -> np.ndarray:
        """How close each passage is to the question in meaning: the average of the whole
        passage and its best piece. Rounded, so tiny differences cannot change the order."""
        q = qvec / max(float(np.linalg.norm(qvec)), 1e-12)
        whole = self.embeddings @ q
        best = np.full(len(self.chunks), -1.0, dtype=np.float32)
        np.maximum.at(best, self.piece_rows, self.pieces @ q)
        return np.round((whole + best) / 2, 3)

    @property
    def id(self) -> str:
        return f'{self.manifest["snapshot"]}@{self.manifest["hashes"]["chunks.jsonl"][:12]}'
