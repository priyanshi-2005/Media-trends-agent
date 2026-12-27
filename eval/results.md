# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "13/15",
 "same_facts": 10,
 "average_fact_overlap": 0.78,
 "repeatable": 10,
 "same_wording": 1,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 19.3 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 21.4 |
| q03 | answered | True | True | False | 0.33 | False | True | 0 | 25.9 |
| q04 | answered | True | True | False | 0.38 | False | True | 0 | 36.7 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 20.9 |
| q06 | answered | True | True | False | 0.33 | False | True | 0 | 63.1 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 28.7 |
| q08 | answered | True | True | False | 0.2 | False | True | 0 | 69.1 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 31.4 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 21.1 |
| q11 | answered | True | True | False | 0.86 | False | True | 0 | 33.4 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 25.3 |
| q13 | answered | True | False | False | 0.44 | False | True | 0 | 78.4 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 4.9 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 13.9 |
| q16 | answered | True | False | True | 1.0 | True | True | 0 | 27.4 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi film about a group of college friends who try to save their local single-screen cinema from closing. [E1]
  - *How to test:* Post a short logline on a film community forum and ask 20 readers aged 15-30 if they would watch it.
- Create a social-media-first marketing campaign for a Hindi film using meme-style clips aimed at viewers under 30. [E1]
  - *How to test:* Run a small Instagram Reels ad test with two versions and compare click-through rates.
- Develop a first-day box office strategy that targets the 15-30 age segment through digital ticketing apps. [E1]
  - *How to test:* Survey 30 cinema-goers under 30 about which ticketing app they use most.

### Gaps in the evidence
- The snippet does not break down the under-30 share by specific age bands, genre, region, or language within Hindi cinema.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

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
  - *How to test:* Run identical trailer teasers on YouTube and Instagram for one week, track views and engagement, then compare recall after a limited in-theatre ad run in a single multiplex.
- Partner with BookMyShow for prominent placement and ticketing-app notifications when promoting a new Hindi film, given its highest recall among ticketing apps. [E1]
  - *How to test:* Offer a BookMyShow-exclusive discount code for a film's opening weekend and measure redemption rates against a control group without the app promotion.
- Design a social-media meme contest tied to a film's release, encouraging audiences to share film-related memes after watching in theatres. [E1]
  - *How to test:* Launch a meme hashtag with a small prize for a single-screen release and count user-generated posts and theatre footfall over the opening weekend.

### Gaps in the evidence
- The snippets do not provide the relative importance or percentage share of each marketing source.
- They do not specify which sources matter most for different age groups, regions, or film genres.
- They do not cover non-digital or offline discovery channels beyond in-theatre advertising.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

People go to theatres less often because streaming and staying at home are convenient, costs are high, and few films feel worth the visit; overpriced food and beverages are the single biggest barrier, outweighing ticket prices.

### What the reports say
- In September 2022, YouGov found that urban Indians went to the cinema less often than before the pandemic because they can stream films (44%), prefer to stay at home (42%), find it too expensive (32%) and see no films worth the visit (32%). [E4]
- According to the 2026 report, overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E11]

### Creative hypotheses (ideas to test, not facts)
- A slice-of-life Hindi film about a group of friends who plan a weekly cinema outing but keep cancelling because ticket and food costs are too high, eventually turning their living room into a makeshift theatre. [E4] [E11]
  - *How to test:* Post a short concept video on Instagram and YouTube asking viewers to vote on whether cost or convenience stops them from going to theatres, and track comments and shares.
- A comedy series set in a multiplex where staff and regulars debate whether overpriced popcorn or weak storylines keep audiences away, with characters sneaking in homemade snacks. [E4] [E11]
  - *How to test:* Run a low-cost poll in a college or office WhatsApp group asking which barrier matters more: expensive F&B or lack of films worth watching.
- A drama about a small-town family that saves for months to watch one Hindi film in the city, only to find the theatre food costs more than the tickets, forcing them to choose between snacks and the movie. [E4] [E11]
  - *How to test:* Share a one-minute teaser on regional Facebook groups and measure how many people tag friends with similar experiences.

### Gaps in the evidence
- Whether rural audiences face the same barriers as urban Indians.
- Which specific film genres or titles audiences consider worth a theatre visit.
- How barriers differ by age group or gender for Hindi film audiences.

### Sources
- **[E4]** Seven in ten urban Indians go to the cinema less often than before the pandemic, YouGov India (2022), page 1 (article). [link](https://yougov.com/articles/44094-seven-ten-urban-indians-claim-their-frequency-goin)
- **[E11]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

India's OTT audience grew from 423.8 million in 2022 to 664.9 million in 2026, with annual growth rates of 20% (2021-2022), 13.5% (2022-2023), 13.8% (2023-2024), 9.9% (2024-2025), and 11% (2025-2026).

### What the reports say
- As per the report, India's OTT audience universe, defined as those who have watched a digital video at least once in the last one month, is now at 423.8 Million (or 42.38 Crore) people. [E1]
- The growth from 2021 to 2022 stands a healthy 20%, with 70.6 Million new audiences entering the universe. [E1]
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E2]
- The latest edition of The Ormax OTT Audience Report sizes India’s digital video universe at 664.9 million users. [E3]
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025 [E3]
- As per the report, India's OTT audience universe, defined as those who have watched digital videos at least once in the last one month, is now at 547.3 Million (or 54.73 Crore) people. [E4]
- The growth from 2023 to 2024 stands at 13.8%, which is comparable to the growth from 2022 to 2023 (13.5%). [E4]
- The latest edition of The Ormax OTT Audience Report sizes India’s digital video universe at 601.2 million users. [E5]

### Creative hypotheses (ideas to test, not facts)
- A rural family in a small town discovers free streaming on a shared smartphone, showing how AVOD drives OTT growth beyond metros. [E1] [E4]
  - *How to test:* Post a short video concept on social media and track comments and shares from users in Tier 2 and Tier 3 towns.
- A comedy about a household arguing over which paid OTT subscription to keep as costs rise and free content dominates. [E2] [E3] [E5]
  - *How to test:* Run a poll in a film writers' group asking which paid platforms people would drop first.
- A drama centered on a village getting its first smart TV and the community gathering around Connected TV for the first time. [E2] [E3]
  - *How to test:* Create a one-minute teaser and measure watch time among viewers in non-metro regions.

### Gaps in the evidence
- The snippets do not provide the OTT audience size for 2021 or 2023.
- The snippets do not break down the audience by age, gender, language, or device type.

### Sources
- **[E1]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E3]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E4]** A rise in AVOD audience fuels India's OTT growth, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/a-rise-in-avod-audience-fuels-indias-ott-growth.html)
- **[E5]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the Ormax Cine Sense report and TOBAR 2026 identify five types of Hindi movie-goers in India.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven story featuring five distinct Hindi film-goers whose different movie-going behaviours and content tastes bring them together at a single theatre. [E1] [E2]
  - *How to test:* Draft character sketches for each of the five types and share them with a small group of Hindi film audiences to see if they recognize themselves.
- Create a series of short films, each centred on one type of Hindi movie-goer and the genre or content they prefer. [E1] [E2]
  - *How to test:* Produce one pilot short film for a single segment and measure audience reaction through a local screening and feedback form.
- Develop a theatre marketing campaign that tailors film promotions and touchpoints to each of the five Hindi movie-goer segments. [E1] [E2]
  - *How to test:* Run two different promotional messages for an upcoming Hindi film and compare ticket inquiries or sales from each targeted segment.

### Gaps in the evidence
- The specific names, definitions, behaviours, and content tastes of the five types of Hindi movie-goers are not provided in the chosen snippets.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi box office collections in 2024, falling to 7% in 2025.

### What the reports say
- Dependence on dubbed South films dropped from 31% in 2024 to just 7% in 2025. [E1]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E4]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker whose career depended on remaking dubbed South Indian hits must reinvent his storytelling when audience appetite for those films collapses in 2025. [E1] [E4]
  - *How to test:* Post a short logline on film Twitter and Reddit, then track comments and shares for one week to gauge interest.
- A small-town single-screen cinema owner who survived by screening dubbed South Indian films faces closure as Hindi audiences switch to original Hindi films. [E1] [E4]
  - *How to test:* Interview three single-screen theatre owners in Hindi-speaking towns and record whether their dubbed South film bookings fell between 2024 and 2025.
- A dubbing artist who voiced South Indian stars for Hindi releases loses most of her work in 2025 and starts a YouTube channel reviewing original Hindi cinema. [E1] [E4]
  - *How to test:* Create a pilot YouTube video and measure views, likes, and subscriber growth over two weeks.

### Gaps in the evidence
- The snippets do not provide the absolute rupee value of dubbed South Indian film contributions for either year.

### Sources
- **[E1]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E4]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding about a 70% share since 2022 and 71% in 2025, while direct-to-OTT films and fiction series together make up 75-100% of all major platforms' portfolios.

### What the reports say
- Since 2022, fiction series continue to be the dominant format, with about 70% share of OTT originals. [E1]
- There hasn't been a fundamental shift in the format breakup since 2023, with fiction series dominating, at 71% share. [E2]
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E5]
- Fiction series dominate the portfolio of all major platforms in 2025. [E10]
- Between fiction series and direct-to-OTT films, all platforms are in the 75-100% range, highlighting the continued dominance of scripted content in the streaming originals space in India. [E10]
- Since 2022, fiction series continue to be the dominant format, with its share hovering around the 70% mark. [E12]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi fiction series set in a small Indian town that follows a family-run business facing modern pressures, reflecting the dominant fiction-series format. [E1] [E2] [E5] [E10]
  - *How to test:* Post a one-page series pitch and logline on a writers' forum or social media and track comments, shares, and requests for more from Indian creators or readers over two weeks.
- Create a multi-language fiction series anthology with separate Hindi, Tamil, and Telugu episodes, targeting the languages that dominate streaming originals. [E2] [E10]
  - *How to test:* Publish the first episode in one language on a free video platform and compare views, watch time, and audience location against a second-language episode after 30 days.
- Develop a direct-to-OTT thriller film about a whistleblower in a streaming platform, since scripted fiction and direct-to-OTT films together account for 75-100% of platform portfolios. [E10]
  - *How to test:* Create a short teaser trailer or script excerpt and run a small paid poll among Indian streaming viewers to measure interest and completion rate.

### Gaps in the evidence
- The snippets do not break down fiction series into specific genres such as crime, romance, drama, or comedy.
- They do not provide audience demand or viewership data for any genre.
- They do not compare genre performance across different Indian languages or platforms beyond overall format shares.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2024, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2024.html)
- **[E2]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E5]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E10]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E12]** Supply trends: Indian streaming originals in 2024, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2024.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Micro Dramas are mobile-first, vertical short-form dramas designed for short, high-frequency individual viewing moments, and they reached 73.2 million viewers in India in less than a year.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E7]
- Micro Dramas are built for mobile-first, vertical viewing, and optimised for short, high-frequency, individual consumption moments. [E7]
- 75% of Micro Drama base is in AVOD and 55% is in rural markets. [E11]

### Creative hypotheses (ideas to test, not facts)
- Write a vertical micro drama series for rural Indian audiences that tells a complete story in short, high-frequency episodes released on free ad-supported platforms. [E7] [E11]
  - *How to test:* Produce a 5-episode pilot with each episode under 5 minutes, release it on a free AVOD app, and track completion rates and repeat views from rural pin codes over two weeks.
- Create a micro drama about a first-time smartphone user in a village discovering vertical video, using mobile-only visual storytelling techniques. [E7] [E11]
  - *How to test:* Shoot a 3-minute vertical pilot on a smartphone, share it via WhatsApp and a free AVOD platform in one rural district, and measure shares and re-watches.
- Develop an anthology of micro dramas where each story fits a single short consumption moment, such as a commute or a tea break, targeting individual mobile viewers. [E7]
  - *How to test:* Release three 2-minute stories on a mobile video app and compare drop-off points against a standard 10-minute short film.

### Gaps in the evidence
- The report does not define the typical episode length or duration of a Micro Drama.
- It does not name specific platforms, genres, or creators producing Micro Dramas in India.
- It does not provide demographic details such as age or gender of the 73.2 million viewers.

### Sources
- **[E7]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E11]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers are most influenced by recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while actors drive 18% of choices and AI-driven platform recommendations account for up to 80% of viewing decisions on major platforms.

### What the reports say
- 18% of viewers make selections based on the actors involved. [E3]
- AI-driven recommendation engines are responsible for up to 80% of viewing decisions on major OTT platforms. [E4]
- Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E9]
- Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E9]

### Creative hypotheses (ideas to test, not facts)
- A family drama where a group of relatives argues over what to watch, with each member pushing a different factor—one trusts influencer reels, another only watches trailers, and a third insists on a favorite actor—until an algorithm suggests a show none of them would have picked. [E3] [E4] [E9]
  - *How to test:* Write a 3-minute pilot scene and post it on Instagram Reels and YouTube Shorts; measure completion rate, comments, and shares to see which decision factor resonates most with viewers.
- A thriller series built around an AI recommendation engine that starts predicting—and then controlling—what its users watch, blurring the line between personalization and manipulation. [E4] [E9]
  - *How to test:* Create a short teaser showing the AI interface and run a poll among OTT viewers asking whether they would trust an algorithm that chooses 80% of their viewing; track poll responses and qualitative feedback.
- A rom-com about two strangers who keep getting recommended the same shows by an OTT platform and by mutual friends, eventually meeting because their overlapping watchlists lead them to the same screening event. [E9]
  - *How to test:* Draft a one-page synopsis and share it in writer forums or WhatsApp groups; ask readers to rate how relatable the premise is on a 1–5 scale and collect one-sentence feedback.

### Gaps in the evidence
- The snippets do not explain how these factors vary by age, gender, city tier, language, or platform type.
- They do not describe the decision-making process or sequence viewers follow when choosing content.
- They do not cover regional content preferences, subscription cost, or device used for viewing.

### Sources
- **[E3]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E4]** Press Play: India's OTT Story Goes Global, Primus Partners with Rolling Stone India and Amazon Web Services (2025), page 24. [link](https://primuspartners.in/docs/documents/Press%20Play%20Indias%20OTT%20Story%20Goes%20Global.pdf#page=24)
- **[E9]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The report frames theatre-going as a social experience and collected accompaniment data for 24 post-pandemic Hindi films, asking viewers whether they went with friends/siblings, spouse/partner, entire family, or alone.

### What the reports say
- Theatre-going offers entertainment deeply rooted in the idea of social experience. [E11]
- Different social groups exist for audiences to partake in theatre-going with, and understanding the nature of social group for a particular film will help in developing a sharper marketing strategy for it. [E11]
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers, post release, where they were asked to pick one out of four options based on whom they went to the theatre to watch the film with. [E11]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, and Alone. [E11]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings debates which Hindi film to watch together, showing how the social outing itself becomes part of the story. [E11]
  - *How to test:* Post a short dialogue excerpt on a writers' forum and ask readers whether the group dynamic feels authentic and relatable.
- Develop a marketing campaign for a Hindi film that targets spouse/partner pairs, using date-night imagery and couple-focused promotions. [E11]
  - *How to test:* Run two small social-media ad sets—one couple-focused and one general—and compare click-through rates.
- Create a short film about a person who goes to the theatre alone and unexpectedly connects with another solo viewer. [E11]
  - *How to test:* Share a one-page pitch with a local filmmaking group and gather feedback on emotional appeal.

### Gaps in the evidence
- The snippets do not state which accompaniment option people usually choose or provide any percentages or rankings for Hindi film theatre viewers.

### Sources
- **[E11]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Connected TV is turning streaming back into a shared family activity: most CTV viewers watch with others, about three people watch one screen together, and sessions last longer than on mobile, pushing platforms toward more age- and family-inclusive content.

### What the reports say
- For audiences who use Connected TVs, the division is 34% solo versus 66% collective. [E1]
- On connected TV, 66% of viewers watch together with others, and 70% live with their family. [E2]
- On average 3.1 people watch one screen together. [E2]
- People watch JioHotstar on a connected TV for more than 100 minutes a day, 1.5 times as long as on a mobile phone. [E2]
- Today, the CTV phenomenon has heralded a new era, as families emerged from their mobiles and tablets to re-enter their living rooms and enjoy watching content together on the big screen. [E4]
- Thus, shifting away from solo viewing. [E4]
- But within the existing SVOD audience base, the growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies, to make them more age and family-inclusive. [E6]
- There's a small but significant shift that can be seen from solo or individualistic viewing, to collective viewing. [E7]

### Creative hypotheses (ideas to test, not facts)
- Develop a multi-generational comedy series that blends Hindi and English dialogue and includes marketing that positions the show as a living-room event rather than solo mobile viewing. [E1] [E6] [E7]
  - *How to test:* Create a two-minute teaser and measure co-viewing intent among 30 households using a connected TV versus a mobile phone.
- Write a family drama in which three generations gather in the living room to watch a long-form series on a big screen, with plot beats designed for co-viewing and discussion. [E2] [E4]
  - *How to test:* Outline a pilot episode and run a short survey with 20 families asking whether they would watch it together and how long they would stay engaged.
- Produce an anthology film with standalone segments short enough for a family to watch across one evening on a big screen, encouraging collective viewing after years of solo mobile streaming. [E2] [E4]
  - *How to test:* Host a free screening for 10 families and track how many watch all segments together versus splitting up.

### Gaps in the evidence
- The snippets do not specify which genres or titles families actually choose to watch together on CTV.
- They do not provide data on how children, elders, or individual family members influence what is selected.
- They do not show whether co-viewing on CTV is replacing linear TV entirely or simply adding to it.

### Sources
- **[E1]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E2]** Connected TV Playbook (press release), JioStar and Ipsos (2025), page 1 (article). [link](https://cdn.jiostar.com/jiostar/wp-content/uploads/2025/08/JIOSTAR-LAUNCHES-CONNECTED-TV-PLAYBOOK-TO-DECODE-INDIAS-PREMIUM-LIVING-ROOM-AUDIENCES.pdf#page=1)
- **[E4]** India CTV Report 2022, mediasmart (2022), page 4. [link](https://info.mediasmart.io/hubfs/mediasmart/CTV%20Report%202022.pdf#page=4)
- **[E6]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E7]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम उम्र के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम उम्र के दर्शकों से आता है। [E1]

### Creative hypotheses (ideas to test, not facts)
- 15-30 वर्ष के युवा दर्शकों पर केंद्रित एक हिंदी फिल्म बनाएं, क्योंकि वे बॉक्स ऑफिस का बड़ा हिस्सा बनाते हैं। [E1]
  - *How to test:* युवा दर्शकों के बीच एक छोटा टीज़र रिलीज़ करें और सोशल मीडिया पर उनकी प्रतिक्रिया व शेयरिंग मापें।
- फिल्म की रिलीज़ के पहले दिन युवा दर्शकों को आकर्षित करने के लिए यूट्यूब, इंस्टाग्राम और ऑनलाइन टिकटिंग ऐप्स पर मार्केटिंग अभियान चलाएं। [E1]
  - *How to test:* पहले दिन की टिकट बिक्री में युवा आयु वर्ग का हिस्सा ट्रैक करें।
- फिल्म देखने के बाद युवा दर्शकों द्वारा सोशल मीडिया पर मीम शेयर करने को प्रोत्साहित करने वाला कंटेंट बनाएं। [E1]
  - *How to test:* रिलीज़ के बाद फिल्म से संबंधित मीम्स की संख्या और पहुंच मापें।

### Gaps in the evidence
- 30 वर्ष से कम उम्र के दर्शकों का और अधिक विस्तृत आयुवार बंटवारा नहीं दिया गया है।

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=False · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Hindi filmon ke liye log theatre kam jaate hain kyunki unhe content ki quality ki chinta hai, mool ya aakarshak content ki kami hai, aur streaming ki chhoti window ke karan ve intezaar karna pasand karte hain; saath hi audience bahut selective ho gayi hai aur Hindi film-going audience universe shrink ho raha hai.

### What the reports say
- 75% cinemagoers ne kaha ki cinema jane ki mukhya chinta content ki quality hai, aur 55% ne bhi yehi kaha. [E3]
- 81% cinemagoers ne maana ki streaming release theatrical release ke aath hafton ke andar hota hai, 34% chhote streaming window ke liye intezaar karne ko taiyaar hain, aur 53% ne pichle teen mahine mein ek ya ek se zyada film ka streaming release ke liye intezaar kiya. [E3]
- Shehri Bharatiyon se pucha gaya ki 2022 ki badi Bollywood filman jaise Laal Singh Chaddha, Raksha Bandhan aur Shamshera kyun fail hui. [E6]
- 49% ne mool script ki kami, 41% ne kharab casting ya nepotism aur 31% ne mehengi tickets ko wajah bataya. [E6]
- Film ko reject karne ki top wajah ye thi ki usme mool ya aakarshak content nahi tha (42%). [E6]
- Box office theek dikhta hai kyunki kuch filman behtar perform karti hain, lekin Hindi film-going audience universe vastav mein shrink ho raha hai. [E8]
- Audience apne theatre visits ke baare mein bahut selective ho chuke hain. [E8]
- COVID lockdown aur streaming ki growth ne is audience change ko uske tipping point tak accelerate kar diya. [E8]

### Creative hypotheses (ideas to test, not facts)
- Ek aisi kahani jisme ek chhote sheher ka filmmaker apni mool kahani ke saath theatre wapas lane ki koshish karta hai, jabki bade studios mehngi tickets aur purane formula par dhyan dete hain. [E3] [E6]
  - *How to test:* Idea ka ek 2 minute ka teaser YouTube par release karein aur comments aur share se maapein ki log mool content ki maang kar rahe hain ya nahi.
- Ek series jisme do dost ek film dekhne theatre jaate hain lekin ticket ki keemat aur OTT intezaar ke beech uljh jate hain, jo aaj ke audience ke faisle ko dikhaye. [E3] [E6] [E8]
  - *How to test:* Idea ka pitch 20-30 college students ko sunayein aur unse poochein ki ve theatre jayenge ya OTT ka intezaar karenge, aur jawab note karein.
- Ek drama jisse pata chale ki COVID ke baad kaise logon ki film dekhne ki aadat badli aur ve ab sirf select filman hi theatre mein dekhna pasand karte hain. [E8]
  - *How to test:* Idea ka ek short reel Instagram par post karein aur views, likes aur comments se audience ki ruchi check karein.

### Gaps in the evidence
- Snippets mein ye nahi bataya gaya ki ticket ki keemat ka asar kitna hai, sivaye E6.7 ke 31% ke zikr ke.
- Piracy ka asar theatre jaane par wahan nahi diya gaya, bhale hi E3 mein piracy ka zikr ho.
- Snippets mein kisi specific demographic ya region ka data nahi hai jisse pata chale ki kaun kam theatre ja raha hai.

### Sources
- **[E3]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E6]** Content is a bigger reason than cast for movie buffs to watch a film in a theatre, YouGov India (2022), page 1 (article). [link](https://yougov.com/articles/44819-content-bigger-reason-cast-movie-buffs-watch-film-)
- **[E8]** Hindi cinema's moment of reckoning, Ormax Media (2022), page 1 (article). [link](https://www.ormaxmedia.com/insights/stories/hindi-cinemas-moment-of-reckoning.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% that year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E2]

### Sources
- **[E2]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

भारत में ऑनलाइन वीडियो देखने वाले कुल 547.3 मिलियन (54.73 करोड़) लोग हैं।

### What the reports say
- रिपोर्ट के अनुसार, भारत का OTT दर्शक ब्रह्मांड, जिसे पिछले एक महीने में कम से कम एक बार डिजिटल वीडियो देखने वाले के रूप में परिभाषित किया गया है, अब 547.3 मिलियन (या 54.73 करोड़) लोगों पर है। [E9]

### Creative hypotheses (ideas to test, not facts)
- एक छोटे शहर की कहानी जहां एक परिवार का पहला स्मार्टफोन खरीदना और मुफ्त ऑनलाइन वीडियो देखना उनके दैनिक जीवन को कैसे बदल देता है। [E9]
  - *How to test:* एक छोटे शहर में 10-15 परिवारों का सर्वेक्षण करें कि वे किस प्लेटफॉर्म पर मुफ्त वीडियो देखते हैं और यह उनकी दिनचर्या को कैसे प्रभावित करता है।
- एक वेब सीरीज का विचार जो मुफ्त वीडियो प्लेटफॉर्म पर कंटेंट बनाने वाले युवा क्रिएटर्स के संघर्ष और सफलता पर केंद्रित हो। [E9]
  - *How to test:* यूट्यूब और सोशल मीडिया पर सक्रिय 5-10 नए कंटेंट क्रिएटर्स से उनके दर्शकों की संख्या और कमाई के बारे में बातचीत करें।
- ग्रामीण भारत में डिजिटल वीडियो देखने के बढ़ते चलन पर एक डॉक्यूमेंट्री, जो दिखाए कि इंटरनेट पहुंच कैसे मनोरंजन की आदतों को बदल रही है। [E9]
  - *How to test:* किसी एक गांव में जाकर वहां के निवासियों से पूछें कि वे ऑनलाइन वीडियो कहां और कितनी बार देखते हैं।

### Gaps in the evidence
- रिपोर्ट में यह नहीं बताया गया है कि ये आंकड़े किस वर्ष के हैं या किन विशिष्ट प्लेटफॉर्मों पर वीडियो देखे जाते हैं।

### Sources
- **[E9]** A rise in AVOD audience fuels India's OTT growth, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/a-rise-in-avod-audience-fuels-indias-ott-growth.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.6.0 · prompt answer-v7</sub>

---
