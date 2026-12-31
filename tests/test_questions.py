"""The 100-question test itself: the split, and that every right answer really is on the page it names."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

import run_test  # noqa: E402
import write_training_questions as training  # noqa: E402
from media_agent.config import snapshot_dir  # noqa: E402
from media_agent.embedder import model_id  # noqa: E402
from media_agent.index import Snapshot  # noqa: E402
from media_agent.schemas import Brief, Evidence, FinalAnswer, Claim  # noqa: E402

OPEN, UNSEEN = run_test.load("open"), run_test.load("unseen")
NEW = run_test.load("new")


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
    for q in OPEN + UNSEEN + NEW:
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


def test_100_new_questions_are_about_other_pages():
    assert len(NEW) == len({q["id"] for q in NEW}) == len({q["question"].lower() for q in NEW}) == 100
    assert not {q["page"] for q in NEW} & {q["page"] for q in OPEN + UNSEEN}
    assert not {q["question"].lower() for q in NEW} & {q["question"].lower() for q in OPEN + UNSEEN}


def test_the_library_was_built_with_the_search_model_of_the_settings():
    built = Snapshot(snapshot_dir()).embedding_model
    assert {k: built[k] for k in model_id()} == model_id()


def test_no_training_question_is_about_a_page_of_the_tests():
    snap = Snapshot(snapshot_dir())
    chunks = training.passages(snap)
    left_out = training.test_pages()
    assert len(chunks) == len({c.chunk_id for c in chunks}) > 2500
    assert not {(training.study_of(c.report_id), c.page) for c in chunks} & left_out
    if training.OUT.exists():
        written = {json.loads(line)["chunk_id"] for line in training.OUT.read_text(encoding="utf-8").splitlines()}
        assert not {(training.study_of(snap.by_id[i].report_id), snap.by_id[i].page) for i in written} & left_out


def test_only_usable_training_questions_are_kept():
    snap = Snapshot(snapshot_dir())
    chunks = training.passages(snap)[:2]

    class Writer:
        def chat_json(self, system, user, schema):
            assert schema["required"] == ["P1", "P2"] and "[P2] From:" in user
            return {"P1": {"useful": True, "english": "Which films do young people watch in theatres?",
                           "hinglish": "What does the report say about young people?",
                           "hindi": "युवा लोग सिनेमाघर में कौन सी फिल्में देखते हैं?"},
                    "P2": {"useful": False, "english": "Who wrote this?", "hinglish": "", "hindi": ""}}

    first, second = training.write_questions(Writer(), snap, chunks)
    assert first == {"chunk_id": chunks[0].chunk_id, "questions": {
        "en": "Which films do young people watch in theatres?", "hi": "युवा लोग सिनेमाघर में कौन सी फिल्में देखते हैं?"}}
    assert second["questions"] == {}
