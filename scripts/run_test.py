"""The 100-question test: is the answer right, and if not, where does it go wrong?

    python scripts/run_test.py open              # 70 questions, used to find and fix what fails
    python scripts/run_test.py unseen            # 30 questions, asked only for the final score
    python scripts/run_test.py new               # 100 more questions, to compare two search models
    python scripts/run_test.py open --search     # only the search step, works without an API key

Each question in eval/test_questions.yaml and eval/new_questions.yaml has the facts that a right answer must contain and the
reports that hold them. The script looks for those facts first in the passages that the search found
in these reports and then in the answer, so every failure gets a reason:
  no passage       the search did not find a page with the fact
  left out         the passage was there, but the answer does not contain the fact
  refused          the agent said "Not enough evidence" although the passage was there
  should refuse    the agent answered a question that the reports do not cover
  error            the model could not be reached
Writes eval/test_<split>.md and .json, or eval/test_<split>_search.* with --search. --name gives another file name.
"""
import argparse
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from media_agent.config import ROOT, settings, snapshot_dir  # noqa: E402
from media_agent.schemas import Brief, study_of  # noqa: E402

QUESTIONS = [ROOT / "eval" / "test_questions.yaml", ROOT / "eval" / "new_questions.yaml"]
LANGUAGES = {"en": "English", "hing": "Hinglish", "hi": "Hindi script"}
USERS = {"story_writer": "Story writer", "agency": "Agency"}
BUSY_WAIT_S = 1800      # when the free NVIDIA limit is reached, wait up to 30 minutes instead of losing the question
DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def plain(text: str) -> str:
    """One way of writing for both sides: "₹1,278 Cr", "57 percent" and "15–19%" become "1278 cr", "57%" and "15-19%"."""
    text = " ".join(text.lower().translate(DIGITS).replace("–", "-").replace("’", "'").replace("₹", "").split())
    text = re.sub(r"(?<=\d),(?=\d)", "", text)
    return re.sub(r"\s*(?:%|per ?cent\b|प्रतिशत|फ़ीसदी|फीसदी)", "%", text)


def contains(fact: str, text: str) -> bool:
    """True when any of the forms of the fact ("a|b") is in the text. A number only counts as a whole number."""
    text = plain(text)
    for form in fact.split("|"):
        form = plain(form)
        pattern = (r"(?<![\d.])" if form[0].isdigit() else "") + re.escape(form) + (r"(?!\d|\.\d)" if form[-1].isdigit() else "")
        if re.search(pattern, text):
            return True
    return False


def load(split: str) -> list[dict]:
    return [q for f in QUESTIONS for q in yaml.safe_load(f.read_text(encoding="utf-8")) if q["split"] == split]


def mark(q: dict, passages: list[str], answer=None) -> dict:
    """The result of one question. answer is None when only the search was run."""
    in_passages = sum(contains(f, " ".join(passages)) for f in q["facts"])
    need = len(q["facts"])
    if q["expect"] == "insufficient":
        refused = answer is None or answer.status == "insufficient_evidence"
        return {"result": "right" if refused else "wrong", "reason": "" if refused else "should refuse"}
    row = {"facts": need, "facts_in_passages": in_passages}
    if answer is None:
        return row | {"result": "right" if in_passages == need else "partly" if in_passages else "wrong",
                      "reason": "" if in_passages == need else "no passage"}
    said = " ".join([answer.summary, *(c.text for c in answer.claims if c.type == "fact")])
    in_answer = sum(contains(f, said) for f in q["facts"])
    refused = answer.status not in ("answered", "partial")
    result = "wrong" if refused or not in_answer else "right" if in_answer == need else "partly"
    reason = "" if result == "right" else "no passage" if in_passages < need else "refused" if refused else "left out"
    return row | {"facts_in_answer": in_answer, "result": result, "reason": reason}


def ask_all(questions: list[dict], search_only: bool) -> list[dict]:
    from media_agent.graph import Agent, english_version
    from media_agent.index import Snapshot
    from media_agent.nvidia import NvidiaClient, _DiskCache
    from media_agent.retrieve import retrieve

    snap = Snapshot(snapshot_dir())
    if search_only:
        from media_agent.embedder import LocalEmbedder
        embedder, llm = LocalEmbedder(), NvidiaClient() if os.environ.get("NVIDIA_API_KEY") else None
        if llm:
            llm.busy_wait_s = BUSY_WAIT_S
    else:   # empty caches, so that every question really goes to the model
        tmp = Path(tempfile.mkdtemp())
        llm = NvidiaClient(cache_path=tmp / "nvidia.sqlite")
        llm.busy_wait_s = BUSY_WAIT_S
        agent = Agent(llm=llm, answer_cache=_DiskCache(tmp / "answers.sqlite"))
    rows = []
    for q in questions:
        brief, answer, started = Brief(question=q["question"], user_type=q["user_type"]), None, time.time()
        row = {k: q.get(k) for k in ("id", "language", "user_type", "level", "topic", "question", "expect", "page", "answer")}
        try:
            if search_only:
                found = [e.chunk_id for e in retrieve(snap, brief, None, embedder, english_version(llm, brief.question) if llm else None)[0]]
            else:
                answer = agent.ask(brief)
                found = answer.retrieved
            right = {study_of(r) for r in q["accept"]}      # a number in another report can be there by chance
            row |= mark(q, [snap.by_id[c].text for c in found if study_of(snap.by_id[c].report_id) in right], answer)
            row["passages"] = found
            if answer is not None:
                row |= {"status": answer.status, "summary": answer.summary,
                        "said": [c.text for c in answer.claims if c.type == "fact"],
                        "cited": sorted({e.report_id for e in answer.evidence}),
                        "right_source": bool({study_of(e.report_id) for e in answer.evidence} & right) if q["accept"] else None,
                        "notes": answer.notes, "search_question": answer.search_question,
                        "selected": answer.selected}
        except Exception as e:   # one failed call must not lose the other results
            row |= {"result": "wrong", "reason": "error", "error": f"{type(e).__name__}: {e}"[:300]}
        rows.append(row | {"seconds": round(time.time() - started, 1)})
        print(f'{q["id"]} {row["result"]:<6} {row["reason"]}', flush=True)
    return rows


def report(rows: list[dict], split: str, search_only: bool) -> tuple[dict, str]:
    def score(some):
        return {"questions": len(some), **{r: sum(x["result"] == r for x in some) for r in ("right", "partly", "wrong")}}

    groups = [("All", rows)]
    groups += [(name, [r for r in rows if r["language"] == k]) for k, name in LANGUAGES.items()]
    groups += [(name, [r for r in rows if r["user_type"] == k]) for k, name in USERS.items()]
    groups += [("Answer is in the reports", [r for r in rows if r["expect"] == "answer"]),
               ("No answer in the reports", [r for r in rows if r["expect"] == "insufficient"])]
    reasons = {}
    for r in rows:
        if r["reason"]:
            reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
    summary = {"split": split, "search_only": search_only, "snapshot": settings()["snapshot"],
               "scores": {name: score(some) for name, some in groups if some}, "reasons": reasons}
    md = [f"# The 100-question test: {len(rows)} {split} questions" + (", search step only" if search_only else ""), "",
          "| Group | Questions | Right | Partly right | Wrong |", "|---|---:|---:|---:|---:|"]
    md += [f'| {name} | {s["questions"]} | {s["right"]} | {s["partly"]} | {s["wrong"]} |' for name, s in summary["scores"].items()]
    if reasons:
        md += ["", "| Why it was not right | Questions |", "|---|---:|"]
        md += [f"| {k} | {v} |" for k, v in sorted(reasons.items(), key=lambda x: (-x[1], x[0]))]
    for r in rows:
        md += ["", f'## {r["id"]}: {r["question"]}', "",
               f'**{r["result"].capitalize()}**' + (f' ({r["reason"]})' if r["reason"] else ""), "",
               f'- Right answer: {r["answer"]}' + (f' ({r["page"]})' if r["page"] else "")]
        if r.get("status"):
            md += [f'- The agent: {r["summary"]}'] + [f"  - {t}" for t in r["said"]]
        if r.get("error"):
            md += [f'- Error: {r["error"]}']
    return summary, "\n".join(md) + "\n"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("split", choices=["open", "unseen", "new"])
    p.add_argument("--search", action="store_true", help="run only the search step")
    p.add_argument("--name", help="name of the result files, without the ending")
    args = p.parse_args()
    rows = ask_all(load(args.split), args.search)
    summary, md = report(rows, args.split, args.search)
    name = args.name or f"test_{args.split}" + ("_search" if args.search else "")
    (ROOT / "eval" / f"{name}.json").write_text(json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=1) + "\n",
                                                encoding="utf-8")
    (ROOT / "eval" / f"{name}.md").write_text(md, encoding="utf-8")
    head = md.split("\n## ")[0]
    print("\n" + head)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(head)


if __name__ == "__main__":
    main()
