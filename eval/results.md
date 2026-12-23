# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "15/15",
 "same_facts": 13,
 "average_fact_overlap": 0.94,
 "repeatable": 13,
 "same_wording": 1,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 20.7 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 21.7 |
| q03 | answered | True | True | True | 1.0 | True | True | 0 | 28.3 |
| q04 | answered | True | True | False | 0.71 | False | True | 0 | 46.5 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 22.3 |
| q06 | answered | True | True | False | 0.33 | False | True | 0 | 22.7 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 17.8 |
| q08 | answered | True | True | True | 1.0 | True | True | 0 | 24.6 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 32.1 |
| q10 | partial | True | True | False | 1.0 | False | True | 0 | 26.0 |
| q11 | answered | True | True | True | 1.0 | True | True | 0 | 25.1 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 22.4 |
| q13 | answered | True | True | True | 1.0 | True | True | 0 | 44.2 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 7.9 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 29.4 |
| q16 | answered | True | True | True | 1.0 | True | True | 0 | 36.3 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi film story centered on college friends whose shared love of cinema drives opening-weekend ticket sales. [E1]
  - *How to test:* Post a short logline on a film-writers forum and ask 20 readers whether they would watch it in theatres on day one.
- Create a social-media-first marketing campaign using memes and short videos to target viewers aged 15-30 for a Hindi film release. [E1]
  - *How to test:* Run a small Instagram ad for a mock film poster and measure clicks from users under 30.

### Gaps in the evidence
- The snippets do not provide the share of Hindi box office from audiences under 30 broken down by year, region, genre, or language.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram, and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a short film or series trailer campaign that releases first on YouTube and Instagram, then runs in-theatre ads to capture audiences across the top discovery sources. [E1]
  - *How to test:* Run identical teaser clips on YouTube and Instagram for one week, track views and comments, then compare recall with a small survey of theatre-goers after in-theatre ads play.
- Partner with BookMyShow for prominent app placement and push notifications when promoting a new Hindi film, given its highest recall among ticketing apps. [E1]
  - *How to test:* Offer a limited-time discount code exclusively through BookMyShow and measure redemption rates against other ticketing apps.
- Design a social-first marketing strategy that encourages audiences to share film-related memes after watching, leveraging digital discovery habits. [E1]
  - *How to test:* Release meme templates alongside a film's digital trailer and track user-generated shares on Instagram and YouTube over two weeks.

### Gaps in the evidence
- The snippets do not provide the percentage of audiences who use each marketing source.
- The snippets do not compare the relative influence or conversion impact of each source.
- The snippets do not cover non-digital or offline discovery channels beyond in-theatre advertising.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Going to theatres is seen as costly and cumbersome because it requires coordinating with social groups, arranging transport, and paying high prices, with overpriced food and beverages being the biggest barrier to more frequent movie-going.

### What the reports say
- Watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E2]
- Theatre-going turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E2]
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E5]

### Creative hypotheses (ideas to test, not facts)
- A comedy about a group of friends who spend more time arguing over showtimes, transport, and expensive snacks than actually watching the film. [E2] [E5]
  - *How to test:* Post a short scene or premise on social media and track comments and shares from Hindi-speaking audiences to see if the friction points resonate.
- A drama about a family that skips the theatre because of high ticket and F&B costs and instead recreates the cinema experience at home. [E2] [E5]
  - *How to test:* Run a small poll among local college students asking whether F&B prices stop them from visiting theatres more often.
- A thriller set inside a multiplex where the high cost of food and the effort of coordinating a group create tension before the movie even starts. [E2] [E5]
  - *How to test:* Share a one-line logline with a few writer groups and ask if they would watch a film built around theatre-going barriers.

### Gaps in the evidence
- The snippets do not cover barriers for solo viewers, language or dubbing issues, film quality, theatre availability, or piracy.

### Sources
- **[E2]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E5]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

India's OTT audience grew from 423.8 million in 2022 to 664.9 million in 2026, with annual growth rates including 20% from 2021 to 2022, 13.5% from 2022 to 2023, 13.8% from 2023 to 2024, 9.9% from 2024 to 2025, and 11% from 2025 to 2026.

### What the reports say
- India's OTT universe grew by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E1]
- As per the report, India's OTT audience universe, defined as those who have watched a digital video at least once in the last one month, is now at 423.8 Million (or 42.38 Crore) people. [E2]
- The growth from 2021 to 2022 stands a healthy 20%, with 70.6 Million new audiences entering the universe. [E2]
- As per the report, India's OTT audience universe, defined as those who have watched digital videos at least once in the last one month, is now at 547.3 Million (or 54.73 Crore) people. [E4]
- The growth from 2023 to 2024 stands at 13.8%, which is comparable to the growth from 2022 to 2023 (13.5%). [E4]
- The latest edition of The Ormax OTT Audience Report sizes India’s digital video universe at 601.2 million users. [E5]
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 601.2 million in 2025, i.e., a growth of 9.9% vis-a-vis 2024 [E5]

### Creative hypotheses (ideas to test, not facts)
- A rural family in a small town discovers free streaming on a shared smartphone, showing how AVOD drives OTT growth beyond metros. [E2] [E4]
  - *How to test:* Post a 60-second concept video on regional social media and measure comments and shares from Tier-2 and Tier-3 towns over one week.
- A drama following new users entering the digital video universe, reflecting the 70.6 million new audiences added between 2021 and 2022. [E2]
  - *How to test:* Interview 10 first-time OTT users in a local community and note what motivated them to start watching online videos.
- A comedy about a household upgrading from a phone to a Connected TV, capturing the jump from 69.7 million to 129.2 million CTV users in a single year. [E5]
  - *How to test:* Run a poll among 50 viewers asking if they would watch a series centered on a family's first smart TV purchase.

### Gaps in the evidence
- The snippets do not provide the 2021 audience base figure, so the total growth from 2021 to 2026 cannot be calculated from the chosen evidence alone.
- The snippets do not break down audience size by language, gender, age, or specific platforms.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)
- **[E4]** A rise in AVOD audience fuels India's OTT growth, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/a-rise-in-avod-audience-fuels-indias-ott-growth.html)
- **[E5]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the Hindi edition of Ormax Cine Sense and TOBAR 2026 identify five types of Hindi movie-goers in India.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven story featuring five distinct Hindi film-goers whose contrasting movie-going behaviours and content tastes bring them together at a single theatre. [E1] [E2]
  - *How to test:* Draft a one-page synopsis introducing the five audience types and share it with a small group of Hindi film fans to see if the characters feel recognisable and distinct.
- Create a web series where each episode follows one type of Hindi movie-goer through their weekly cinema choices, barriers, and motivations. [E1] [E2]
  - *How to test:* Produce a short pilot episode focused on one segment and measure audience reactions and completion rates among a targeted social-media community.
- Develop a marketing campaign for a new Hindi film that tailors promotional touchpoints to each of the five audience segments identified in the reports. [E1] [E2]
  - *How to test:* Run two small social-media ad sets—one generic and one segmented by audience type—and compare click-through and engagement rates.

### Gaps in the evidence
- The specific names, definitions, behaviours, and content tastes of the five types of Hindi movie-goers are not provided in the chosen snippets.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but only 7% in 2025.

### What the reports say
- Dependence on dubbed South films dropped from 31% in 2024 to just 7% in 2025. [E2]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E6]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker who built a career remaking South Indian hits must pivot to original stories after dubbed films lose their Hindi-box-office dominance. [E2] [E6]
  - *How to test:* Post a one-line logline on social media and track comments, shares, and poll votes from Hindi-film fans over one week.
- A small-town cinema owner who relied on dubbed South blockbusters faces ruin when audiences switch to original Hindi films. [E2] [E6]
  - *How to test:* Interview five single-screen theatre owners in one town about their 2024 versus 2025 footfall and record their responses.
- A dubbing artist who voiced South Indian stars for Hindi releases struggles to stay relevant as demand for dubbed content collapses. [E2] [E6]
  - *How to test:* Create a short video of the artist’s dilemma and measure views and engagement on a short-video platform.

### Gaps in the evidence
- The snippets do not provide absolute rupee amounts for dubbed South film contributions in either year.

### Sources
- **[E2]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E6]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding a 71% share of those launched in 2025.

### What the reports say
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E1]

### Creative hypotheses (ideas to test, not facts)
- Develop a fiction series that explores the emotional fallout of a major corporate merger, mirroring the Disney+ Hotstar and JioCinema consolidation. [E1]
  - *How to test:* Post a one-page series pitch on a writers' forum and track the number of comments and expressions of interest over one week.
- Create a limited fiction series set in a small town where a popular streaming platform is banned, examining how residents adapt to losing local content. [E1]
  - *How to test:* Run a short poll among 20 friends asking if they would watch a series about platform bans and record the yes/no responses.

### Gaps in the evidence
- The snippets do not identify which specific fiction genres (e.g., thriller, romance, drama) are most popular within the 71% share.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical-format series of 60 to 100 episodes, each running 30 to 120 seconds, and they reach an audience of 73.2 million in India.

### What the reports say
- Micro Dramas have an audience size of 73.2 million. [E1]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E8]

### Creative hypotheses (ideas to test, not facts)
- Write a 70-episode micro drama in a regional Indian language, with each episode under two minutes, targeting small-town and rural mobile viewers. [E1] [E8]
  - *How to test:* Release the first 10 episodes on a short-video app and track downloads, completion rates, and audience location for two weeks.
- Create a vertical-format romance micro drama series with 60 to 100 short episodes and pitch it to bootstrapped micro-episodic platforms. [E8]
  - *How to test:* Produce a pilot of three episodes and measure viewer retention and shares on Instagram Reels and YouTube Shorts.

### Gaps in the evidence
- The snippets do not define the term 'micro dramas' beyond describing their format and audience size.
- The snippets do not provide audience demographics beyond the overlap with CTV viewers.

### Sources
- **[E1]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E8]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers decide what to watch mainly through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while 18% choose based on actors.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E1]
- 39% of viewers base content selection on reviews from friends/family/influencers, 33% on promos, 29% on storyline, 19% on overall popularity, 18% on actors, 18% on number of episodes, 17% on country of origin, 17% on genre, and 15% on content advisory. [E2]
- 15% of viewers base content selection on personalized recommendations from OTT platforms, 15% on continuation with previous season, 14% on director/production house, 12% on IMDB ratings, 12% on show location setting, and 2% on any other factor. [E2]

### Creative hypotheses (ideas to test, not facts)
- A thriller series where a struggling actor leverages 'hero worship' to get viewers to choose his new OTT show, while rival creators compete with trailers and popularity metrics. [E1] [E2]
  - *How to test:* Run a poll with 15 social media followers asking if they would start watching a show primarily because of a favorite actor, and compare responses to the 18% figure.
- A family drama about a group of relatives who gather every weekend to pick a show using their friends' and influencers' recommendations, only to argue over which trailer convinced them most. [E2]
  - *How to test:* Post a short scene concept on a writers' forum and ask 10 Indian viewers whether the recommendation-driven conflict feels relatable to their own household viewing habits.
- A rom-com about two strangers who keep choosing the same OTT series because of personalized platform recommendations and end up meeting at a watch party. [E2]
  - *How to test:* Create a one-minute video pitch and share it with 10 potential viewers to see if the premise of platform-driven matchmaking sparks interest.

### Gaps in the evidence
- The snippets do not explain how viewers combine multiple factors when making a single viewing decision.
- The snippets do not cover regional language preferences or differences across age groups, income levels, or urban versus rural viewers.
- The snippets do not describe the actual discovery process, such as which apps or social platforms viewers browse before choosing content.

### Sources
- **[E1]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Partly answered**

The report treats theatre-going as a social experience and collected accompaniment data for 24 post-pandemic Hindi films, asking viewers whether they went with friends/siblings, spouse/partner, entire family, or alone.

### What the reports say
- Theatre-going offers the audience entertainment that is deeply rooted in the idea of social experience. [E8]
- Different social groups exist for audiences to partake in theatre-going with, and understanding the nature of social group for a particular film will help in developing a sharper marketing strategy for it. [E8]
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers, post release, where they were asked to pick one out of the following four options based on whom they went to the theatre to watch the film with. [E8]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, and Alone. [E8]

### Creative hypotheses (ideas to test, not facts)
- Write a family drama set in a single-screen theatre where three generations argue over which Hindi film to watch together, then show how their shared viewing changes their relationships. [E8]
  - *How to test:* Post a short scene on a writers' forum and ask readers whether the family dynamic feels authentic to their own theatre outings.
- Develop a rom-com about a couple who only watch Hindi films in theatres on anniversaries, using spouse/partner accompaniment as the central ritual. [E8]
  - *How to test:* Run an Instagram poll asking followers who they usually watch Hindi films with in theatres and compare responses to the four options.
- Create a coming-of-age story about college friends who bunk class to watch a Hindi film in theatres, centering the friends/siblings accompaniment group. [E8]
  - *How to test:* Interview five college students about their last theatre visit and note who they went with.

### Gaps in the evidence
- The snippets do not state which accompaniment option people usually choose or the percentage of viewers for each group.
- The snippets do not break down accompaniment by age, gender, region, or film genre.

### Sources
- **[E8]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Connected TVs are shifting Indian streaming from solo to collective viewing, with two-thirds of CTV viewers watching with family, pushing SVOD platforms to make content and marketing more age- and family-inclusive.

### What the reports say
- For audiences who use Connected TVs, the solo versus collective division is 34-66. [E2]
- Within the existing SVOD audience base, growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies to make them more age and family-inclusive. [E4]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E5]

### Creative hypotheses (ideas to test, not facts)
- A family drama series designed for Connected TV co-viewing, with storylines that appeal to multiple generations and natural pause points for discussion. [E2] [E4] [E5]
  - *How to test:* Release a pilot episode on a CTV app and track completion rates, co-viewing duration, and family-member surveys compared to a solo-viewing benchmark.
- An interactive anthology where each episode can be watched alone or together, with optional family discussion prompts after key scenes. [E2] [E5]
  - *How to test:* Prototype two versions of one episode (solo and co-viewing) and test recall and satisfaction with small family groups in urban India.
- A multi-generational comedy film marketed explicitly as a 'family TV night' experience, with age-inclusive casting and themes. [E4] [E5]
  - *How to test:* Run a small digital ad campaign targeting urban Indian households and measure click-through and intent-to-watch among parents versus teens.

### Gaps in the evidence
- The snippets do not specify which genres or formats perform best on Connected TV.
- They do not provide data on rural CTV co-viewing or how children specifically influence family viewing choices.
- They do not address pricing, subscription willingness, or technical barriers for families adopting Connected TVs.

### Sources
- **[E2]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E4]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E5]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E3]

### Creative hypotheses (ideas to test, not facts)
- 30 वर्ष से कम उम्र के दर्शकों के लिए एक हिंदी फिल्म बनाएं और उनकी पसंद के विषयों पर ध्यान दें। [E3]
  - *How to test:* 30 वर्ष से कम उम्र के 50 दर्शकों के एक छोटे समूह को फिल्म का ट्रेलर दिखाएं और उनकी रुचि का सर्वेक्षण करें।
- पहले दिन के बॉक्स ऑफिस को बढ़ाने के लिए 15-30 वर्ष के दर्शकों को लक्षित करके मार्केटिंग अभियान चलाएं। [E3]
  - *How to test:* 15-30 वर्ष के दर्शकों के लिए एक सोशल मीडिया विज्ञापन चलाएं और पहले दिन की टिकट बुकिंग की तुलना पिछली फिल्मों से करें।

### Gaps in the evidence
- हिंदी बॉक्स ऑफिस में 30 वर्ष से कम उम्र के दर्शकों का हिस्सा वर्षवार कैसे बदलता है, इसका विवरण नहीं दिया गया है।

### Sources
- **[E3]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Log theatre kam jaate hain kyunki unki sabse badi chinta content ki quality hai, theatre ek mehenga luxury option hai jiske liye ek family of four ko OTT apps ke annual subscription se zyada kharch karne padte hain, aur 70% audience maante hain ki Hindi films mein South aur Hollywood ke muqable originality ki kami hai.

### What the reports say
- 75% Cinemagoers indicated that the key 55% concern about going to cinema is quality of content. [E2]
- Cinemagoers indicate the key concern about going to cinema is quality of content. [E3]
- Outdoor entertainment, by its very nature, is a luxury item in the budget planning of most Indian families. [E5]
- A single trip to a theatre for a family of four can cost them most than annual subscription of three OTT apps. [E5]
- When asked about whether they felt that Hindi films lacked originality in comparison with South and Hollywood, 70% audience agreed with this statement. [E6]

### Creative hypotheses (ideas to test, not facts)
- Ek chhote sheher ki family ki kahani jo theatre jaane ke liye paise bachati hai lekin film dekhne ke baad mehsoos karti hai ki content unke paise ke layak nahi tha. [E2] [E5]
  - *How to test:* Ek local community group mein 10-15 logon ka chhota survey karein ki woh theatre jane ke kharch aur content ki quality ke baare mein kya sochte hain.
- Ek multiplex owner ki kahani jo dikhata hai ki log OTT par intezar karna pasand karte hain kyunki streaming release jaldi aate hain, jisse theatre ki footfall gir rahi hai. [E2] [E5]
  - *How to test:* Local cinema ke ticket sales data ka OTT subscription trends se comparison karein aur audience se poochein ki woh kab theatre jaate hain.
- Ek Bollywood screenwriter ki kahani jo South aur Hollywood films se inspired hokar original kahani likhne ki koshish karta hai kyunki audience originality ki maang kar rahe hain. [E3] [E6]
  - *How to test:* Short film ya script ka pilot test karein aur audience se feedback lein ki unhe yeh original laga ya nahi.

### Gaps in the evidence
- Snippets mein yeh nahi bataya gaya ki ticket ki exact price kya hai ya OTT subscription ki exact cost kya hai.
- Snippets mein yeh nahi hai ki audience kis type ka original content dekhna chahte hain.
- Snippets mein piracy aur short digital windows ka bhi zikr hai lekin unka direct effect theatre jaane par nahi bataya gaya.

### Sources
- **[E2]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E3]** The story of film exhibition in India 2025, EY (2025), page 8. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/pdf/ey-the-story-of-film-exhibition-in-india-2025.pdf#page=8)
- **[E5]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% that year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a feature story on the Indian M&E sector's growth to INR2.78 trillion in 2025, highlighting the 9% increase and its contribution to India's economy. [E1]
  - *How to test:* Publish a short article on a media industry website and measure reader engagement through page views and social shares over one week.

### Gaps in the evidence
- The snippets do not provide a sector size breakdown by individual segment for 2025.

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

2026 की रिपोर्ट के अनुसार, भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- भारत का OTT दर्शक ब्रह्मांड 2025 में 601.2 मिलियन दर्शकों से बढ़कर 2026 में 664.9 मिलियन दर्शक हो गया है। [E2]

### Creative hypotheses (ideas to test, not facts)
- एक ऐसी कहानी लिखें जो एक छोटे शहर के परिवार के इर्द-गिर्द घूमे, जो पहली बार अपने घर में इंटरनेट कनेक्शन लगवाता है और ऑनलाइन वीडियो देखने की दुनिया में कदम रखता है। [E2]
  - *How to test:* कहानी का पहला अध्याय 10-15 लक्षित पाठकों को पढ़वाएं और उनसे पूछें कि क्या वे पात्रों के अनुभवों से जुड़ाव महसूस करते हैं।
- एक वेब सीरीज़ बनाएं जो विभिन्न आयु वर्ग के लोगों के बीच ऑनलाइन वीडियो देखने की आदतों में अंतर को दर्शाती है। [E2]
  - *How to test:* सीरीज़ का एक छोटा टीज़र सोशल मीडिया पर जारी करें और विभिन्न आयु समूहों से मिलने वाले व्यूज़ और कमेंट्स का विश्लेषण करें।
- एक डॉक्यूमेंट्री बनाएं जो दिखाए कि 664.9 मिलियन दर्शकों की यह संख्या भारत के विभिन्न राज्यों और शहरों में कैसे फैली हुई है। [E2]
  - *How to test:* डॉक्यूमेंट्री का एक छोटा क्लिप स्थानीय सामुदायिक केंद्रों में दिखाएं और दर्शकों से फीडबैक फॉर्म भरवाएं।

### Gaps in the evidence
- रिपोर्ट में यह नहीं बताया गया है कि इन 664.9 मिलियन दर्शकों में कितने लोग केवल मुफ्त वीडियो देखते हैं और कितने पेड़ सब्सक्रिप्शन लेते हैं।
- रिपोर्ट में यह नहीं बताया गया है कि इन दर्शकों का लिंग, आयु और क्षेत्रीय वितरण क्या है।

### Sources
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v7</sub>

---
