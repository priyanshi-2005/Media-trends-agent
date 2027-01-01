"""Web page for the agent (runs on Streamlit Community Cloud).

Set NVIDIA_API_KEY in the app's Settings > Secrets. Meaning search needs no key:
its open-source model is downloaded once, on the first start.
"""
import json
import os
import sys
import traceback

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import streamlit as st  # noqa: E402

try:  # Streamlit Cloud secrets -> environment variable the agent reads
    if not os.environ.get("NVIDIA_API_KEY") and "NVIDIA_API_KEY" in st.secrets:
        os.environ["NVIDIA_API_KEY"] = st.secrets["NVIDIA_API_KEY"]
except Exception:  # no secrets file locally; .env / shell variable is used instead
    pass

from media_agent import graph, nvidia  # noqa: E402
from media_agent.config import snapshot_dir  # noqa: E402
from media_agent.schemas import Brief, FinalAnswer  # noqa: E402

FORMATS = {"Any format": "any", "Film in theatres": "film_theatrical", "Film on OTT": "film_ott",
           "Series on OTT": "series_ott", "TV": "tv"}
ROLES = {"Story writer": "story_writer", "Media agency": "agency"}

EXAMPLES = [  # every one of these is answered by the report library
    ("Young audiences", "What share of Hindi box office comes from audiences under 30?", "Story writer"),
    ("हिंदी में पूछें", "भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?", "Story writer"),
    ("Hinglish mein", "Hindi filmon ke liye log theatre kyun kam jaate hain?", "Story writer"),
    ("For agencies", "How do Indian viewers decide what to watch on OTT platforms?", "Media agency"),
]

STEPS = {  # what the page shows while each step of the agent runs
    "check_brief": "Looking for a saved answer...",
    "cache_lookup": "Understanding the question...",
    "understand": "Searching the reports...",
    "retrieve": "Picking the evidence that answers the question...",
    "select": "Writing the answer...",
    "write": "Checking every fact against its source page...",
    "validate": "Finishing...",
}

STATUS = {
    "answered": ("success", "Answered", "The reports answer this question. Every fact below links to its page."),
    "partial": ("warning", "Partly answered",
                "The reports answer part of this question. See \"Gaps in the evidence\" for what is missing."),
    "insufficient_evidence": ("info", "Not enough evidence",
                              "The reports in the library do not answer this question, so the agent does not guess."),
}

KIND_NOTE = {"public_highlights": " (free highlights of a paid report)", "article": " (article)"}
KIND_TYPE = {"public_highlights": "Highlights", "article": "Article"}


# ---------- data and agent, loaded once ----------
def manifest() -> dict:
    return json.loads((snapshot_dir() / "manifest.json").read_text(encoding="utf-8"))


def library_rows() -> list[dict]:
    m = manifest()
    missing = set(m.get("missing_sources", []))
    reports = json.loads((snapshot_dir() / "reports.json").read_text(encoding="utf-8"))
    return [r for r in reports if r["report_id"] not in missing]


@st.cache_resource(max_entries=1, show_spinner=False)
def get_agent(library_version: str, code_version: int):
    """Kept in memory until the library is rebuilt or the code is updated.

    After an update, Streamlit loads the code again and the classes are new. An agent made by the old code
    would fail on every new question, because it does not accept the new classes."""
    return graph.Agent(llm=nvidia.NvidiaClient())


# ---------- answer display ----------
def esc(text: str) -> str:
    """Two dollar signs in one line would otherwise turn into a math formula."""
    return (text or "").replace("$", "\\$")


def link(e) -> str:
    return f"{e.url}#page={e.page}" if e.url.lower().endswith(".pdf") else e.url


def show_answer(ans: FinalAnswer) -> None:
    if ans.status == "needs_clarification":
        st.info("**Please add a bit more detail.** " + esc(ans.clarification))
        return
    st.markdown(f"**Your question:** {esc(ans.brief.question)}")
    kind, label, meaning = STATUS.get(ans.status, ("error", "Something went wrong", ""))
    getattr(st, kind)(f"**{label}**" + (" (saved answer)" if ans.from_cache else "") + f"  \n{meaning}")
    st.markdown(esc(ans.summary))

    if ans.notes:
        st.caption("This answer used word search only, because the meaning search model was not available. "
                   "It may miss reports that use different words, and it was not saved.")
        with st.expander("Technical details"):
            st.markdown("\n".join(f"- {n}" for n in ans.notes))

    by_id = {e.evidence_id: e for e in ans.evidence}

    def cite(ids: list[str]) -> str:
        return " ".join(f"[[{i}]]({link(by_id[i])})" if i in by_id else f"[{i}]" for i in ids)

    facts = [c for c in ans.claims if c.type == "fact"]
    ideas = [c for c in ans.claims if c.type == "creative_hypothesis"]
    if facts:
        st.subheader("What the reports say")
        st.markdown("\n".join(f"- {esc(c.text)} {cite(c.evidence_ids)}" for c in facts))
    if ideas:
        st.subheader("Ideas to test")
        st.caption("Suggestions based on the facts above. They are not facts themselves.")
        for c in ideas:
            with st.container(border=True):
                st.markdown(f"💡 {esc(c.text)} {cite(c.evidence_ids)}")
                st.caption(f"How to test it: {esc(c.how_to_test)}")
    if ans.gaps:
        st.subheader("Gaps in the evidence")
        st.markdown("\n".join(f"- {esc(g)}" for g in ans.gaps))
    if ans.status == "insufficient_evidence":
        st.markdown("**What to try next**\n"
                    "- Ask about audiences, box office, OTT viewing or the media industry in India.\n"
                    "- Use other words, or ask in English.\n"
                    "- Widen the report years or set the format to \"Any format\" under *Narrow it down*.\n"
                    "- Open the **Report library** tab to see which topics the reports cover.")
    if ans.evidence:
        st.subheader("Sources")
        st.markdown("\n".join(
            f"- **[{e.evidence_id}]** {esc(e.title)}, {e.publisher}, {e.year}, {e.pages}"
            + KIND_NOTE.get(e.kind, "")
            + f" · [open]({link(e)})" for e in ans.evidence))
    if ans.withheld:
        with st.expander(f"{len(ans.withheld)} statement(s) held back because they failed the fact check"):
            st.markdown("\n".join(f"- {esc(w['claim'])} ({esc(w['reason'])})" for w in ans.withheld))

    st.download_button("Download this answer (Markdown)", graph.render_markdown(ans),
                       file_name="media-trends-answer.md", mime="text/markdown", icon=":material/download:")
    st.caption(f"Report library {ans.fingerprint.get('snapshot', '')} · "
               f"workflow {ans.fingerprint.get('workflow_version', '')}")


def friendly_error(e: Exception) -> str:
    text = f"{type(e).__name__}: {e}"
    if "NVIDIA_API_KEY" in text:
        return "The app is missing its NVIDIA key, so it cannot write answers. The owner needs to add it in the app's settings."
    if any(w in text.lower() for w in ("timeout", "timed out", "429", "rate", "connection", "503", "502")):
        return "The writing service is busy or did not reply in time. Please try again in a minute."
    return "Something went wrong while writing this answer. Please try again. If it keeps happening, try another question."


def fill_example(question: str, role: str) -> None:
    st.session_state.question = question
    st.session_state.role = role


# ---------- page ----------
st.set_page_config(page_title="Media Trends Agent", page_icon="🎬", layout="centered")

rows = library_rows()
years = sorted({r["year"] for r in rows}) or [2022, 2026]
st.title("🎬 Media Trends Agent")
st.markdown("Answers about Hindi film and series audiences in India, taken only from published media reports.")
articles = sum(r["kind"] == "article" for r in rows)
library_size = f"{len(rows) - articles} reports" + (f" and {articles} articles" if articles else "")
st.caption(f"{library_size} · {years[0]} to {years[-1]} · every fact linked to its source page")

ask_tab, library_tab, how_tab = st.tabs(["Ask a question", "Report library", "How it works"])

with ask_tab:
    st.markdown("**1. Ask** in English, Hindi or Hinglish &nbsp;·&nbsp; **2. Narrow it down** if you like "
                "&nbsp;·&nbsp; **3. Check the source**: click **[E1]** to open the report page.")
    question = st.text_area("Your question", key="question", height=68,
                            placeholder="For example: What kind of Hindi films do audiences under 30 go to theatres for?")
    with st.expander("Narrow it down (optional)"):
        audience = st.text_input("Audience", placeholder="e.g. 18-24, women, Tier 2 cities",
                                 help="Who you want to know about. Leave empty for everyone.")
        fmt = st.selectbox("Format", list(FORMATS), help="Only use reports about this kind of content.")
        role = st.radio("I am a", list(ROLES), key="role", horizontal=True,
                        help="Story writers get story ideas to test. Agencies get ideas for planning and campaigns.")
        y0, y1 = st.slider("Report years", 2022, 2026, (2022, 2026), help="Only use reports published in these years.")
    with st.container(horizontal=True, wrap=True, gap="small", vertical_alignment="center"):
        ask = st.button("Ask", key="ask", type="primary", icon=":material/search:", width="content")
        st.caption("or try:", width="content")
        for label, example, ex_role in EXAMPLES:
            st.button(label, key=f"ex_{label}", help=example, on_click=fill_example, args=(example, ex_role),
                      width="content")

    answer_area = st.empty()
    if ask:
        st.session_state.pop("answer", None)       # the old answer disappears at once
        answer_area.empty()
        if len((question or "").strip()) < 3:
            st.session_state.answer = "empty"
        else:
            with answer_area.container():
                try:
                    with st.status("Getting ready... (the first question after a restart takes about a minute)",
                                   expanded=False) as status:
                        agent = get_agent(json.dumps(manifest(), sort_keys=True), id(graph.Agent))
                        status.update(label="Checking the question...")
                        brief = Brief(question=question.strip(), user_type=ROLES[role], format=FORMATS[fmt],
                                      audience=audience, year_from=y0, year_to=y1)
                        ans = None
                        for step, result in agent.stream(brief):
                            if step == "done":
                                ans = result
                            elif step in STEPS:
                                status.update(label=STEPS[step])
                        status.update(label="Done", state="complete")
                    st.session_state.answer = ans
                except Exception as e:  # show a plain message; details go to the server log
                    traceback.print_exc()
                    st.session_state.answer = ("error", friendly_error(e))
            answer_area.empty()

    shown = st.session_state.get("answer")
    with answer_area.container():
        if shown == "empty":
            st.info("Please type a question first, or pick one of the examples.")
        elif isinstance(shown, tuple):
            st.error(shown[1])
        elif shown is not None:
            show_answer(shown)

with library_tab:
    st.markdown(f"The agent answers only from these **{library_size}**. It never searches the open web.")
    search = st.text_input("Search the reports", key="lib_search", placeholder="e.g. OTT, box office, Ormax, 2025")
    table = [{"Report": r["title"], "Link": r["url"], "Publisher": r["publisher"], "Year": r["year"],
              "Type": KIND_TYPE.get(r["kind"], "Full")}
             for r in sorted(rows, key=lambda r: (-r["year"], r["publisher"], r["title"]))]
    if search.strip():
        words = search.lower().split()
        table = [t for t in table if all(w in f"{t['Report']} {t['Publisher']} {t['Year']} {t['Type']}".lower()
                                         for w in words)]
    st.dataframe(table, hide_index=True, width="stretch",
                 column_config={"Report": st.column_config.TextColumn("Report", width=340),
                                "Link": st.column_config.LinkColumn("Link", display_text="Open", width=60),
                                "Publisher": st.column_config.TextColumn("Publisher", width=120),
                                "Year": st.column_config.NumberColumn("Year", format="%d", width=60),
                                "Type": st.column_config.TextColumn("Type", width=90)})
    st.caption("Full: the complete report. Highlights: the free public summary of a longer paid report. "
               "Article: a short article on a topic that the reports do not cover.")
    st.caption(f"{len(table)} shown. All rights remain with the publishers.")

with how_tab:
    st.markdown("""
**1. A fixed library.** The reports are downloaded once, read page by page and cut into short passages.
Each passage keeps its report name and page number. Articles are used only for topics that the reports
do not cover, and at most 6 of the 20 passages behind an answer can come from articles.

**2. Finding passages.** For each question the agent runs two searches and combines them:
*word search* finds passages that share words with the question, and *meaning search* finds passages
that say the same thing in other words, also when the question is in Hindi or Hinglish and the report
is in English. Meaning search uses two free, open-source models that run inside this app. One of them
was trained on questions about these reports.
A fixed word list adds the words that reports use for everyday phrases, such as "accompaniment" for
"who they go with". For a question in Hindi or Hinglish the agent also writes a short English version.
Both are only for searching.
The answer is written in your language, but some facts in a Hinglish answer can stay in English.

**3. Picking the evidence.** An AI model picks the sentences that answer the question, three times.
Only sentences picked at least twice are used, so the choice is steady.

**4. Writing the answer.** The model writes one short fact for each chosen sentence, then ideas to test.
The app, not the model, attaches the source of each fact.

**5. Checking every fact.** Code checks that each fact has a source and that every number in it
appears on the cited page. Anything that fails is held back and listed separately.

**6. Saying no.** If the reports do not answer the question, the agent says "Not enough evidence"
instead of guessing.
""")
    st.subheader("Limits")
    st.markdown("""
- The number check confirms that a number is on the cited page, not that the sentence explains it correctly.
  Open the source before using a figure.
- Many Ormax Media sources are free highlights of longer paid reports.
- Charts saved only as pictures are not read.
- A new answer usually takes 10 to 30 seconds. A question asked before with the same settings is answered
  at once from the saved answer.
""")
