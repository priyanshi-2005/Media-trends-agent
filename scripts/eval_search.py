"""Search test: does the agent find the right report? Needs no API key.

For each question in eval/search_questions.yaml it runs the same search the agent uses
and checks whether one of the passages it keeps comes from an accepted report.
It compares word search alone with the full search (word + meaning search), per language.
When NVIDIA_API_KEY is set it adds a third column: the full search that also uses the plain
English version of Hindi and Hinglish questions, as the agent does. It writes eval/search_results.json and eval/search_results.md.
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

from media_agent.config import ROOT, settings, snapshot_dir  # noqa: E402
from media_agent.embedder import LocalEmbedder  # noqa: E402
from media_agent.graph import english_version  # noqa: E402
from media_agent.index import Snapshot  # noqa: E402
from media_agent.retrieve import retrieve  # noqa: E402
from media_agent.schemas import Brief, study_of  # noqa: E402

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
    llm = None
    if os.environ.get("NVIDIA_API_KEY"):
        from media_agent.nvidia import NvidiaClient
        llm = NvidiaClient()
        llm.busy_wait_s = 1800      # when the free NVIDIA limit is reached, wait instead of losing the English version
    modes = ("word", "full", "english") if llm else ("word", "full")
    counts = {mode: {k: 0 for k in [*LANGS, "all"]} for mode in modes}
    totals = {k: 0 for k in [*LANGS, "all"]}
    rows, times = [], []
    for q in questions:
        brief, accept = Brief(question=q["question"]), {study_of(r) for r in q["accept"]}
        word, _ = retrieve(snap, brief, None, None)
        t = time.time()
        full, trace = retrieve(snap, brief, None, embedder)
        times.append(time.time() - t)
        if trace["degraded"]:
            raise SystemExit(f"meaning search did not run: {trace['degraded']}")
        found = {"word": any(study_of(e.report_id) in accept for e in word),
                 "full": any(study_of(e.report_id) in accept for e in full)}
        english = None
        if llm:
            try:
                english = english_version(llm, q["question"])
            except Exception as e:   # counted as a search without the English version
                print(f"WARNING {q['id']}: no English version ({type(e).__name__})", file=sys.stderr)
            withen, _ = retrieve(snap, brief, None, embedder, english or None)
            found["english"] = any(study_of(e.report_id) in accept for e in withen)
        for k in (q["language"], "all"):
            totals[k] += 1
            for mode in found:
                counts[mode][k] += found[mode]
        rows.append({"id": q["id"], "language": q["language"], **found, "english_version": english,
                     "top_reports": list(dict.fromkeys(e.report_id for e in full))[:4]})
    result = {"processor": processor(), "model": embedder.id, "snapshot": snap.id,
              "model_load_s": round(load_s, 1), "search_ms_median": round(1000 * sorted(times)[len(times) // 2]),
              "found": {m: {k: f"{v}/{totals[k]}" for k, v in c.items()} for m, c in counts.items()},
              "questions": rows}
    out = ROOT / "eval"
    (out / "search_results.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = ["# Search test results", "",
          f"How often the right report is among the {settings()['retrieval']['final_k']} passages the agent keeps, for "
          f"{totals['all']} questions written in other words than the reports use.", "",
          "| Language | Word search only | Word + meaning search |" + (" + English version of the question |" if llm else ""),
          "|---|---:|---:|" + ("---:|" if llm else "")]
    md += [f"| {label} | " + " | ".join(f"{counts[m][k]} of {totals[k]}" for m in modes) + " |"
           for k, label in [*LANGS.items(), ("all", "**All**")]]
    p = result["processor"]
    md += ["", f"Search models: `{embedder.id['model']}`. Processor: {p['name']} ({p['machine']}, "
               f"VNNI {'yes' if p['vnni'] else 'no'}). Median search time: {result['search_ms_median']} ms.", ""]
    (out / "search_results.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
