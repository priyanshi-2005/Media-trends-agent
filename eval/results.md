# Evaluation summary

```
{
 "questions": 15,
 "errors": 0,
 "status_ok": 13,
 "retrieval_hit": "11/14",
 "same_facts": 13,
 "average_fact_overlap": 0.96,
 "repeatable": 14,
 "same_wording": 3,
 "same_retrieval": 15,
 "degraded_runs": 15
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 59.0 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 69.1 |
| q03 | answered | True | False | True | 1.0 | True | True | 0 | 67.2 |
| q04 | answered | True | True | True | 1.0 | True | True | 0 | 74.8 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 61.8 |
| q06 | answered | True | True | True | 1.0 | True | True | 0 | 68.6 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 63.7 |
| q08 | answered | True | True | False | 0.67 | True | True | 0 | 64.2 |
| q09 | answered | True | True | False | 0.67 | False | True | 0 | 84.1 |
| q10 | insufficient_evidence | False | False | True | 1.0 | True | True | 0 | 52.0 |
| q11 | answered | True | True | True | 1.0 | True | True | 0 | 96.4 |
| q12 | insufficient_evidence | False | False | True | 1.0 | True | True | 0 | 45.4 |
| q13 | answered | True | True | True | 1.0 | True | True | 0 | 85.6 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 45.1 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 52.6 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to TOBAR 2026, 57% of Hindi box office revenue comes from audiences below the age of 30.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a coming-of-age Hindi film targeting viewers aged 15-30, since they drive the majority of box office revenue. [E1]
  - *How to test:* Release a short teaser on YouTube and Instagram and track engagement from viewers under 30.
- Plan a Hindi film's marketing campaign around digital platforms like YouTube, Instagram, and online ticketing apps to reach the under-30 audience. [E1]
  - *How to test:* Run a small-budget digital ad campaign on YouTube and Instagram and measure ticket pre-sales from the under-30 demographic.
- Create a story centered on a film's opening day experience, as 70% of first-day box office comes from audiences aged 15-30. [E1]
  - *How to test:* Survey a small group of college students about what motivates them to watch a film on its first day.

### Gaps in the evidence
- The snippet does not provide a breakdown of the under-30 audience by specific age brackets (e.g., 15-20 vs 21-30).
- The snippet does not compare the under-30 share across different years between 2022 and 2026.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram and online ticketing apps as the top three sources, followed by in-theatre advertising.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about a young couple who decide which Hindi movie to watch based on YouTube trailers, Instagram reels and BookMyShow ratings, ending with them seeing an in-theatre ad for their next film. [E1]
  - *How to test:* Post a 60-second version on Instagram and YouTube, then track views, shares and comments for one week.
- A web series episode set inside a multiplex lobby where characters debate film choices using online ticketing app reviews while in-theatre ads play on screens around them. [E1]
  - *How to test:* Release the episode on a free streaming platform and measure completion rate and audience poll responses about discovery sources.
- A social-first marketing campaign for a new Hindi film that releases teaser clips on YouTube and Instagram first, then runs in-theatre ads only in cities where digital engagement is highest. [E1]
  - *How to test:* Run the campaign for one film and compare ticket sales in test cities versus control cities with traditional marketing only.

### Gaps in the evidence
- The snippets do not provide percentage breakdowns or recall rates for each marketing source.
- They do not compare digital sources against non-digital sources such as television, print, radio or word of mouth.
- They do not show how discovery sources vary by age group, gender, city tier or language region.
- They do not identify which single source matters most among the top three.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Theatre-going is hindered by the effort of coordinating groups, arranging transport, and high costs, especially when free or low-cost options like television and OTT are available.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E7]
- It turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E7]

### Creative hypotheses (ideas to test, not facts)
- A story about a group of friends who struggle to align their schedules and budgets to watch a Hindi film together, eventually choosing a free OTT alternative. [E7]
  - *How to test:* Post a short poll on social media asking Hindi film fans if coordinating with friends and cost are the main reasons they skip theatres.
- A series comparing the step-by-step effort of planning a theatre visit versus the simplicity of streaming at home, highlighting the friction points. [E7]
  - *How to test:* Create a short video showing both processes and measure viewer comments identifying which steps feel most burdensome.

### Gaps in the evidence
- The specific cost difference between theatre tickets and OTT subscriptions.
- Whether these barriers apply equally across different age groups or regions in India.

### Sources
- **[E7]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience grew by 11% from 601.2 million in 2025 to 664.9 million in 2026.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025. [E1]
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E2]

### Creative hypotheses (ideas to test, not facts)
- A family drama about three generations in a small town discovering online video streaming together, showing how the 11% growth in OTT audiences changes their daily routines and relationships. [E1] [E2]
  - *How to test:* Post a 60-second teaser of the family drama on a short-video platform and measure completion rate and shares from Tier 2 and Tier 3 cities over one week.
- A thriller series about a small-town content creator whose video goes viral overnight, exploring the impact of the growing 664.9 million-strong OTT universe on fame and privacy. [E1]
  - *How to test:* Create a mock social-media profile for the protagonist and post one 'viral' video to see how quickly it gains views and comments from outside the creator's home city.
- A romantic comedy set in one of the 44 Indian cities with an OTT audience of one million or more, where two strangers connect through their shared binge-watching habits. [E2]
  - *How to test:* Run a poll on Instagram asking users in those 44 cities if they would watch a show about people meeting through OTT platforms, targeting at least 500 responses.

### Gaps in the evidence
- The snippets do not provide OTT audience figures for years before 2025, so the full growth trend from 2022 to 2026 cannot be shown.
- The snippets do not break down the audience by age, gender, region, or device type beyond the overall universe size.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the Ormax Cine Sense 2023 report and the TOBAR 2026 report identify five types of Hindi movie-goers in India based on movie-going behaviour and content taste.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India, which have been defined in this article. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India, which have been defined in this article. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven Hindi film featuring five protagonists, each representing one of the five movie-goer types identified by Ormax Cine Sense 2023. [E1]
  - *How to test:* Draft character sketches for the five types and pitch them to a small focus group of Hindi film viewers to see if the archetypes feel distinct and relatable.
- Create a Hindi short film contrasting the five movie-goer types from the 2023 Ormax report with the five types from the 2026 TOBAR report to show how audience behaviour has shifted. [E1] [E2]
  - *How to test:* Write a two-page treatment comparing the two segmentations and share it with a few local filmmakers or film students for feedback on narrative potential.
- Develop a Hindi web series where each episode follows one of the five TOBAR 2026 theatregoer segments as they decide whether to watch a new film in theatres or on OTT. [E2]
  - *How to test:* Create a short pilot scene for one segment and test audience reaction through an informal social media poll among Hindi cinema fans.

### Gaps in the evidence
- The specific names and definitions of the five movie-goer types in both reports.
- The demographic or behavioural characteristics that distinguish each type.
- Any data on how the five types changed between 2023 and 2026.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but their share fell to just 7% in 2025 as original Hindi films accounted for 93% of collections.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Notably, 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E3]
- Notably, 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025 [E4]

### Creative hypotheses (ideas to test, not facts)
- A drama about a Hindi film crew whose dubbed South Indian blockbuster props up their studio in 2024, then faces a crisis in 2025 when audiences suddenly demand original Hindi stories. [E3] [E4]
  - *How to test:* Post a one-line logline on a screenwriting forum and ask 10 writers if they would read the first 10 pages.
- A comedy about a small-time dubbing artist who becomes famous voicing South Indian hits in Hindi in 2024, then struggles to find work in 2025 as the market shifts to original Hindi films. [E3] [E4]
  - *How to test:* Run a poll on Instagram Stories with 50 followers asking which premise sounds more watchable.
- A documentary-style series following two Hindi cinema exhibitors—one who relied on dubbed South films in 2024 and one who bet on original Hindi films in 2025—comparing their fortunes. [E3] [E4]
  - *How to test:* Interview two local single-screen owners and record their responses on a phone to gauge emotional interest.

### Gaps in the evidence
- The exact rupee value of dubbed South Indian film contributions in 2024 and 2025.
- Whether the drop in dubbed South film share was driven by fewer releases, lower per-film collections, or both.
- Genre-wise or language-wise breakdown of the dubbed South Indian films that contributed to Hindi box office.

### Sources
- **[E3]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)
- **[E4]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding a 71% share in 2025 and about 70% since 2022 across all major platforms.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E1]
- Fiction series dominate the portfolio of all major platforms in 2025. [E2]
- However, since 2022, fiction series continue to be the dominant format, with about 70% share of OTT originals [E5]

### Creative hypotheses (ideas to test, not facts)
- A crime thriller series set in a small Indian town where a local secret unravels after a high-profile disappearance. [E1] [E2]
  - *How to test:* Post a one-line logline and character sketches on a writers' forum or social media and track engagement such as likes, comments, and shares.
- A family drama series exploring generational conflict within a joint family running a traditional business. [E5]
  - *How to test:* Create a short teaser trailer or mood board and run a small poll among target viewers to gauge interest.

### Gaps in the evidence
- The snippets do not identify specific genres such as thriller, romance, or comedy within fiction series.
- They do not provide genre-wise breakdowns or audience preferences for particular fiction sub-genres.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E2]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E5]** Supply trends: Indian streaming originals in 2024, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2024.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=True · withheld=0

**Status: Answered**

Micro Dramas are mobile-first, short-form, high-frequency viewing content, and they have reached 73.2 million viewers in India in less than a year.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- CTV and Micro Dramas are highly contrasting use cases: large-screen, long-form co-viewing vs. mobile-first, short-form, high-frequency viewing. [E1]
- In parallel, a new content format, Micro Dramas, has rapidly established a meaningful footprint, amassing 73.2 million viewers in less than a year of existence in the Indian market. [E2]

### Creative hypotheses (ideas to test, not facts)
- A mobile-first series of short, high-frequency drama episodes targeting small-town and rural Indian viewers. [E1] [E2]
  - *How to test:* Release a pilot of five short vertical drama episodes on a free mobile video platform and track viewer count and repeat views over one month.
- A short-form drama series designed for individual mobile consumption moments rather than family co-viewing on large screens. [E1]
  - *How to test:* Compare completion rates of vertical short episodes versus horizontal long episodes among mobile-only users in a small test group.

### Gaps in the evidence
- The report does not define the typical length or episode structure of Micro Dramas.
- It does not provide demographic details such as age or gender of the 73.2 million viewers.
- It does not state which platforms host Micro Dramas or how they are monetized.

### Sources
- **[E1]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Indian OTT viewers decide what to watch primarily through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while 18% choose based on actors and 14% on director or production house.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E2]
- A viewer always prefers to watch a series with familiar actors who have delivered good shows in the past. [E2]
- A 48-year-old male from Bareily says past performance gives him confidence to watch new shows. [E2]
- The director and production house play a crucial role in shaping viewer expectations beyond the cast. [E2]
- Promotional campaigns frequently emphasize phrases like "From the makers of XXX," capitalizing on brand recognition and reputation of established studios. [E2]
- Viewers often develop loyalty towards certain production houses, trusting their ability to consistently deliver high-quality content. [E2]
- Reviews from friends/family/influencers 39, Promo (Video trailers, Ads) 33, Storyline 29, Overall popularity of the show 19, Actors 18, Number of episodes 18, Country of origin 17, Genre (Action/Thriller/Family/Historical, etc.) 17, Content advisory for Adults only / wider age group 15, Personalized recommendations from OTT platform 15, Continuation with previous season 15, Director / Production house 14, IMDB ratings 12, Show location Setting 12, Any other 2. [E6]
- 39% of viewers base their content choices on recommendations from friends, family, and influencers. [E6]

### Creative hypotheses (ideas to test, not facts)
- A thriller series built around a popular actor's past hit roles, using familiar faces to draw in viewers who trust their previous work. [E2]
  - *How to test:* Create two short trailer concepts—one featuring a known actor and one with unknown actors—and ask a small group which they would click on.
- A limited series marketed as "From the makers of [hit show]," testing whether production-house branding alone drives viewership. [E2]
  - *How to test:* Post two identical show descriptions on a community forum, one with a famous production house name and one without, and compare sign-up intent.
- A family drama series where each episode is recommended by a different family member, showing how word-of-mouth shapes viewing choices. [E6]
  - *How to test:* Run a small social media poll asking viewers whether they would watch a show because a friend or family member recommended it, and track responses.

### Gaps in the evidence
- The snippets do not cover how viewers decide across different age groups, regions, or device types.
- They do not explain the decision-making process for first-time OTT users versus regular subscribers.
- They do not address the role of subscription cost, free trials, or platform exclusivity in viewing decisions.

### Sources
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E6]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=False · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Connected TV is shifting Indian families from isolated streaming to shared viewing, with two-thirds of CTV users watching with family and each impression reaching an average of 2.5 people, pushing platforms to create more age- and family-inclusive content.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E2]
- Within the existing SVOD audience base, the growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies, to make them more age and family-inclusive. [E6]
- One CTV impression reaches an average of 2.5 people, creating a household reach multiplier. [E7]

### Creative hypotheses (ideas to test, not facts)
- A multi-generational family drama series designed for CTV co-viewing, featuring storylines that appeal to grandparents, parents, and children simultaneously. [E2] [E6]
  - *How to test:* Release a pilot episode on a CTV app and track completion rates and repeat viewing among households with multiple age groups.
- A family movie night programming block on a streaming platform, curating films that suit mixed-age audiences and promoting them as shared living-room experiences. [E2] [E7]
  - *How to test:* Run a two-week curated block and measure average viewers per household using CTV ad or login data.
- An interactive family quiz show for CTV where multiple people in one household can play together using their phones as controllers. [E6] [E7]
  - *How to test:* Produce one episode and test it with 50 CTV households, recording how many people participate per screen.

### Gaps in the evidence
- The snippets do not specify which genres or content formats families prefer on CTV.
- They do not provide data on how co-viewing affects subscription churn or pricing willingness.
- They do not cover regional-language family viewing patterns or differences across age groups in detail.

### Sources
- **[E2]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)
- **[E6]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E7]** The Connected TV Era: India's New Prime Time, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-connected-tv-era-indias-new-prime-time.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=False · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences OTT aur TV ke badalte options ke karan theatre jaane ki habit kho chuke hain, aur unka maanna hai ki Hindi films South cinema ki tulna mein originality aur story mein kam hain; iske saath theatre mein mehenga F&B bhi unke jaane mein bada badha hai.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- OTT aur linear TV channels jaise wide range of alternatives ke karan, Hindi-speaking markets ke average Indian ke liye movie theatre jaane ka bahut kam incentive milta hai. [E2]
- Ek baar habit toot jaane ke baad, use dobara wapas lana mushkil hai. [E2]
- 70% Hindi theatre-going audience ka maanna hai ki Hindi films South aur Hollywood films ki tulna mein originality mein kam hain. [E5]
- Sirf 11% Hindi theatre-going audience ka maanna hai ki Hindi films South films se behtar hain, jabki 46% ne mehsoos kiya ki South films behtar hain, aur baaki ne dono ko equally good paya. [E5]
- South films ki behtar stories ki perception, South films ki preference ke liye sabse mazboot reason hai. [E5]
- Movie theatres mein overpriced F&B, movie-going ki higher incidence ko rokne wala sabse bada barrier hai, high ticket prices se bhi zyada. [E7]

### Creative hypotheses (ideas to test, not facts)
- Ek chhote sheher ki kahani jahan ek parivaar OTT par film dekhne ki aadat mein itna dhal chuka hai ki theatre jaana unke liye ab ek purani yaad ban chuki hai, aur unki wapsi ek special community screening se shuru hoti hai. [E2]
  - *How to test:* Ek local community hall mein ek Hindi film ki free screening karein aur dekhein ki kitne log aate hain aur kya woh dobara ticket kharidne ko taiyaar hain.
- Ek Hindi film ki script jisme South cinema ki tarah mazboot aur original story ho, aur uski marketing mein yehi baat highlight ki jaye ki yeh Bollywood ki nayi soch hai. [E5]
  - *How to test:* Script ka ek short teaser YouTube par release karein aur comments mein audience se poochein ki kya unhe yeh story South films se behtar lagti hai.
- Ek theatre chain ka campaign jisme F&B ki keematon mein badi kami ki jaye aur ticket ke saath sasta combo offer diya jaye taaki zyada log theatre aayein. [E7]
  - *How to test:* Ek single screen theatre mein ek mahine ke liye discounted F&B combo launch karein aur footfall mein aane wale badlav ko note karein.

### Gaps in the evidence
- Snippets mein yeh nahi bataya gaya ki ticket ki keemat, film ki release ki frequency, ya sheher-graamin antar ka kya prabhav hai.
- Yeh nahi pata chalta ki audience kis genre ki Hindi films ko pasand karte hain ya unki umra kya hai.

### Sources
- **[E2]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E5]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)
- **[E7]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.


<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% from the previous year.

> Note: meaning search skipped (the report library was built without it); reranking skipped (ReadTimeout: HTTPSConnectionPool(host='ai.api.nvidia.com', port=443): Read timed out. (read timeout=20)). This answer may differ from a normal run and was not saved.

### What the reports say
- Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion [E7]

### Gaps in the evidence
- The snippets do not provide a breakdown of the INR2.78 trillion total by segment for 2025.

### Sources
- **[E7]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@d480752d29b9 · workflow 0.2.1 · prompt answer-v4</sub>

---
