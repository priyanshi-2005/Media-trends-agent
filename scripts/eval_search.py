"""Search test: does the agent find the right report? Needs no API key.

For each question in eval/search_questions.yaml it runs the same search the agent uses
and checks whether one of the 8 passages it keeps comes from an accepted report.
It compares word search alone with the full search (word + meaning search), per language,
and writes eval/search_results.json and eval/search_results.md.
The processor is recorded, because the int8 search model can behave differently on some CPUs.
"""
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import yaml  # noqa: E402

from media_agent.config import ROOT, snapshot_dir  # noqa: E402
from media_agent.embedder import LocalEmbedder  # noqa: E402
from media_agent.index import Snapshot  # noqa: E402
from media_agent.retrieve import retrieve  # noqa: E402
from media_agent.schemas import Brief  # noqa: E402

LANGS = {"hi": "Hindi script", "hing": "Hinglish", "en": "English"}


def processor() -> dict:
    name, flags = platform.processor() or platform.machine(), ""
    try:
        if Path("/proc/cpuinfo").exists():
            text = Path("/proc/cpuinfo").read_text()
            name = next((l.split(":", 1)[1].strip() for l in text.splitlines() if l.startswith("model name")), name)
            flags = next((l for l in text.splitlines() if l.startswith("flags")), "")
        elif sys.platform == "darwin":
            name = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip()
    except Exception:
        pass
    return {"name": name, "machine": platform.machine(),
            "vnni": "avx512_vnni" in flags or "avx_vnni" in flags}


def main() -> None:
    questions = yaml.safe_load(open(ROOT / "eval" / "search_questions.yaml", encoding="utf-8"))
    snap = Snapshot(snapshot_dir())
    t = time.time()
    embedder = LocalEmbedder()
    load_s = time.time() - t
    counts = {mode: {k: 0 for k in [*LANGS, "all"]} for mode in ("word", "full")}
    totals = {k: 0 for k in [*LANGS, "all"]}
    rows, times = [], []
    for q in questions:
        brief, accept = Brief(question=q["question"]), set(q["accept"])
        word, _ = retrieve(snap, brief, None, None)
        t = time.time()
        full, trace = retrieve(snap, brief, None, embedder)
        times.append(time.time() - t)
        if trace["degraded"]:
            raise SystemExit(f"meaning search did not run: {trace['degraded']}")
        found = {"word": any(e.report_id in accept for e in word), "full": any(e.report_id in accept for e in full)}
        for k in (q["language"], "all"):
            totals[k] += 1
            for mode in found:
                counts[mode][k] += found[mode]
        rows.append({"id": q["id"], "language": q["language"], **found,
                     "top_reports": list(dict.fromkeys(e.report_id for e in full))[:4]})
    result = {"processor": processor(), "model": embedder.id, "snapshot": snap.id,
              "model_load_s": round(load_s, 1), "search_ms_median": round(1000 * sorted(times)[len(times) // 2]),
              "found": {m: {k: f"{v}/{totals[k]}" for k, v in c.items()} for m, c in counts.items()},
              "questions": rows}
    out = ROOT / "eval"
    (out / "search_results.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = ["# Search test results", "",
          f"How often the right report is among the 8 passages the agent keeps, for "
          f"{totals['all']} questions written in other words than the reports use.", "",
          "| Language | Word search only | Word + meaning search |", "|---|---:|---:|"]
    md += [f"| {label} | {counts['word'][k]} of {totals[k]} | {counts['full'][k]} of {totals[k]} |"
           for k, label in [*LANGS.items(), ("all", "**All**")]]
    p = result["processor"]
    md += ["", f"Search model: `{embedder.id['model']}`. Processor: {p['name']} ({p['machine']}, "
               f"VNNI {'yes' if p['vnni'] else 'no'}). Median search time: {result['search_ms_median']} ms.", ""]
    (out / "search_results.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
