"""Cuts each evidence passage into small numbered snippets (E1.1, E1.2, ...).

The model picks snippets by number instead of writing facts freely. Numbers are easy to
compare between calls, so several picks can be combined by a vote in plain Python.
"""
from __future__ import annotations

import re
from collections import Counter

from pydantic import BaseModel

from .schemas import Evidence

MAX_CHARS = 350
_SENTENCE_END = re.compile(r"(?<=[.!?।])\s+(?=[A-Z0-9\"'“‘₹\u0900-\u097F])")
_BULLET = re.compile(r"\s*[•\x83\x84\u25aa\u25cf]+\s*")


class Snippet(BaseModel):
    snippet_id: str      # "E1.3" = third snippet of passage E1
    evidence_id: str
    text: str


def _is_pdf(url: str) -> bool:
    return url.split("?")[0].split("#")[0].lower().endswith(".pdf")


def _units(text: str, pdf: bool) -> list[str]:
    # A PDF breaks lines wherever the page is full, so its lines are joined back together.
    # In saved web pages every line is already a complete heading, bullet or paragraph.
    blocks = re.split(r"\n\s*\n", text) if pdf else text.split("\n")
    out = []
    for block in blocks:
        for part in _BULLET.split(" ".join(block.split())):
            out += _SENTENCE_END.split(part)
    return [u.strip() for u in out if u.strip()]


def _shorten(unit: str) -> list[str]:
    """Break an over-long unit (often a table) at spaces."""
    parts = []
    while len(unit) > MAX_CHARS:
        cut = unit.rfind(" ", 0, MAX_CHARS)
        cut = cut if cut > 0 else MAX_CHARS
        parts.append(unit[:cut].strip())
        unit = unit[cut:].strip()
    return parts + ([unit] if unit else [])


def split_evidence(evidence: list[Evidence]) -> list[Snippet]:
    out, seen = [], set()
    for e in evidence:
        n = 0
        for unit in _units(e.text, _is_pdf(e.url)):
            for part in _shorten(unit):
                norm = part.lower()
                if len(part) < 20 or norm in seen:   # headings and repeated lines
                    continue
                seen.add(norm)
                n += 1
                out.append(Snippet(snippet_id=f"{e.evidence_id}.{n}", evidence_id=e.evidence_id, text=part))
    return out


def tally(votes: list[dict], snippets: list[Snippet], needed: int, limit: int) -> tuple[str, list[Snippet]]:
    """Combine several picks. Returns (coverage, chosen snippets in reading order).

    Passages arrive sorted by relevance, so if too many snippets win, the first ones are kept."""
    counts = Counter(sid for v in votes for sid in set(v["snippet_ids"]))
    chosen = [s for s in snippets if counts[s.snippet_id] >= needed][:limit]
    coverage, n = Counter(v["coverage"] for v in votes).most_common(1)[0]
    if n < needed:                 # no majority: say so honestly instead of picking a side
        coverage = "partial"
    return coverage, chosen
