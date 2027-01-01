"""The web page, run with Streamlit's own test runner and a stand-in agent (no key, no network)."""
from pathlib import Path

import pytest
import streamlit as st
from streamlit.testing.v1 import AppTest

from media_agent import graph, nvidia
from media_agent.schemas import Brief, Claim, Evidence, FinalAnswer

APP = str(Path(__file__).resolve().parents[1] / "streamlit_app.py")


def answer_for(brief: Brief) -> FinalAnswer:
    ev = Evidence(evidence_id="E1", chunk_id="r:p2:0", report_id="r", title="Test report", publisher="Ormax Media",
                  year=2025, page=2, url="https://example.org/r.pdf", text="57 percent.", score=1.0, kind="article")
    return FinalAnswer(status="answered", brief=brief, summary=f"Summary for: {brief.question}",
                       claims=[Claim(text="57 percent are under 30.", type="fact", evidence_ids=["E1"])],
                       evidence=[ev], fingerprint={"snapshot": "v1@test", "workflow_version": "test"})


class StubAgent:
    calls: list[Brief] = []
    fail: Exception | None = None

    def __init__(self, *args, **kwargs):
        pass

    def stream(self, brief):
        StubAgent.calls.append(brief)
        if StubAgent.fail:
            raise StubAgent.fail
        for step in ("check_brief", "cache_lookup", "retrieve", "select", "write", "validate", "finish"):
            yield step, None
        yield "done", answer_for(brief)


@pytest.fixture
def app(monkeypatch):
    StubAgent.calls, StubAgent.fail = [], None
    monkeypatch.setattr(graph, "Agent", StubAgent)
    monkeypatch.setattr(nvidia, "NvidiaClient", lambda *a, **k: None)
    st.cache_resource.clear()
    at = AppTest.from_file(APP, default_timeout=30)
    at.run()
    assert not at.exception
    return at


def page_text(at) -> str:
    return " ".join(str(m.value) for m in at.markdown) + " " + " ".join(str(m.value) for m in at.info)


def test_empty_question_gets_a_friendly_message_and_no_model_call(app):
    app.button(key="ask").click().run()
    assert "Please type a question first" in app.info[-1].value
    assert StubAgent.calls == []


def test_example_button_fills_in_the_question(app):
    app.button(key="ex_For agencies").click().run()
    assert app.text_area(key="question").value == "How do Indian viewers decide what to watch on OTT platforms?"
    assert app.radio(key="role").value == "Media agency"
    app.button(key="ask").click().run()
    assert StubAgent.calls[-1].user_type == "agency"
    assert "Summary for: How do Indian viewers" in page_text(app)


def test_new_answer_replaces_the_old_one(app):
    app.text_area(key="question").input("What share of Hindi box office comes from audiences under 30?")
    app.button(key="ask").click().run()
    assert "Summary for: What share" in page_text(app)
    app.text_area(key="question").input("How big is India's OTT audience?")
    app.button(key="ask").click().run()
    text = page_text(app)
    assert not app.exception
    assert "Test report, Ormax Media, 2025, page 2 (article)" in text
    assert "Summary for: How big" in text and "Summary for: What share" not in text
    assert "Your question:** How big is India's OTT audience?" in text      # the question stays above its answer
    assert any("Answered" in s.value for s in app.success)


def test_agent_is_built_again_when_the_code_was_updated(app, monkeypatch):
    """Streamlit loads the code again after an update. An agent made by the old code would reject new questions."""
    app.button(key="ex_For agencies").click().run()
    app.button(key="ask").click().run()
    used = []

    class UpdatedAgent(StubAgent):
        def stream(self, brief):
            used.append(brief.question)
            yield from super().stream(brief)

    monkeypatch.setattr(graph, "Agent", UpdatedAgent)
    app.button(key="ask").click().run()
    app.button(key="ask").click().run()
    assert len(used) == 2


def test_errors_are_shown_in_plain_language(app):
    StubAgent.fail = TimeoutError("Request timed out")
    app.text_area(key="question").input("How big is India's OTT audience?")
    app.button(key="ask").click().run()
    assert not app.exception
    assert "busy" in app.error[0].value and "TimeoutError" not in app.error[0].value


def test_report_library_tab_lists_and_filters_the_reports(app):
    everything = len(app.dataframe[0].value)
    assert everything >= 50
    app.text_input(key="lib_search").input("Ipsos").run()
    shown = app.dataframe[0].value
    assert 0 < len(shown) < everything and all("Ipsos" in p for p in shown["Publisher"])
