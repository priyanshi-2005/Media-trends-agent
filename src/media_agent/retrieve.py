"""Finding evidence: hybrid search with a fixed, explainable order.

1. Keyword search (BM25 via SQLite FTS5) finds pages that share words with the question.
2. Meaning search finds pages that say the same thing in other words, including
   Hindi and Hinglish questions against English reports. It uses an open-source
   embedding model that runs inside the app (see embedder.py), so no online
   service is needed.
3. Reciprocal Rank Fusion merges the two lists using only rank positions.
4. Optional: an online reranker re-scores the top candidates (off by default).
Every sort ends with chunk_id as a tie-breaker, so equal scores never swap places.
"""
from __future__ import annotations

import re

import numpy as np

from .config import settings
from .index import Snapshot
from .prompts import answer_language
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


_EDITION = re.compile(r"^(.+)-(\d{4})$")   # report ids such as ormax-ott-2025 and ormax-ott-2026


def _add_newer_editions(snap: Snapshot, kept: list[tuple[str, float]], qvecs, allowed: set[str], cfg: dict,
                        trace: dict) -> list[tuple[str, float]]:
    """When a kept passage comes from a yearly report and a newer edition of that report is in the
    library (and allowed by the filters) but not in the list, add the newer edition's best passage
    by meaning, right after the older one. Plain code, so the latest figures can reach the model."""
    rows_of: dict[str, list[int]] = {}
    for i, ch in enumerate(snap.chunks):
        if ch.chunk_id in allowed:
            rows_of.setdefault(ch.report_id, []).append(i)
    editions: dict[str, list[tuple[int, str]]] = {}
    for rid, rep in snap.reports.items():
        m = _EDITION.match(rep.study)
        if m:
            editions.setdefault(m.group(1), []).append((int(m.group(2)), rid))
    def study(chunk_id: str) -> str:
        return snap.reports[snap.by_id[chunk_id].report_id].study

    in_list = {study(c) for c, _ in kept}
    added: list[str] = []
    out = list(kept)
    for cid, score in kept:
        if len(added) >= cfg.get("max_newer_editions", 2):
            break
        m = _EDITION.match(study(cid))
        if not m:
            continue
        newer = [(y, r) for y, r in editions[m.group(1)] if y > int(m.group(2)) and r in rows_of]
        if not newer:
            continue
        rid = max(newer)[1]
        if snap.reports[rid].study in in_list:
            continue
        rows = rows_of[rid]
        sims = np.max(np.stack([snap.embeddings[rows] @ (q / max(float(np.linalg.norm(q)), 1e-12)) for q in qvecs]), axis=0)
        best = min(range(len(rows)), key=lambda i: (-round(float(sims[i]), 3), snap.chunks[rows[i]].chunk_id))
        new_id = snap.chunks[rows[best]].chunk_id
        out.insert(out.index((cid, score)) + 1, (new_id, score))
        in_list.add(snap.reports[rid].study)
        added.append(new_id)
    if added:
        trace["newer_editions"] = added
    return out[: cfg["final_k"]]


def rrf(lists: list[list[str]], k: int, weights: list[float] | None = None) -> list[tuple[str, float]]:
    scores: dict[str, float] = {}
    for lst, w in zip(lists, weights or [1.0] * len(lists)):
        for rank, cid in enumerate(lst, start=1):
            scores[cid] = scores.get(cid, 0.0) + w / (k + rank)
    return sorted(((c, round(s, 8)) for c, s in scores.items()), key=lambda x: (-x[1], x[0]))


def _meaning_search_problem(snap: Snapshot, embedder) -> str | None:
    """Why meaning search cannot run for this library, or None if it can."""
    if snap.embeddings is None:
        return "meaning search skipped (the report library was built without it)"
    built_with = (snap.embedding_model or {}).get("model"), (snap.embedding_model or {}).get("revision")
    if built_with != (embedder.id["model"], embedder.id["revision"]):
        return (f"meaning search skipped (the report library was built with {built_with[0]}, "
                f"but the app uses {embedder.id['model']}; build the library again)")
    return None


def retrieve(snap: Snapshot, brief: Brief, llm=None, embedder=None,
             english: str | None = None) -> tuple[list[Evidence], dict]:
    """llm is only needed for the optional online reranker; embedder runs meaning search.

    english is an optional plain English version of a Hindi or Hinglish question. When given,
    both searches also run with it, so English reports can be matched word for word."""
    cfg = settings()["retrieval"]
    allowed = _allowed(snap, brief)
    query = search_text(brief)
    queries = [query] + ([search_text(brief.model_copy(update={"question": english}))] if english else [])
    trace: dict = {"query": query, "allowed_chunks": len(allowed)}
    if english:
        trace["english_query"] = queries[1]

    # Word search cannot match a Hindi or Hinglish question against English reports,
    # so meaning search counts more for those questions.
    dense_weight = 1.0 if answer_language(brief.question) == "English" else cfg["dense_weight_not_english"]
    lists, weights, qvecs = [], [], []
    for q in queries:
        lists.append(bm25(snap, q, cfg["bm25_k"], allowed))
        weights.append(1.0)
    trace["bm25"] = lists[0][:10]
    trace["degraded"] = []
    if cfg["use_dense"]:
        problem = "meaning search skipped (the search model could not be loaded)" if embedder is None \
            else _meaning_search_problem(snap, embedder)
        if problem:
            trace["degraded"].append(problem)
        else:
            try:
                for qvec in embedder.embed(queries, input_type="query"):
                    qvecs.append(qvec)
                    lists.append(dense(snap, qvec, cfg["dense_k"], allowed))
                    weights.append(dense_weight)
                trace["dense"] = lists[len(queries)][:10]
            except Exception as e:   # keep going with keyword search only
                trace["degraded"].append(f"meaning search skipped ({describe_error(e)})")

    fused = rrf(lists, cfg["rrf_k"], weights)[: cfg["fused_k"]]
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

    kept, per_report, articles = [], {}, 0
    for cid, score in fused:        # at most a few passages per report, so one long report cannot fill the list
        rep = snap.reports[snap.by_id[cid].report_id]
        if per_report.get(rep.study, 0) >= cfg["max_per_report"]:
            continue
        if rep.kind == "article":   # articles add to the reports, they do not replace them
            if articles >= cfg.get("max_articles", 3):
                continue
            articles += 1
        per_report[rep.study] = per_report.get(rep.study, 0) + 1
        kept.append((cid, score))
    kept = kept[: cfg["final_k"]]
    if qvecs:
        kept = _add_newer_editions(snap, kept, qvecs, allowed, cfg, trace)
    evidence = []
    for n, (cid, score) in enumerate(kept, start=1):
        ch = snap.by_id[cid]
        rep = snap.reports[ch.report_id]
        evidence.append(Evidence(evidence_id=f"E{n}", chunk_id=cid, report_id=rep.report_id, title=rep.title,
                                 publisher=rep.publisher, year=rep.year, page=ch.page, url=rep.url,
                                 text=ch.text, score=score, kind=rep.kind))
    return evidence, trace
