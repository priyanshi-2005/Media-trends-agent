"""How a passage is prepared for meaning search.

One vector for a whole page is a blend of everything on it, so one number in the middle of the
page is hard to find. Each passage therefore gets:
  - one vector for the whole passage, and
  - one vector for each shorter piece of it (about 600 letters). Every piece starts with the
    title, publisher and year of the report and the heading of the page, because a piece alone
    often does not say what it is about ("48% friends, 30% partner").
The score of a passage is the average of its whole-passage score and its best piece. The pieces
are only used for searching: the model and the user always get the full passage.
"""
from __future__ import annotations

import re

from .schemas import Chunk, Report

PIECE_CHARS = 600
MIN_LAST_PIECE = 150     # a shorter rest is added to the piece before it


def split_pieces(text: str, size: int = PIECE_CHARS) -> list[str]:
    """Pieces of about `size` letters, cut only at the end of a line or sentence."""
    units: list[str] = []
    for line in text.split("\n"):
        units += [line] if len(line) <= size else re.split(r"(?<=[.!?])\s+", line)
    pieces, buf = [], ""
    for unit in units:
        if buf and len(buf) + len(unit) > size:
            pieces.append(buf.strip())
            buf = ""
        buf += unit + "\n"
    if buf.strip():
        if pieces and len(buf) < MIN_LAST_PIECE:
            pieces[-1] += "\n" + buf.strip()
        else:
            pieces.append(buf.strip())
    return pieces


def heading_of(text: str) -> str:
    return text.split("\n")[0][:120]


def search_pieces(chunks: list[Chunk], reports: dict[str, Report]) -> tuple[list[int], list[str]]:
    """(position of the passage, text to turn into a vector) for every piece of every passage."""
    heading: dict[tuple[str, int], str] = {}
    for c in chunks:
        if c.chunk_id.endswith(":0"):
            heading[(c.report_id, c.page)] = heading_of(c.text)
    rows, texts = [], []
    for i, c in enumerate(chunks):
        rep = reports[c.report_id]
        top = f"{rep.title} ({rep.publisher}, {rep.year})"
        if not c.chunk_id.endswith(":0"):        # the first part of a page already shows the heading
            top += f" | {heading.get((c.report_id, c.page), '')}"
        for piece in split_pieces(c.text):
            rows.append(i)
            texts.append(f"{top}\n{piece}")
    return rows, texts
