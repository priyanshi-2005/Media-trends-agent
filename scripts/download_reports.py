"""Downloads approved reports listed in data/catalogue.csv into data/raw/<report_id>.pdf.

Only direct PDF links are fetched. Pages that need a login or form must be
saved by hand into data/raw/ with the same file name.
"""
import os
import sys

import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from media_agent.corpus import RAW_DIR, load_catalogue  # noqa: E402

RAW_DIR.mkdir(parents=True, exist_ok=True)
for r in load_catalogue():
    dest = RAW_DIR / f"{r.report_id}.pdf"
    if dest.exists():
        print("have   ", r.report_id)
        continue
    try:
        resp = requests.get(r.url, timeout=60, headers={"User-Agent": "media-trends-agent/0.1"})
        if resp.ok and resp.content[:4] == b"%PDF":
            dest.write_bytes(resp.content)
            print("saved  ", r.report_id, len(resp.content) // 1024, "KB")
        else:
            print("MANUAL ", r.report_id, "not a direct PDF:", r.url)
    except requests.RequestException as e:
        print("FAILED ", r.report_id, e)
