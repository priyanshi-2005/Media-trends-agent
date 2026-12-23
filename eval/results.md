# Evaluation summary

```
{
 "questions": 15,
 "errors": 0,
 "status_ok": 13,
 "retrieval_hit": "12/14",
 "repeatable": 3,
 "same_wording": 3,
 "same_retrieval": 15,
 "degraded_runs": 15
}
```

| id | status | status ok | right source | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | False | True | 0 | 61.5 |
| q02 | partial | True | True | False | True | 0 | 75.3 |
| q03 | partial | True | True | False | True | 0 | 68.7 |
| q04 | answered | True | True | False | True | 0 | 65.0 |
| q05 | partial | True | True | False | True | 0 | 55.1 |
| q06 | answered | True | True | False | True | 0 | 56.0 |
| q07 | partial | True | True | False | True | 0 | 65.3 |
| q08 | answered | True | True | False | True | 0 | 64.5 |
| q09 | partial | True | True | False | True | 0 | 63.5 |
| q10 | insufficient_evidence | False | False | True | True | 0 | 105.0 |
| q11 | partial | True | True | False | True | 0 | 58.9 |
| q12 | insufficient_evidence | False | False | True | True | 0 | 44.6 |
| q13 | partial | True | True | False | True | 0 | 87.3 |
| q14 | insufficient_evidence | True | None | True | True | 0 | 46.7 |
| q15 | answered | True | True | False | True | 0 | 56.6 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Answered**

57% of Hindi box office comes from audiences below age 30; this rises to 70% for first-day box office.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 57% of Hindi box office comes from audiences below the age of 30. [E1]
- 70% of first-day Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: Design Hindi film marketing campaigns targeting 15-30 year olds via YouTube, Instagram, and online ticketing apps, since this age group drives the majority of box office, especially first-day collections. [E1]
  - *How to test:* Run a small-budget social media campaign on YouTube and Instagram for an upcoming Hindi film and compare first-day ticket sales against a similar film without the targeted campaign.
- Creative hypothesis: Create shareable film-related meme content for post-theatre social media sharing, as 40% of audiences already share memes after watching a film in theatre. [E1]
  - *How to test:* Produce meme templates for a film release and track organic shares and theatre footfall among under-30 audiences.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

Hindi film audiences discover new films mainly through digital channels—YouTube, Instagram, and online ticketing apps—with BookMyShow leading among ticketing apps, followed by District; in-theatre advertising is the next most important source.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]
- 57% of Hindi box office comes from audiences below age 30, rising to 70% for first-day box office, making 15-30 years a critical marketing segment. [E1]
- 40% of audiences share film-related memes on social media after watching a film in theatre. [E1]
- TOBAR 2026 covers marketing touchpoints for new films among Hindi theatregoers, based on primary research among 2,000 regular Hindi theatregoers representing 28.5 million regular Hindi cinema audiences (15+ urban). [E4]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: Design a YouTube-first trailer campaign paired with Instagram meme templates that audiences can remix and share after watching, since 40% already share film-related memes post-theatre. [E1]
  - *How to test:* Run a small-budget trailer launch on YouTube and Instagram for an upcoming film, track meme shares and ticketing-app recall via BookMyShow and District against a control film using only traditional media.
- Creative hypothesis: Place short in-theatre ads right before trailers targeting the 15-30 age group, since they drive 70% of first-day box office and digital discovery dominates their awareness. [E1]
  - *How to test:* Test in-theatre ad recall and first-day ticket sales in a few multiplexes for one film, comparing screens with and without the targeted pre-trailer spot.

### Gaps in the evidence
- The evidence does not provide percentage breakdowns for each marketing source (e.g., how much YouTube vs. Instagram vs. ticketing apps contribute individually).
- No data on non-digital or offline discovery sources such as word-of-mouth, television, print, or radio.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E4]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

The evidence identifies barriers to Hindi theatre-going: low habit frequency, high cost and effort, strong competition from OTT/TV and other entertainment, and dependence on event-based triggers.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Only about 2% of India's population goes to theatres to watch a Hindi film at least once in 3-4 months, and overall theatre penetration is just 8.6% of the country's population. [E2]
- With OTT and linear TV widely available, there is very little incentive for an average Indian in Hindi-speaking markets to visit a movie theatre, and once the habit is broken it is hard to reinstate. [E2]
- Just 22 million Indian urban adults watched three or more Hindi films in a theatre in 2022, down from about 35 million in pre-pandemic years. [E6]
- Hindi audiences watched an average of just 3.0 films in theatres in 2023, showing cinema-going is not a regular habit but an occasional activity tied to specific movies, events, or personal interests. [E7]
- Going to the theatre is costly and cumbersome compared to free or low-cost options like television or OTT, requiring coordination with social groups, showtimes, transportation, and significant expense. [E7]
- Cinema-going depends heavily on external triggers such as major releases, festivals, and holidays, while internal triggers like boredom and social needs face robust competition from live events, experiential activities, and restaurants. [E7]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: A Hindi film designed as a low-friction, social outing with bundled transport or group discounts could overcome the cost and coordination barriers that keep occasional viewers away. [E7]
  - *How to test:* Run a small pilot with a single theatre chain offering group ticket-plus-transport packages for one mid-budget Hindi film and compare group bookings against standard pricing.
- Creative hypothesis: A series of short, event-driven Hindi films released only during festivals or holidays could tap into the external triggers that currently drive the few theatre visits people make. [E7]
  - *How to test:* Release two festival-window Hindi shorts in theatres and measure footfall against non-festival weekday releases of similar scale.

### Gaps in the evidence
- The evidence does not provide a ranked list of specific barriers (e.g., ticket price vs. content quality vs. travel time) directly from audience surveys.

### Sources
- **[E2]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E7]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Answered**

India's OTT audience universe is estimated at 664.9 million users in 2026, representing 45% of the population, with growth from 423.8 million in 2022 to 601.2 million in 2025 and 664.9 million in 2026.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- India's OTT audience universe is estimated at 664.9 million users in 2026, representing 45% of the population. [E1] [E2]
- The OTT audience grew by 11% from 601.2 million in 2025 to 664.9 million in 2026. [E1] [E2]
- The Connected TV (CTV) audience base grew from 129.2 million in 2025 to 206.9 million in 2026, a 60% single-year increase. [E1] [E2]
- Active paid OTT subscriptions are estimated at 172.6 million in 2026, up 16% from 148.2 million in 2025. [E1] [E2]
- India's OTT universe grew from 423.8 million in 2022 to 601.2 million in 2025, with a 20% growth in 2022 and 9.9% growth in 2025. [E3] [E4]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: A story set in a small town where CTV adoption transforms family viewing habits, reflecting the 60% CTV growth. [E1] [E2]
  - *How to test:* Survey 50 households in a tier-2 town about CTV purchase and viewing changes over the past year.
- Creative hypothesis: A drama about a rural entrepreneur launching a micro-drama channel, tapping into the 50% audience growth for micro dramas. [E5]
  - *How to test:* Launch a pilot micro-drama series on a free platform and track weekly audience growth for 4 weeks.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E3]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)
- **[E4]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)
- **[E5]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

The evidence identifies five types of Hindi film-goers in two reports (2023 and 2026) but does not name or describe the segments in the provided text.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Ormax Cine Sense: 2023 classifies 21.6 Million (2.2 Cr) Hindi film-goers in India into five segments based on movie-going behaviour and content taste. [E1]
- Ormax Bollywood Audience Report (TOBAR) 2026 classifies 28.5 Million regular Hindi theatregoers in India into five segments based on movie-going behaviour and content taste. [E2]
- Only 22 million Indian urban adults watched three or more Hindi films in a theatre in 2022, suggesting Hindi movie-going is not as mass as popularly believed. [E4]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: A story following five friends, each representing one of the five Hindi film-goer segments, as they navigate a single theatrical release together. [E1] [E2]
  - *How to test:* Run a short focus group with Hindi film-goers to see if they recognize themselves in the five character types and find the premise relatable.
- Creative hypothesis: A comedy-drama set in a small-town single-screen cinema where the owner tailors the weekly film slate to attract each of the five audience types. [E1] [E2]
  - *How to test:* Survey local cinema owners about whether they already segment their programming by audience type and if a five-type model matches their experience.

### Gaps in the evidence
- The names and defining characteristics of the five Hindi film-goer segments are not provided in the evidence passages.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)
- **[E4]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi box office in 2024, falling to 7% in 2025.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Dubbed title revenues declined by 73% in 2025. [E1]
- Original Hindi language films grew by 59% in 2025. [E1]
- In 2024, 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E2]
- In 2025, only 7% of Hindi box office collections came from dubbed South films, down from 31% in 2024. [E3]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: A Hindi-language drama about a small-town cinema owner who stops screening dubbed South Indian blockbusters to champion original Hindi stories, mirroring the industry’s shift away from dubbed dependence. [E2] [E3]
  - *How to test:* Post a short logline and character sketch on a screenwriting forum or social media and measure audience comments, shares, and intent-to-watch signals.
- Creative hypothesis: A comedy series set in a Hindi film dubbing studio whose business collapses as audiences switch to original Hindi films, forcing the crew to reinvent themselves as original content creators. [E2] [E3]
  - *How to test:* Create a 60-second teaser concept and run a low-cost poll with Hindi film audiences to gauge interest and recall.

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 121. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=121)
- **[E2]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)
- **[E3]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

Fiction series dominate Indian streaming originals, holding about 70% share in 2024 and 71% in 2025, while direct-to-OTT films and non-fiction make up the remainder.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Fiction series held a 71% share of streaming originals launched in India in 2025. [E1]
- Across all major platforms in 2025, fiction series and direct-to-OTT films together made up 75-100% of originals, showing continued dominance of scripted content. [E2]
- Fiction series accounted for about 70% of OTT originals in India in 2024. [E5]
- Hindi accounted for 65% of streaming originals in India in 2024, with Bengali second, ahead of Telugu and Tamil. [E5]
- Amazon MX Player featured 7 reality shows in India's top 50 OTT shows in 2025, indicating non-fiction reality content also reaches large audiences. [E6]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: Develop a Hindi-language fiction series as the core offering, since fiction dominates original supply across platforms. [E1] [E5]
  - *How to test:* Launch a pilot Hindi fiction series on a niche OTT platform and compare its completion rate and social buzz against a non-fiction pilot from the same slot.
- Creative hypothesis: Pair a flagship fiction series with a companion reality or unscripted show to capture both scripted dominance and reality-show viewership spikes. [E2] [E6]
  - *How to test:* Release a reality companion show alongside a fiction series on the same platform and track whether the reality show drives new subscribers to the fiction series.

### Gaps in the evidence
- No genre-level breakdown (e.g., thriller, romance, comedy) is provided; only format-level data (fiction series vs direct-to-OTT films vs non-fiction) is available.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E2]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E5]** Supply trends: Indian streaming originals in 2024, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2024.html)
- **[E6]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 233. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=233)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Answered**

Micro dramas are mobile-first, vertical, short-form, high-frequency individual viewing moments, distinct from long-form co-viewing on CTV. Their Indian audience reached 73.2 million as of July 2025 (projected to near 100 million shortly after), with 75% from AVOD, 55% from rural markets, 60-75% from Tier-II and III cities, over 70% male, 80% aged 18-34, and daily watch times of 40-90 minutes with completion rates exceeding 90%.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Micro dramas are a mobile-first, vertical, short-form, high-frequency content format optimised for individual consumption moments, contrasting with CTV's large-screen, long-form co-viewing. [E1] [E2]
- Micro dramas amassed 73.2 million viewers in India in less than a year of existence, as of July 2025, with projections to reach close to 100 million shortly thereafter. [E2]
- 75% of micro drama viewers come from AVOD segments and 55% are from rural markets. [E4] [E5]
- 60% to 75% of micro drama users originate from Tier-II and III cities, over 70% of the audience is male, and 80% are between 18 and 34 years of age. [E8]
- Daily watch times for micro-drama fans range between 40 minutes and 90 minutes, with completion rates exceeding 90%. [E8]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: Romance, family drama and comedy micro dramas set in small-town and rural India, released vertically on social feeds, could capture the AVOD-heavy, rural-skewing audience. [E3] [E4]
  - *How to test:* Pilot a 5-episode vertical micro drama series in Hindi and one regional language on Instagram Reels and YouTube Shorts; measure completion rate, shares, and comments over two weeks.
- Creative hypothesis: AI-assisted micro dramas in aspirational, fantasy or mythology genres could appeal to the 47% of viewers who find AI-generated micro drama content unique and creative, while keeping production costs low for Tier-II/III markets. [E3] [E8]
  - *How to test:* Produce two short micro dramas—one AI-assisted and one traditionally produced—in the same genre; compare audience retention, completion rate, and perceived uniqueness via a small viewer survey.
- Creative hypothesis: Cliffhanger-led micro drama episodes designed for solo, private viewing (90% watch alone) could drive binge behaviour and high completion among 18-34 male viewers in Tier-II and III cities. [E3] [E8]
  - *How to test:* Release a 10-episode micro drama series with end-of-episode cliffhangers on a short-video platform; track daily watch time and episode-to-episode completion over 30 days.

### Sources
- **[E1]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E3]** Micro Dramas: The India Story, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/micro-dramas-the-india-story.html)
- **[E4]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E5]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E8]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 52. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=52)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

Indian OTT viewers decide what to watch primarily through recommendations from friends, family, and influencers (39%), followed by promos/trailers (33%) and storyline (29%). Actor-driven selection ('hero worship') influences 18% of viewers, while director/production house loyalty accounts for 14%. OTT penetration in urban India stands at 64%, with NCCS A leading at 69%.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved, reflecting 'hero worship' from Indian cinema. [E2]
- OTT penetration in urban India is 64%, with NCCS A at 69% and NCCS BC at 58%. [E3]
- 39% of Indian OTT viewers base their content choices on recommendations from friends, family, and influencers. [E6]
- 33% of viewers select content based on promos such as video trailers and ads. [E6]
- 29% of viewers choose content based on storyline. [E6]
- 14% of viewers are influenced by director or production house reputation when selecting OTT content. [E6]

### Creative hypotheses (ideas to test, not facts)
- Creative hypothesis: A series featuring a familiar actor with a proven track record, promoted through micro-influencer reels and a strong trailer, could drive discovery among the 39% recommendation-driven and 18% actor-driven segments. [E2] [E6]
  - *How to test:* Run a small pilot with one micro-influencer in a Tier II city, release a 30-second trailer featuring a known actor, and track watch intent via a WhatsApp poll among 100 local viewers.
- Creative hypothesis: A 'from the makers of' campaign leveraging a trusted production house's brand could attract the 14% director/production-house-loyal segment and the 19% popularity-driven segment. [E2] [E6]
  - *How to test:* A/B test two social media ads—one highlighting the production house legacy, one highlighting the cast—on Instagram and measure click-through to a landing page.

### Gaps in the evidence
- The evidence does not cover rural India OTT decision-making factors, nor does it detail how decisions vary by age group or language preference.

### Sources
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E3]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 1. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=1)
- **[E6]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=False · retrieval_hit=False · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


### Gaps in the evidence
- No passage reports companionship (alone, family, friends, partner, etc.) for Hindi film theatre viewing.

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

Connected TV is shifting Indian families from individual mobile streaming to shared large-screen viewing, with co-viewing rising across metros and smaller towns, while linear TV loses audiences to CTV.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 66% of connected TV viewers watch streaming content with other family members. [E1]
- CTV penetration is not limited to metro cities; five of the bottom 10 states with the lowest GDP per capita are among the top 10 regions with the highest growth in CTV impressions. [E1]
- Connected TV sets neared 68 million, with 40 million connected weekly, up from 30 million in 2024. [E3]
- Growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink content and marketing strategies to make them more age and family-inclusive. [E6]
- One CTV impression reaches an average of 2.5 people, creating a household reach multiplier. [E8]
- More than half of NCCS A households are now CTV homes, and in these homes only 40% watch linear TV regularly. [E8]
- Daily CTV watch time is 2.9 hours on average. [E8]
- Mini Metros, Small Towns and Rural markets are going to drive the next phase of growth of CTV in India. [E8]

### Gaps in the evidence
- Specific genre preferences of co-viewing families; exact age breakdown of CTV co-viewers.

### Sources
- **[E1]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)
- **[E3]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 75. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=75)
- **[E6]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E8]** The Connected TV Era: India's New Prime Time, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-connected-tv-era-indias-new-prime-time.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=False · retrieval_hit=False · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


### Gaps in the evidence
- हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का प्रतिशत या हिस्सा।

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

Hindi filmon ke liye theatre jaane wale log kam ho rahe hain kyunki cinema ab mass nahi rahi, ticket aur F&B ke overpriced rates hain, aur audience ko lagta hai ki Hindi films ki stories South aur Hollywood films se kam original hain. Yeh sab OTT aur TV jaise alternatives ke saath milkar theatre-going habit ko break kar raha hai.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Hindi language cinema ka audience 2022 se 2023 mein 58% badhkar 92.2 Million (9.2 Crore) ho gaya, jo dikhata hai ki decline ke baad bhi Hindi theatre audience mein recovery ho rahi hai. [E2]
- Cinema-going habit elusive ho rahi hai; OTT aur linear TV jaise wide alternatives ke karan average Indian ke liye Hindi-speaking markets mein theatre jaane ka bahut kam incentive bachta hai, aur ek baad habit tootne par use wapas lana mushkil hai. [E3]
- Theatre-going ek social experience hai jahan audience friends/siblings, spouse/partner, entire family ya alone ja sakte hain; is social group ko samajhna marketing strategy ke liye important hai. [E4]
- India ka theatre-going universe sirf 11.1% population hai (157.4 Million ya 15.7 Crore), jo dikhata hai ki cinema mass entertainment nahi balki ek niche activity ban gayi hai. [E5]
- 70% Hindi theatre-going audience maante hain ki Hindi films South aur Hollywood films ke comparison mein originality mein lack karti hain; sirf 11% maante hain ki Hindi films South films se behtar hain, jabki 46% South films ko superior maante hain. [E6]
- Overpriced F&B movie theatres mein sabse bada barrier hai jo movie-going ki higher incidence ko rokti hai, yeh high ticket prices se bhi zyada important hai. [E7]
- Hindi box office ka 57% audience 30 saal se kam umar ka hai, aur first-day box office ka 70% isi age group se aata hai, jo 15-30 saal ko critical marketing segment banata hai. [E7]
- 40% audiences theatre mein film dekhne ke baad social media par film-related memes share karte hain, jo dikhata hai ki social media ab film viewing experience ka bada hissa hai. [E7]

### Gaps in the evidence
- Kya specific genres ya content types Hindi audience ko theatre wapas laa sakte hain, iska data nahi hai.
- Ticket price aur F&B price mein kya exact difference audience ko rok raha hai, iska breakdown nahi hai.

### Sources
- **[E2]** Sizing the cinema: India's theatre-going population in numbers, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/sizing-the-cinema-indias-theatre-going-population-in-numbers.html)
- **[E3]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E4]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)
- **[E5]** Sizing the cinema: India's theatre-going population in numbers, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/sizing-the-cinema-indias-theatre-going-population-in-numbers.html)
- **[E6]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)
- **[E7]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


### Gaps in the evidence
- The winner of the IPL cricket final in 2026 is not mentioned in any passage.

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion (US$32 billion) in 2025, growing 9% from INR2.55 trillion in 2024.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Advertising grew 13.5% to reach INR1.5 trillion, with digital media contributing 63% of total ad revenues. [E2]
- Live events grew 44% in 2025, driven by ticketed events, weddings, government events and religious gatherings including the Maha Kumbh Mela. [E2]
- Digital subscription revenues increased by 60%, reaching INR163 billion, with paid video subscriptions rising to 216 million. [E2]
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion (US$32 billion). [E6]
- Excluding online and video games, the sector grew 11.8% in 2025 to reach INR2.86 trillion (US$32.9 billion). [E6]
- Digital media was the largest segment in 2025 at INR1,110 billion, followed by television at INR617 billion. [E6]
- The M&E sector contributes around 0.8% of India's GDP and provides direct employment to around 2.75 million people. [E6]
- The sector is expected to grow 2.8% in 2026 and reach INR3.3 trillion (US$37.9 billion) by 2028. [E6]

### Sources
- **[E2]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 13. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=13)
- **[E6]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.4 · prompt answer-v3</sub>

---
