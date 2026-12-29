"""Reading reports: spreadsheets, page ranges, written-out pages, web articles, and sites that refuse a download."""
import csv

import openpyxl

from media_agent.config import corrections, settings, snapshot_dir
from media_agent.corpus import (CATALOGUE, TRANSCRIPT_DIR, chunk_report, clean_web_text, corrected, find_source_file, join_short_pages,
                                load_catalogue, parse_pages)
from media_agent.index import Snapshot, build_snapshot
from media_agent.pieces import PIECE_CHARS, search_pieces, split_pieces
from media_agent.retrieve import bm25, retrieve, top_of_list_first
from media_agent.schemas import Brief, Chunk, Report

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
    text = "Horror films in Hindi cinema and their audience, part {}. " + "More about the films. " * 8
    limit = settings()["retrieval"]["max_per_report"]
    snap = library(tmp_path, [("horror-2026", "public_highlights", [text.format(n) for n in range(4)]),
                              ("horror-2026-full", "full_pdf", [text.format(n) for n in range(4, 8)])])
    ev, _ = retrieve(snap, Brief(question="horror films audience in Hindi cinema"), None, FakeEmbedder())
    assert len(ev) == limit < 8                                   # both files are counted together


def test_articles_do_not_crowd_out_reports(tmp_path):
    line = "Horror films audience in Hindi cinema."
    rows = [(f"article-{n}", "article", [line + f" Article number {n} has more to say here."]) for n in range(9)]
    rows += [(f"report-{n}", "full_pdf", [line + f" This longer report, number {n}, also looks at other kinds of films."])
             for n in range(3)]
    ev, _ = retrieve(library(tmp_path, rows), Brief(question="horror films audience in Hindi cinema"), None, FakeEmbedder())
    kinds = [e.kind for e in ev]
    assert kinds.count("article") == settings()["retrieval"]["max_articles"] and kinds.count("full_pdf") == 3


def test_one_title_per_page_becomes_one_list(tmp_path):
    titles = [f"{n}\n\nSHOW NUMBER {n}\n\n{30 - n}.5 Mn\n\nHindi Fiction Series | SomeApp" for n in range(1, 15)]
    pages = ["Foreword. " + "This report lists the most watched shows. " * 8, *titles, "Thank you. " + "Contact us for more. " * 12]
    snap = library(tmp_path, [("top-shows-2026", "full_pdf", pages)])
    assert [(c.page, c.page_to) for c in snap.chunks] == [(1, 0), (2, 13), (14, 15), (16, 0)]
    lines = snap.by_id["top-shows-2026:p2:0"].text.split("\n\n")
    assert lines[0] == "top-shows-2026: list on pages 2 to 13"
    assert lines[1] == "1, SHOW NUMBER 1, 29.5 Mn, Hindi Fiction Series | SomeApp" and len(lines) == 13
    assert join_short_pages(snap.chunks, "top-shows-2026") == snap.chunks       # doing it twice changes nothing
    ev, _ = retrieve(snap, Brief(question="Which show was the most watched, show number 1?"), None, FakeEmbedder())
    assert "pages 2 to 13" in {e.pages for e in ev} and "page 1" in {e.pages for e in ev}


def test_a_few_short_pages_stay_apart():
    short = [Chunk(chunk_id=f"r:p{p}:0", report_id="r", page=p, text="A picture with a short caption") for p in (1, 2, 3, 7, 8)]
    assert join_short_pages(short, "R") == short


def test_pieces_carry_the_report_and_page_heading():
    rep = report()
    text = "\n".join(f"Line {n} says something about the audience of Hindi films in small towns." for n in range(20))
    chunks = [Chunk(chunk_id="r-2026:p3:0", report_id="r-2026", page=3, text="Small towns\n" + text),
              Chunk(chunk_id="r-2026:p3:1", report_id="r-2026", page=3, text="Tickets cost 173 rupees.")]
    rows, texts = search_pieces(chunks, {"r-2026": rep})
    top = f"{rep.title} ({rep.publisher}, {rep.year})"
    assert rows == sorted(rows) and set(rows) == {0, 1} and rows.count(0) >= 2
    assert all(t.startswith(top) and len(t) < PIECE_CHARS + 300 for t in texts)
    assert texts[-1] == f"{top} | Small towns\nTickets cost 173 rupees."
    assert "".join(split_pieces(text)).replace("\n", "") == text.replace("\n", "")     # nothing is lost


def test_word_search_ignores_word_endings_and_lists_start_at_the_top(tmp_path):
    heading = "Most watched Hindi films on SomeApp, by number of views."
    part = [heading + "\n" + "\n".join(f"Number {n}, Film {n}: {90 - n} million views." for n in range(a, a + 50)) for a in (1, 51)]
    snap = library(tmp_path, [("someapp-2026", "full_pdf", ["\n".join(part)]),
                              ("other-2026", "full_pdf", ["Ticket prices went up in the big cities again, says the study."])])
    assert bm25(snap, "price of tickets", 5, {c.chunk_id for c in snap.chunks}) == ["other-2026:p1:0"]
    first, last = "someapp-2026:p1:0", snap.chunks[-1].chunk_id
    assert first != last
    key = snap.list_of[first]                 # each part repeats the heading in the real library, so they are one list
    snap.list_of[last], snap.parts_of_list[key] = key, [first, last]
    ranked = [(last, 0.9), ("other-2026:p1:0", 0.5), (first, 0.4)]
    assert top_of_list_first(snap, ranked, {c.chunk_id for c in snap.chunks}) == [(first, 0.9), ("other-2026:p1:0", 0.5), (last, 0.4)]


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


def test_wrongly_read_text_is_put_right():
    fix = corrections()[0]
    page = Chunk(chunk_id="x:p1:0", report_id=fix["report_id"], page=fix["page"], text=f"Before. {fix['wrong']} After.")
    other = page.model_copy(update={"page": fix["page"] + 1})
    assert corrected([page, other]) == [page.model_copy(update={"text": f"Before. {fix['right']} After."}), other]


def test_library_has_every_correction():
    snap = Snapshot(snapshot_dir())
    for fix in corrections():
        text = "\n".join(c.text for c in snap.chunks if (c.report_id, c.page) == (fix["report_id"], fix["page"]))
        assert fix["right"] in text and fix["wrong"] not in text, fix["why"]
