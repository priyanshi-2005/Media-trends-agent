# Evaluation summary

```
{
 "questions": 17,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "15/16",
 "same_facts": 12,
 "average_fact_overlap": 0.84,
 "repeatable": 13,
 "same_wording": 3,
 "same_retrieval": 17,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 20.9 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 25.4 |
| q03 | answered | True | True | False | 0.75 | False | True | 0 | 37.7 |
| q04 | answered | True | True | False | 0.0 | False | True | 0 | 39.3 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 19.4 |
| q06 | answered | True | True | True | 1.0 | True | True | 0 | 24.9 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 36.5 |
| q08 | answered | True | True | False | 0.83 | False | True | 0 | 31.6 |
| q09 | answered | True | True | False | 0.75 | True | True | 0 | 36.5 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 27.7 |
| q11 | answered | True | True | True | 1.0 | True | True | 0 | 30.2 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 29.0 |
| q13 | answered | True | True | False | 0.0 | False | True | 0 | 45.0 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 4.5 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 10.5 |
| q16 | insufficient_evidence | False | False | True | 1.0 | True | True | 0 | 9.3 |
| q17 | answered | True | True | True | 1.0 | True | True | 0 | 32.2 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a coming-of-age Hindi film centered on college friends who plan their lives around first-day movie releases. [E1]
  - *How to test:* Post a short concept teaser on Instagram and YouTube targeting users aged 15-30 and measure engagement and comment volume.
- Create a series where each episode follows a different under-30 audience member deciding which Hindi film to watch on opening weekend. [E1]
  - *How to test:* Run a small poll among college students asking which opening-weekend film factors matter most to them.
- Develop a marketing campaign for a Hindi film that uses meme-style social media content to appeal to the under-30 box office share. [E1]
  - *How to test:* Release two versions of a trailer—one meme-heavy and one traditional—and compare views and shares among viewers under 30.

### Gaps in the evidence
- The snippet does not provide a breakdown of the under-30 audience by specific age bands, gender, region, or language preference.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about two rival ticketing apps competing for the attention of Hindi film audiences, using YouTube and Instagram as key battlegrounds. [E1]
  - *How to test:* Post a 30-second teaser on YouTube and Instagram and track which platform drives more ticketing-app recall in a small audience poll.
- A series set inside a cinema where in-theatre advertising shapes the characters' film choices and relationships. [E1]
  - *How to test:* Run a social-media poll asking viewers whether in-theatre ads influence what they watch next.
- A comedy sketch about a meme page that becomes the most trusted source for discovering new Hindi films. [E1]
  - *How to test:* Create meme-style posts about upcoming films on Instagram and measure engagement and recall among followers.

### Gaps in the evidence
- The snippets do not provide percentages or audience shares for each marketing source.
- The snippets do not cover non-digital or offline discovery channels beyond in-theatre advertising.
- The snippets do not break down discovery sources by age, gender, region, or language preference.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Hindi-speaking audiences have little incentive to visit theatres because OTT and linear TV offer easy alternatives, while theatre-going requires social coordination, transport, and significant expense. Overpriced food and beverages are an even bigger barrier than ticket prices, and unpredictable film quality prevents cinema-going from becoming a regular habit.

### What the reports say
- With a wide range of alternatives to watch movie content being available, including OTT and linear TV channels, there is very little incentive for an average Indian in the Hindi-speaking markets to visit a movie theatre. [E1]
- Additionally, given the social nature of the activity, watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E2]
- It's turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E2]
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E5]
- The biggest hindrance to cinema-going emerging as a definitive habit in India, is the sizeable variance in the quality of the movies being created. [E9]
- Therefore, uncertainty about the quality of films, and the absence of a strong string of films as a given, prevents greater involvement in the activity. [E9]

### Creative hypotheses (ideas to test, not facts)
- A slice-of-life story about a group of friends who plan a theatre outing but keep delaying it because coordinating schedules, transport, and costly tickets and snacks makes the plan feel like too much effort compared to streaming at home. [E2] [E5]
  - *How to test:* Post a short scene or logline on a Hindi film writers' forum or social media and ask readers whether they have abandoned theatre plans for similar reasons, tracking which barrier—cost, coordination, or F&B—gets mentioned most.
- A drama centred on a single-screen theatre owner trying to survive by lowering F&B prices and curating a reliable string of good Hindi films to rebuild the local habit of regular cinema-going. [E5] [E9]
  - *How to test:* Interview a few local theatre managers or owners about whether cheaper snacks and a guaranteed run of well-reviewed films would bring back repeat customers, and note their top operational constraints.
- A comedy about a family that saves up for one big cinema trip, only to find the film disappointing, highlighting how uneven movie quality makes audiences hesitant to spend money and time on theatres. [E9]
  - *How to test:* Run a small poll among college students or young adults asking how often they avoid theatres because they are unsure a film will be good, and compare responses to those citing cost as the main reason.

### Gaps in the evidence
- The snippets do not provide data on how many people cite each specific barrier, so it is unclear which factor is most decisive for different audience segments.
- There is no information about geographic differences within Hindi-speaking markets, such as urban versus rural access to theatres.
- The snippets do not mention language or dubbing preferences, release windows, or piracy as possible deterrents.
- No demographic breakdown is given for who is most affected by high F&B prices or uncertain film quality.

### Sources
- **[E1]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E2]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E5]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E9]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

India's OTT audience reached 664.9 million in 2026, growing 11% from 601.2 million in 2025, and has expanded from 423.8 million in 2022.

### What the reports say
- India's OTT universe grew by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E1]
- The report defines an OTT audience as anyone who watched at least one online video (free or paid) during the past month. [E1]
- India's CTV audience base is now at 206.9 million, which is a staggering 60% growth over the 2025 CTV audience base of 129.2 million. [E1]
- The total number of active paid OTT subscriptions are estimated at 172.6 million. [E1]
- Paid subscriptions have seen a 16% growth vis-à-vis 148.2 Mn in 2025. [E1]
- 44 cities in India have an OTT audience that is 1 million or more in size. [E1]
- The 2022 edition of The Ormax OTT Audience (Sizing) Report pegs India's digital video universe at 423.8 Million, i.e., a growth of 20% over the previous year. [E2]
- The 2022 edition of The Ormax OTT Audience (Sizing) Report reveals that India's OTT universe has grown by 20% over the last year. [E2]

### Creative hypotheses (ideas to test, not facts)
- A family drama set in one of the 44 Indian cities with an OTT audience of one million or more, exploring how streaming habits differ across generations. [E1]
  - *How to test:* Post a short scene concept on social media targeting users from those 44 cities and measure engagement and comments.
- A thriller about a rural migrant who discovers CTV streaming in a big city, reflecting the 60% growth in Connected TV audiences from 129.2 million to 206.9 million. [E1]
  - *How to test:* Run a small poll among viewers in tier-2 and tier-3 cities asking if they have recently started watching content on a connected TV.
- A romance where two characters connect over a shared paid OTT subscription, capturing the 16% growth in active paid subscriptions to 172.6 million. [E1]
  - *How to test:* Create a 30-second video teaser and track watch time and shares among OTT subscribers.

### Gaps in the evidence
- The snippets do not provide the total population of India or the percentage of the population that constitutes the OTT audience for 2026.
- The snippets do not provide year-by-year audience figures for every year between 2022 and 2026.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the Hindi edition of Ormax Cine Sense and TOBAR 2026 identify five types of Hindi movie-goers in India.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi film script featuring five distinct characters, each representing one of the five movie-goer types identified by Ormax Cine Sense. [E1]
  - *How to test:* Draft character sketches for each type and share them with a small group of Hindi film viewers to see if they recognize themselves.
- Develop a Hindi theatre marketing campaign that tailors messaging to each of the five audience types from both reports. [E1] [E2]
  - *How to test:* Run two versions of a trailer—one generic and one segmented—and track ticket inquiries from different audience groups.
- Create a series of short Hindi videos profiling the five TOBAR 2026 theatregoer segments and their content preferences. [E2]
  - *How to test:* Publish one video per segment on social media and compare engagement across the five videos.

### Gaps in the evidence
- The specific names and definitions of the five types of movie-goers are not provided in the chosen snippets.
- The snippets do not describe how the five types differ in behaviour, content taste, or demographics.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but only 7% in 2025.

### What the reports say
- 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025. [E2]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E6]

### Creative hypotheses (ideas to test, not facts)
- A Hindi film producer who built a business on dubbing South Indian hits must pivot to original Hindi storytelling after dubbed films' share of Hindi box office collapses from 31% to 7%. [E2] [E6]
  - *How to test:* Post a one-page logline on a screenwriting forum and ask readers whether they would watch the film and why.
- A rivalry between a director of original Hindi films and a distributor of dubbed South Indian films plays out as audience tastes shift. [E2] [E6]
  - *How to test:* Run a Twitter poll asking followers which type of film they prefer: original Hindi or dubbed South Indian.
- A small-town cinema owner decides whether to keep screening dubbed South Indian films or switch entirely to original Hindi releases as their box office contribution shrinks. [E2] [E6]
  - *How to test:* Interview three local cinema owners about their screening choices and audience demand.

### Gaps in the evidence
- The snippets do not provide absolute rupee amounts for dubbed South Indian film contributions in either year, only percentages.

### Sources
- **[E2]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E6]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding about 70% share since 2022 and 71% share in 2025.

### What the reports say
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E1]
- However, since 2022, fiction series continue to be the dominant format, with about 70% share of OTT originals. [E2]
- There hasn't been a fundamental shift in the format breakup since 2023, with fiction series dominating, at 71% share. [E3]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi fiction series about a family-run streaming platform struggling to survive after a major merger and platform bans. [E1] [E3]
  - *How to test:* Post a one-page series pitch on a writers' forum and ask 10 readers if they would watch it.
- Create a thriller series set in a small Indian town where a reality show turns into a real crime investigation. [E2]
  - *How to test:* Run a poll with 20 potential viewers asking whether they prefer fiction series or reality shows on OTT.
- Develop a multi-language fiction series featuring Hindi, Telugu, and Tamil characters to reflect shifting language shares on streaming platforms. [E3]
  - *How to test:* Survey 15 viewers in Hindi, Telugu, and Tamil markets about their interest in multi-language originals.

### Gaps in the evidence
- The snippets do not provide genre breakdowns within fiction series, such as crime, romance, or drama.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E2]** Supply trends: Indian streaming originals in 2024, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2024.html)
- **[E3]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Micro dramas are professionally produced, mobile-first, vertical short-form series of 60 to 100 episodes, each running 30 to 120 seconds, designed for high-frequency individual viewing. In India, they reached 73.2 million viewers in less than a year, with 75% of their base in AVOD and 55% in rural markets.

### What the reports say
- CTV and Micro Dramas are contrasting use cases: large-screen, long-form co-viewing versus mobile-first, short-form, high-frequency viewing. [E1]
- Only about 15 million audiences are common to CTV's 129.2 million audience and Micro Dramas' 73.2 million audience size. [E1]
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E2]
- Micro Dramas are built for mobile-first, vertical viewing, and optimised for short, high-frequency, individual consumption moments. [E2]
- 75% of Micro Drama audiences are in AVOD and 55% are in rural markets. [E3]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E9]

### Creative hypotheses (ideas to test, not facts)
- A crossover story that contrasts a large-screen family co-viewing drama with a mobile-first micro drama for the same characters, targeting the small 15 million overlapping audience. [E1]
  - *How to test:* Create one episode each in CTV long-form and micro drama formats, promote to both audience segments, and measure cross-platform viewership and overlap.
- A rural Indian micro drama series told in vertical 60-second episodes about everyday village life, distributed free on AVOD platforms. [E2] [E3] [E9]
  - *How to test:* Produce a pilot of five 60-second episodes in one regional language, release on a free AVOD app, and measure views, completion rate, and rural audience share within four weeks.
- A high-frequency micro drama for individual mobile viewers, releasing one 30- to 120-second episode daily to build a habit-forming audience. [E2] [E9]
  - *How to test:* Release daily episodes for two weeks on a mobile app and track daily active viewers, repeat viewership, and average watch time per episode.

### Gaps in the evidence
- The snippets do not define the term 'micro drama' beyond describing its format and viewing behaviour.
- The snippets do not provide audience demographics such as age, gender, or income beyond rural/urban and AVOD share.
- The snippets do not state revenue, monetisation, or time-spent metrics for micro dramas in India.

### Sources
- **[E1]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E3]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E9]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers choose what to watch mainly through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while 18% select based on actors.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E1]
- Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E2]
- Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E2]

### Creative hypotheses (ideas to test, not facts)
- A thriller in which an aspiring actor lands a lead role because 18% of viewers choose shows by cast, then must live up to the audience's hero-worship expectations. [E1]
  - *How to test:* Run a poll among 50 regular OTT viewers asking whether they would start a new series solely for a favourite actor.
- A family drama about a group of relatives who gather every weekend to pick a show using only influencer reels and friend recommendations, ignoring trailers and ratings entirely. [E2]
  - *How to test:* Post a short pilot scene on Instagram and YouTube Shorts and measure comments asking for a full episode versus scroll-past rates.
- A comedy series set in a writers' room where the team obsessively designs promos, storylines, and episode counts to match the top selection factors rather than artistic vision. [E2]
  - *How to test:* Create a two-minute animatic and test recall of the promo-driven plot points with a small viewing group.

### Gaps in the evidence
- The snippets do not cover regional-language differences, age or gender breakdowns, subscription cost, or platform-specific behaviour.

### Sources
- **[E1]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The report collected accompaniment data for 24 post-pandemic Hindi films from theatre viewers, who chose among four options: Friends/Siblings, Spouse/Partner, Entire Family, and Alone.

### What the reports say
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers, post release, where they were asked to pick one out of four options based on whom they went to the theatre to watch the film with. [E9]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, and Alone. [E9]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings debate which Hindi film to watch together in a theatre, highlighting how their shared experience shapes their reactions. [E9]
  - *How to test:* Post a short poll on social media asking Hindi film viewers whether they most often go to theatres with friends/siblings, spouse/partner, entire family, or alone, and compare responses.
- Develop a story about a couple watching a Hindi film with their spouse or partner, using the theatre outing as a turning point in their relationship. [E9]
  - *How to test:* Interview five theatre-goers outside a cinema after a Hindi film screening and ask who they came with and why they chose that companion.
- Create a family drama centered on an entire family going to the theatre to watch a Hindi film, exploring generational differences in taste and the social dynamics of the outing. [E9]
  - *How to test:* Run a small focus group with families who recently watched a Hindi film together and ask what influenced their decision to attend as a full family.

### Gaps in the evidence
- The snippets do not state which accompaniment option people usually choose or how often each option is selected.
- The snippets do not provide any percentages, rankings, or trends for theatre accompaniment across the 24 films.

### Sources
- **[E9]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Connected TV is shifting Indian families from solo to collective streaming, with two-thirds of CTV viewers watching with family members and one CTV impression reaching an average of 2.5 people, pushing SVOD platforms to make content and marketing more age and family-inclusive.

### What the reports say
- For Connected TV users, the solo versus collective division is 34-66. [E2]
- Within the existing SVOD audience base, growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies to make them more age and family-inclusive. [E4]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E6]
- One CTV impression reaches an average of 2.5 people, creating a household reach multiplier. [E12]

### Creative hypotheses (ideas to test, not facts)
- An anthology of short films where each story targets a different age group, encouraging families to gather around the Connected TV and shift away from solo smartphone viewing. [E2] [E4]
  - *How to test:* Release three short films on a CTV app and track completion rates and co-viewing behavior using in-app analytics from a friendly platform partner.
- A family drama series designed for co-viewing on Connected TV, with storylines that appeal across generations and natural ad breaks suited to a household audience. [E4] [E6]
  - *How to test:* Pilot a 10-minute family-friendly episode with 20 urban households that own a CTV, then survey how many family members watched together and whether they would watch more.
- A multi-generational comedy film marketed as a 'big-screen at home' experience, leveraging the fact that one CTV impression reaches an average of 2.5 people. [E6] [E12]
  - *How to test:* Run a small social-media ad campaign targeting CTV-owning households and measure click-through and stated intent to watch as a family.

### Gaps in the evidence
- The snippets do not provide data on how Connected TV viewing changes the specific genres or themes families choose.
- The snippets do not cover rural CTV co-viewing patterns in detail beyond general growth mentions.
- The snippets do not state how much time families spend watching together versus individually on Connected TV.

### Sources
- **[E2]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E4]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E6]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)
- **[E12]** The Connected TV Era: India's New Prime Time, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-connected-tv-era-indias-new-prime-time.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम उम्र के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम उम्र के दर्शकों से आता है। [E3]

### Creative hypotheses (ideas to test, not facts)
- किशोरों और युवा वयस्कों पर केंद्रित एक हिंदी फिल्म बनाएं, क्योंकि वे बॉक्स ऑफिस का अधिकांश हिस्सा बनाते हैं। [E3]
  - *How to test:* 30 वर्ष से कम उम्र के दर्शकों के एक छोटे समूह को फिल्म का कॉन्सेप्ट दिखाएं और उनकी रुचि और टिकट खरीदने की इच्छा का सर्वेक्षण करें।
- रिलीज के पहले दिन युवा दर्शकों को आकर्षित करने के लिए यूट्यूब, इंस्टाग्राम और ऑनलाइन टिकटिंग ऐप्स पर मार्केटिंग अभियान चलाएं। [E3]
  - *How to test:* पहले दिन की टिकट बिक्री को ट्रैक करें और युवा दर्शकों के लिए लक्षित डिजिटल विज्ञापनों के प्रभाव को मापें।
- फिल्म देखने के बाद सोशल मीडिया पर मीम साझा करने के लिए प्रोत्साहित करने वाली सामग्री बनाएं, क्योंकि 40% दर्शक ऐसा करते हैं। [E3]
  - *How to test:* रिलीज के बाद सोशल मीडिया पर फिल्म से संबंधित मीम्स की संख्या और पहुंच को ट्रैक करें।

### Gaps in the evidence
- स्निपेट 30 वर्ष से कम उम्र के दर्शकों के भीतर विशिष्ट आयु समूहों का विवरण नहीं देता है।

### Sources
- **[E3]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Log theatre kam jaate hain kyunki unki sabse badi chinta content ki quality hai, aur theatre jaana bahut mehenga hai. Iske alawa, 70% audience ka maanna hai ki Hindi films mein South aur Hollywood ke muqable originality ki kami hai, aur story South cinema ka mukhya antar hai.

### What the reports say
- 75% cinemagoers indicated that the key concern about going to cinema is quality of content. [E2]
- Cinemagoers indicate the key concern about going to cinema is quality of content. [E3]
- Outdoor entertainment, by its very nature, is a luxury item in the budget planning of most Indian families. [E5]
- A single trip to a theatre for a family of four can cost them most than annual subscription of three OTT apps. [E5]
- When asked about whether they felt that Hindi films lacked originality in comparison with South and Hollywood, 70% audience agreed with this statement. [E6]
- Story emerges as the key differentiator for South cinema over Hindi, which is in line with concerns that Hindi cinema faces regarding original and imaginative stories. [E11]

### Creative hypotheses (ideas to test, not facts)
- Ek aisi kahani jahan ek middle-class parivaar theatre jaane ke liye paise bachata hai, lekin film dekhne ke baad unhe mehsoos hota hai ki content unke paise ke layak nahi tha. [E2] [E5]
  - *How to test:* Ek chhota survey karein 20 parivaaron mein ki kya woh theatre jaane ki tulna mein OTT subscriptions ko zyada value for money maante hain.
- Ek comedy series jisme log theatre jaane ke liye bahane dhoondte hain lekin ant mein unhe ehsas hota hai ki unki sabse badi chinta film ki quality hai, na ki ticket ki keemat. [E2] [E5]
  - *How to test:* Ek 2 minute ka reel banayein jo theatre jaane ki mehngai aur kharab content ke beech ke tanav ko dikhaye aur engagement dekhein.
- Ek drama jisme ek Hindi film director apni film ki originality badhane ke liye South cinema ki storytelling technique seekhta hai taaki audience wapas theatre mein aayein. [E6] [E11]
  - *How to test:* Ek short film ka concept pitch karein jo original story par adharit ho aur uska reaction social media par check karein.

### Gaps in the evidence
- Snippets mein ye nahi bataya gaya ki ticket ki exact keemat kya hai ya OTT subscriptions ki exact cost kya hai.
- Snippets mein ye nahi hai ki audience kis genre ki original stories dekhna chahte hain.
- Snippets mein piracy ya digital windows ka asar theatre jaane ke faisle par directly nahi samjhaya gaya hai.

### Sources
- **[E2]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E3]** The story of film exhibition in India 2025, EY (2025), page 8. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/pdf/ey-the-story-of-film-exhibition-in-india-2025.pdf#page=8)
- **[E5]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)
- **[E11]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025 after growing 9% that year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q16: OTT par log kaunsi web series sabse zyada dekhte hain?

status_ok=False · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q17: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

2026 की रिपोर्ट के अनुसार, भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- भारत में ऑनलाइन वीडियो देखने वाले दर्शकों की संख्या 2025 में 601.2 मिलियन से बढ़कर 2026 में 664.9 मिलियन हो गई है। [E2]

### Creative hypotheses (ideas to test, not facts)
- एक ऐसी कहानी लिखें जो एक छोटे शहर के परिवार के इर्द-गिर्द घूमे, जो 664.9 मिलियन दर्शकों के इस विशाल समूह का हिस्सा है और ऑनलाइन वीडियो के माध्यम से अपने सपनों को पूरा करने की कोशिश कर रहा है। [E2]
  - *How to test:* छोटे शहरों के 10-15 दर्शकों से बात करके जानें कि वे ऑनलाइन वीडियो का उपयोग कैसे करते हैं और उनकी कहानियों में क्या समानता है।
- एक वेब सीरीज़ का प्लॉट तैयार करें जो भारत में बढ़ते OTT दर्शकों के बीच कंटेंट की खपत और डिजिटल विभाजन को दर्शाती हो। [E2]
  - *How to test:* सोशल मीडिया पर एक छोटा पोल चलाकर यह जानें कि दर्शक किस तरह की कहानियों को देखना पसंद करते हैं।
- एक डॉक्यूमेंट्री का विचार बनाएं जो 2025 से 2026 तक ऑनलाइन वीडियो दर्शकों में आई 11% वृद्धि के सामाजिक प्रभाव को दिखाए। [E2]
  - *How to test:* स्थानीय स्तर पर कुछ लोगों का इंटरव्यू लेकर देखें कि इंटरनेट और वीडियो प्लेटफॉर्म ने उनके जीवन में क्या बदलाव लाए हैं।

### Gaps in the evidence
- रिपोर्ट में यह स्पष्ट नहीं है कि 664.9 मिलियन में कितने लोग केवल मुफ्त वीडियो देखते हैं और कितने भुगतान करने वाले ग्राहक हैं।

### Sources
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---
