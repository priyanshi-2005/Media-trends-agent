# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "13/15",
 "same_facts": 14,
 "average_fact_overlap": 0.94,
 "repeatable": 14,
 "same_wording": 1,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 28.5 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 48.6 |
| q03 | answered | True | True | True | 1.0 | True | True | 0 | 28.8 |
| q04 | answered | True | True | True | 1.0 | True | True | 0 | 36.8 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 40.6 |
| q06 | answered | True | True | False | 0.33 | False | True | 0 | 21.2 |
| q07 | answered | True | False | True | 1.0 | True | True | 0 | 24.7 |
| q08 | answered | True | True | True | 1.0 | True | True | 0 | 39.1 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 42.5 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 46.3 |
| q11 | answered | True | True | False | 0.71 | False | True | 0 | 36.0 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 26.0 |
| q13 | partial | True | False | True | 1.0 | True | True | 1 | 74.2 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 5.3 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 14.3 |
| q16 | answered | True | True | True | 1.0 | True | True | 0 | 41.7 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a coming-of-age Hindi film targeting viewers aged 15-30, since they drive the majority of box office revenue. [E1]
  - *How to test:* Release a short teaser on YouTube and Instagram and track engagement from users under 30.
- Create a series with a strong opening-day hook to capture the 70% first-day box office share from young audiences. [E1]
  - *How to test:* Run a small social media campaign and measure first-week ticket pre-sales from the 15-30 age group.

### Gaps in the evidence
- The snippets do not provide a breakdown of the under-30 audience by specific age brackets, gender, or region.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram, and online ticketing apps as the top three sources, followed by in-theatre advertising; BookMyShow leads ticketing app recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a short film or series trailer campaign that releases first on YouTube and Instagram, then runs in-theatre ads to capture audiences across the top discovery sources. [E1]
  - *How to test:* Run identical teaser content on YouTube, Instagram, and in-theatre screens for two weeks, then survey theatre-goers on which platform they first saw it.
- Partner with BookMyShow for prominent app placement and push notifications when promoting a new Hindi film, since it has the highest recall among ticketing apps. [E1]
  - *How to test:* Book a featured slot on BookMyShow for a film's opening week and compare ticket sales against a similar film without app placement.
- Design a social-first marketing strategy using meme-worthy moments from the film, encouraging audiences to share content on Instagram and YouTube after watching. [E1]
  - *How to test:* Release three meme templates tied to the film before launch and track shares and mentions on Instagram and YouTube over one month.

### Gaps in the evidence
- The snippets do not provide the percentage of audiences who use each marketing source.
- The snippets do not compare the relative effectiveness or conversion rates of different sources.
- The snippets do not cover non-digital or offline discovery methods beyond in-theatre advertising.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Overpriced food and beverages at theatres is the biggest barrier to more frequent movie-going, ahead of ticket prices, while other deterrents include streaming at home, preferring to stay home, cost, and a lack of films worth visiting for.

### What the reports say
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E2]
- The reasons were that they can stream films (44%), prefer to stay at home (42%), find it too expensive (32%) and see no films worth the visit (32%). [E19]

### Creative hypotheses (ideas to test, not facts)
- A comedy-drama about a group of friends who sneak homemade snacks into a theatre because F&B prices are too high, turning their outing into a heist-style mission. [E2]
  - *How to test:* Post a short concept video on Instagram and YouTube asking viewers if they would watch a film about beating high theatre snack prices, and track likes, comments and shares.
- A romantic thriller set inside a multiplex where the high cost of tickets and food creates tension between a couple on a tight budget. [E2] [E19]
  - *How to test:* Create a one-page pitch and share it with a small writers’ group or on a screenwriting forum to gauge interest and feedback.
- A slice-of-life series following different urban Indians who choose streaming or staying home over theatres, exploring the personal reasons behind each skipped cinema visit. [E19]
  - *How to test:* Run a poll on X or Instagram Stories asking followers which reason—streaming, staying home, cost, or no good films—keeps them from theatres most often.

### Gaps in the evidence
- Whether specific demographic groups (age, gender, city tier) cite different barriers.
- Whether the barriers differ for Hindi films specifically versus all films.
- What would make people return to theatres more often.

### Sources
- **[E2]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E19]** Seven in ten urban Indians go to the cinema less often than before the pandemic, YouGov India (2022), page 1 (article). [link](https://yougov.com/articles/44094-seven-ten-urban-indians-claim-their-frequency-goin)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience reached 664.9 million in 2026, growing 11% from 601.2 million in 2025.

### What the reports say
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E1]
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025. [E2]

### Creative hypotheses (ideas to test, not facts)
- A family drama about a household in a tier-2 city where multiple generations share one smartphone to watch online videos, reflecting the scale of India's monthly OTT audience. [E1] [E2]
  - *How to test:* Post a short scene or logline on a writers' forum and ask readers if the family-sharing setup feels authentic to their own viewing habits.
- A comedy series set in a small-town internet cafe where neighbors gather to stream content together, capturing the growth of India's digital video universe. [E1] [E2]
  - *How to test:* Run a poll among local college students asking how often they watch online videos in shared public spaces versus alone at home.
- A romance between two people who meet through comments on the same regional-language OTT show, set against the backdrop of 664.9 million Indian viewers. [E1] [E2]
  - *How to test:* Create a one-minute teaser and measure engagement (likes, shares, comments) on a short-video platform popular in India.

### Gaps in the evidence
- The snippets do not provide historical OTT audience figures before 2025, so longer-term growth trends cannot be shown.
- The snippets do not break down the audience by age, gender, region, or language, which could inform more targeted story settings.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the 2023 Cine Sense report and the 2026 TOBAR report divide Hindi film-goers into five segments based on movie-going behaviour and content taste, covering 21.6 million film-goers in 2023 and 28.5 million regular theatregoers in 2026.

### What the reports say
- The Ormax Bollywood Audience Report (TOBAR) 2026 classifies 28.5 Million regular Hindi theatregoers in India into five segments, based on their movie-going behaviour and content taste. [E1]
- The Hindi edition of Ormax Cine Sense: 2023 classifies 21.6 Million (2.2 Cr) Hindi film-goers in India into five segments, based on their movie-going behaviour and content taste. [E13]

### Creative hypotheses (ideas to test, not facts)
- Write a five-character ensemble drama where each character represents one of the five Hindi film-goer segments, showing how their different movie-going behaviours and content tastes shape their lives. [E1] [E13]
  - *How to test:* Post a short character concept on a writers' forum and ask readers whether the five segments feel distinct and relatable.
- Create a series of five short films, each tailored to one segment's content taste and movie-going behaviour, then compare audience response. [E1] [E13]
  - *How to test:* Release the shorts on a free video platform and track which segment's film gets the most views and completions.
- Develop a comedy about a multiplex that tries to serve all five types of Hindi film-goers at once, with each segment demanding a different kind of experience. [E1] [E13]
  - *How to test:* Pitch the premise to a small group of regular cinema-goers and note which conflicts they find most believable.

### Gaps in the evidence
- The specific names and defining traits of the five segments are not provided in the chosen snippets.
- The snippets do not explain how the five segments differ from each other or how they have changed between 2023 and 2026.

### Sources
- **[E1]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)
- **[E13]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, falling to 7% in 2025.

### What the reports say
- Dependence on dubbed South films dropped from 31% in 2024 to just 7% in 2025. [E1]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E8]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker who built a career remaking South Indian hits must reinvent his craft when dubbed versions lose their box office dominance. [E1] [E8]
  - *How to test:* Post a one-minute concept teaser on social media and track comments and shares from Hindi-film audiences over one week.
- A small-town cinema owner who relied on dubbed South blockbusters faces a crisis as audiences switch to original Hindi films. [E1] [E8]
  - *How to test:* Interview five single-screen theatre owners in one town about their 2024 versus 2025 dubbed-film footfalls.
- A dubbing artist who voiced South Indian stars for Hindi releases struggles to stay relevant as demand for dubbed content collapses. [E1] [E8]
  - *How to test:* Run a short poll among Hindi-film viewers asking whether they prefer original Hindi films or dubbed South Indian films.

### Gaps in the evidence
- The snippets do not provide absolute rupee amounts contributed by dubbed South Indian films in either year.

### Sources
- **[E1]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E8]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Action Crime Thriller dominates Hindi fiction originals on OTT at 43%, followed by Human Drama at 26%, Feel Good at 20%, and Gen Z at 11%.

### What the reports say
- About 43% of Hindi fiction originals on OTT fall within the ACT (Action Crime Thriller) genre cluster, with Human Drama (26%), Feel Good (20%), and Gen Z (11%) making up the remainder. [E10]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi streaming original that blends Action Crime Thriller with Human Drama to capture the two largest genre clusters. [E10]
  - *How to test:* Draft a one-page pitch combining ACT and Human Drama elements and share it with a small group of Hindi OTT viewers to gauge interest.
- Develop a Feel Good series aimed at the 20% audience segment that is underserved compared to ACT and Human Drama. [E10]
  - *How to test:* Create a short Feel Good pilot script and run a low-cost social media poll among Hindi-speaking viewers to measure response.
- Create a Gen Z-focused original targeting the 11% slice of Hindi fiction originals on OTT. [E10]
  - *How to test:* Produce a short Gen Z-themed video and track engagement from young Hindi-speaking audiences on a free video platform.

### Gaps in the evidence
- The snippets do not cover non-fiction Hindi originals or originals in languages other than Hindi.

### Sources
- **[E10]** Streaming has a new bias: The male lead, Ormax Media (2025), page 1 (article). [link](https://www.ormaxmedia.com/insights/stories/streaming-has-a-new-bias-the-male-lead.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical-format series of 60 to 100 episodes, each running 30 to 120 seconds, and they reached 73.2 million viewers in India in less than a year.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E17]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E20]

### Creative hypotheses (ideas to test, not facts)
- Create a Hindi micro drama about family drama with 100 episodes of 30 to 120 seconds each, targeting mobile-first viewers who do not use streamers or TV. [E17] [E20]
  - *How to test:* Release the series on a mobile app and measure whether it attracts viewers within the 73.2 million micro drama audience by monitoring downloads and episode completions.
- Write a 90-second vertical micro drama series in Hindi about a small-town romance, releasing one episode daily for 60 days. [E20]
  - *How to test:* Publish the first five episodes on a short-video app and track views, completion rate, and audience comments over two weeks.
- Develop a regional-language micro drama in Hindi that offers crisper storytelling than long-form TV, aimed at the growing short-form video audience. [E20]
  - *How to test:* Produce a pilot episode, share it on social media, and compare watch time and shares against a standard long-form clip.

### Gaps in the evidence
- The snippets do not define the term 'micro drama' beyond describing its format and audience size.
- The snippets do not provide demographic details of the 73.2 million viewers.
- The snippets do not state how many of the 73.2 million viewers are active or paying users.

### Sources
- **[E17]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E20]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers are most influenced by reviews from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while AI-driven recommendation engines account for up to 80% of viewing decisions on major platforms.

### What the reports say
- 18% of viewers make selections based on the actors involved. [E5]
- AI-driven recommendation engines are responsible for up to 80% of viewing decisions on major OTT platforms. [E6]
- Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E10]
- Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E10]

### Creative hypotheses (ideas to test, not facts)
- A family drama about a household that argues over what to watch each night, with each member relying on a different discovery method—one on influencer reels, one on algorithm suggestions, and one on a favorite actor's name. [E5] [E6] [E10]
  - *How to test:* Post a short concept video on social media and track comments from viewers saying which character's discovery habit matches their own.
- A romantic comedy where two strangers keep seeing the same show recommended by the OTT algorithm, eventually bonding over their shared watch history. [E6] [E10]
  - *How to test:* Create a one-page script excerpt and ask a few potential viewers if the algorithm-driven meet-cute feels relatable to their own OTT experience.
- A thriller in which a small-town director's new series gains viewers only after a popular influencer recommends it, showing how word-of-mouth can overtake platform algorithms. [E10]
  - *How to test:* Run a poll among a writer's circle asking whether they would watch an unknown show based solely on an influencer's recommendation versus a platform suggestion.

### Gaps in the evidence
- The snippets do not specify the age groups, regions, or devices used by viewers when making these decisions.
- They do not explain how viewers combine multiple factors when choosing content.
- They do not cover the role of subscription cost or free trials in selection decisions.

### Sources
- **[E5]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E6]** Press Play: India's OTT Story Goes Global, Primus Partners with Rolling Stone India and Amazon Web Services (2025), page 24. [link](https://primuspartners.in/docs/documents/Press%20Play%20Indias%20OTT%20Story%20Goes%20Global.pdf#page=24)
- **[E10]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Most Hindi film theatre-goers watch with friends, siblings, or a spouse/partner, with friends/siblings being the single largest group at 49%.

### What the reports say
- According to the 2024 report, Spouse/Partner 24%; Friends/Siblings 49%; Entire Family 18%; Alone 9%. [E8]
- According to the 2024 report, 73% of the audience preferring to watch films with either friends, siblings or spouse/partners. [E8]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings plan a spontaneous trip to the theatre to watch a new Hindi film, highlighting the social excitement of shared viewing. [E8]
  - *How to test:* Post a short social media poll asking followers who they usually go to the cinema with and compare the results to the 49% friends/siblings figure.
- Develop a story about a couple whose relationship evolves through weekly Friday-night movie dates at the local theatre. [E8]
  - *How to test:* Share a one-paragraph synopsis with a small writers' group and ask if the premise feels relatable to their own cinema-going habits.
- Create a short film contrasting a loud, fun family outing at the movies with a quiet solo viewing experience to explore different accompaniment moods. [E8]
  - *How to test:* Show a 30-second teaser to ten people and ask which accompaniment scenario they personally identify with most.

### Gaps in the evidence
- The snippets do not break down accompaniment by age group, gender, region, or film genre.
- They do not explain why people choose specific companions or how accompaniment has changed over time.

### Sources
- **[E8]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 4 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=4)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Connected TV is shifting streaming from a solo, mobile habit toward a shared, family-centered experience, with most CTV viewers watching together and spending significantly more time on the big screen than on a phone.

### What the reports say
- On connected TV, 66% of viewers watch together with others, and 70% live with their family. [E5]
- On average 3.1 people watch one screen together. [E5]
- People watch JioHotstar on a connected TV for more than 100 minutes a day, 1.5 times as long as on a mobile phone. [E5]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E6]
- The 43-57 solo vs. collective division changes to 34-66 for the audiences who use Connected TVs. [E7]
- Television is dominantly watched collectively, forming a family ritual. [E9]

### Creative hypotheses (ideas to test, not facts)
- A family drama series set in a multigenerational Indian household where the connected TV becomes the new hearth, with episodes built around shared viewing moments and intergenerational debates over what to watch. [E5] [E6]
  - *How to test:* Run a low-cost focus group with 6-8 families in one metro city; show a 10-minute pilot clip on a TV and observe whether they naturally gather, comment, and stay for the full clip versus watching on phones separately.
- A limited series or film about a couple rediscovering conversation through nightly connected TV viewing, contrasting their earlier isolated smartphone streaming with the longer, collective sessions the data shows. [E5] [E7]
  - *How to test:* Post a short scene on social media and track comments from viewers tagging family members they would watch with, plus completion rate on TV versus mobile uploads.
- An interactive family game-show format designed for the big screen, where 3.1 average co-viewers can play together using their phones as controllers while the main action runs on the connected TV. [E5] [E6]
  - *How to test:* Build a simple web-based prototype and test it with 3-4 households, measuring how many people join per screen and how long they stay engaged.

### Gaps in the evidence
- The snippets do not cover rural connected TV co-viewing patterns in detail.
- They do not specify which genres or content types families prefer to watch together on connected TV.
- They do not address how connected TV affects children's viewing habits specifically.
- They do not compare connected TV collective viewing with linear TV collective viewing beyond the general ritual observation.

### Sources
- **[E5]** Connected TV Playbook (press release), JioStar and Ipsos (2025), page 1 (article). [link](https://cdn.jiostar.com/jiostar/wp-content/uploads/2025/08/JIOSTAR-LAUNCHES-CONNECTED-TV-PLAYBOOK-TO-DECODE-INDIAS-PREMIUM-LIVING-ROOM-AUDIENCES.pdf#page=1)
- **[E6]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)
- **[E7]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E9]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E1]

### Creative hypotheses (ideas to test, not facts)
- 30 वर्ष से कम उम्र के दर्शकों के लिए एक हिंदी फिल्म बनाएं और रिलीज के पहले दिन उनकी प्रतिक्रिया पर ध्यान दें। [E1]
  - *How to test:* एक छोटे बजट की हिंदी फिल्म बनाएं, युवा दर्शकों को लक्षित करके रिलीज करें और पहले दिन के बॉक्स ऑफिस आंकड़ों की तुलना करें।
- यूट्यूब, इंस्टाग्राम और ऑनलाइन टिकटिंग ऐप्स के माध्यम से युवा दर्शकों के लिए फिल्म का प्रचार करें। [E1]
  - *How to test:* डिजिटल प्लेटफॉर्म पर एक प्रचार अभियान चलाएं और टिकट बुकिंग के स्रोतों का विश्लेषण करें।

### Gaps in the evidence
- रिपोर्ट में 30 वर्ष से कम उम्र के दर्शकों के भीतर विभिन्न आयु समूहों का अलग-अलग विवरण नहीं दिया गया है।

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=False · same_facts=True · repeatable=True · withheld=1

**Status: Partly answered**

Cinema screens kam ho rahe hain aur bahut se ilakon mein screen nahi hain, jabki content ki kharab quality, streaming par jaldi uplabdhta aur piracy logon ko theatre jaane se rok rahe hain.

### What the reports say
- Bharat ke lagbhag 19,000 pin codes mein se 16,350 ke paas koi cinema screen nahi hai. [E1]
- Bharat mein janasankhya ke prati screen ki sankhya 2018 mein 7.6 thi, jo gir kar 2024 mein 6.8 ho gayi hai. [E1]
- 75% cinema jaane walon ne kaha ki cinema jane ki mukhya chinta film ki content ki quality hai, jabki 55% ne isse sambandhit chinta jatai. [E1]
- 81% cinema jaane walon ka maanna tha ki streaming release theatrical release ke aath hafton ke bhitar hoti hai, 34% chhote streaming window ki sthiti mein intezar karne ko taiyar hain, aur 53% ne pichle teen mahine mein ek ya adhik filmon ke streaming par release hone ka intezar kiya hai. [E1]
- 75% media consumers ne kaha ki ve pirated sources se content access karte hain, jabki 51% media consumers pirated sources se content access karte hain. [E1]

### Creative hypotheses (ideas to test, not facts)
- Ek chhote sheher ki kahani jahan sabse nikat cinema bahut door hai aur parivaar ko film dekhne ke liye lambi yatra karni padti hai, jo access ki kami ko dikhaye. [E1]
  - *How to test:* Ek chhote sheher ke 20 logon ka saral survey karein ki unke sabse nikat cinema kitne door hai aur ve kitni baar theatre jaate hain.
- Ek aisi film ki script jisme nayak content ki kharab quality se pareshan ho kar theatre jaana chhod deta hai aur phir apni kahani khud banata hai. [E1]
  - *How to test:* Target audience ke 15 logon ko script ka ek chhota saar sunayein aur poochein ki kya ve is samasya se jud paate hain.
- Ek series jisme ek mitra group naye film ke theatre release ke bajaye uske streaming par aane ka intezar karta hai, jo chhote digital window ki aadat ko ujagar kare. [E1]
  - *How to test:* College ke 10 doston ka group discussion karein ki ve naye film ke liye kitne din intezar kar sakte hain.

### Gaps in the evidence
- Snippets mein ye nahi bataya gaya ki ticket ki keemat, parking ya theatre ki safai jaise karan theatre jaane ko kaise prabhavit karte hain.
- Snippets mein ye nahi diya gaya ki ye data kis varsh ka hai ya kis varsh collect kiya gaya tha.

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)

<details><summary>1 claim(s) withheld by the citation checker</summary>

- INR 100 crore ya usse adhik kamane wali filmon ki sankhya 2019 mein 41 se gir kar 2024 mein 24 ho gayi hai. (numbers not found in cited pages: ['24'])

</details>

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% that year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a series profiling the sectors that drove the 9% growth in India's M&E industry in 2025. [E1]
  - *How to test:* Publish a short explainer video on the sector's growth and track audience engagement and comments.

### Gaps in the evidence
- The snippets do not provide a sector-by-sector breakdown of the INR2.78 trillion total for 2025.

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

2026 की रिपोर्ट के अनुसार, भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- 2026 में भारत का डिजिटल वीडियो यूनिवर्स 664.9 मिलियन उपयोगकर्ताओं का है। [E2]

### Creative hypotheses (ideas to test, not facts)
- एक ऐसी कहानी लिखें जो एक छोटे शहर के परिवार पर केंद्रित हो, जो पहली बार स्मार्टफोन पर ऑनलाइन वीडियो देखना शुरू करता है और कैसे यह उनकी दिनचर्या और रिश्तों को बदल देता है। [E2]
  - *How to test:* कहानी का एक छोटा अंश लिखें और इसे लक्षित दर्शकों के एक छोटे समूह के साथ साझा करके उनकी प्रतिक्रिया और भावनात्मक जुड़ाव का आकलन करें।
- एक वेब सीरीज़ का विचार विकसित करें जो भारत के विभिन्न क्षेत्रों में ऑनलाइन वीडियो देखने के बढ़ते चलन और इसके सामाजिक प्रभाव को दर्शाती हो। [E2]
  - *How to test:* सीरीज़ के कॉन्सेप्ट और पहले एपिसोड की रूपरेखा को कुछ संभावित दर्शकों के सामने प्रस्तुत करके उनकी रुचि जानें।
- एक डॉक्यूमेंट्री बनाएं जो दिखाए कि 664.9 मिलियन उपयोगकर्ताओं के विशाल दर्शक वर्ग ने भारतीय मनोरंजन उद्योग को कैसे प्रभावित किया है। [E2]
  - *How to test:* डॉक्यूमेंट्री का एक छोटा ट्रेलर बनाएं और इसे सोशल मीडिया पर साझा करके व्यूज और एंगेजमेंट मेट्रिक्स को ट्रैक करें।

### Gaps in the evidence
- रिपोर्ट में पिछले वर्षों के सटीक आंकड़े नहीं दिए गए हैं, केवल 2026 का आंकड़ा उपलब्ध है।
- उपयोगकर्ताओं के जनसांख्यिकीय विवरण जैसे आयु, लिंग या स्थान का विवरण नहीं दिया गया है।

### Sources
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.8.0 · prompt answer-v9</sub>

---
