# Media Trends Agent

[![tests](https://github.com/priyanshi-2005/Media-trends-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/priyanshi-2005/Media-trends-agent/actions/workflows/ci.yml)

Media Trends Agent answers questions about Hindi film and series audiences in India. It uses only a fixed library of 124 public media reports and 76 short articles from 2022 to 2026, and shows the source and page behind every fact. If the reports do not answer a question, it says "Not enough evidence" instead of guessing.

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
  A[Approved report list] --> B[Download PDFs, web pages and spreadsheets]
  B --> C[Read the text page by page]
  C --> D[Split it into short passages]
  D --> E[Make the passages searchable]
  E --> F[(Report library)]
```

1. **Report list.** `data/catalogue.csv` lists the approved reports and articles. Nothing else can enter the library.
2. **Download.** A script gets each PDF, web page or spreadsheet from its publisher. If a site refuses the download, the build keeps the text it read from the same file the last time. If a report is missing, the build stops.
3. **Read.** PyMuPDF reads the text. Many reports have two columns, charts and tables, so the code reads one column at a time and keeps each chart label next to its number. This lowers the risk of a number being linked to the wrong topic. Three kinds of sources are read in another way:
   - *Netflix spreadsheets* list every title in the world. The code keeps the 120 most watched Hindi titles of each list.
   - *Reports that are only pictures* have no text to read. Their tables and key pages are written out in `data/transcripts/`.
   - *News and company articles* are not copied. `data/transcripts/` lists their facts in our own words, with a link to the article.
4. **Split.** Each page is cut into passages of up to 1,800 characters. Every passage keeps its report name and page number, which is what makes exact sources possible. Some reports show a ranking with one title on each page. Those pages are joined into one passage, so the agent can read the list as a list.
5. **Index.** The passages are stored in a SQLite index for word search. For meaning search, two versions of the small open-source model `multilingual-e5-small` turn a text into numbers that represent what it says: the original model, and one that was [fine-tuned on this library](#the-search-model). Texts with a similar meaning get similar numbers, even in different languages. This is done for each whole passage, and again for shorter pieces of about 600 characters that start with the report title, year and page heading. The whole passage shows the topic, and the short pieces make one number in the middle of a page easy to find.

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
3. **Find passages.** The agent searches the library and keeps the best twenty passages, labelled `E1`, `E2` and so on. The newest report comes first.
   - Word search finds passages that share words with the question, also when the word ending differs ("film" and "films"). Meaning search finds passages that say the same thing in other words. The two result lists are merged by rank.
   - People ask in everyday words, but reports use the words of the industry. A fixed [word list](config/word_list.yaml) links the two, for example "who they go with" and "accompaniment". When a question has such a phrase, the agent searches with the report words too.
   - For a Hindi or Hinglish question, the language model also writes a short English version, and the agent searches with both. The report words and the English version are used only for searching. The answer is written in the user's language, but some facts in a Hinglish answer can stay in English.
   - At most five passages can come from one report, and at most six from articles, so the reports come first. If an older edition of a yearly report is found, the best passage from the newest edition is added on top, so the latest figures are used.
4. **Pick the evidence.** The code cuts the passages into small numbered sentences. The language model picks the few sentences that directly answer the question, at most six. It does this up to three times, and the code keeps only the sentences picked at least twice. This makes the choice steadier than asking once.
5. **Write the answer.** The model writes one sentence for each chosen one, then a summary, story ideas and gaps. It must fill a fixed form, so it cannot add extra facts. The code attaches the sources, not the model. A fact that only repeats another one is left out. If the answer comes back in a different language from the question, it is written once more.
6. **Check every fact.** The code holds back any fact that has no source or contains a number that is not in the cited passage. The only exception is the year of the report itself. The numbers in the summary are checked in the same way. Held-back facts are listed separately with the reason. If every fact fails, the answer is rewritten once. If that fails too, the agent says "Not enough evidence".

### The search model

Meaning search has a hard job here. People ask in everyday Hindi, Hinglish or English, but most reports use the English words of the industry. So the search model was fine-tuned on questions about these reports.

1. **Training questions.** The language model read passages of the library and wrote [questions](data/training/questions.jsonl) for them in English, Hinglish and Hindi.
2. **Clean-up.** Repeated questions, and questions too close to the test questions, were removed. That left 5,622 pairs of a question and the passage that answers it for the training, and 734 questions for checking.
3. **Training.** For every question, the model learned to score the right passage higher than wrong ones, including one that looks very similar.

The [fine-tuned model](https://huggingface.co/priyanshi-ag2012/multilingual-e5-small-hindi-media) is public. The agent uses it together with the original model. Both score every passage for the question, and the agent uses a fixed mix of the two scores. Together they found the right passage more often than either model alone. For the checking questions, the original model found it for 80%, and both together for 91%.

### Why the answers can be trusted

- **Every fact has a source.** Readers can open the report and check it.
- **Numbers are checked by code,** not by the language model.
- **Facts and ideas are kept apart.** Story ideas are always labelled as ideas to test.
- **It can say no.** When the evidence is missing, the agent says so.
- **The search does not depend on an online service.** The search models run inside the app. If they cannot be loaded, the app uses word search and says so in the answer.

## Report library

The library has 200 sources, split into 4,853 passages:

- **68 full reports**
- **56 free highlight pages**, mostly of longer paid reports
- **76 short articles**, only on topics that the reports do not cover, such as horror films, romcoms, small-town stories and TV heroines

| Publisher | Sources | Passages | What they cover |
|---|---:|---:|---|
| Ormax Media, some with partners | 144 | 1,301 | Box office, theatre audiences, OTT, micro-dramas, women in film, and analysis of Hindi films and series |
| FICCI and EY | 4 | 1,989 | Yearly reports on India's media and entertainment sector, 2023 to 2026 |
| Ministry of Information and Broadcasting | 3 | 256 | Yearly statistics on film and TV, and a study of Indian studios |
| Deloitte | 2 | 186 | Money and jobs from film, TV and streaming, video podcasts, micro-dramas |
| EY, one of them with IAMAI | 3 | 155 | Film exhibition, cable TV, piracy |
| PwC India | 3 | 133 | Sector forecasts up to 2030 |
| PVR INOX | 4 | 121 | Cinema visits, occupancy and ticket prices |
| Primus Partners | 1 | 97 | The streaming industry |
| Netflix | 6 | 90 | Views and hours of Hindi titles, July 2023 to June 2026 |
| IAMAI and Kantar | 3 | 87 | Internet and OTT use in cities and villages |
| KPMG India | 1 | 73 | Film cities |
| Research papers | 2 | 69 | Patterns in 70 years of Bollywood films, and content-driven cinema |
| 24 other sources | 24 | 296 | BCG, GroupM, Media Partners Asia, YouGov, IMDb, Geena Davis Institute and others |

The [report list](data/catalogue.csv) has the link to every source. Seven more reports on it are marked `unavailable`, because their files cannot be downloaded. The repository stores the extracted passages, not the original files. All rights remain with the publishers.

## Test results

There are three tests. The first checks only the search, the second checks complete answers, and the third checks whether an answer stays the same.

### Search test

This test has [36 questions](eval/search_questions.yaml) that use different words from the reports. It counts how often a right report is among the 20 passages the agent keeps. The same questions were used to choose the search model and settings.

| Language | Word search alone | With meaning search | With the English version too |
|---|---:|---:|---:|
| Hindi script | 2 of 12 | 12 of 12 | 12 of 12 |
| Hinglish | 7 of 12 | 8 of 12 | 10 of 12 |
| English in other words | 7 of 12 | 11 of 12 | 11 of 12 |
| **Total** | **16 of 36** | **31 of 36** | **33 of 36** |

All three columns also use the word list.

### Answer test

This test asks 170 questions that a story writer or an agency could ask. Each question has a marking key, which lists the facts that a right answer must contain and the report page they are on. The key was written from the reports, and a script marks the answers with it.

- [100 new questions](eval/new_questions.yaml) were written from report pages picked at random. They were not used for training or to improve the agent, so their score is the fairer one.
- [70 other questions](eval/test_questions.yaml) were also used to improve the agent. The file holds 30 more questions, which are kept apart and are not part of these results.

| Questions | 100 new questions | 70 questions used to improve the agent |
|---|---:|---:|
| English | 42 of 54 | 35 of 36 |
| Hinglish | 19 of 26 | 17 of 20 |
| Hindi script | 13 of 20 | 13 of 14 |
| **Total** | **74 of 100** | **65 of 70** |

Seven of the 170 questions have no answer in the reports. The agent said "Not enough evidence" for all seven. A typical answer took 9 seconds.

The same questions also show what the fine-tuned search model adds. Everything else in the agent was the same in both runs.

| | Original search model alone | Both search models |
|---|---:|---:|
| 100 new questions, right answers | 69 | **74** |
| 70 other questions, right answers | **66** | 65 |
| Right page not found, in the 100 new questions | 17 | **9** |

The search finds the right page clearly more often. The final answers improve less: 15 got better and 11 got worse.

The 31 answers that were not fully right show where the agent can fail:

- **The fact was left out (17).** The search found the right page, but the answer used something else. In about half of these, the agent answered a slightly different question. Asked for the number of regular filmgoers in the 2023 study, it gave the number from the 2026 report.
- **The right page was not found (11).**
- **Too careful (3).** It said "Not enough evidence", although a report has the answer.

One of them is marked too strictly: the report gives 5% on one page and 6% on another. The agent said 5%, and the key asks for 6%.

### Repeat test

This test asks [16 questions](eval/questions.yaml) twice, with no saved answers, to see whether the result stays the same. It ran together with the 70 questions above. One of the 16 is a question that the reports do not cover.

| What was checked | Result |
|---|---:|
| Found the same passages both times | 16 of 16 |
| Gave the same facts both times | 10 of 16 |
| Answered when the reports cover the question, and said "Not enough evidence" when they do not | 16 of 16 |
| Used the expected report | 14 of 15 |

In the six pairs that differed, both answers had the same main finding, but they did not list exactly the same facts. The language model runs online and can choose a little differently each time. In the app, a repeated question gets its saved answer, word for word. The one answer that did not use the expected report used another report from the library.

The results are from 31 December 2026 and 1 January 2027. All answers are saved in the repository: the [100 new questions](eval/test_new_after.md) and the [70 other questions](eval/test_open.md), both again with the original search model alone ([100](eval/test_new_before.md), [70](eval/test_open_before.md)), the [repeat test](eval/results.md) and the [search test](eval/search_results.md).

The code also has 97 automated tests for reading reports, searching, marking test answers, picking evidence, checking facts, handling failures and the web page.

## Tools used

| Tool | What it does here | Why it was chosen |
|---|---|---|
| LangGraph | Runs the steps in order | Every step and branch is clear and easy to test |
| NVIDIA Nemotron 3.5 Super | Picks the evidence, writes the answer, and puts Hindi and Hinglish questions into English for the search | Follows the fixed answer form reliably |
| multilingual-e5-small | Meaning search | Open source, understands Hindi and English, and small enough to run inside the app |
| The fine-tuned version of it | Meaning search, together with the original | Trained on questions about these reports, so it finds the right page more often |
| Hugging Face | Stores both search models | Free, and the exact version can be fixed |
| ONNX Runtime | Runs the search models on a normal processor | Fast, and needs no graphics card |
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

The first question downloads the two search models once, about 320 MB. The exact versions are fixed, and the code checks each file before using it.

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
| `evaluate` | By hand | Runs the chosen test, compares two search models, or writes the training questions, and saves the results |
| `nvidia smoke test` | By hand | Checks that the NVIDIA key and the writing model work |

The live app runs on Streamlit Community Cloud and updates after every push to `main`. The NVIDIA key is stored as a private secret in Streamlit and GitHub. It is never in the code.

## Project structure

```
streamlit_app.py          The web page
config/settings.yaml      Models and settings
config/word_list.yaml     Everyday phrases and the words reports use for them
config/corrections.yaml   Text that a report file gives wrongly, put right by hand
data/catalogue.csv        The approved report list
data/transcripts/         Written-out picture pages and facts noted from articles
data/training/            Questions that the search model was fine-tuned with
data/snapshots/v1/        The report library
eval/                     Test questions and results
scripts/                  Report download, training questions, tests of search and answers, key check
tests/                    Automated tests
src/media_agent/
  graph.py                Runs the steps and formats the answer
  pieces.py               Cuts passages into shorter pieces for meaning search
  retrieve.py             Finds the passages
  embedder.py             Runs the two search models
  snippets.py             Cuts passages into sentences and counts the votes
  prompts.py              Instructions and answer forms for the model
  validate.py             Checks sources and numbers
  layout.py               Reads PDF pages in the right order
  corpus.py, index.py     Build the report library
  nvidia.py               Connects to the NVIDIA writing model
  schemas.py              Data shapes
  config.py, cli.py       Settings and terminal commands
```

## Current limits

- **Search can miss a report when the question uses very different words.** In the answer test, the right page was not found for 9 of the 100 new questions. If an answer misses the point, try simpler words or the words a report would use.
- **An answer can fit a slightly different question.** It can be about another year, another group of people or a total instead of a change. Compare the fact with your question.
- **Older reports can say "now".** A fact from a 2022 report may describe 2022 as today. Check the year shown with the source.
- **The number check has a limit.** It confirms that a number is in the cited passage, not that the sentence explains it correctly. Open the source before using a figure.
- **Many Ormax Media sources are free highlights** of longer paid reports.
- **Company figures are not checked by others.** Some articles report a company's own numbers. The passage says so.
- **Charts are only partly read.** The text in a chart is read, but a number can lose its label. Three such mistakes were found and [put right by hand](config/corrections.yaml). Most charts saved as pictures are not read.
- **The free NVIDIA plan has a speed limit,** so answers are slower when many people ask at once.
