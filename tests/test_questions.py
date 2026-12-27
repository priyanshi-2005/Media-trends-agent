"""The 100-question test itself: the split, and that every right answer really is on the page it names."""
import re
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

import run_test  # noqa: E402
from media_agent.config import snapshot_dir  # noqa: E402
from media_agent.index import Snapshot  # noqa: E402
from media_agent.schemas import Brief, Evidence, FinalAnswer, Claim  # noqa: E402

OPEN, UNSEEN = run_test.load("open"), run_test.load("unseen")


def test_100_different_questions():
    everything = OPEN + UNSEEN
    assert (len(OPEN), len(UNSEEN)) == (70, 30)
    assert len({q["id"] for q in everything}) == len({q["question"].lower() for q in everything}) == 100
    assert set(Counter(q["language"] for q in UNSEEN)) == {"en", "hing", "hi"}
    for q in everything:
        assert q["expect"] in ("answer", "insufficient") and q["user_type"] in ("story_writer", "agency"), q["id"]
        assert bool(q["facts"]) == bool(q["accept"]) == bool(q["page"]) == (q["expect"] == "answer"), q["id"]


def test_every_right_answer_is_on_its_page():
    snap = Snapshot(snapshot_dir())
    for q in OPEN + UNSEEN:
        if q["expect"] == "answer":
            report_id, first, last = re.fullmatch(r"(\S+) p\.(\d+)(?:-(\d+))?", q["page"]).groups()
            first, last = int(first), int(last or first)
            text = " ".join(c.text for c in snap.chunks
                            if c.report_id == report_id and c.page <= last and max(c.page, c.page_to) >= first)
            assert all(run_test.contains(f, text) for f in q["facts"]), (q["id"], q["facts"])
            assert report_id in q["accept"] and set(q["accept"]) <= set(snap.reports), q["id"]


@pytest.mark.parametrize("fact, text, found", [
    ("57%", "It is 57 percent of the audience.", True), ("57%", "57 प्रतिशत दर्शक", True), ("57%", "५७%", True),
    ("57%", "It is 157% more.", False), ("1278", "₹1,278 Cr", True), ("4.6", "14.6 million", False), ("4.6", "4.65", False),
    ("youtube|यूट्यूब", "सबसे ज़्यादा यूट्यूब", True), ("youtube|यूट्यूब", "Netflix leads.", False),
])
def test_marking_reads_numbers_in_any_form(fact, text, found):
    assert run_test.contains(fact, text) is found


def answer(status, *facts):
    e = Evidence(evidence_id="E1", chunk_id="r:p1:0", report_id="r", title="R", publisher="P", year=2026, page=1,
                 url="https://example.org", text="t", score=1.0)
    return FinalAnswer(status=status, brief=Brief(question="q q q"), summary="Summary.", fingerprint={}, evidence=[e],
                       claims=[Claim(text=f, type="fact", evidence_ids=["E1"]) for f in facts])


def test_each_kind_of_failure_gets_its_reason():
    q = {"expect": "answer", "facts": ["57%", "youtube"]}
    page = ["57% of people use YouTube."]
    outcome = lambda *a: tuple(run_test.mark(*a)[k] for k in ("result", "reason"))    # noqa: E731
    assert outcome(q, page, answer("answered", "57 percent use YouTube.")) == ("right", "")
    assert outcome(q, page, answer("answered", "Most use YouTube.")) == ("partly", "left out")
    assert outcome(q, ["Nothing here."], answer("answered", "Many people.")) == ("wrong", "no passage")
    assert outcome(q, page, answer("insufficient_evidence")) == ("wrong", "refused")
    assert outcome({"expect": "insufficient", "facts": []}, page, answer("answered", "57%")) == ("wrong", "should refuse")
    assert outcome({"expect": "insufficient", "facts": []}, page, answer("insufficient_evidence")) == ("right", "")
