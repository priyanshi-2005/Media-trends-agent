"""Step 1 of the offline pipeline: report catalogue -> page-level chunks.

The catalogue (data/catalogue.csv) is the human-approved list of reports.
Only rows with status=approved enter a snapshot. Each PDF page keeps its page
number, which is what makes every citation checkable.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

from .config import DATA_DIR
from .layout import page_text
from .schemas import Chunk, Report

CATALOGUE = DATA_DIR / "catalogue.csv"
RAW_DIR = DATA_DIR / "raw"
MAX_CHARS = 1800      # long pages are split so one chunk stays focused


def load_catalogue(path: Path = CATALOGUE, only_approved: bool = True) -> list[Report]:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    reports = []
    for r in rows:
        rep = Report(
            report_id=r["report_id"].strip(), title=r["title"].strip(), publisher=r["publisher"].strip(),
            year=int(r["year"]), url=r["url"].strip(),
            formats=[x.strip() for x in r.get("formats", "").split("|") if x.strip()],
            language=r.get("language", "en").strip() or "en",
            kind=(r.get("kind") or "full_pdf").strip(),
            status=r.get("status", "candidate").strip(), notes=r.get("notes", "").strip(),
        )
        if not only_approved or rep.status == "approved":
            reports.append(rep)
    return sorted(reports, key=lambda r: r.report_id)    # stable order


def _clean(text: str) -> str:
    text = text.replace("­", "")                    # soft hyphens
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


# Web pages end with menus and "related articles" about OTHER reports. Anything after
# these markers is cut, so a page can never be cited for another report's numbers.
WEB_FOOTER_MARKERS = ("Related Insights", "Subscribe to stay updated", "You can read the coverage",
                      "Share this Insight\nRelated")
WEB_NOISE_LINES = {"Loading…", "Share this Insight", "READ ›", "×"}


def clean_web_text(text: str) -> str:
    lines = [ln for ln in text.splitlines() if not ln.startswith("Source: http")]
    text = "\n".join(ln for ln in lines if ln.strip() not in WEB_NOISE_LINES)
    cut = min((i for i in (text.find(m) for m in WEB_FOOTER_MARKERS) if i > 0), default=len(text))
    return text[:cut].strip()


def _split(text: str) -> list[str]:
    """Split into chunks of at most MAX_CHARS, only at line or sentence boundaries."""
    if len(text) <= MAX_CHARS:
        return [text]
    units: list[str] = []
    for line in text.split("\n"):
        if len(line) <= MAX_CHARS:
            units.append(line)
        else:   # a very long line: break at sentence ends
            units.extend(re.split(r"(?<=[.!?])\s+", line))
    parts, buf = [], ""
    for u in units:
        if buf and len(buf) + len(u) + 1 > MAX_CHARS:
            parts.append(buf.strip())
            buf = ""
        buf += u + "\n"
    if buf.strip():
        parts.append(buf.strip())
    return [p[i:i + MAX_CHARS] for p in parts for i in range(0, len(p), MAX_CHARS)]


def find_source_file(report_id: str, raw_dir: Path = RAW_DIR) -> Path | None:
    for ext in (".pdf", ".txt", ".md"):
        p = raw_dir / f"{report_id}{ext}"
        if p.exists():
            return p
    return None


def chunk_report(report: Report, path: Path) -> list[Chunk]:
    """PDF -> one or more chunks per page. .txt/.md files use '\\f' as a page break."""
    if path.suffix == ".pdf":
        import pymupdf
        with pymupdf.open(path) as doc:
            pages = [page_text(page) for page in doc]
    else:
        raw = path.read_text(encoding="utf-8")
        pages = [clean_web_text(p) for p in raw.split("\f")] if raw.startswith("Source: http") else raw.split("\f")
    chunks = []
    for pno, raw in enumerate(pages, start=1):
        text = _clean(raw)
        if len(text) < 40:          # blank, cover or image-only page
            continue
        for n, part in enumerate(_split(text)):
            chunks.append(Chunk(chunk_id=f"{report.report_id}:p{pno}:{n}",
                                report_id=report.report_id, page=pno, text=part))
    return chunks
