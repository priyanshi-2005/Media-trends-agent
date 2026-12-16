# Media Trends Agent (Hindi films & series)

A **deterministic, source-backed** assistant for story writers and media agencies working on
Hindi films and series in India. It answers questions only from a fixed set of public
media-consumption reports (2022 to 2026), and every fact links to a report page.

> Status: early build. The report catalogue is being assembled; tests run on fictional fixtures.

## How it works, in plain words

There are two halves.

**1. Offline: turn reports into a searchable, frozen library ("snapshot")**

| Step | Tool | What it does |
|---|---|---|
| Catalogue | `data/catalogue.csv` | The human-approved list of reports. Only `status=approved` rows are used. |
| Read PDFs | **PyMuPDF** | Pulls the text out of each PDF page and keeps the page number, so every citation can be checked. |
| Keyword index | **SQLite FTS5 (BM25)** | A classic search engine built into Python. Same query, same results, always. |
| Meaning index | **NVIDIA `llama-3.2-nemoretriever-300m-embed-v2`** | Turns each page into a list of numbers ("embedding") so we can find pages that *mean* the same thing, even across Hindi and English. |
| Manifest | `manifest.json` | Fingerprints (hashes) of the data, so we can prove which library produced an answer. |

**2. Online: answer a question, with code in control (LangGraph)**

```mermaid
flowchart LR
  A[check_brief] -->|too vague| C[clarify]
  A --> B[cache_lookup]
  B -->|seen before| F[finish]
  B --> R[retrieve]
  R -->|too little evidence| F
  R --> G[generate]
  G --> V[validate]
  V -->|nothing verified, retry once| G
  V --> F
```

| Node | Tool | What it does |
|---|---|---|
| `check_brief` | Python | Cleans the question and computes a fingerprint of everything that could change the answer. |
| `cache_lookup` | SQLite | If this exact brief was answered before on the same library and settings, return the saved answer word for word. |
| `retrieve` | BM25 + embeddings + **NVIDIA `nemotron-3.5-rerank-1b`** | Finds candidate pages two ways, merges the lists by rank, then a reranker model re-scores them. Ties always break by page ID. |
| `generate` | **NVIDIA Nemotron chat model** via the OpenAI-compatible API | Writes claims as JSON. Temperature 0 and `guided_json` force a fixed shape. |
| `validate` | Plain Python | Drops any fact that cites nothing, cites a page we didn't retrieve, or contains a number not on the cited page. |
| `finish` | Python | Picks a status: answered, partial, or insufficient evidence. Saves verified answers. |

**Why LangGraph?** Each step is a node and each arrow is an ordinary Python `if`, so the model
never decides the route. That is what makes the workflow repeatable.

**Why not "temperature 0 = deterministic"?** Hosted models can still vary slightly run to run.
So we make everything *around* the model deterministic, check its output in code, and cache
verified answers so a repeat question gets the identical answer.

## Run it locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest                                   # runs on fictional fixtures, no key needed

cp .env.example .env                     # put your NVIDIA key here (never commit it)
export $(cat .env | xargs)
python scripts/smoke_test.py             # checks the key and model names
python scripts/download_reports.py       # fetches approved PDFs into data/raw/
PYTHONPATH=src python -m media_agent.cli build v1
PYTHONPATH=src python -m media_agent.cli ask "Which genres do Tier 2 Hindi OTT viewers prefer?"
streamlit run streamlit_app.py           # web UI at http://localhost:8501
```

## Project layout

```
config/settings.yaml   every model name and number that can change an answer
data/catalogue.csv     the report list (human approved)
data/snapshots/v1/     frozen library built from the catalogue
src/media_agent/       the agent (see comments at the top of each file)
tests/                 tests on fictional fixture reports
streamlit_app.py       web page (Streamlit), deployed on Streamlit Community Cloud
```

## Deploy (Streamlit Community Cloud, free)

1. Sign in at share.streamlit.io with GitHub.
2. Create app: repo `priyanshi-2005/Media-trends-agent`, branch `main`, file `streamlit_app.py`.
3. In Advanced settings > Secrets, add `NVIDIA_API_KEY = "nvapi-..."`.
Every push to `main` redeploys automatically.
