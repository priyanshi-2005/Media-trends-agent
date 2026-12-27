"""Downloads approved reports listed in data/catalogue.csv into data/raw/.

  * PDF links  -> data/raw/<report_id>.pdf
  * Netflix spreadsheets -> data/raw/<report_id>.xlsx
  * Web pages  -> data/raw/<report_id>.md  (visible text only, scripts/menus removed)

Pages that need a login must be saved by hand into data/raw/ with the same file name.
"""
import os
import sys
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit

import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from media_agent.corpus import RAW_DIR, find_source_file, load_catalogue  # noqa: E402

SKIP = {"script", "style", "nav", "header", "footer", "noscript", "svg", "form"}
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "tr", "br", "section", "article", "table"}


class _Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.out.append(data.strip() + " ")


def html_to_text(html: str) -> str:
    p = _Text()
    p.feed(html)
    lines = [" ".join(line.split()) for line in "".join(p.out).splitlines()]
    return "\n".join(line for line in lines if line)


# Text of the "checking your browser" pages some sites show to automated downloads.
BLOCKED_PAGE = ("request is being verified", "checking your browser", "verify you are human",
                "enable javascript and cookies")


MAX_FAILURES = 5     # a site that fails this often in a row is down: do not wait for it again and again


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    failed_in_a_row = Counter()      # per site
    for r in load_catalogue():
        if find_source_file(r.report_id):
            print("have   ", r.report_id)
            continue
        site = urlsplit(r.file_url or r.url).hostname
        if failed_in_a_row[site] >= MAX_FAILURES:
            print("SKIPPED", r.report_id, f"({site} does not answer)")
            continue
        try:
            resp = requests.get(r.file_url or r.url, timeout=60, headers={"User-Agent": "media-trends-agent/0.1 (research)"})
            resp.raise_for_status()
        except requests.RequestException as e:
            print("FAILED ", r.report_id, e)
            failed_in_a_row[site] += 1
            continue
        failed_in_a_row[site] = 0
        if resp.content[:4] == b"%PDF":
            (RAW_DIR / f"{r.report_id}.pdf").write_bytes(resp.content)
            print("pdf    ", r.report_id, len(resp.content) // 1024, "KB")
        elif resp.content[:2] == b"PK" and (r.file_url or r.url).lower().endswith(".xlsx"):
            (RAW_DIR / f"{r.report_id}.xlsx").write_bytes(resp.content)
            print("sheet  ", r.report_id, len(resp.content) // 1024, "KB")
        elif "html" in resp.headers.get("content-type", ""):
            text = html_to_text(resp.text)
            if any(sign in text.lower() for sign in BLOCKED_PAGE):
                print("BLOCKED", r.report_id, "(the site showed a robot check instead of the report)")
                continue
            (RAW_DIR / f"{r.report_id}.md").write_text(f"Source: {r.url}\n\n{text}", encoding="utf-8")
            print("page   ", r.report_id, len(text), "chars")
        else:
            print("MANUAL ", r.report_id, resp.headers.get("content-type"))


if __name__ == "__main__":
    main()
