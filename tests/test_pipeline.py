import json

from media_agent.graph import Agent, render_markdown
from media_agent.index import Snapshot, build_snapshot
from media_agent.nvidia import _DiskCache
from media_agent.retrieve import retrieve
from media_agent.schemas import Brief, Claim
from media_agent.validate import validate

from conftest import FIX, FakeLLM

Q = Brief(question="Which genres do Hindi OTT series viewers in Tier 2 cities prefer?", format="series_ott")


def test_only_approved_reports_enter_snapshot(snap):
    assert set(snap.reports) == {"fx-ott-2025", "fx-boxoffice-2024", "fx-old-2019"}
    assert all(c.page >= 1 for c in snap.chunks)


def test_snapshot_build_is_reproducible(tmp_path):
    m1 = build_snapshot("a", llm=FakeLLM(), catalogue_path=FIX / "catalogue.csv", raw_dir=FIX / "raw", out_root=tmp_path)
    m2 = build_snapshot("b", llm=FakeLLM(), catalogue_path=FIX / "catalogue.csv", raw_dir=FIX / "raw", out_root=tmp_path)
    assert m1["hashes"] == m2["hashes"]


def test_retrieval_is_stable_and_filtered(snap):
    ev1, _ = retrieve(snap, Q, FakeLLM())
    ev2, _ = retrieve(snap, Q, FakeLLM())
    assert [e.chunk_id for e in ev1] == [e.chunk_id for e in ev2]
    assert ev1[0].chunk_id == "fx-ott-2025:p2:0"
    assert all(e.year >= 2022 for e in ev1)                  # 2019 report filtered out
    assert all(e.report_id == "fx-ott-2025" for e in ev1)    # format filter


def test_validator_blocks_invented_numbers_and_ids(snap):
    ev, _ = retrieve(snap, Q, FakeLLM())
    claims = [
        Claim(text="61 percent prefer crime thrillers.", type="fact", evidence_ids=["E1"]),
        Claim(text="75 percent prefer comedy.", type="fact", evidence_ids=["E1"]),
        Claim(text="Something", type="fact", evidence_ids=["E99"]),
        Claim(text="Uncited", type="fact", evidence_ids=[]),
        Claim(text="Try a small-town crime thriller", type="creative_hypothesis", evidence_ids=["E1"], how_to_test=""),
    ]
    kept, withheld = validate(claims, ev)
    assert [c.text for c in kept] == ["61 percent prefer crime thrillers."]
    assert len(withheld) == 4


def good_answer(user):
    return {"summary": "Crime thrillers lead among Tier 2 Hindi OTT series viewers.",
            "claims": [
                {"text": "61 percent of Tier 2 viewers named crime thrillers their favourite genre.", "type": "fact", "evidence_ids": ["E1"], "how_to_test": ""},
                {"text": "Family drama is at 50 percent.", "type": "fact", "evidence_ids": ["E1"], "how_to_test": ""},
                {"text": "A crime thriller set in a Tier 2 city could land well.", "type": "creative_hypothesis", "evidence_ids": ["E1"], "how_to_test": "Test two loglines with 50 Tier 2 viewers."},
            ], "gaps": []}


def test_agent_end_to_end_and_cache(snap, tmp_path):
    llm = FakeLLM(good_answer)
    agent = Agent(llm=llm, snapshot=snap, answer_cache=_DiskCache(tmp_path / "ans.sqlite"))
    a1 = agent.ask(Q)
    assert a1.status == "partial"                         # the invented 50 percent was withheld
    assert [c.text for c in a1.claims][0].startswith("61 percent")
    assert a1.withheld[0]["reason"].startswith("numbers not found")
    assert a1.evidence[0].page == 2
    a2 = agent.ask(Q.model_copy(update={"question": "  Which genres do Hindi OTT series viewers in Tier 2 cities   prefer? "}))
    assert a2.from_cache and llm.chat_calls == 1
    assert a1.model_dump(exclude={"from_cache"}) == a2.model_dump(exclude={"from_cache"})
    md = render_markdown(a1)
    assert "page 2" in md and "How to test" in md


def test_short_question_asks_for_clarification(snap, tmp_path):
    agent = Agent(llm=FakeLLM(good_answer), snapshot=snap, answer_cache=_DiskCache(tmp_path / "a.sqlite"))
    assert agent.ask(Brief(question="genres?")).status == "needs_clarification"


def test_all_claims_unverified_means_insufficient(snap, tmp_path):
    bad = {"summary": "x", "claims": [{"text": "99 percent love horror.", "type": "fact", "evidence_ids": ["E1"], "how_to_test": ""}], "gaps": []}
    llm = FakeLLM(bad)
    agent = Agent(llm=llm, snapshot=snap, answer_cache=_DiskCache(tmp_path / "a.sqlite"))
    ans = agent.ask(Q)
    assert ans.status == "insufficient_evidence"
    assert llm.chat_calls == 2          # one bounded retry with feedback, then stop


def test_web_page_footer_is_removed():
    from media_agent.corpus import clean_web_text
    raw = ("Source: https://example.org/x\nTitle\nLoading…\n57% of Hindi box office comes from under-30s.\n"
           "Share this Insight\nRelated Insights\nOctober box office grossed 1,550 Cr\nREAD ›")
    out = clean_web_text(raw)
    assert "57%" in out and "1,550" not in out and "Source:" not in out and "Loading" not in out


def test_split_respects_line_boundaries():
    from media_agent.corpus import MAX_CHARS, _split
    text = "\n".join(f"Line {i} " + "word " * 30 for i in range(80))
    parts = _split(text)
    assert all(len(p) <= MAX_CHARS for p in parts)
    assert all(p.startswith("Line ") for p in parts)       # never cut mid-line


def test_off_topic_evidence_means_insufficient(snap, tmp_path):
    # The model says the passages don't answer the main question: show no claims, even cited ones.
    off = {**good_answer(""), "coverage": "none"}
    agent = Agent(llm=FakeLLM(off), snapshot=snap, answer_cache=_DiskCache(tmp_path / "a.sqlite"))
    ans = agent.ask(Q)
    assert ans.status == "insufficient_evidence" and ans.claims == []


def test_partial_coverage_is_marked_partial(snap, tmp_path):
    part = {**good_answer(""), "coverage": "partial"}
    agent = Agent(llm=FakeLLM(part), snapshot=snap, answer_cache=_DiskCache(tmp_path / "a.sqlite"))
    assert agent.ask(Q).status == "partial"


def test_answer_language_is_decided_in_code():
    from media_agent.prompts import answer_language
    assert answer_language("Which team won the IPL final?") == "English"
    assert answer_language("हिंदी फिल्मों के दर्शक कौन हैं?").startswith("Hindi")
    assert answer_language("Hindi filmon ke liye log theatre kyun kam jaate hain?").startswith("Hinglish")


def test_claims_come_out_in_a_fixed_order(snap):
    ev, _ = retrieve(snap, Q, FakeLLM())
    claims = [
        Claim(text="A crime thriller idea", type="creative_hypothesis", evidence_ids=["E1"], how_to_test="Poll 50 viewers."),
        Claim(text="61 percent prefer crime thrillers.", type="fact", evidence_ids=["E1"]),
    ]
    kept, _ = validate(claims, ev)
    assert [c.type for c in kept] == ["fact", "creative_hypothesis"]


class DownLLM(FakeLLM):
    """Embedding and rerank services are down; chat still works."""

    def embed(self, texts, input_type):
        if input_type == "query":
            raise RuntimeError("embedding service unavailable")
        return super().embed(texts, input_type)

    def rerank(self, query, passages):
        raise TimeoutError("reranker timed out")


def test_agent_keeps_working_when_search_services_are_down(snap, tmp_path):
    llm = DownLLM(good_answer)
    agent = Agent(llm=llm, snapshot=snap, answer_cache=_DiskCache(tmp_path / "a.sqlite"))
    ans = agent.ask(Q)
    assert ans.status in ("answered", "partial")
    assert any("meaning search skipped" in n for n in ans.notes) and any("reranking skipped" in n for n in ans.notes)
    assert "Note:" in render_markdown(ans)
    agent.ask(Q)
    assert llm.chat_calls == 2   # degraded answers are not saved, so the second ask runs again
