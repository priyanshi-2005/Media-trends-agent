# Media Trends Agent 🎬

**A source-backed research assistant for Hindi film and series creators in India.**

Story writers and media agencies ask a question in English, Hindi or Hinglish, and the agent answers
only from a fixed library of public media-consumption reports published between 2022 and 2026.
Every fact links to the report and page it came from. Creative ideas are clearly labelled as
hypotheses to test, never as facts.

> **Try it:** [the live web page](https://priyanshi-2005-media-trends-agent-streamlit-app-h2smva.streamlit.app/).
> An answer can take up to a minute.

---

## What it does

Ask: *"What kind of Hindi films do audiences under 30 go to theatres for?"*

The agent returns:

- **What the reports say:** short factual findings, each with a citation like `[E1]`
- **Creative hypotheses:** story or content ideas inspired by those facts, each with a cheap way to test it
- **Gaps in the evidence:** what the reports don't cover, so you know where the answer stops
- **Sources:** report title, publisher, year and page number, with a link
- **Status:** `answered`, `partial`, `insufficient evidence` or `needs clarification`

It refuses to guess. If the library doesn't cover a question, it says so instead of making something up.

## Three promises

| Promise | How the code keeps it |
|---|---|
| **Source-backed** | Every factual claim must cite a retrieved page. Code checks that every number in the claim appears on that page. Claims that fail are withheld and shown as withheld. |
| **Repeatable** | Verified answers are saved and returned word for word when the same question is asked again on the same library and settings. A fresh answer can still vary a little, because hosted models do. To limit that, the model picks report sentences several times and code keeps the majority. `eval/results.md` shows how often two fresh runs agree. |
| **Honest about weak evidence** | Each source is tagged `full_pdf`, `public_highlights` or `secondary`, and the answer shows which kind it used. |

---

## How it works, in plain words

There are two halves.

### 1. Offline: turn reports into a frozen, searchable library ("snapshot")

| Step | Tool | What it does |
|---|---|---|
| Catalogue | `data/catalogue.csv` | The human-approved list of reports. Only rows with `status=approved` are used. |
| Download | `scripts/download_reports.py` | Fetches PDFs, and saves web pages as clean text. |
| Read | **PyMuPDF** | Pulls the text out of each PDF page and keeps the page number, so every citation can be checked. Pages with two columns are read one column at a time (`layout.py`). |
| Keyword index | **SQLite FTS5 (BM25)** | A classic search engine built into Python. Same query, same results, always. |
| Meaning index | **NVIDIA `nemotron-3.5-embed-1b`** | Turns each page into a list of numbers ("embedding"), so the agent can find pages that *mean* the same thing, even across Hindi and English. |
| Manifest | `manifest.json` | Fingerprints (hashes) of the data, to prove which library produced an answer. |

### 2. Online: answer a question, with code in control (LangGraph)

```mermaid
flowchart LR
  A[check_brief] -->|too vague| C[clarify]
  A --> B[cache_lookup]
  B -->|seen before| F[finish]
  B --> R[retrieve]
  R -->|too little evidence| F
  R --> S[select]
  S -->|nothing answers it| F
  S --> W[write]
  W --> V[validate]
  V -->|nothing verified, retry once| W
  V --> F
```

| Step (node) | Tool | What it does |
|---|---|---|
| `check_brief` | Python | Cleans up the question and makes a fingerprint of everything that could change the answer. |
| `cache_lookup` | SQLite | If this exact question was answered before on the same library and settings, returns the saved answer. |
| `retrieve` | BM25 + embeddings + **NVIDIA `nemotron-3.5-rerank-1b`** | Finds pages two ways and merges the lists by rank. A reranker model then re-scores them. Ties always break by page ID. |
| `select` | **NVIDIA Nemotron chat model** (OpenAI-compatible API) + Python | Code cuts the pages into numbered snippets. The model picks the ones that answer the question, up to 3 times, and code keeps those picked at least twice. |
| `write` | **NVIDIA Nemotron chat model** | Writes one sentence per chosen snippet, plus a summary and story ideas. `guided_json` forces a fixed shape, and code attaches the citations. |
| `validate` | Plain Python | Drops any fact that cites nothing, cites a page that wasn't retrieved, or has a number not on the cited page. |
| `finish` | Python | Picks the status and saves verified answers. |

**Why LangGraph?** Each step is a box (node), and each arrow is an ordinary Python `if`. The model
never decides what happens next, which is what makes the workflow repeatable.

**Why isn't "temperature 0" enough?** Hosted models can still vary slightly from run to run. So we
make everything *around* the model deterministic, check its output in code, and save verified answers.

---

## The report library

`data/catalogue.csv` has one row per report edition:

| Column | Meaning |
|---|---|
| `report_id` | Short stable ID, used in citations and file names |
| `year` | Publication year (the library covers 2022 to 2026) |
| `formats` | `film_theatrical`, `film_ott`, `series_ott`, `tv` (used to filter searches) |
| `kind` | `full_pdf` (complete report), `public_highlights` (free summary of a paid report), `secondary` (platform or press source) |
| `status` | `candidate` → `approved` or `excluded`. Only `approved` rows enter a snapshot. |

**Scope:** Hindi-language (Bollywood) films and series, India, published 2022 to 2026.
Raw PDFs are not stored in git. The catalogue keeps the original links, and the publishers keep their rights.

---

## Run it locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest                                   # runs on fictional test reports, no key needed

cp .env.example .env                     # put your NVIDIA key here (never commit it)
export $(cat .env | xargs)
python scripts/smoke_test.py             # checks the key and model names
python scripts/download_reports.py       # fetches approved reports into data/raw/
PYTHONPATH=src python -m media_agent.cli build v1
PYTHONPATH=src python -m media_agent.cli ask "Which genres do Hindi OTT viewers prefer?"
streamlit run streamlit_app.py           # web page at http://localhost:8501
```

## GitHub Actions (automation)

| Workflow | When it runs | What it does |
|---|---|---|
| `tests` | Every push and PR | Runs the test suite |
| `nvidia smoke test` | By hand | Checks that the `NVIDIA_API_KEY` secret works and the model names exist |
| `build snapshot` | By hand | Downloads approved reports, builds the library with NVIDIA embeddings, commits it. If the embedding service is down, the library still builds and the agent uses keyword search until the next build |
| `keep app awake` | Every 30 minutes, or by hand | Opens the live web page in a headless browser so Streamlit doesn't put it to sleep, and wakes it if it is asleep. It never asks a question, so it uses no NVIDIA credits |
| `evaluate` | By hand | Asks every question in `eval/questions.yaml` twice and writes `eval/results.md`: right status, right source cited, same facts both times |

## Test results

15 test questions, each asked twice with empty caches. The full answers are in [`eval/results.md`](eval/results.md).

| Check (23 December 2026) | Result |
|---|---|
| The same facts both times | 13 of 15 |
| Answered when the reports cover the question, or said "not enough evidence" when they don't | 13 of 15 |
| Cited the report we expected | 11 of 14 |

These runs used keyword search only, because NVIDIA's embedding service was down. For the two questions
it got wrong (one of them in Hindi), keyword search didn't find the right report.

## Deploy (Streamlit Community Cloud, free)

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. Create an app: repo `priyanshi-2005/Media-trends-agent`, branch `main`, file `streamlit_app.py`.
3. In **Advanced settings → Secrets**, add `NVIDIA_API_KEY = "nvapi-..."`.

Every push to `main` redeploys automatically.

## Project layout

```
config/settings.yaml    every model name and number that can change an answer
data/catalogue.csv      the report list (human approved)
data/snapshots/v1/      frozen library built from the catalogue
src/media_agent/
  corpus.py             catalogue → page-level chunks
  layout.py             reads PDF pages column by column, tables row by row
  index.py              chunks → snapshot (keyword + meaning indexes)
  retrieve.py           hybrid search with a fixed order
  nvidia.py             NVIDIA Build calls, with an on-disk cache
  snippets.py           pages → numbered snippets, and the vote count
  prompts.py            the two prompts the model sees: pick, then write
  validate.py           citation and number checks
  graph.py              the LangGraph workflow and answer formatting
scripts/                smoke test, report downloader
tests/                  tests on fictional fixture reports
streamlit_app.py        the web page
```

## Glossary

- **Agent:** a program that uses an AI model as one step inside a larger, code-controlled process.
- **RAG (retrieval-augmented generation):** find relevant text first, then have the model answer only from it.
- **Embedding:** a list of numbers that represents a text's meaning. Similar meanings give similar numbers.
- **BM25:** a classic keyword-ranking formula used by search engines.
- **Reranker:** a model that re-scores a short list of search results for relevance.
- **Snapshot:** a frozen, versioned copy of the library, so answers can be reproduced.
- **Guided JSON:** a setting that forces the model's reply to match a JSON schema.

## Roadmap

- [x] LangGraph workflow, hybrid search, citation validator, tests
- [x] Streamlit web page
- [x] Review and approve the first report catalogue, build snapshot v1 (54 reports)
- [x] Put the web page online
- [ ] Grow the library to 80 to 100 reports
- [ ] 30 to 50 test questions with expected pages, plus repeat-run checks
- [ ] Hindi and Hinglish question testing
