# Evaluation summary

```
{
 "questions": 15,
 "errors": 0,
 "status_ok": 13,
 "retrieval_hit": "11/14",
 "same_facts": 12,
 "average_fact_overlap": 0.89,
 "repeatable": 12,
 "same_wording": 3,
 "same_retrieval": 15,
 "degraded_runs": 15
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 56.8 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 62.0 |
| q03 | answered | True | False | False | 0.5 | False | True | 0 | 69.0 |
| q04 | answered | True | True | True | 1.0 | True | True | 0 | 75.7 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 63.2 |
| q06 | answered | True | True | True | 1.0 | True | True | 0 | 77.4 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 61.9 |
| q08 | answered | True | True | False | 0.33 | False | True | 0 | 123.6 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 133.0 |
| q10 | insufficient_evidence | False | False | True | 1.0 | True | True | 0 | 45.2 |
| q11 | answered | True | True | False | 0.5 | False | True | 0 | 66.3 |
| q12 | insufficient_evidence | False | False | True | 1.0 | True | True | 0 | 46.0 |
| q13 | answered | True | True | True | 1.0 | True | True | 0 | 86.5 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 106.3 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 55.5 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to TOBAR 2026, 57% of Hindi box office revenue comes from audiences below the age of 30.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a Hindi film targeting viewers under 30, since they account for 57% of box office revenue. [E1]
  - *How to test:* Run a small social-media ad campaign for a film concept aimed at under-30 viewers and measure engagement and ticket pre-sales.
- Focus first-day marketing on the 15-30 age group, as they drive 70% of first-day box office. [E1]
  - *How to test:* Launch a targeted Instagram and YouTube campaign for a new release and track first-day ticket sales by age group.

### Gaps in the evidence
- The snippet does not provide a breakdown of the under-30 audience by specific age brackets, gender, or region.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels—YouTube, Instagram, and online ticketing apps—with in-theatre advertising next; among ticketing apps, BookMyShow is recalled most, followed by District.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about two rival ticketing-app marketers—one from BookMyShow and one from District—competing for the attention of Hindi film audiences on YouTube and Instagram. [E1]
  - *How to test:* Post a 30-second teaser of the short film on YouTube and Instagram and measure which platform drives more ticketing-app searches or app-store visits using a tracked link.
- A web series set inside a multiplex where the plot is driven by in-theatre ads and social-media buzz that decide which Hindi films become hits. [E1]
  - *How to test:* Release the series trailer on YouTube and Instagram and compare comment volume and share rates against a trailer promoted only through in-theatre advertising.
- A rom-com in which the lead characters meet while arguing over which ticketing app—BookMyShow or District—has better film recommendations. [E1]
  - *How to test:* Run a poll on Instagram Stories asking followers to pick their preferred ticketing app and track responses to gauge audience recall and preference.

### Gaps in the evidence
- The snippets do not provide percentage breakdowns or recall rates for each marketing source.
- They do not cover non-digital discovery channels such as word of mouth, television, print, or radio.
- They do not indicate how discovery sources vary by age, gender, region, or urban/rural audience segments.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=False · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

People go to theatres less often because it is a costly and cumbersome activity that requires coordinating with social groups, finding showtimes, arranging transportation, and spending significant money compared to free or low-cost options like television or OTT.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E7]
- Theatre-going turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E7]

### Creative hypotheses (ideas to test, not facts)
- A story about a group of friends who struggle to plan a single theatre outing because of conflicting schedules, transport issues, and ticket costs, eventually choosing to watch at home instead. [E7]
  - *How to test:* Post a short poll on social media asking Hindi-film fans how often they skip theatre plans due to coordination or cost, and track responses for one week.
- A series comparing the effort and expense of a family theatre trip versus a free OTT movie night, highlighting the friction points at each step. [E7]
  - *How to test:* Create two short video reels showing both experiences and measure which one gets more shares and comments from viewers in Hindi-speaking regions.
- A content piece where a protagonist tries to turn cinema-going into a weekly habit but keeps facing barriers like showtime mismatches and high ticket prices. [E7]
  - *How to test:* Publish the story as a blog or social thread and ask readers to comment on which barrier stops them most, then tally the responses.

### Gaps in the evidence
- Whether ticket prices specifically deter Hindi-film audiences more than other costs
- Whether the lack of habit applies equally across all age groups and regions in India
- What specific improvements would make theatre-going feel less cumbersome for Hindi-film viewers

### Sources
- **[E7]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience grew from 601.2 million in 2025 to 664.9 million in 2026, an 11% increase, while CTV viewership surged by 60% to 206.9 million in the same period.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025. [E1]
- 45% of India’s estimated 2026 population is consuming online video content, up from 41% last year. [E1]
- The Connected TV (CTV) audience base has grown from 129.2 million in 2025 to 206.9 million in 2026, i.e., by 60% in a single year. [E1]
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E2]
- India's CTV (Connected TV) audience base is now at 206.9 million , which is a staggering 60% growth over the 2025 CTV audience base of 129.2 million. [E2]
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 601.2 million in 2025, i.e., a growth of 9.9% vis-a-vis 2024. [E3]
- 41% of India’s estimated 2025 population is consuming online video content, up from 38% last year. [E3]
- The Connected TV (CTV) audience base has grown from 69.7 million in 2024 to 129.2 million in 2025, i.e., by 85% in a single year. [E3]

### Creative hypotheses (ideas to test, not facts)
- A family drama about a household in a small town where the introduction of a smart TV changes how different generations bond over streaming content. [E1] [E2]
  - *How to test:* Post a short concept pitch and character sketches on a screenwriting forum to gauge audience interest and gather feedback.
- A romantic comedy set in a city where two strangers meet while competing for the same popular OTT series watch party. [E1] [E2]
  - *How to test:* Create a 30-second teaser trailer and share it on social media to measure engagement and comments.
- A thriller series exploring the dark side of digital addiction among young adults in India as online video consumption reaches nearly half the population. [E1] [E3]
  - *How to test:* Conduct informal interviews with college students about their streaming habits to inform character development.

### Gaps in the evidence
- The snippets do not provide OTT audience figures for years prior to 2024.
- The snippets do not specify the total population of India used to calculate the percentages.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E3]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both Ormax Cine Sense (2023) and TOBAR 2026 classify Hindi film-goers in India into five types based on movie-going behaviour and content taste.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven Hindi film featuring five protagonists, each representing one of the five movie-goer types identified by Ormax Cine Sense. [E1]
  - *How to test:* Draft character sketches for the five types and pitch them to a small focus group of Hindi cinema viewers to see if the archetypes feel distinct and relatable.
- Develop a marketing campaign for a new Hindi film that tailors its trailer and social-media messaging to each of the five audience segments from both reports. [E1] [E2]
  - *How to test:* Run two versions of a teaser—one broad and one segmented—on social media and compare engagement rates among self-identified Hindi film-goers.
- Create a web series episode that contrasts how the five Hindi movie-goer types from TOBAR 2026 choose which films to watch in theatres. [E2]
  - *How to test:* Produce a short pilot scene and run an informal survey with 20 regular Hindi theatregoers to check which type they identify with most.

### Gaps in the evidence
- The specific names and definitions of the five movie-goer types are not provided in the chosen snippets.
- Demographic or behavioural details distinguishing the five types are not included.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but their share fell to just 7% in 2025 as original Hindi films accounted for 93% of collections.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Notably, 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E2]
- Notably, 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025 [E3]

### Creative hypotheses (ideas to test, not facts)
- A drama about a Hindi film crew whose dubbed South Indian blockbuster props up their studio in 2024, then faces a crisis in 2025 when audiences suddenly demand original Hindi stories. [E2] [E3]
  - *How to test:* Post a one-line logline on a screenwriting forum and ask 10 writers whether the 31% to 7% shift makes the premise compelling.
- A comedy following a small-time dubbing artist who voices South Indian stars for Hindi releases in 2024 and must reinvent himself as original Hindi cinema dominates in 2025. [E2] [E3]
  - *How to test:* Run a poll with 15 Hindi-film fans asking if they would watch a film centered on a dubbing artist’s career decline.
- A thriller set in 2025 where a producer bets everything on an original Hindi film after the market’s reliance on dubbed South films collapses from 31% to 7%. [E2] [E3]
  - *How to test:* Share the concept with 5 indie producers and ask if they would consider developing it on a micro-budget.

### Gaps in the evidence
- The snippets do not provide the absolute rupee value of dubbed South Indian film collections in either year, only percentage shares.
- They do not explain why the dependence on dubbed South films dropped from 31% to 7%.

### Sources
- **[E2]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)
- **[E3]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding a 71% share of launches in 2025 and leading the portfolios of all major platforms.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E1]
- Fiction series dominate the portfolio of all major platforms in 2025. [E2]

### Creative hypotheses (ideas to test, not facts)
- A crime thriller series set in a small Indian town where a local secret unravels after a high-profile disappearance. [E1] [E2]
  - *How to test:* Post a one-minute teaser concept on social media and measure audience comments and shares.
- A family drama series exploring generational conflict within a joint family running a traditional business. [E1] [E2]
  - *How to test:* Run a short survey among target viewers asking which family-drama themes they would watch.
- A romance series following two strangers who meet during a cross-country train journey across India. [E1] [E2]
  - *How to test:* Publish a pilot script excerpt on a writing platform and track reader engagement.

### Gaps in the evidence
- The snippets do not provide data on non-fiction genres or specific sub-genres within fiction.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E2]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Micro Dramas are mobile-first, vertical short-form dramas designed for short, high-frequency individual viewing moments, and they reached 73.2 million viewers in India in less than a year.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E2]
- Micro Dramas are built for mobile-first, vertical viewing, and optimised for short, high-frequency, individual consumption moments. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a vertical micro drama series where each episode is under two minutes and ends on a cliffhanger to encourage repeat daily viewing. [E2]
  - *How to test:* Produce a pilot of five short vertical episodes and track completion and re-watch rates on a mobile video platform.
- Create a micro drama aimed at solo mobile viewers during commute or break times, using high-frequency short episodes. [E2]
  - *How to test:* Release episodes at fixed daily times and measure audience return rate over one week.
- Develop a micro drama series and promote it to reach a large Indian audience quickly, given the format's rapid viewer growth. [E2]
  - *How to test:* Launch the series on a short-video app and track viewer count over the first few months.

### Gaps in the evidence
- The snippets do not define the typical episode length or genre of Micro Dramas.
- The snippets do not provide demographic details of the 73.2 million viewers.

### Sources
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian viewers primarily decide what to watch on OTT platforms based on recommendations from friends, family, and influencers (39%), followed by promos and ads (33%), overall popularity (19%), and actors (18%).

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E2]
- The director and production house play a crucial role in shaping viewer expectations. [E2]
- Social media influencers transitioning into OTT content is rapidly gaining traction, capturing audience attention. [E2]
- 39% of viewers base their content choices on recommendations from friends, family, and influencers. [E6]
- Reviews from friends/family/influencers 39 [E6]
- Promo (Video trailers, Ads) 33 [E6]
- Overall popularity of the show 19 [E6]
- Number of episodes 18 [E6]

### Creative hypotheses (ideas to test, not facts)
- A drama series about a group of friends who rely on a shared influencer's recommendations to choose their weekend binge-watch, leading to unexpected real-life conflicts. [E2] [E6]
  - *How to test:* Post a short concept teaser on Instagram and track engagement and comments from users who follow entertainment influencers.
- A thriller where a production house's brand loyalty leads viewers to a show with a dark secret, exploring how 'from the makers of' marketing shapes expectations. [E2]
  - *How to test:* Run a small poll among cinema-goers asking if they choose content based on production house reputation.
- A comedy about a viewer who saves influencer reels to decide what to watch, only to find the suggestions lead them into chaotic situations. [E6]
  - *How to test:* Create a 30-second reel showing a character following influencer advice and measure shares and saves.

### Gaps in the evidence
- The snippets do not explain how viewers combine multiple factors when making a final decision.
- There is no data on differences in decision-making across age groups, regions, or gender.
- The snippets do not cover the role of subscription cost or platform availability in content selection.

### Sources
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E6]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=False · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Connected TV is shifting streaming from individual to collective family viewing, with 66% of CTV viewers watching with family members and one CTV impression reaching an average of 2.5 people.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Connected TV devices to watch streaming video increased from 32 million to 46 million during the last two years, and 66% of connected TV viewers watch streaming content with other family members. [E1]
- The pace at which Connected TV consumption can grow will determine how pay streaming can move towards collective consumption. [E6]
- Within the existing SVOD audience base, growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies to make them more age and family-inclusive. [E6]
- One CTV impression reaches an average of 2.5 people, creating a household reach multiplier. [E8]

### Creative hypotheses (ideas to test, not facts)
- A family drama series where each episode is designed for co-viewing across generations, featuring storylines that appeal to both parents and children. [E1] [E6]
  - *How to test:* Create a short pilot episode and run a small screening with 10 families, then survey whether parents and children both found it engaging.
- A marketing campaign for a streaming platform that positions CTV as the new family living room experience rather than a personal screen. [E1] [E8]
  - *How to test:* Run two small social media ad sets—one emphasizing solo viewing and one emphasizing family viewing—and compare click-through rates.
- A limited film series released specifically for CTV platforms that encourages families to watch together during weekend prime time. [E6] [E8]
  - *How to test:* Release a short film on a CTV app and track average household viewership per impression using basic analytics.

### Gaps in the evidence
- Specific genres or content types that families prefer on CTV
- Age breakdown of co-viewers
- How CTV co-viewing affects subscription pricing or payment behavior

### Sources
- **[E1]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)
- **[E6]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E8]** The Connected TV Era: India's New Prime Time, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-connected-tv-era-indias-new-prime-time.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=False · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences OTT aur TV ke zyada options ki wajah se theatre kam jaate hain, aur ek baar habit tootne par wapas aana mushkil hota hai. Unka yeh bhi maanna hai ki Hindi films South films ke muqable originality aur stories mein kam hain, aur theatre mein mehenga F&B bhi unke jaane mein bada rukaavat hai.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- OTT aur linear TV channels jaise bahut saare options available hone ki wajah se Hindi-speaking markets ke average Indian ke liye movie theatre jaane ka bahut kam incentive hai. [E3]
- Ek baar habit toot jaane ke baad use wapas laana mushkil hai. [E3]
- 70% Hindi theatre-going audience ka maanna hai ki Hindi films South aur Hollywood films ke muqable originality mein kam hain. [E6]
- Sirf 11% Hindi theatre-going audience ka maanna hai ki Hindi films South films se behtar hain, jabki 46% ne mehsoos kiya ki South films behtar hain, aur baaki ne dono ko equally good paya. [E6]
- South films ki behtar stories ki perception, South films ki preference ke liye sabse mazboot reason hai. [E6]
- Movie theatres mein overpriced F&B, movie-going ki higher incidence ko rokne wala sabse bada barrier hai, high ticket prices se bhi zyada. [E7]

### Creative hypotheses (ideas to test, not facts)
- Ek chhote sheher ki kahani jahan doston ka group sabse pehle theatre jaata tha, lekin OTT aur mehnge F&B ki wajah se unki habit chhoot gayi, aur phir unhein wapas theatre lane ki koshish. [E3] [E7]
  - *How to test:* Ek local community group ya college ke saath ek sasta screening event karein jisme F&B ke discounted rates hon, aur dekhein kitne log aate hain aur kya unki theatre jaane ki habit wapas aati hai.
- Ek film ya series jisme ek Hindi film director South films ki safalta ka adhyayan karta hai aur apni film mein originality laane ki koshish karta hai kyunki audience South ki stories ko zyada pasand karte hain. [E6]
  - *How to test:* Ek short film ya pilot script likhein jisme South-style storytelling ho, use YouTube par release karein, aur Hindi-speaking audience se feedback lein ki unhe yeh Hindi films se behtar lagta hai ya nahi.
- Ek comedy-drama jisme theatre ke bahar ek chhota F&B stall chalane wala logon ko saste snacks aur ghar ki bani cheezein bechta hai taaki unhe mehnge theatre F&B se bachaya ja sake aur unhe wapas theatre lane mein madad mile. [E7]
  - *How to test:* Ek multiplex ke bahar ek weekend ke liye saste snacks ka stall lagayein aur track karein ki kitne log theatre jaane se pehle yahan aate hain aur kya unki theatre visit ki frequency badhti hai.

### Gaps in the evidence
- Snippets mein yeh nahi bataya gaya ki ticket prices ke alawa aur kaunse factors theatre jaane ko rok rahe hain.
- Snippets mein yeh nahi hai ki OTT platforms par kaunsi specific Hindi content log zyada dekh rahe hain.
- Snippets mein yeh nahi bataya gaya ki audience kis tarah ki original stories chahte hain jo Hindi films mein nahi hain.

### Sources
- **[E3]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)
- **[E7]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% from the previous year.

> Note: meaning search skipped (BadRequestError: Error code: 400 | {"status":400,"title":"Bad Request","detail":"Function id 'df5396b2-ecdb-45f0-9a79-d1cc9a18d769': DEGRADED function cannot be invoked"}); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion [E6]

### Sources
- **[E6]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.2.0 · prompt answer-v4</sub>

---
