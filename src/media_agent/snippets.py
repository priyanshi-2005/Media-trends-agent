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
MIN_CHARS = 20       # shorter lines are headings, unless they belong to a table or chart
ROW_CHARS = 70
_SENTENCE_END = re.compile(r"(?<=[.!?।])\s+(?=[A-Z0-9\"'“‘₹\u0900-\u097F])")
_BULLET = re.compile(r"\s*[•\x83\x84\u25aa\u25ba\u25cf]+\s*")

# A table or chart row: a label, then its number, such as "Storyline 29" (or two such pairs)
_ROW = re.compile(r"(?:\D*[^\W\d_]{2}\D*\d[\d.,]*\s*%?\s*)+")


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
        lines = [" ".join(line.split()) for line in block.split("\n") if line.strip()]
        rows = sum(_is_row(line) for line in lines)
        if pdf and rows >= 3 and 2 * rows >= len(lines):     # a table or chart: keep its rows apart
            out += lines
            continue
        for part in _BULLET.split(" ".join(block.split())):
            out += _SENTENCE_END.split(part)
    return [u.strip() for u in out if u.strip()]


def _is_row(line: str) -> bool:
    # A line that starts in lower case is the middle of a sentence, even if it ends in a number.
    return len(line) <= ROW_CHARS and not line[0].islower() and bool(_ROW.fullmatch(line))


def _join_rows(units: list[str]) -> list[str]:
    """Put the rows of a table or chart into one snippet, under the title above them.

    One by one, short rows such as "Storyline 29" would be dropped and the rest would lose
    the title that says what the numbers mean. Loose chart numbers without a label are left alone."""
    out: list[str] = []
    i = 0
    while i < len(units):
        j = i
        while j < len(units) and _is_row(units[j]):
            j += 1
        if j - i < 3:
            out.append(units[i])
            i += 1
            continue
        title = ""
        if out and i and len(units[i - 1]) <= ROW_CHARS and units[i - 1][-1] not in ".!?।%0123456789":
            title = out.pop() + ": "
        rows = title + units[i]
        for row in units[i + 1:j]:
            if len(rows) + len(row) + 2 > MAX_CHARS:
                out.append(rows)
                rows = title + row
            else:
                rows += "; " + row
        out.append(rows)
        i = j
    return out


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
        pdf = _is_pdf(e.url)
        units = _units(e.text, pdf)
        for unit in _join_rows(units) if pdf else units:
            for part in _shorten(unit):
                norm = part.lower()
                if len(part) < MIN_CHARS or norm in seen:   # headings and repeated lines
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
