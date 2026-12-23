"""Reads the text of a PDF page in the order a person would.

A PDF stores pieces of text with positions, not a reading order. Reading strictly top to
bottom mixes two columns line by line, which can put a number next to the wrong topic.
Here each column of running text is read to its end before the next one starts, also when a
chart stands beside it. Tables are still read row by row, so a number stays next to its label.
"""
from __future__ import annotations

from typing import NamedTuple

MIN_LINES = 3        # running text has at least this many long lines, and most of its text is in them
MIN_LINE_CHARS = 26  # a long line; table cells and chart labels are usually shorter


class Line(NamedTuple):
    x0: float
    y0: float
    x1: float
    y1: float
    text: str

    @property
    def mid(self) -> float:
        return (self.y0 + self.y1) / 2


def _is_prose(lines: list[Line]) -> bool:
    long = [len(ln.text) for ln in lines if len(ln.text) >= MIN_LINE_CHARS]
    return len(long) >= MIN_LINES and 2 * sum(long) >= sum(len(ln.text) for ln in lines)


def _same_rows(a: list[Line], b: list[Line]) -> float:
    """Share of lines on the shorter side that sit level with a line on the other side."""
    few, many = sorted((a, b), key=len)
    return sum(any(abs(f.y1 - m.y1) < 1.5 for m in many) for f in few) / len(few)


def _are_columns(sides: tuple[list[Line], list[Line]]) -> bool:
    prose = [_is_prose(s) for s in sides]
    if all(prose):
        return True
    # Running text beside a chart: read them apart too. In a table the two sides line up instead.
    return any(prose) and all(sides) and _same_rows(*sides) < 0.5


def _bands(lines: list[Line], x: float) -> list[tuple[str, list[Line]]]:
    """Cut the page at every line that crosses x (a heading, for example)."""
    out: list[tuple[str, list[Line]]] = []
    for ln in sorted(lines, key=lambda ln: (ln.mid, ln.x0)):
        kind = "across" if ln.x0 < x < ln.x1 else "sides"
        if out and out[-1][0] == kind:
            out[-1][1].append(ln)
        else:
            out.append((kind, [ln]))
    return out


def _sides(band: list[Line], x: float) -> tuple[list[Line], list[Line]]:
    return [ln for ln in band if ln.x1 <= x], [ln for ln in band if ln.x0 >= x]


def _gap_between_columns(lines: list[Line]) -> float | None:
    """The x position that separates the most running text into two columns, if there is one."""
    left, right = min(ln.x0 for ln in lines), max(ln.x1 for ln in lines)
    best, best_x = 0, None
    for step in range(20, 81):
        x = left + (right - left) * step / 100
        score = sum(sum(len(ln.text) for ln in band) for kind, band in _bands(lines, x)
                    if kind == "sides" and _are_columns(_sides(band, x)))
        if score > best:
            best, best_x = score, x
    return best_x


def _rows(lines: list[Line]) -> str:
    """Plain top-to-bottom, left-to-right text, with a blank line between paragraphs."""
    rows: list[list[Line]] = []
    for ln in sorted(lines, key=lambda ln: (ln.mid, ln.x0)):
        if rows and abs(ln.mid - rows[-1][0].mid) < 0.5 * (ln.y1 - ln.y0):
            rows[-1].append(ln)
        else:
            rows.append([ln])
    out, bottom = "", None
    for row in rows:
        top, height = min(ln.y0 for ln in row), max(ln.y1 - ln.y0 for ln in row)
        if bottom is not None:
            out += "\n\n" if top - bottom > 0.6 * height else "\n"
        out += " ".join(ln.text for ln in sorted(row, key=lambda ln: ln.x0))
        bottom = max(ln.y1 for ln in row)
    return out


def order_lines(lines: list[Line]) -> str:
    if not lines:
        return ""
    x = _gap_between_columns(lines)
    if x is None:
        return _rows(lines)
    parts = []
    for kind, band in _bands(lines, x):
        sides = _sides(band, x)
        if kind == "sides" and _are_columns(sides):
            parts += [order_lines(s) for s in sides]      # a side may itself hold two columns
        else:
            parts.append(_rows(band))
    return "\n\n".join(parts)


def _line_text(spans: list[dict]) -> str:
    """Joins the pieces of one line and keeps separate numbers separate.

    A small raised number is a footnote mark: left in, "2025" with footnote 62 would read as
    202562. A raised number in full size is a chart label, so it stays, after a space.
    """
    size = max((span["size"] for span in spans), default=0)
    out = ""
    for span in spans:
        text, raised = span["text"], bool(span["flags"] & 1)
        if raised and span["size"] < 0.9 * size and text.strip(" ,").isdigit():
            continue
        if raised and out[-1:].isdigit() and text[:1].isdigit():
            out += " "
        out += text
    return out.strip()


def page_text(page) -> str:
    """Text of one PyMuPDF page in reading order."""
    lines: list[Line] = []
    for block in page.get_text("dict")["blocks"]:
        for raw in block.get("lines", []):
            text = _line_text(raw["spans"])
            if not text:
                continue
            ln = Line(*raw["bbox"], text)
            # Shadowed headings are stored twice, a hair apart. Keep one.
            if not any(o.text == text and abs(o.x0 - ln.x0) < 4 and abs(o.y0 - ln.y0) < 4 for o in lines[-40:]):
                lines.append(ln)
    return order_lines(lines)
