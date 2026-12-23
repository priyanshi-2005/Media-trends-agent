# Media Trends Agent

[![tests](https://github.com/priyanshi-2005/Media-trends-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/priyanshi-2005/Media-trends-agent/actions/workflows/ci.yml)

Media Trends Agent answers questions about Hindi film and series audiences in India. It uses only a fixed library of 55 public media reports from 2022 to 2026, and shows the report and page behind every fact. If the reports do not answer a question, it says "Not enough evidence" instead of guessing.

**Live app:** https://priyanshi-2005-media-trends-agent-streamlit-app-h2smva.streamlit.app/ (no account needed)

## What it does

Useful facts about film and series audiences are spread across long industry reports. This agent finds the right passages, turns them into a short answer, and shows where each fact came from.

It is made for story writers, and it also has a mode for media agencies. Questions can be asked in English, Hindi or Hinglish. The user can also choose an audience, a format (film or series, theatre or OTT) and the report years.

Every answer has these parts:

| Part | What it shows |
|---|---|
| Status | Answered, partly answered, or not enough evidence |
| What the reports say | Short facts, each with a source label such as `[E3]` |
| Ideas to test | Story ideas based on those facts, each with a low-cost way to test it |
| Gaps in the evidence | What the reports do not cover |
| Sources | Report title, publisher, year, page and link |

## How to use the app

1. **Ask.** Type a question in English, Hindi or Hinglish, or click one of the example buttons.
2. **Narrow it down (optional).** Choose an audience, a format, your role and the report years.
3. **Check the source.** Click a label such as `[E1]` next to a fact to open the report behind it.

The page shows which step is running while it works. A finished answer can be downloaded as a text file. The **Report library** tab lists every report, and the **How it works** tab explains the steps.

These questions show what the agent can do. A new answer usually takes 10 to 30 seconds.

| Question | Answer to expect | Source |
|---|---|---|
| What share of Hindi box office comes from audiences under 30? | 57% | Ormax TOBAR 2026 |
| How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025? | It fell from 31% to 7% | Ormax Box Office Reports 2024 and 2025 |
| How do Indian viewers decide what to watch on OTT platforms? | Reviews from friends, family and influencers 39%, promos 33%, storyline 29% | Ipsos India 2025 |
| हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है? | An answer in Hindi: 57% | Ormax TOBAR 2026 |
| South ki dubbed filmon se Hindi box office ko kitna paisa mila? | A Hinglish answer: 31% of collections in 2024 | Ormax Box Office Report 2024 |
| Which team won the IPL cricket final in 2026? | "Not enough evidence", because the reports do not cover it | None |

## How it works

The project has two parts. The first builds the report library ahead of time. The second answers questions from that library.

### Part 1: Building the library

```mermaid
flowchart LR
  A[Approved report list] --> B[Download PDFs and web pages]
  B --> C[Read the text page by page]
  C --> D[Split it into short passages]
  D --> E[Make the passages searchable]
  E --> F[(Report library)]
```

1. **Report list.** `data/catalogue.csv` lists the approved reports. Nothing else can enter the library.
2. **Download.** A script gets each PDF or web page from its publisher.
3. **Read.** PyMuPDF reads the text. Many reports have two columns, charts and tables, so the code reads one column at a time and keeps each chart label next to its number. This lowers the risk of a number being linked to the wrong topic.
4. **Split.** Each page is cut into passages of up to 1,800 characters. Every passage keeps its report name and page number, which is what makes exact sources possible.
5. **Index.** The passages are stored in a SQLite index for word search. For meaning search, the `multilingual-e5-small` model turns each passage into a list of 384 numbers that represents what it says. Texts with a similar meaning get similar numbers, even in different languages.

The library then stays fixed until it is built again. The agent never searches the open web, so every answer can be traced to a known set of reports.

### Part 2: Answering a question

```mermaid
flowchart TD
  Q([Question]) --> A[1. Check the question]
  A -->|too short| C[Ask for more detail]
  A --> B[2. Look for a saved answer]
  B -->|found| Z([Answer])
  B --> R[3. Find passages]
  R -->|too few| N[Not enough evidence]
  R --> S[4. Pick the evidence]
  S -->|nothing answers it| N
  S --> W[5. Write the answer]
  W --> V[6. Check every fact]
  V -->|every fact failed: rewrite once| W
  V --> Z
```

LangGraph runs these steps in a fixed order. Python code decides every branch, so the language model never chooses what happens next.

1. **Check the question.** The code tidies the wording. If the question has fewer than three words, the agent asks for more detail.
2. **Look for a saved answer.** If the same question was already answered with the same library and settings, the saved answer is shown word for word.
3. **Find passages.** The agent searches the library and keeps up to eight passages, labelled `E1` to `E8`.
   - Word search finds passages that share words with the question. Meaning search finds passages that say the same thing in other words. The two result lists are merged by rank.
   - For a Hindi or Hinglish question, the language model also writes a short English version, and the agent searches with both. The answer is written in the user's language, but some facts in a Hinglish answer can stay in English.
   - At most two passages can come from one report. If an older edition of a yearly report is found, the best passage from the newest edition is added, so the latest figures are used.
4. **Pick the evidence.** The code cuts the passages into small numbered pieces. The language model picks the pieces that answer the question. It does this up to three times, and the code keeps only the pieces picked at least twice. This makes the choice steadier than asking once.
5. **Write the answer.** The model writes one sentence for each chosen piece, then a summary, story ideas and gaps. It must fill a fixed form, so it cannot add extra facts. The code attaches the sources, not the model.
6. **Check every fact.** The code holds back any fact that has no source or contains a number that is not in the cited passage. The only exception is the year of the report itself. Held-back facts are listed separately with the reason. If every fact fails, the answer is rewritten once. If that fails too, the agent says "Not enough evidence".

### Why the answers can be trusted

- **Every fact has a source.** Readers can open the report and check it.
- **Numbers are checked by code,** not by the language model.
- **Facts and ideas are kept apart.** Story ideas are always labelled as ideas to test.
- **It can say no.** When the evidence is missing, the agent says so.
- **The search does not depend on an online service.** The search model runs inside the app. If it cannot be loaded, the app uses word search and says so in the answer.

## Report library

The library has 55 reports, split into 2,375 passages.

| Publisher | Reports | Passages | What they cover |
|---|---:|---:|---|
| Ormax Media | 48 | 262 | Box office, theatre audiences and OTT (free public articles and PDFs) |
| FICCI and EY | 4 | 1,989 | Yearly reports on India's media and entertainment sector, 2023 to 2026 |
| KPMG India | 1 | 73 | Film cities |
| EY | 1 | 43 | Film exhibition in India |
| Ipsos India | 1 | 8 | How viewers choose what to watch on OTT |

The [report list](data/catalogue.csv) has the link to every report. It has 61 approved reports, and six are not in the library because their files could not be downloaded. The repository stores the extracted passages, not the original files. All rights remain with the publishers.

## Test results

There are two tests. The first checks only the search. The second checks complete answers.

### Search test

This test has [36 questions](eval/search_questions.yaml) that use different words from the reports. It counts how often a right report is among the eight passages the agent keeps. The same questions were used to choose the search model and settings.

| Language | Word search alone | With meaning search | With the English version too |
|---|---:|---:|---:|
| Hindi script | 2 of 12 | 12 of 12 | 12 of 12 |
| Hinglish | 4 of 12 | 6 of 12 | 9 of 12 |
| English in other words | 6 of 12 | 6 of 12 | 6 of 12 |
| **Total** | **12 of 36** | **24 of 36** | **27 of 36** |

### Answer test

This test has [16 questions](eval/questions.yaml): 15 that the reports cover and one that they do not. Each question was asked twice, with no saved answers, to see whether the result stays the same.

| What was checked | Result |
|---|---:|
| Answered when the reports cover the question, and said "Not enough evidence" when they do not | 16 of 16 |
| Used the expected report | 15 of 15 |
| Gave the same facts both times | 13 of 16 |
| Finished without an error | 16 of 16 |

Both runs found the same passages for all 16 questions. In the three pairs that differed, the main figures stayed the same.

One answer shows where the agent can still improve. For **who people watch Hindi films with**, it used the right report but missed the main figure, that 49% go with friends or siblings.

The results are from 23 December 2026. All answers are in [`eval/results.md`](eval/results.md), and the search results are in [`eval/search_results.md`](eval/search_results.md).

The code also has 55 automated tests for reading PDFs, searching, picking evidence, checking facts, handling failures and the web page.

## Tools used

| Tool | What it does here | Why it was chosen |
|---|---|---|
| LangGraph | Runs the steps in order | Every step and branch is clear and easy to test |
| NVIDIA Nemotron 3.5 Super | Picks the evidence, writes the answer, and puts Hindi and Hinglish questions into English for the search | Follows the fixed answer form reliably |
| multilingual-e5-small | Meaning search | Open source, understands Hindi and English, and small enough to run inside the app |
| ONNX Runtime | Runs the search model on a normal processor | Fast, and needs no graphics card |
| SQLite FTS5 | Word search and saved answers | Same search, same result, and no extra server |
| PyMuPDF | Reads PDF reports | Gives the position of the text and the page number |
| Pydantic | Checks the shape of the data | Catches a badly formed answer before it is shown |
| Streamlit | Web page and hosting | Free, and updates when the code changes |
| GitHub Actions | Tests and scheduled jobs | Runs directly from the repository |

## Run it yourself

You need Python 3.12 or later and an NVIDIA API key from [build.nvidia.com](https://build.nvidia.com).

```bash
git clone https://github.com/priyanshi-2005/Media-trends-agent.git
cd Media-trends-agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

pytest                               # runs the tests, no key needed
python scripts/eval_search.py        # runs the search test, no key needed

export NVIDIA_API_KEY="your-key"
streamlit run streamlit_app.py       # opens the web page on your computer
```

The first question downloads the search model once, about 135 MB. The exact version is fixed, and the code checks the file before using it.

To ask a question from the terminal:

```bash
PYTHONPATH=src python -m media_agent.cli ask "How big is India's OTT audience?"
```

All settings that can change an answer, such as the model names and the number of passages, are in [`config/settings.yaml`](config/settings.yaml).

## Automation

| GitHub workflow | When it runs | What it does |
|---|---|---|
| `tests` | On every push | Runs the automated tests |
| `keep app awake` | Every 30 minutes | Opens the live app, and wakes it if it is asleep |
| `build snapshot` | By hand | Downloads the reports and builds the library again |
| `evaluate` | By hand | Runs the search test and the full answer test, and saves the results |
| `nvidia smoke test` | By hand | Checks that the NVIDIA key and the writing model work |

The live app runs on Streamlit Community Cloud and updates after every push to `main`. The NVIDIA key is stored as a private secret in Streamlit and GitHub. It is never in the code.

## Project structure

```
streamlit_app.py          The web page
config/settings.yaml      Models and settings
data/catalogue.csv        The approved report list
data/snapshots/v1/        The report library
eval/                     Test questions and results
scripts/                  Report download, tests of search and answers, key check
tests/                    Automated tests
src/media_agent/
  graph.py                Runs the steps and formats the answer
  retrieve.py             Finds the passages
  embedder.py             Runs the open-source search model
  snippets.py             Cuts passages into pieces and counts the votes
  prompts.py              Instructions and answer forms for the model
  validate.py             Checks sources and numbers
  layout.py               Reads PDF pages in the right order
  corpus.py, index.py     Build the report library
  nvidia.py               Connects to the NVIDIA writing model
  schemas.py              Data shapes
  config.py, cli.py       Settings and terminal commands
```

## Current limits

- **Search can miss a report when the question uses very different words.** In the search test this happened most with reworded English, where it found the right report for half of the questions. If an answer misses the point, try simpler words or the words a report would use.
- **Older reports can say "now".** A fact from a 2022 report may describe 2022 as today. Check the year shown with the source.
- **The number check has a limit.** It confirms that a number is in the cited passage, not that the sentence explains it correctly. Open the source before using a figure.
- **Most Ormax Media sources are free highlights** of longer paid reports.
- **Charts are only partly read.** The text in a chart is read, but a number can lose its label. Charts saved as pictures are not read.
- **The free NVIDIA plan has a speed limit,** so answers are slower when many people ask at once.
