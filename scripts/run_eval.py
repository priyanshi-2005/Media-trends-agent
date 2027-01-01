"""Runs eval/questions.yaml through the real agent, twice, and writes a report.

Checks per question:
  * status matches what we expect (answer vs insufficient evidence)
  * retrieval hit: one of the expected reports is among the cited sources
  * same facts: two fresh runs give the same status and the same facts (cited passage + numbers)
  * repeatable: stricter; the story ideas must also cite the same passages
The two runs share nothing: each has its own answer cache and its own search cache.
Writes eval/results.md and eval/results.json.
"""
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from media_agent.graph import Agent, render_markdown  # noqa: E402
from media_agent.nvidia import NvidiaClient, _DiskCache  # noqa: E402
from media_agent.schemas import Brief, study_of  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
questions = yaml.safe_load(open(os.path.join(ROOT, "eval", "questions.yaml"), encoding="utf-8"))


def fresh_agent():   # empty caches, so each run really searches and really calls the model
    tmp = Path(tempfile.mkdtemp())
    llm = NvidiaClient(cache_path=tmp / "nvidia.sqlite")
    llm.busy_wait_s = 1800      # when the free NVIDIA limit is reached, wait instead of losing the question
    return Agent(llm=llm, answer_cache=_DiskCache(tmp / "answers.sqlite"))


NUMBER = re.compile(r"\d+(?:[.,]\d+)*")


def facts(ans):
    """What each fact rests on: the cited passage and the numbers it states."""
    chunk = {e.evidence_id: e.chunk_id for e in ans.evidence}
    return {(chunk[e], tuple(sorted(set(NUMBER.findall(c.text))))) for c in ans.claims if c.type == "fact"
            for e in c.evidence_ids}


def overlap(a, b):
    return len(a & b) / len(a | b) if a | b else 1.0


def key(ans):
    """Same outcome = same status, same cited pages and the same numbers in the facts.
    The hosted model can word a sentence differently between runs even at temperature 0,
    so exact wording is reported separately (same_wording) and not counted here."""
    nums = sorted({n for c in ans.claims if c.type == "fact" for n in re.findall(r"\d+(?:[.,]\d+)?", c.text)})
    return ans.status, sorted({e.chunk_id for e in ans.evidence}), nums


def wording(ans):
    return [(c.type, c.text, tuple(c.evidence_ids)) for c in ans.claims]


runs = [fresh_agent(), fresh_agent()]
rows, md = [], ["# Evaluation results", ""]
for q in questions:
    brief = Brief(question=q["question"], user_type=q.get("user_type", "story_writer"))
    t = time.time()
    try:
        a1 = runs[0].ask(brief)
        a2 = runs[1].ask(brief)
    except Exception as e:
        rows.append({"id": q["id"], "error": f"{type(e).__name__}: {e}"})
        md += [f"## {q['id']}: {q['question']}", "", f"**ERROR** {type(e).__name__}: {e}", ""]
        continue
    cited = {e.report_id for e in a1.evidence}
    answered = a1.status in ("answered", "partial")
    status_ok = answered if q["expect"] == "answer" else not answered
    hit = bool({study_of(c) for c in cited} & {study_of(r) for r in q["should_cite"]}) if q["should_cite"] else None
    same = key(a1) == key(a2)
    row = {"id": q["id"], "status": a1.status, "status_ok": status_ok, "retrieval_hit": hit,
           "same_facts": a1.status == a2.status and facts(a1) == facts(a2),
           "fact_overlap": round(overlap(facts(a1), facts(a2)), 2),
           "repeatable": same, "same_wording": wording(a1) == wording(a2),
           "same_retrieval": a1.retrieved == a2.retrieved,
           "degraded": bool(a1.notes or a2.notes), "cited": sorted(cited), "withheld": len(a1.withheld),
           "seconds": round(time.time() - t, 1),
           "runs": [{"status": a.status, "selected": a.selected, "facts": [c.text for c in a.claims if c.type == "fact"]}
                    for a in (a1, a2)]}
    rows.append(row)
    md += [f"## {q['id']}: {q['question']}", "",
           f"status_ok={status_ok} · retrieval_hit={hit} · same_facts={row['same_facts']} · repeatable={same} · withheld={len(a1.withheld)}", "",
           render_markdown(a1), "", "---", ""]

ok = [r for r in rows if "error" not in r]
summary = {
    "questions": len(rows), "errors": len(rows) - len(ok),
    "status_ok": sum(r["status_ok"] for r in ok),
    "retrieval_hit": f'{sum(1 for r in ok if r["retrieval_hit"])}/{sum(1 for r in ok if r["retrieval_hit"] is not None)}',
    "same_facts": sum(r["same_facts"] for r in ok),
    "average_fact_overlap": round(sum(r["fact_overlap"] for r in ok) / max(len(ok), 1), 2),
    "repeatable": sum(r["repeatable"] for r in ok),
    "same_wording": sum(r["same_wording"] for r in ok),
    "same_retrieval": sum(r["same_retrieval"] for r in ok),
    "degraded_runs": sum(r["degraded"] for r in ok),
}
table = ["| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |", "|---|---|---|---|---|---|---|---|---|---|"]
table += [f'| {r["id"]} | {r.get("status", "ERROR")} | {r.get("status_ok", "")} | {r.get("retrieval_hit", "")} | '
          f'{r.get("same_facts", "")} | {r.get("fact_overlap", "")} | '
          f'{r.get("repeatable", "")} | {r.get("same_retrieval", "")} | {r.get("withheld", "")} | {r.get("seconds", "")} |' for r in rows]
head = ["# Evaluation summary", "", "```", json.dumps(summary, indent=1), "```", ""] + table + [""]
open(os.path.join(ROOT, "eval", "results.md"), "w", encoding="utf-8").write("\n".join(head + md))
json.dump({"summary": summary, "rows": rows},
          open(os.path.join(ROOT, "eval", "results.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("\n".join(head))
if os.environ.get("GITHUB_STEP_SUMMARY"):
    open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write("\n".join(head))
