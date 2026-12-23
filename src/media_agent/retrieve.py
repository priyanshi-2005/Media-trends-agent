"""Finding evidence: hybrid search with a fixed, explainable order.

1. Keyword search (BM25 via SQLite FTS5) finds pages that share words with the question.
2. Meaning search (embeddings) finds pages that say the same thing in other words,
   including Hindi questions against English reports.
3. Reciprocal Rank Fusion merges the two lists using only rank positions.
4. The reranker re-scores the top candidates.
Every sort ends with chunk_id as a tie-breaker, so equal scores never swap places.
"""
from __future__ import annotations

import re

import numpy as np

from .config import settings
from .index import Snapshot
from .schemas import Brief, Evidence

_WORD = re.compile(r"[\wऀ-ॿ]+", re.UNICODE)
_STOP = {"the", "a", "an", "of", "in", "on", "for", "to", "and", "or", "is", "are", "what", "which",
         "how", "do", "does", "did", "with", "by", "from", "at", "as", "be", "that", "this", "it",
         "should", "i", "my", "we", "our", "about", "between", "vs", "kya", "hai", "ke", "ki", "ka"}



def describe_error(e: Exception) -> str:
    """Short, readable error text, including the server's reply when there is one."""
    body = ""
    resp = getattr(e, "response", None)
    if resp is not None:
        try:
            body = (resp.text or "")[:200]
        except Exception:
            body = ""
    return f"{type(e).__name__}: {e}" + (f" | {body}" if body and body not in str(e) else "")

def _fts_query(text: str) -> str:
    words = sorted({w.lower() for w in _WORD.findall(text) if w.lower() not in _STOP and len(w) > 1})
    return " OR ".join(f'"{w}"' for w in words)


def _allowed(snap: Snapshot, brief: Brief) -> set[str]:
    """Metadata filter: publication year window and (if chosen) media format."""
    ok = set()
    for c in snap.chunks:
        r = snap.reports[c.report_id]
        if not (brief.year_from <= r.year <= brief.year_to):
            continue
        if brief.format != "any" and r.formats and brief.format not in r.formats:
            continue
        ok.add(c.chunk_id)
    return ok


def search_text(brief: Brief) -> str:
    parts = [brief.question]
    if brief.audience:
        parts.append(brief.audience)
    if brief.format != "any":
        parts.append(brief.format.replace("_", " "))
    return " ".join(parts)


def bm25(snap: Snapshot, query: str, k: int, allowed: set[str]) -> list[str]:
    q = _fts_query(query)
    if not q:
        return []
    rows = snap.db.execute(
        "SELECT chunk_id, bm25(chunks) AS s FROM chunks WHERE chunks MATCH ? ORDER BY s, chunk_id LIMIT ?",
        (q, k * 5)).fetchall()
    return [cid for cid, _ in rows if cid in allowed][:k]


def dense(snap: Snapshot, qvec: np.ndarray, k: int, allowed: set[str]) -> list[str]:
    if snap.embeddings is None:
        return []
    q = qvec / max(float(np.linalg.norm(qvec)), 1e-12)
    sims = snap.embeddings @ q
    order = sorted(range(len(sims)), key=lambda i: (-round(float(sims[i]), 3), snap.chunks[i].chunk_id))
    return [snap.chunks[i].chunk_id for i in order if snap.chunks[i].chunk_id in allowed][:k]


def rrf(lists: list[list[str]], k: int) -> list[tuple[str, float]]:
    scores: dict[str, float] = {}
    for lst in lists:
        for rank, cid in enumerate(lst, start=1):
            scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + rank)
    return sorted(((c, round(s, 8)) for c, s in scores.items()), key=lambda x: (-x[1], x[0]))


def retrieve(snap: Snapshot, brief: Brief, llm=None) -> tuple[list[Evidence], dict]:
    cfg = settings()["retrieval"]
    allowed = _allowed(snap, brief)
    query = search_text(brief)
    trace: dict = {"query": query, "allowed_chunks": len(allowed)}

    kw = bm25(snap, query, cfg["bm25_k"], allowed)
    trace["bm25"] = kw[:10]
    lists = [kw]
    trace["degraded"] = []
    if cfg["use_dense"] and llm is not None and snap.embeddings is None:
        trace["degraded"].append("meaning search skipped (the report library was built without it)")
    elif cfg["use_dense"] and llm is not None:
        try:
            qvec = llm.embed([query], input_type="query")[0]
            dn = dense(snap, qvec, cfg["dense_k"], allowed)
            trace["dense"] = dn[:10]
            lists.append(dn)
        except Exception as e:   # NVIDIA embedding service down: keep going with keyword search only
            trace["degraded"].append(f"meaning search skipped ({describe_error(e)})")

    fused = rrf(lists, cfg["rrf_k"])[: cfg["fused_k"]]
    scores = None
    if cfg["use_rerank"] and llm is not None and fused:
        try:
            scores = llm.rerank(query, [snap.by_id[c].text for c, _ in fused])
        except Exception as e:   # reranker down: keep the fused order
            trace["degraded"].append(f"reranking skipped ({describe_error(e)})")
    if scores is not None:
        # 2 decimals: the hosted reranker can differ in the 3rd decimal between calls
        fused = sorted(((c, round(s, 2)) for (c, _), s in zip(fused, scores)), key=lambda x: (-x[1], x[0]))
    trace["ranked"] = [c for c, _ in fused]

    evidence = []
    for n, (cid, score) in enumerate(fused[: cfg["final_k"]], start=1):
        ch = snap.by_id[cid]
        rep = snap.reports[ch.report_id]
        evidence.append(Evidence(evidence_id=f"E{n}", chunk_id=cid, report_id=rep.report_id, title=rep.title,
                                 publisher=rep.publisher, year=rep.year, page=ch.page, url=rep.url,
                                 text=ch.text, score=score, kind=rep.kind))
    return evidence, trace
