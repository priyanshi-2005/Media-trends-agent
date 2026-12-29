"""Step 1 of the offline pipeline: report catalogue -> page-level chunks.

The catalogue (data/catalogue.csv) is the human-approved list of reports.
Only rows with status=approved enter a snapshot. Each PDF page keeps its page
number, which is what makes every citation checkable.

Some sources are not downloaded. Their text is in data/transcripts/ instead:
  - a few reports are pictures without readable text; their pages were written out by hand
  - news and company articles are not copied; the file lists their facts in our own words
"""
from __future__ import annotations

import csv
import re
from collections import Counter
from itertools import groupby
from pathlib import Path

from .config import DATA_DIR, corrections
from .layout import page_text
from .schemas import Chunk, Report

CATALOGUE = DATA_DIR / "catalogue.csv"
RAW_DIR = DATA_DIR / "raw"
TRANSCRIPT_DIR = DATA_DIR / "transcripts"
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
            file_url=(r.get("file_url") or "").strip(), pages=(r.get("pages") or "").strip(),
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
    lines = [ln for ln, _ in groupby(text[:cut].strip().split("\n"))]     # the title is often repeated
    return "\n".join(_without_author_box(lines)).strip()


def _without_author_box(lines: list[str]) -> list[str]:
    """Leaves out the writers' biographies under an article: they start at the first line that
    is only the name of a writer from the "By ..." line at the top."""
    by = next((i for i, ln in enumerate(lines[:15]) if ln.startswith("By ")), None)
    if by is None:
        return lines
    writers = {name.strip() for name in lines[by][3:].split(",")}
    end = next((i for i in range(by + 1, len(lines)) if lines[i].strip() in writers), len(lines))
    return lines[:end]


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


def find_source_file(report_id: str, raw_dir: Path = RAW_DIR, transcript_dir: Path = TRANSCRIPT_DIR) -> Path | None:
    written_out = transcript_dir / f"{report_id}.md"
    if written_out.exists():
        return written_out
    for ext in (".pdf", ".xlsx", ".txt", ".md"):
        p = raw_dir / f"{report_id}{ext}"
        if p.exists():
            return p
    return None


def parse_pages(spec: str) -> set[int]:
    """"3-5,9" -> {3, 4, 5, 9}. An empty text means every page, returned as an empty set."""
    out: set[int] = set()
    for part in filter(None, (p.strip() for p in spec.split(","))):
        first, _, last = part.partition("-")
        out.update(range(int(first), int(last or first) + 1))
    return out


_PAGE_MARK = re.compile(r"^=== page (\d+) ===$", flags=re.M)     # used in data/transcripts/


def _read_pages(path: Path) -> list[tuple[int, str]]:
    """(page number, text) for each page of a downloaded report."""
    if path.suffix == ".pdf":
        import pymupdf
        with pymupdf.open(path) as doc:
            return [(n, page_text(page)) for n, page in enumerate(doc, start=1)]
    raw = path.read_text(encoding="utf-8")
    marked = _PAGE_MARK.split(raw)
    if len(marked) > 1:
        return [(int(n), text) for n, text in zip(marked[1::2], marked[2::2])]
    parts = raw.split("\f")
    if raw.startswith("Source: http"):
        parts = [clean_web_text(p) for p in parts]
    return list(enumerate(parts, start=1))


# Netflix lists every title in the world in one spreadsheet, without a language column.
# Hindi titles are recognised by their Hindi (Devanagari) name or by "(Hindi)" after the name.
_HINDI_TITLE = re.compile(r"[\u0900-\u097f]|\(Hindi\)")
_TITLES_PER_PASSAGE = 12
_MAX_TITLES = 120        # per sheet; the titles below that have very few views


def _netflix_passages(path: Path) -> list[tuple[int, str]]:
    """(sheet number, passage) with the Hindi titles of a Netflix "What We Watched" spreadsheet."""
    import openpyxl
    out = []
    for sheet_no, sheet in enumerate(openpyxl.load_workbook(path, read_only=True), start=1):
        rows = [[c for c in row if c is not None] for row in sheet.iter_rows(values_only=True)]
        rows = [r for r in rows if r]
        period = re.search(r"from (\w+ to \w+ \d{4})", " ".join(str(r[0]) for r in rows[:5])).group(1)
        kind = "films" if sheet.title.lower().startswith(("film", "movie")) else "series and shows"
        titles = [r for r in rows if len(r) >= 5 and _HINDI_TITLE.search(str(r[0])) and isinstance(r[-1], int)]
        titles.sort(key=lambda r: (-r[-1], str(r[0])))
        titles = titles[:_MAX_TITLES]
        for start in range(0, len(titles), _TITLES_PER_PASSAGE):
            lines = [f"Most watched Hindi {kind} on Netflix worldwide, {period}, by number of views."]
            for rank, r in enumerate(titles[start:start + _TITLES_PER_PASSAGE], start=start + 1):
                name = str(r[0]).split(" // ")[0].strip()
                lines.append(f"Number {rank}, {name}: {r[-1] / 1e6:.1f} million views, "
                             f"{r[-3] / 1e6:.1f} million hours viewed.")
            out.append((sheet_no, "\n".join(lines)))
    return out


def chunk_report(report: Report, path: Path) -> list[Chunk]:
    """One or more passages per page. Pages keep their number, so every fact can be checked."""
    if path.suffix == ".xlsx":
        passages = _netflix_passages(path)
    else:
        wanted = parse_pages(report.pages)
        passages = [(page, part) for page, raw in _read_pages(path) if not wanted or page in wanted
                    for part in _parts(raw)]
    counts: dict[int, int] = {}
    chunks = []
    for page, text in passages:
        n = counts.get(page, 0)
        counts[page] = n + 1
        chunks.append(Chunk(chunk_id=f"{report.report_id}:p{page}:{n}", report_id=report.report_id, page=page, text=text))
    return join_short_pages(chunks, report.title)


def corrected(chunks: list[Chunk]) -> list[Chunk]:
    """Puts right the text that a report file gives wrongly, such as a hidden number under the visible one."""
    out = []
    for c in chunks:
        text = c.text
        for fix in corrections():
            if (fix["report_id"], fix["page"]) == (c.report_id, c.page):
                text = text.replace(fix["wrong"], fix["right"])
        out.append(c if text == c.text else c.model_copy(update={"text": text}))
    return out


# Some reports show a ranking with one title on each page ("1, SPECIAL OPS S2, 29.6 Mn").
# One title alone does not say what the list is, so such pages are joined into one passage,
# with the title of the report as its heading.
SHORT_PAGE = 200         # letters
MIN_SHORT_PAGES = 4      # this many short pages in a row are one list
MAX_JOINED_PAGES = 12    # the length of one joined passage


def join_short_pages(chunks: list[Chunk], title: str) -> list[Chunk]:
    """Joins runs of very short pages. The passage records its first and last page."""
    parts_of = Counter(c.page for c in chunks)
    out: list[Chunk] = []
    run: list[Chunk] = []

    def close_run() -> None:
        if len(run) < MIN_SHORT_PAGES:
            out.extend(run)
        else:
            for start in range(0, len(run), MAX_JOINED_PAGES):
                part = run[start:start + MAX_JOINED_PAGES]
                lines = [", ".join(ln.strip() for ln in c.text.splitlines() if ln.strip()) for c in part]
                heading = f"{title}: list on pages {part[0].page} to {part[-1].page}"
                out.append(part[0].model_copy(update={"page_to": part[-1].page, "text": "\n\n".join([heading, *lines])}))
        run.clear()

    for c in chunks:
        short = parts_of[c.page] == 1 and len(c.text) < SHORT_PAGE
        if run and not (short and c.page == run[-1].page + 1):
            close_run()
        if short:
            run.append(c)
        else:
            out.append(c)
    close_run()
    return out


def _parts(raw: str) -> list[str]:
    text = _clean(raw)
    return _split(text) if len(text) >= 40 else []       # skip blank, cover and picture-only pages
