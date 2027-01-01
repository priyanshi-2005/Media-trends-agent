import json

import pytest

from media_agent import embedder, nvidia
from media_agent.graph import Agent, render_markdown
from media_agent.index import Snapshot, build_snapshot
from media_agent.nvidia import _DiskCache
from media_agent.config import settings, word_list
from media_agent.prompts import answer_language, in_language
from media_agent.retrieve import report_words, retrieve
from media_agent.schemas import Brief, Claim
from media_agent.validate import unbacked_numbers, validate, without_repeats

from conftest import FIX, FakeEmbedder, FakeLLM

Q = Brief(question="Which genres do Hindi OTT series viewers in Tier 2 cities prefer?", format="series_ott")


def test_only_approved_reports_enter_snapshot(snap):
    assert set(snap.reports) == {"fx-ott-2025", "fx-boxoffice-2024", "fx-old-2019"}
    assert all(c.page >= 1 for c in snap.chunks)


def test_snapshot_build_is_reproducible(tmp_path):
    m1 = build_snapshot("a", embedder=FakeEmbedder(), catalogue_path=FIX / "catalogue.csv", raw_dir=FIX / "raw", out_root=tmp_path)
    m2 = build_snapshot("b", embedder=FakeEmbedder(), catalogue_path=FIX / "catalogue.csv", raw_dir=FIX / "raw", out_root=tmp_path)
    assert m1["hashes"] == m2["hashes"]


def test_retrieval_is_stable_and_filtered(snap):
    ev1, _ = retrieve(snap, Q, FakeLLM(), FakeEmbedder())
    ev2, _ = retrieve(snap, Q, FakeLLM(), FakeEmbedder())
    assert [e.chunk_id for e in ev1] == [e.chunk_id for e in ev2]
    assert ev1[0].chunk_id == "fx-ott-2025:p2:0"
    assert all(e.year >= 2022 for e in ev1)                  # 2019 report filtered out
    assert all(e.report_id == "fx-ott-2025" for e in ev1)    # format filter
    assert len(ev1) <= settings()["retrieval"]["max_per_report"]


def test_validator_blocks_invented_numbers_and_ids(snap):
    ev, _ = retrieve(snap, Q, FakeLLM(), FakeEmbedder())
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


CRIME, DRAMA = "61 percent", "34 percent"       # words that identify two snippets in the fixture report


def write_up(chosen, facts=None):
    """A writer that copies each chosen snippet, unless `facts` overrides one by its key words."""
    texts = {i: next((new for word, new in (facts or {}).items() if word in t), t) for i, t in chosen.items()}
    return {"facts": texts, "summary": "Crime thrillers lead.", "gaps": [],
            "ideas": [{"text": "A crime thriller set in a Tier 2 city.", "based_on": [next(iter(chosen))],
                       "how_to_test": "Test two loglines with 50 Tier 2 viewers."}]}


def make_agent(snap, tmp_path, llm):
    return Agent(llm=llm, snapshot=snap, answer_cache=_DiskCache(tmp_path / "answers.sqlite"))


def test_agent_end_to_end_and_cache(snap, tmp_path):
    llm = FakeLLM(pick=[("direct", [CRIME, DRAMA])], write=write_up)
    agent = make_agent(snap, tmp_path, llm)
    a1 = agent.ask(Q)
    assert a1.status == "answered"
    facts = [c for c in a1.claims if c.type == "fact"]
    assert [w for c in facts for w in (CRIME, DRAMA) if w in c.text] == [CRIME, DRAMA]
    assert all(c.evidence_ids == ["E1"] for c in facts)           # attached by code, not by the model
    assert a1.evidence[0].page == 2
    assert (llm.pick_calls, llm.write_calls) == (2, 1)            # two identical picks: no third needed
    a2 = agent.ask(Q.model_copy(update={"question": "  Which genres do Hindi OTT series viewers in Tier 2 cities   prefer? "}))
    assert a2.from_cache and llm.write_calls == 1
    assert a1.model_dump(exclude={"from_cache"}) == a2.model_dump(exclude={"from_cache"})
    md = render_markdown(a1)
    assert "page 2" in md and "How to test" in md


def test_vote_ignores_a_pick_made_only_once(snap, tmp_path):
    picks = [("direct", [CRIME, DRAMA]), ("direct", [CRIME]), ("partial", [CRIME])]
    ans1 = make_agent(snap, tmp_path / "1", FakeLLM(pick=picks, write=write_up)).ask(Q)
    ans2 = make_agent(snap, tmp_path / "2", FakeLLM(pick=picks[::-1], write=write_up)).ask(Q)
    assert ans1.selected == ans2.selected and len(ans1.selected) == 1
    assert ans1.status == ans2.status == "answered"


def test_invented_number_is_withheld(snap, tmp_path):
    llm = FakeLLM(pick=[("direct", [CRIME, DRAMA])], write=lambda c: write_up(c, {DRAMA: "Family drama is at 50 percent."}))
    ans = make_agent(snap, tmp_path, llm).ask(Q)
    assert ans.status == "partial"
    assert ans.withheld[0]["reason"].startswith("numbers not found")


def test_short_question_asks_for_clarification(snap, tmp_path):
    assert make_agent(snap, tmp_path, FakeLLM()).ask(Brief(question="genres?")).status == "needs_clarification"


def test_all_claims_unverified_means_insufficient(snap, tmp_path):
    def bad(chosen):
        return {**write_up(chosen, {CRIME: "99 percent love horror."}), "ideas": []}
    llm = FakeLLM(pick=[("direct", [CRIME])], write=bad)
    assert make_agent(snap, tmp_path, llm).ask(Q).status == "insufficient_evidence"
    assert llm.write_calls == 2          # one bounded retry with feedback, then stop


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
    # The model says the passages don't answer the main question: nothing is written up.
    llm = FakeLLM(pick=[("none", [CRIME])], write=write_up)
    ans = make_agent(snap, tmp_path, llm).ask(Q)
    assert ans.status == "insufficient_evidence" and ans.claims == [] and llm.write_calls == 0


def test_partial_coverage_is_marked_partial(snap, tmp_path):
    llm = FakeLLM(pick=[("partial", [CRIME])], write=write_up)
    assert make_agent(snap, tmp_path, llm).ask(Q).status == "partial"


def test_snippets_are_short_numbered_and_not_repeated():
    from media_agent.schemas import Evidence
    from media_agent.snippets import MAX_CHARS, split_evidence
    base = dict(report_id="r", title="t", publisher="p", year=2025, page=1, score=1.0)
    web = Evidence(evidence_id="E1", chunk_id="r:p1:0", url="https://x.org/a.html", **base,
                   text="Summary\n45% of people watch online video\n45% of people watch online video\n"
                        "Paid plans grew by 16% this year. Connected TV grew by 60% in a year.")
    pdf = Evidence(evidence_id="E2", chunk_id="r:p1:1", url="https://x.org/a.pdf", **base,
                   text="Audiences under 30 bring in\n57 percent of the box office.\n\n" + "word " * 200)
    out = split_evidence([web, pdf])
    assert [s.text for s in out[:3]] == ["45% of people watch online video", "Paid plans grew by 16% this year.",
                                         "Connected TV grew by 60% in a year."]
    assert out[3].snippet_id == "E2.1" and out[3].text == "Audiences under 30 bring in 57 percent of the box office."
    assert all(len(s.text) <= MAX_CHARS for s in out)


def test_sentence_lines_ending_in_numbers_are_not_a_chart():
    from media_agent.schemas import Evidence
    from media_agent.snippets import split_evidence
    ev = Evidence(evidence_id="E1", chunk_id="r:p1:0", report_id="r", title="t", publisher="p", year=2025, page=1,
                  score=1.0, url="https://x.org/a.pdf",
                  text="Revenue of the segment fell by 9%\nin a year, after growth of 12% in 2023\nand a decline in 2022")
    assert [s.text for s in split_evidence([ev])] == [
        "Revenue of the segment fell by 9% in a year, after growth of 12% in 2023 and a decline in 2022"]


@pytest.mark.parametrize("gap", ["\n", "\n\n"])
def test_chart_rows_stay_together_under_their_title(gap):
    from media_agent.schemas import Evidence
    from media_agent.snippets import split_evidence
    ev = Evidence(evidence_id="E1", chunk_id="r:p1:0", report_id="r", title="t", publisher="p", year=2025, page=1,
                  score=1.0, url="https://x.org/a.pdf",
                  text="Viewers often ask friends first.\n\nWhat decides the choice (%)\n\n"
                       + gap.join(["Reviews from friends 39", "Storyline 29", "Actors 18"])
                       + "\n\nSource: a survey of urban viewers in India.")
    assert [s.text for s in split_evidence([ev])] == [
        "Viewers often ask friends first.",
        "What decides the choice (%): Reviews from friends 39; Storyline 29; Actors 18",
        "Source: a survey of urban viewers in India."]


def test_claims_come_out_in_a_fixed_order(snap):
    ev, _ = retrieve(snap, Q, FakeLLM(), FakeEmbedder())
    claims = [
        Claim(text="A crime thriller idea", type="creative_hypothesis", evidence_ids=["E1"], how_to_test="Poll 50 viewers."),
        Claim(text="61 percent prefer crime thrillers.", type="fact", evidence_ids=["E1"]),
    ]
    kept, _ = validate(claims, ev)
    assert [c.type for c in kept] == ["fact", "creative_hypothesis"]


class BrokenEmbedder(FakeEmbedder):
    """The search model fails on questions; chat still works."""

    def embed(self, texts, input_type):
        if input_type == "query":
            raise RuntimeError("model file is damaged")
        return super().embed(texts, input_type)


def test_agent_keeps_working_without_meaning_search(snap, tmp_path):
    llm = FakeLLM(pick=[("direct", [CRIME])], write=write_up)
    agent = Agent(llm=llm, snapshot=snap, answer_cache=_DiskCache(tmp_path / "answers.sqlite"), embedder=BrokenEmbedder())
    ans = agent.ask(Q)
    assert ans.status == "answered"
    assert any("meaning search skipped" in n for n in ans.notes)
    note = next(line for line in render_markdown(ans).split("\n") if line.startswith("> Note:"))
    assert "meaning search was not available" in note and "RuntimeError" not in note
    agent.ask(Q)
    assert llm.write_calls == 2   # answers without meaning search are not saved, so the second ask runs again


def test_agent_works_when_the_search_model_cannot_be_loaded(snap, tmp_path):
    agent = Agent(llm=FakeLLM(pick=[("direct", [CRIME])], write=write_up), snapshot=snap,
                  answer_cache=_DiskCache(tmp_path / "answers.sqlite"), embedder=None)
    ans = agent.ask(Q)
    assert ans.status == "answered" and "could not be loaded" in ans.notes[0]


def test_full_answers_have_no_note_and_use_no_online_search(snap, tmp_path):
    class NoRerank(FakeLLM):
        def rerank(self, query, passages):
            raise AssertionError("the online reranker is off by default")
    agent = make_agent(snap, tmp_path, NoRerank(pick=[("direct", [CRIME])], write=write_up))
    ans = agent.ask(Q)
    assert ans.status == "answered" and ans.notes == []
    assert ans.fingerprint["models"]["embedding"]["model"] == "test/fake-embedder"
    assert "rerank_model" not in ans.fingerprint["models"]
    assert agent.ask(Q).from_cache


def test_library_can_be_built_without_meaning_search(tmp_path):
    class NoEmbed(FakeEmbedder):
        def embed(self, texts, input_type):
            raise RuntimeError("model could not be downloaded")
    kw = dict(catalogue_path=FIX / "catalogue.csv", raw_dir=FIX / "raw", out_root=tmp_path)
    build_snapshot("a", embedder=FakeEmbedder(), **kw)
    manifest = build_snapshot("a", embedder=NoEmbed(), **kw)
    snap = Snapshot(tmp_path / "a")
    assert manifest["embeddings"] is None and snap.embeddings is None      # old vectors are gone too
    ev, trace = retrieve(snap, Q, FakeLLM(), FakeEmbedder())
    assert ev and "built without it" in trace["degraded"][0]


def test_library_built_with_another_model_is_not_mixed(snap):
    class Other(FakeEmbedder):
        id = {**FakeEmbedder.id, "model": "test/other-model"}
    ev, trace = retrieve(snap, Q, FakeLLM(), Other())
    assert ev and "build the library again" in trace["degraded"][0] and "dense" not in trace
    assert snap.embedding_model["model"] == "test/fake-embedder" and snap.embedding_model["embeddings.npy"]


def test_model_file_must_match_its_pinned_hash(tmp_path, monkeypatch):
    import huggingface_hub
    from media_agent.embedder import LocalEmbedder
    fake_file = tmp_path / "model.onnx"
    fake_file.write_bytes(b"not the real model")
    monkeypatch.setattr(huggingface_hub, "hf_hub_download", lambda *a, **k: str(fake_file))
    with pytest.raises(RuntimeError, match="does not match the pinned hash"):
        LocalEmbedder()


HINDI_Q = Brief(question="टियर 2 शहरों में ओटीटी सीरीज़ देखने वाले कौन सी शैलियाँ पसंद करते हैं?", format="series_ott")


def test_hindi_question_is_also_searched_in_english(snap, tmp_path):
    llm = FakeLLM(pick=[("direct", [CRIME])], write=write_up)
    ans = make_agent(snap, tmp_path, llm).ask(HINDI_Q)
    assert llm.search_calls == 1 and ans.search_question == FakeLLM.english
    assert ans.status == "answered"
    assert ans.brief.question == HINDI_Q.question            # the page still shows the user's own words


def test_answer_in_the_wrong_language_is_written_again(snap, tmp_path):
    q = Brief(question="Tier 2 shehron mein log kaunsi OTT series dekhna pasand karte hain?", format="series_ott")
    hinglish = {**write_up({"E1.1": "x"}), "summary": "Tier 2 mein log crime thriller sabse zyada dekhte hain."}
    prompts = []

    class Writer(FakeLLM):
        def chat_json(self, system, user, schema):
            if "facts" in schema["properties"]:
                prompts.append(user)
            return super().chat_json(system, user, schema)

    def second_time_right(chosen):
        return {**write_up(chosen), **({"summary": hinglish["summary"]} if len(prompts) > 1 else {})}

    ans = make_agent(snap, tmp_path / "1", Writer(pick=[("direct", [CRIME])], write=second_time_right)).ask(q)
    assert ans.summary == hinglish["summary"] and len(prompts) == 2 and "in Hinglish" in prompts[1]
    never = Writer(pick=[("direct", [CRIME])], write=write_up)
    ans = make_agent(snap, tmp_path / "2", never).ask(q)
    assert ans.status == "answered" and never.write_calls == 2        # asked once more, never in a loop


def test_english_question_needs_no_english_version(snap, tmp_path):
    llm = FakeLLM(pick=[("direct", [CRIME])], write=write_up)
    ans = make_agent(snap, tmp_path, llm).ask(Q)
    assert llm.search_calls == 0 and ans.search_question is None


def test_same_question_reads_the_same_passages(snap, tmp_path):
    """Without the saved answer too: nothing in the search of an English question depends on the language model."""
    first = make_agent(snap, tmp_path / "1", FakeLLM(pick=[("direct", [CRIME])], write=write_up)).ask(Q)
    second = make_agent(snap, tmp_path / "2", FakeLLM(pick=[("direct", [CRIME])], write=write_up)).ask(Q)
    assert not second.from_cache and first.retrieved == second.retrieved


def test_word_list_adds_the_words_of_a_report(snap):
    assert report_words("Who do people watch Hindi films with in theatres?").startswith("accompaniment")
    assert report_words("Paisa dekar kaun dekhta hai?", "Who are the people who pay for OTT?").startswith("SVOD")
    assert report_words("Do people like filmstars?") == ""             # only whole words count
    _, trace = retrieve(snap, Brief(question="Who do people watch Hindi films with?"), None, FakeEmbedder())
    assert trace["report_words"].startswith("accompaniment")
    assert "report_words" not in retrieve(snap, Q, None, FakeEmbedder())[1]


def test_word_list_is_well_formed():
    said = [p for w in word_list() for p in w["people_say"]]
    assert len(said) == len(set(said)) and all(p == p.lower().strip() for p in said)
    assert all(w["reports_say"] for w in word_list())


def test_wrong_number_in_the_summary_is_never_shown(snap, tmp_path):
    class Writer(FakeLLM):
        drafts = 0
        always_wrong = False

        def chat_json(self, system, user, schema):
            out = super().chat_json(system, user, schema)
            if "summary" in schema["properties"]:
                self.drafts += 1
                if self.drafts == 1 or self.always_wrong:
                    out = {**out, "summary": "Exactly 987654 people like crime thrillers."}
            return out
    fixed = Writer(pick=[("direct", [CRIME])], write=write_up)
    ans = make_agent(snap, tmp_path / "1", fixed).ask(Q)
    assert ans.status == "answered" and "987654" not in ans.summary and fixed.drafts == 2
    never = Writer(pick=[("direct", [CRIME])], write=write_up)
    never.always_wrong = True
    ans = make_agent(snap, tmp_path / "2", never).ask(Q)
    assert never.drafts == 2 and ans.summary == next(c.text for c in ans.claims if c.type == "fact")


def test_a_fact_that_repeats_another_one_is_left_out():
    def left(*texts):
        return [c.text for c in without_repeats([Claim(text=t, type="fact", evidence_ids=["E1"]) for t in texts])]
    long = "Connected TV growth is driving long-form consumption, due to the larger screen."
    assert left("Connected TV led to more long-form consumption.", long) == [long]
    assert left(long, long) == [long]
    assert len(left("Men watch crime series on TV.", "Women watch crime series on TV.")) == 2       # another word
    assert len(left("OTT grew 11% in 2026.", "OTT grew 14% in 2026.")) == 2                         # another number
    assert len(left("Tickets fell in 2025.", "Tickets grew in 2025, says the report.")) == 2


def test_newest_report_is_read_first(tmp_path):
    from test_corpus import library
    text = "India has {} million online video viewers in total, says this report about the audience."
    rows = [("viewers-2026", "full_pdf", [text.format(601)]), ("viewing-old", "full_pdf", [text.format(423) + " Online video viewers."])]
    snap = library(tmp_path, rows)
    snap.reports["viewing-old"].year = 2022
    ev, _ = retrieve(snap, Brief(question="How many online video viewers are there in total?"), None, FakeEmbedder())
    assert [(e.evidence_id, e.year) for e in ev] == [("E1", 2026), ("E2", 2022)]


def test_failed_english_version_falls_back_to_the_original_question(snap, tmp_path):
    llm = FakeLLM(pick=[("direct", [CRIME])], write=write_up)
    llm.english = TimeoutError("chat model busy")
    agent = make_agent(snap, tmp_path, llm)
    ans = agent.ask(HINDI_Q)
    assert ans.status in ("answered", "partial", "insufficient_evidence") and ans.search_question is None
    agent.ask(HINDI_Q)
    assert llm.search_calls == 2          # not saved, so the second ask tries again


def test_number_check_accepts_the_cited_reports_year_only():
    from media_agent.schemas import Evidence
    e = Evidence(evidence_id="E1", chunk_id="r:p1:0", report_id="ormax-ott-2026", title="The Ormax OTT Audience Report: 2026",
                 publisher="Ormax Media", year=2026, page=1, url="https://example.org", text="OTT audience: 664.9 million", score=1.0)
    ok = Claim(type="fact", text="According to the 2026 report, the OTT audience is 664.9 million.", evidence_ids=["E1"])
    bad = Claim(type="fact", text="In 2025 the OTT audience was 664.9 million.", evidence_ids=["E1"])
    kept, withheld = validate([ok, bad], [e])
    assert kept == [ok]                                         # the report's own year is allowed
    assert "2025" in withheld[0]["reason"]                      # any other year must be in the passage


@pytest.mark.parametrize("question, language", [
    ("Mobile par chhote chhote episode wali kahaniyan kaun dekhta hai?", "Hinglish"),
    ("Bina paise diye free OTT dekhne walon ke types batao", "Hinglish"),
    ("Is saal ab tak OTT par sabse zyada kaunsi series dekhi gayi?", "Hinglish"),
    ("Hindi filmon ke liye log theatre kyun kam jaate hain?", "Hinglish"),
    ("How did Kuch Kuch Hota Hai do at the box office?", "English"),
    ("Which films are like Yeh Jawaani Hai Deewani?", "English"),
    ("What is the share of Hindi films?", "English"),
    ("Which team won the IPL final?", "English"),
    ("लोग क्या देखते हैं?", "Hindi"),
])
def test_answer_language(question, language):
    assert answer_language(question).startswith(language)
    assert in_language(question, answer_language(question))
    assert not in_language("Going to the cinema is costly.", "Hindi (Devanagari script)")
    assert not in_language("Going to the cinema is costly.", "Hinglish (Hindi written in English letters)")


class Reversed(FakeEmbedder):
    def embed(self, texts, input_type):
        return super().embed([t[::-1] + " same" for t in texts], input_type)


def test_two_search_models_share_the_say_by_their_weights(monkeypatch):
    monkeypatch.setattr(embedder.LocalEmbedder, "_tokenizer", staticmethod(lambda cfg: None))
    monkeypatch.setattr(embedder, "_Model", lambda cfg, model, tokenizer: FakeEmbedder() if model["repo"] == "a" else Reversed())
    cfg = {"dimensions": 64, "models": [{"repo": r, "revision": "0", "model_file": "m", "model_sha256": "0", "weight": w}
                                        for r, w in (("a", 0.8), ("b", 0.2))]}
    both = embedder.LocalEmbedder(cfg)
    question, passage = both.embed(["young"], "query")[0], both.embed(["young people"], "passage")[0]
    one, two = (m.embed(["young"], "query")[0] @ m.embed(["young people"], "passage")[0] for m in both.models)
    assert len(question) == both.id["dimensions"] == 128 and one != two
    assert question @ passage == pytest.approx(0.8 * one + 0.2 * two)
    assert both.id["model"] == "a + b" and both.id["weights"] == [0.8, 0.2]


def test_library_of_other_weights_is_not_used(snap):
    class OtherWeights(FakeEmbedder):
        id = {**FakeEmbedder.id, "weights": [0.5, 0.5]}

    trace = retrieve(snap, Brief(question="Which films do young people like?"), None, OtherWeights())[1]
    assert "build the library again" in trace["degraded"][0]


def test_waits_for_the_free_limit_only_when_asked(monkeypatch, tmp_path):
    import httpx
    from openai import RateLimitError

    busy = RateLimitError("429", response=httpx.Response(429, request=httpx.Request("POST", "http://x")), body=None)
    reply = type("R", (), {"choices": [type("C", (), {"message": type("M", (), {"content": '{"a": 1}'}), "finish_reason": "stop"})]})
    answers, slept = [], []

    def create(**kwargs):
        out = answers.pop(0)
        if isinstance(out, Exception):
            raise out
        return out

    monkeypatch.setattr(nvidia.time, "sleep", slept.append)
    llm = nvidia.NvidiaClient(api_key="x", cache_path=tmp_path / "c.sqlite")
    monkeypatch.setattr(llm.client.chat.completions, "create", create)

    answers[:] = [busy, reply]
    with pytest.raises(RateLimitError):         # the app: tell the user at once
        llm.chat_json("s", "u", {})
    llm.busy_wait_s = 120
    answers[:] = [busy, busy, reply]
    assert llm.chat_json("s", "u", {}) == {"a": 1} and slept.count(60) == 2
    answers[:] = [busy, busy, busy, reply]
    with pytest.raises(RateLimitError):         # the limit lasts longer than the wait
        llm.chat_json("s", "u", {})
