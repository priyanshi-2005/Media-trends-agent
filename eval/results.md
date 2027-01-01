# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "14/15",
 "same_facts": 10,
 "average_fact_overlap": 0.78,
 "repeatable": 10,
 "same_wording": 2,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 12.8 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 19.5 |
| q03 | answered | True | True | True | 1.0 | True | True | 0 | 16.0 |
| q04 | answered | True | True | True | 1.0 | True | True | 0 | 17.0 |
| q05 | answered | True | True | False | 0.33 | False | True | 0 | 19.7 |
| q06 | answered | True | True | False | 0.33 | False | True | 0 | 15.6 |
| q07 | answered | True | False | False | 0.2 | False | True | 0 | 26.4 |
| q08 | answered | True | True | False | 0.33 | False | True | 0 | 16.4 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 27.6 |
| q10 | answered | True | True | False | 0.5 | False | True | 0 | 15.4 |
| q11 | answered | True | True | True | 1.0 | True | True | 0 | 19.7 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 21.9 |
| q13 | answered | True | True | False | 0.71 | False | True | 0 | 26.2 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 4.7 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 8.7 |
| q16 | answered | True | True | True | 1.0 | True | True | 0 | 21.1 |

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
- Create a series where each episode follows a different under-30 audience member deciding which Hindi film to watch on opening day. [E1]
  - *How to test:* Release a pilot episode on a free video platform and track completion rates among viewers under 30 using platform analytics.
- Develop a social-media-first marketing campaign for a Hindi film that encourages under-30 viewers to share memes after watching. [E1]
  - *How to test:* Run a small meme contest for a recent Hindi film release and count entries and shares from participants under 30.

### Gaps in the evidence
- The snippets do not provide the share of Hindi box office from audiences aged 30 and above.
- The snippets do not break down the under-30 share by specific age brackets, gender, region, or film genre.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a short film or series trailer campaign that releases first on YouTube and Instagram, then runs in-theatre ads to capture audiences across the top discovery sources. [E1]
  - *How to test:* Run identical trailer teasers on YouTube and Instagram for one week, track views and engagement, then compare recall after a one-week in-theatre ad run in a single multiplex.
- Write a story set around a ticketing app rivalry, featuring BookMyShow and District as the platforms through which characters discover and book films. [E1]
  - *How to test:* Post a short scene or concept note on social media and measure audience comments and shares mentioning either app name.
- Develop a digital-first marketing case study for a Hindi film that allocates the majority of its budget to YouTube, Instagram and online ticketing apps, with a smaller portion for in-theatre advertising. [E1]
  - *How to test:* Survey 20 Hindi film-goers outside a theatre about which source made them aware of the film they are watching, and tally responses against the three digital sources versus in-theatre ads.

### Gaps in the evidence
- The snippets do not provide percentage breakdowns or relative importance of each marketing source.
- The snippets do not cover non-digital or offline discovery channels beyond in-theatre advertising.
- The snippets do not specify audience demographics or regional differences in discovery behaviour.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Overpriced food and beverages at theatres is the biggest barrier to more frequent movie-going, while other reasons include streaming at home, preferring to stay home, cost, and a lack of films worth visiting for.

### What the reports say
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E2]
- The reasons were that they can stream films (44%), prefer to stay at home (42%), find it too expensive (32%) and see no films worth the visit (32%). [E19]

### Creative hypotheses (ideas to test, not facts)
- A comedy-drama about a group of friends who sneak homemade snacks into a theatre because they cannot afford the F&B, leading to a series of misadventures. [E2]
  - *How to test:* Post a short concept video on Instagram and YouTube asking viewers if they would watch a film about avoiding expensive theatre food, and track likes, comments, and shares.
- A thriller set in a single night at a multiplex where a family debates whether a new Hindi film is worth the ticket price versus streaming it at home. [E19]
  - *How to test:* Run a poll on X and Instagram Stories asking audiences whether they choose theatre or OTT for a new Hindi film and why.
- A slice-of-life series following different urban Indian households choosing between going to the cinema and staying home to stream films. [E19]
  - *How to test:* Publish a short teaser reel on YouTube and measure watch time and audience retention against similar local content.

### Gaps in the evidence
- Whether the barriers differ by age group, gender, city tier, or film genre.
- Whether specific film types or marketing tactics could overcome these barriers.

### Sources
- **[E2]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E19]** Seven in ten urban Indians go to the cinema less often than before the pandemic, YouGov India (2022), page 1 (article). [link](https://yougov.com/articles/44094-seven-ten-urban-indians-claim-their-frequency-goin)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience grew by 11% from 601.2 million in 2025 to 664.9 million in 2026.

### What the reports say
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025. [E1]
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E2]

### Creative hypotheses (ideas to test, not facts)
- A family drama about three generations discovering online video together, showing how a household moves from zero to daily streaming. [E1] [E2]
  - *How to test:* Post a 60-second concept teaser on Instagram and YouTube Shorts targeting Hindi-speaking viewers aged 18-45 and measure completion rate and comment sentiment over one week.
- A comedy series set in a small town where a local tea shop becomes an unofficial OTT viewing hub after the owner gets a smart TV. [E1] [E2]
  - *How to test:* Run a poll on a Hindi film community WhatsApp group asking if viewers would watch a show about shared community streaming, and track yes/no responses.
- A thriller about a village where a single paid OTT subscription is shared among twenty friends, exploring trust, password sharing, and digital access. [E1] [E2]
  - *How to test:* Create a one-page synopsis and survey 50 college students in a Hindi-speaking city on whether they would pay to watch it, using a free Google Form.

### Gaps in the evidence
- The snippets do not provide historical OTT audience figures before 2025, so the full growth trajectory over the 2022-2026 period cannot be determined.
- The snippets do not break down the audience by language, region, gender, age, or device type beyond the overall universe and CTV figures.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Both reports classify Hindi film-goers into five segments based on movie-going behaviour and content taste, covering 28.5 Million regular theatregoers in TOBAR 2026 and 21.6 Million (2.2 Cr) film-goers in Cine Sense 2023.

### What the reports say
- The Ormax Bollywood Audience Report (TOBAR) 2026 classifies 28.5 Million regular Hindi theatregoers in India into five segments, based on their movie-going behaviour and content taste. [E1]
- The Hindi edition of Ormax Cine Sense: 2023 classifies 21.6 Million (2.2 Cr) Hindi film-goers in India into five segments, based on their movie-going behaviour and content taste. [E11]

### Creative hypotheses (ideas to test, not facts)
- Write a five-character ensemble drama where each protagonist represents one of the five Hindi film-goer segments, showing how their distinct movie-going behaviour and content taste shape their lives and relationships. [E1] [E11]
  - *How to test:* Draft character sketches for the five segments and share them with a small group of Hindi cinema viewers to see if they recognize themselves and find the distinctions believable.
- Create a series of short films, each tailored to one of the five audience segments, and release them together as an anthology to compare which segment responds most strongly to which story. [E1] [E11]
  - *How to test:* Produce one micro-film per segment using a phone crew, screen it to a local audience, and collect simple feedback on which story each viewer preferred and why.
- Develop a marketing campaign for a Hindi film that uses five different posters and trailers, each designed to appeal to one of the five film-goer segments identified in the reports. [E1] [E11]
  - *How to test:* Run a small social-media poll showing the five creative options to Hindi film-goers and track which segment engages with which version.

### Gaps in the evidence
- The specific names and defining characteristics of the five segments in each report are not provided.
- The reports do not explain how the five segments differ between 2023 and 2026 or what caused any changes.
- No demographic, geographic, or psychographic details beyond movie-going behaviour and content taste are included.

### Sources
- **[E1]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)
- **[E11]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but only 7% in 2025.

### What the reports say
- 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025. [E3]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E11]

### Creative hypotheses (ideas to test, not facts)
- A Hindi screenwriter loses work as dubbed South films dominate the Hindi box office, then stages a comeback with an original Hindi blockbuster. [E3] [E11]
  - *How to test:* Post a one-page pitch on a writers’ forum and track how many producers request the full script within two weeks.
- A small-town cinema owner switches from screening dubbed South films to original Hindi films and watches his audience shrink before a local Hindi hit revives his theatre. [E3]
  - *How to test:* Run a poll among 30 regular moviegoers asking whether they would watch more original Hindi films if dubbed South films were removed from the schedule.
- A rivalry between a Hindi film director and a South Indian dubbed-film distributor plays out over one release window in 2024 versus 2025. [E3] [E11]
  - *How to test:* Create a short trailer for the concept and measure engagement (likes, comments, shares) on Instagram reels over seven days.

### Gaps in the evidence
- The snippets do not provide the absolute rupee value of dubbed South film contributions to Hindi box office in either year.
- The snippets do not explain why the share of dubbed South films fell from 31% to 7%.

### Sources
- **[E3]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E11]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=False · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Action-Crime-Thriller is the dominant genre for Indian streaming originals because it drives franchise creation.

### What the reports say
- The Action-Crime-Thriller (ACT) space emerged as the principal source of franchise creation in Indian streaming. [E2]

### Creative hypotheses (ideas to test, not facts)
- Develop a multi-season Action-Crime-Thriller series with a recurring protagonist, unresolved conflicts, and season-ending cliffhangers to encourage repeat viewership. [E2]
  - *How to test:* Release a pilot episode on a streaming platform and measure completion rates and audience intent to watch a second season.
- Create a crime-thriller anthology where each season features a new case but shares a connected character universe to build franchise scale. [E2]
  - *How to test:* Run a small social-media campaign with a concept trailer and track engagement and sign-up interest.
- Write an action-driven streaming original designed around elaborate character universes that can support multiple seasons. [E2]
  - *How to test:* Pitch the series bible to a producer and request feedback on franchise potential.

### Gaps in the evidence
- The snippets do not provide audience size or viewership numbers by genre.
- The snippets do not compare Action-Crime-Thriller with other genres such as comedy, drama, or romance.
- The snippets do not specify which platforms dominate Action-Crime-Thriller originals.

### Sources
- **[E2]** Beyond franchises: The changing face of Indian streaming, Ormax Media (2026), page 1 (article). [link](https://www.ormaxmedia.com/insights/stories/beyond-franchises-the-changing-face-of-indian-streaming.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical-format series of 60 to 100 episodes, each running 30 to 120 seconds, and they reached 73.2 million viewers in India in less than a year.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E18]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E20]

### Creative hypotheses (ideas to test, not facts)
- Create a micro drama series designed for short, high-frequency individual viewing moments on mobile, distinct from long-form streaming or TV. [E18] [E20]
  - *How to test:* Publish one vertical episode daily for a week and measure daily unique viewers and repeat viewership.
- Write a 60-episode micro drama in a regional Indian language, with each episode lasting 30 to 120 seconds, targeting mobile-first viewers. [E20]
  - *How to test:* Release the first five episodes on a short-video app and track views, completion rate, and audience comments over two weeks.
- Develop a romance, fiction, drama, or sitcom micro-episodic series with 10 to 60 episodes of 90 to 180 seconds each to appeal to India's short-form video audience. [E20]
  - *How to test:* Produce a pilot of three episodes, upload them to app stores, and monitor downloads against the benchmark of over 5 million cumulative downloads for Indian MECs.

### Gaps in the evidence
- The snippets do not define the term 'micro drama' beyond describing its format and episode structure.
- The snippets do not provide demographic details of the 73.2 million micro drama viewers.
- The snippets do not state how many of the 73.2 million viewers are unique or repeat audiences.

### Sources
- **[E18]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E20]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian viewers decide what to watch on OTT platforms mainly through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while AI-driven recommendation engines account for up to 80% of viewing decisions on major platforms.

### What the reports say
- AI-driven recommendation engines are responsible for up to 80% of viewing decisions on major OTT platforms. [E6]
- A substantial 39% of viewers base their content choices on recommendations from friends, family, and influencers. [E7]
- Factors influencing content selection on OTT (%): Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E7]
- Factors influencing content selection on OTT (%): Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E7]
- A notable 19% of viewers are driven by a show's overall popularity, a trend more evident among higher socio-economic classes, where content accessibility contributes to the challenge of excessive choice. [E15]
- The storyline and genre of a series are decisive factors for 29% and 17% of viewers, respectively. [E15]

### Creative hypotheses (ideas to test, not facts)
- A drama series about a Mumbai-based influencer whose OTT recommendations make or break obscure regional shows, exploring how word-of-mouth and algorithmic visibility shape what India watches. [E6] [E7]
  - *How to test:* Run a small Instagram poll among 50 Indian OTT users asking whether they have ever started a show solely because an influencer recommended it, and compare responses across age groups.
- A limited series set in a Tier 2 city where friends gather weekly to decide their next binge-watch by voting between algorithm-suggested titles and friend-recommended ones, highlighting the tension between personalization and social influence. [E6] [E7]
  - *How to test:* Host a free viewing session for 20 college students, offer two short films—one picked by a platform algorithm and one by peer vote—and record which film the majority chooses to watch.
- A romantic comedy in which two strangers keep choosing the same OTT shows because of identical storyline and genre preferences, eventually meeting through a fan discussion group for a niche series. [E7] [E15]
  - *How to test:* Post a short casting call on a local filmmakers' WhatsApp group and measure how many writers express interest in developing a romance centered on shared OTT genre taste.

### Gaps in the evidence
- The snippets do not specify how decision factors vary by age, gender, region, language, or device type.
- They do not explain the relative weight viewers assign to free versus paid OTT platforms.
- No data is provided on how often viewers abandon a show after starting it or what triggers that decision.
- The snippets do not cover the role of subscription cost, regional content availability, or parental controls in selection decisions.

### Sources
- **[E6]** Press Play: India's OTT Story Goes Global, Primus Partners with Rolling Stone India and Amazon Web Services (2025), page 24. [link](https://primuspartners.in/docs/documents/Press%20Play%20Indias%20OTT%20Story%20Goes%20Global.pdf#page=24)
- **[E7]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)
- **[E15]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 3. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=3)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

People usually watch Hindi films in theatres with friends or siblings (49%), followed by a spouse or partner (24%), making similar-age-group companions the norm for 73% of the audience.

### What the reports say
- According to the 2024 report, accompaniment across 24 films was: Spouse/Partner 24%, Friends/Siblings 49%, Entire Family 18%, Alone 9%. [E9]
- According to the 2024 report, 73% of the audience prefers to watch films with either friends, siblings or spouse/partners. [E9]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of college friends plans a weekend theatre outing for a new Hindi film, focusing on their banter and shared reactions rather than family dynamics. [E9]
  - *How to test:* Post a short excerpt on a writers' forum and ask readers whether the characters' behaviour feels authentic to how they watch films with friends.
- Develop a romantic subplot in which a couple's relationship milestone happens during a theatre date, contrasting their experience with the larger groups around them. [E9]
  - *How to test:* Run a quick Instagram poll asking followers if they remember a significant date at the cinema and what film they saw.
- Create a comedy sketch about the awkwardness of watching a Hindi film alone in a theatre where almost everyone else arrived with friends, siblings, or partners. [E9]
  - *How to test:* Perform a 60-second version at an open mic or college event and note audience laughter and comments.

### Gaps in the evidence
- The snippets do not break down accompaniment by age group, gender, region, or film genre.
- They do not explain why people choose specific companions or how accompaniment varies by time of day or day of week.

### Sources
- **[E9]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 4 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=4)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Connected TV is turning streaming into a shared family activity, with most viewers watching together and sessions lasting longer than on mobile.

### What the reports say
- On connected TV, 66% of viewers watch together with others, and 70% live with their family. [E6]
- On average 3.1 people watch one screen together. [E6]
- People watch JioHotstar on a connected TV for more than 100 minutes a day, 1.5 times as long as on a mobile phone. [E6]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E7]
- The 43-57 solo vs. collective division changes to 34-66 for the audiences who use Connected TVs. [E8]
- There's a small but significant shift that can be seen from solo or individualistic viewing, to collective viewing. [E10]

### Creative hypotheses (ideas to test, not facts)
- Write a family drama where the living-room TV becomes the nightly gathering point, with parents, children, and grandparents co-viewing Hindi films and series for over 100 minutes at a time. [E6]
  - *How to test:* Post a short scene on a writers' forum and ask readers whether the co-viewing dynamic feels realistic for Indian families.
- Develop a series pitch designed for family co-viewing on connected TV, targeting urban SVOD households where 36% regularly stream on big screens. [E7]
  - *How to test:* Draft a one-page pitch and share it with a small writers' group for feedback on family appeal.
- Create a multi-generational sitcom about a household negotiating what to watch on the big screen, reflecting the shift from solo phone viewing to collective TV viewing. [E8] [E10]
  - *How to test:* Run a quick poll among friends or family asking if they now watch streaming shows together more than they did two years ago.

### Gaps in the evidence
- How connected TV affects viewing in rural areas
- Which specific genres or titles families prefer to watch together
- Whether co-viewing on connected TV replaces or supplements linear TV family rituals

### Sources
- **[E6]** Connected TV Playbook (press release), JioStar and Ipsos (2025), page 1 (article). [link](https://cdn.jiostar.com/jiostar/wp-content/uploads/2025/08/JIOSTAR-LAUNCHES-CONNECTED-TV-PLAYBOOK-TO-DECODE-INDIAS-PREMIUM-LIVING-ROOM-AUDIENCES.pdf#page=1)
- **[E7]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)
- **[E8]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E10]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E1]

### Creative hypotheses (ideas to test, not facts)
- 30 वर्ष से कम उम्र के दर्शकों के लिए एक हिंदी फिल्म बनाएं, जिसमें युवा विषय और भाषा हो। [E1]
  - *How to test:* एक छोटे युवा समूह को फिल्म का ट्रेलर दिखाकर उनकी रुचि और टिकट खरीदने की इच्छा का सर्वेक्षण करें।
- फिल्म की रिलीज़ के पहले दिन युवा दर्शकों को आकर्षित करने के लिए डिजिटल मार्केटिंग अभियान चलाएं। [E1]
  - *How to test:* यूट्यूब और इंस्टाग्राम पर एक छोटा प्रचार वीडियो जारी करके क्लिक-थ्रू दर और टिकट बुकिंग मापें।

### Gaps in the evidence
- 30 वर्ष से कम उम्र के दर्शकों का लिंग, शहर या आय स्तर के अनुसार विभाजन नहीं दिया गया है।

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Log theatre kam jaate hain kyunki content ki quality chintajanak hai, F&B aur ticket ke overpriced rates hain, aur OTT jaise saste aur aasaan vikalp uplabdh hain, jisse theatre jaane ka incentive kam ho gaya hai.

### What the reports say
- 55% Cinemagoers indicated that the key concern about going to cinema is quality of content. [E3]
- 81% cinemagoers believed streaming releases were within eight weeks of theatrical release, 34% are willing to wait if the streaming window was short, and 53% had waited for one or more films to release on streaming platforms in the last three months. [E3]
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E4]
- It's turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E12]
- With a wide range of alternatives to watch movie content being available, including OTT and linear TV channels, there is very little incentive for an average Indian in the Hindi-speaking markets to visit a movie theatre. [E14]
- A single trip to a theatre for a family of four can cost them most than annual subscription of three OTT apps. [E17]

### Creative hypotheses (ideas to test, not facts)
- Ek series jisme ek filmmaker apni film ki quality sudhaarne ki koshish karta hai kyunki 55% log content ki quality ko mukhya chinta maante hain. [E3]
  - *How to test:* Ek script ka pilot episode likhein aur focus group se feedback lein ki kya quality par focus unhein theatre khinch sakta hai.
- Ek comedy sketch jisme ek family theatre jaane ki planning karti hai lekin F&B ki bahut zyada keemat dekhkar wapas ghar aa jati hai. [E4]
  - *How to test:* Sketch ko social media par post karein aur engagement aur comments ke madhyam se audience ki pratikriya jaanein.
- Ek chhote sheher ki family ki kahani jo ek saath cinema jaane ki bachat karti hai, lekin aakhri waqt mein mehsoos karti hai ki OTT par film dekhna zyada aasaan aur sasta hai. [E12] [E17]
  - *How to test:* Ek short film ka teaser banayein aur target audience se poochein ki kya ve theatre ki tulna mein OTT ko priority denge.

### Gaps in the evidence
- Khaas Hindi film genres ka kya asar hai theatre attendance par, iska uttar nahi milta.
- Ticket prices ke alawa aur kaun-kaun se financial barriers hain, iska vistrit data nahi hai.

### Sources
- **[E3]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E4]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E12]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E14]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E17]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% that year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

2026 में भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- भारत का OTT दर्शक ब्रह्मांड (पिछले महीने कम से कम एक बार ऑनलाइन वीडियो देखने वाले लोगों की संख्या) 2026 में 664.9 मिलियन अनुमानित है, जो 2025 की तुलना में 11% की वृद्धि है। [E1]

### Creative hypotheses (ideas to test, not facts)
- एक ऐसी कहानी लिखें जो एक छोटे शहर के परिवार को दिखाए जो पहली बार स्मार्टफोन पर ऑनलाइन वीडियो देखना शुरू करता है और कैसे यह उनके दैनिक जीवन और रिश्तों को बदलता है। [E1]
  - *How to test:* एक छोटे फोकस ग्रुप में कहानी का पहला भाग पढ़वाएं और पूछें कि क्या पात्रों का अनुभव उनके अपने ऑनलाइन वीडियो अपनाने से मेल खाता है।
- एक वेब सीरीज़ बनाएं जो 664.9 मिलियन दर्शकों के विविध समूहों को लक्षित करते हुए, भारत के विभिन्न क्षेत्रों और भाषाओं में ऑनलाइन वीडियो देखने के अलग-अलग कारणों को दर्शाए। [E1]
  - *How to test:* सीरीज़ के कॉन्सेप्ट को सोशल मीडिया पर पोस्ट करें और देखें कि विभिन्न क्षेत्रों के लोग किस तरह प्रतिक्रिया देते हैं।
- एक डॉक्यूमेंट्री बनाएं जो 2025 से 2026 तक 11% वृद्धि के पीछे के कारणों की जांच करे, जिसमें छोटे शहरों के नए दर्शकों पर ध्यान केंद्रित किया जाए। [E1]
  - *How to test:* कुछ नए ऑनलाइन वीडियो दर्शकों का साक्षात्कार लें और पूछें कि उन्होंने ऑनलाइन वीडियो देखना कब और क्यों शुरू किया।

### Gaps in the evidence
- स्निपेट में ऑनलाइन वीडियो देखने वालों का लिंग, आयु, क्षेत्र या भाषा-wise विवरण नहीं दिया गया है।
- स्निपेट में यह नहीं बताया गया है कि लोग ऑनलाइन वीडियो किन प्लेटफॉर्म या उपकरणों पर देखते हैं।

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---
