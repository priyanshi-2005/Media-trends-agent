"""Streamlit web page for the agent (used on Streamlit Community Cloud).

Set NVIDIA_API_KEY in the app's Settings > Secrets.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import streamlit as st  # noqa: E402

try:  # Streamlit Cloud secrets -> environment variable the agent reads
    if not os.environ.get("NVIDIA_API_KEY") and "NVIDIA_API_KEY" in st.secrets:
        os.environ["NVIDIA_API_KEY"] = st.secrets["NVIDIA_API_KEY"]
except Exception:  # no secrets file locally; .env / shell variable is used instead
    pass

from media_agent.config import snapshot_dir  # noqa: E402
from media_agent.graph import Agent, render_markdown  # noqa: E402
from media_agent.nvidia import NvidiaClient  # noqa: E402
from media_agent.schemas import Brief  # noqa: E402

FORMATS = {"Any": "any", "Film (theatrical)": "film_theatrical", "Film (OTT)": "film_ott",
           "Series (OTT)": "series_ott", "TV": "tv"}


@st.cache_resource(max_entries=1)
def get_agent(library_version: str):   # a rebuilt library has a new version, so the agent loads again
    return Agent(llm=NvidiaClient())


st.set_page_config(page_title="Media Trends Agent", page_icon="🎬", layout="wide")
st.title("Media Trends Agent")
st.caption("Source-backed answers about Hindi film and series audiences in India, from a fixed set of "
           "public reports (2022 to 2026). Every fact links to a report page.")

with st.form("ask"):
    q = st.text_area("Your question (English, Hindi or Hinglish)",
                     placeholder="What kind of Hindi films do audiences under 30 go to theatres for?")
    c1, c2, c3 = st.columns([2, 2, 1])
    audience = c1.text_input("Audience (optional)", placeholder="e.g. 18-24, Tier 2 cities, women")
    fmt = c2.selectbox("Format", list(FORMATS))
    user_type = c3.radio("I am a", ["story_writer", "agency"],
                         format_func=lambda x: "Story writer" if x == "story_writer" else "Agency")
    y0, y1 = st.slider("Report years", 2022, 2026, (2022, 2026))
    submitted = st.form_submit_button("Ask", type="primary")

if submitted:
    try:
        agent = get_agent((snapshot_dir() / "manifest.json").read_text(encoding="utf-8"))
    except Exception as e:
        st.error(f"The agent is not ready yet. {type(e).__name__}: {e}")
        st.stop()
    with st.spinner("Searching the reports and checking citations..."):
        try:
            ans = agent.ask(Brief(question=q, user_type=user_type, format=FORMATS[fmt],
                                  audience=audience, year_from=y0, year_to=y1))
            st.markdown(render_markdown(ans), unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Something went wrong: {type(e).__name__}: {e}")
