"""Gradio web app. This is what runs on the Hugging Face Space."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import gradio as gr  # noqa: E402

from media_agent.graph import Agent, render_markdown  # noqa: E402
from media_agent.nvidia import NvidiaClient  # noqa: E402
from media_agent.schemas import Brief  # noqa: E402

try:
    agent, STARTUP_ERROR = Agent(llm=NvidiaClient()), ""
except Exception as e:  # e.g. no snapshot built yet, or key missing
    agent, STARTUP_ERROR = None, f"{type(e).__name__}: {e}"
FORMATS = [("Any", "any"), ("Film (theatrical)", "film_theatrical"), ("Film (OTT)", "film_ott"),
           ("Series (OTT)", "series_ott"), ("TV", "tv")]


def answer(question, user_type, fmt, audience, y0, y1):
    if agent is None:
        return f"**The agent is not ready yet.** {STARTUP_ERROR}"
    try:
        brief = Brief(question=question, user_type=user_type, format=fmt, audience=audience,
                      year_from=int(y0), year_to=int(y1))
        return render_markdown(agent.ask(brief))
    except Exception as e:  # show a clear error instead of a blank page
        return f"**Something went wrong:** {type(e).__name__}: {e}"


with gr.Blocks(title="Hindi Media Trends Agent") as demo:
    gr.Markdown("# Hindi Media Trends Agent\nSource-backed answers about Hindi film and series audiences in India, "
                "from a fixed set of public reports. Every fact links to a report page.")
    with gr.Row():
        with gr.Column(scale=2):
            q = gr.Textbox(label="Your question (English, Hindi or Hinglish)", lines=3,
                           placeholder="What genres are Hindi OTT audiences in Tier 2 cities watching?")
            audience = gr.Textbox(label="Audience (optional)", placeholder="e.g. 18-24, Tier 2 cities, women")
        with gr.Column(scale=1):
            user_type = gr.Radio([("Story writer", "story_writer"), ("Agency", "agency")], value="story_writer", label="I am a")
            fmt = gr.Dropdown(FORMATS, value="any", label="Format")
            with gr.Row():
                y0 = gr.Number(value=2022, label="From year", precision=0)
                y1 = gr.Number(value=2026, label="To year", precision=0)
    btn = gr.Button("Ask", variant="primary")
    out = gr.Markdown()
    btn.click(answer, [q, user_type, fmt, audience, y0, y1], out)

if __name__ == "__main__":
    demo.launch()
