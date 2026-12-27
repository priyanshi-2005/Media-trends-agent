"""Reading reports: spreadsheets, page ranges, written-out pages, web articles, and sites that refuse a download."""
import csv

import openpyxl

from media_agent.corpus import CATALOGUE, TRANSCRIPT_DIR, chunk_report, clean_web_text, find_source_file, load_catalogue, parse_pages
from media_agent.index import Snapshot, build_snapshot
from media_agent.retrieve import retrieve
from media_agent.schemas import Brief, Report

from conftest import FIX, FakeEmbedder


def report(**kw) -> Report:
    return Report(**{"report_id": "r-2026", "title": "T", "publisher": "P", "year": 2026, "url": "https://example.org/r", **kw})


def netflix_file(path):
    book = openpyxl.Workbook()
    book.remove(book.active)
    for sheet_name, first in (("Shows", "Taaza Show: Season 1 // \u0924\u093e\u091c\u093c\u093e"), ("Films", "Naya Film (Hindi)")):
        sheet = book.create_sheet(sheet_name)
        sheet.append([None, "What We Watched: A report on titles viewed from January to June 2026"])
        sheet.append([None, "Title", "Available Globally?", "Release Date", "Hours Viewed", "Runtime", "Views"])
        sheet.append([None, "Foreign Title", "Yes", "2026-01-01", 900_000_000, "1:00", 90_000_000])
        sheet.append([None, "Chhota (Hindi)", "Yes", "2026-01-01", 2_000_000, "1:00", 1_000_000])
        sheet.append([None, first, "Yes", "2026-01-01", 50_000_000, "2:00", 25_000_000])
    book.save(path)


def test_netflix_spreadsheet_keeps_hindi_titles_in_order(tmp_path):
    netflix_file(tmp_path / "r-2026.xlsx")
    chunks = chunk_report(report(), tmp_path / "r-2026.xlsx")
    assert [c.page for c in chunks] == [1, 2]                   # sheet number
    shows, films = chunks[0].text, chunks[1].text
    assert "Hindi series and shows" in shows and "January to June 2026" in shows
    assert "Number 1, Taaza Show: Season 1: 25.0 million views, 50.0 million hours viewed." in shows
    assert "Number 2, Chhota (Hindi)" in shows
    assert "Hindi films" in films and "Foreign Title" not in shows + films


def test_page_ranges():
    assert parse_pages("") == set()
    assert parse_pages("3-5, 9") == {3, 4, 5, 9}


def test_only_the_listed_pages_are_used_and_keep_their_number(tmp_path):
    pages = "\f".join(f"This is the text of page {n} and it is long enough to keep." for n in range(1, 6))
    (tmp_path / "r-2026.txt").write_text(pages, encoding="utf-8")
    chunks = chunk_report(report(pages="2,4-5"), tmp_path / "r-2026.txt")
    assert [c.chunk_id for c in chunks] == ["r-2026:p2:0", "r-2026:p4:0", "r-2026:p5:0"]


def test_written_out_pages_are_preferred_and_keep_their_number(tmp_path):
    raw, written = tmp_path / "raw", tmp_path / "transcripts"
    raw.mkdir(), written.mkdir()
    (raw / "r-2026.pdf").write_bytes(b"%PDF pictures only")
    (written / "r-2026.md").write_text(
        "=== page 7 ===\nWomen speak 27% of the lines in trailers of Hindi films.\n"
        "=== page 12 ===\nWomen hold 12% of the senior jobs in the studied films.\n", encoding="utf-8")
    src = find_source_file("r-2026", raw, written)
    assert src == written / "r-2026.md"
    assert [(c.page, c.text[:14]) for c in chunk_report(report(), src)] == [(7, "Women speak 27"), (12, "Women hold 12%")]


def test_article_text_without_menu_and_biographies():
    page = "\n".join(["Source: https://example.org/a", "", "Horror films", "Loading\u2026", "Horror films", "Horror films",
                      "By Asha Rao , Vir Sen", "Summary", "Three horror films were released.", "Authors", "Asha Rao",
                      "Asha has a degree in marketing.", "Related Insights", "Another article"])
    assert clean_web_text(page).split("\n") == ["Horror films", "By Asha Rao , Vir Sen", "Summary",
                                                "Three horror films were released.", "Authors"]


def test_report_stays_in_the_library_when_its_site_refuses_a_download(tmp_path):
    kw = dict(embedder=FakeEmbedder(), catalogue_path=FIX / "catalogue.csv", out_root=tmp_path)
    first = build_snapshot("a", raw_dir=FIX / "raw", **kw)
    before = (tmp_path / "a" / "chunks.jsonl").read_text(encoding="utf-8")
    again = build_snapshot("a", raw_dir=tmp_path / "empty", **kw)
    assert first["kept_from_last_build"] == [] and again["missing_sources"] == []
    assert len(again["kept_from_last_build"]) == 3
    assert (tmp_path / "a" / "chunks.jsonl").read_text(encoding="utf-8") == before


def library(tmp_path, rows):
    """rows: (report_id, kind, pages of text)"""
    raw = tmp_path / "raw"
    raw.mkdir()
    with open(tmp_path / "catalogue.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["report_id", "title", "publisher", "year", "url", "formats", "language", "kind", "status"])
        for rid, kind, pages in rows:
            w.writerow([rid, rid, "Test", 2026, "https://example.org/" + rid, "film_theatrical", "en", kind, "approved"])
            (raw / f"{rid}.txt").write_text("\f".join(pages), encoding="utf-8")
    build_snapshot("a", embedder=FakeEmbedder(), catalogue_path=tmp_path / "catalogue.csv", raw_dir=raw, out_root=tmp_path)
    return Snapshot(tmp_path / "a")


def test_short_page_and_full_file_of_a_report_count_as_one(tmp_path):
    text = "Horror films in Hindi cinema and their audience, part {}."
    snap = library(tmp_path, [("horror-2026", "public_highlights", [text.format(n) for n in (1, 2)]),
                              ("horror-2026-full", "full_pdf", [text.format(n) for n in (3, 4)])])
    ev, _ = retrieve(snap, Brief(question="horror films audience in Hindi cinema"), None, FakeEmbedder())
    assert len(ev) == 2                                          # max_per_report counts both files together


def test_articles_do_not_crowd_out_reports(tmp_path):
    line = "Horror films audience in Hindi cinema."
    rows = [(f"article-{n}", "article", [line + f" Article number {n} has more to say here."]) for n in range(6)]
    rows += [(f"report-{n}", "full_pdf", [line + f" This longer report, number {n}, also looks at other kinds of films."])
             for n in range(3)]
    ev, _ = retrieve(library(tmp_path, rows), Brief(question="horror films audience in Hindi cinema"), None, FakeEmbedder())
    kinds = [e.kind for e in ev]
    assert kinds.count("article") == 3 and kinds.count("full_pdf") == 3


def test_every_report_in_the_list_is_complete():
    rows = load_catalogue(only_approved=False)
    assert len({r.report_id for r in rows}) == len(rows)
    for r in load_catalogue():
        assert r.url.startswith("https://") and r.formats and 2022 <= r.year <= 2026, r.report_id
        assert r.kind in {"full_pdf", "public_highlights", "article"}, r.report_id
        parse_pages(r.pages)
    listed = {r.report_id for r in load_catalogue()}
    assert {p.stem for p in TRANSCRIPT_DIR.glob("*.md")} <= listed
    assert CATALOGUE.exists()


def test_download_does_not_wait_again_and_again_for_a_site_that_is_down(tmp_path, monkeypatch, capsys):
    import sys
    sys.path.insert(0, str(FIX.parents[1] / "scripts"))
    import download_reports as d
    asked = []

    def get(url, **kw):
        asked.append(url)
        if "down.example" in url:
            raise d.requests.ConnectionError("no answer")
        page = d.requests.Response()
        page.status_code, page._content, page.headers["content-type"] = 200, b"<p>A page with text.</p>", "text/html"
        return page

    rows = [report(report_id=f"a{n}", url=f"https://down.example/{n}") for n in range(9)]
    rows.append(report(report_id="b", url="https://up.example/b"))
    monkeypatch.setattr(d, "RAW_DIR", tmp_path)
    monkeypatch.setattr(d, "load_catalogue", lambda: rows)
    monkeypatch.setattr(d.requests, "get", get)
    d.main()
    assert len(asked) == d.MAX_FAILURES + 1 and (tmp_path / "b.md").exists()
    assert "SKIPPED a8" in capsys.readouterr().out
