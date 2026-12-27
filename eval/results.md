# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "14/15",
 "same_facts": 11,
 "average_fact_overlap": 0.78,
 "repeatable": 11,
 "same_wording": 1,
 "same_retrieval": 4,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | False | 0 | 28.8 |
| q02 | answered | True | True | True | 1.0 | True | False | 0 | 26.0 |
| q03 | answered | True | True | True | 1.0 | True | False | 0 | 22.2 |
| q04 | answered | True | True | True | 1.0 | True | False | 0 | 32.5 |
| q05 | answered | True | True | True | 1.0 | True | False | 0 | 25.4 |
| q06 | answered | True | True | False | 0.33 | False | True | 0 | 58.1 |
| q07 | answered | True | False | True | 1.0 | True | False | 0 | 23.2 |
| q08 | answered | True | True | True | 1.0 | True | True | 0 | 28.7 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 47.3 |
| q10 | answered | True | True | False | 0.5 | False | False | 0 | 31.5 |
| q11 | answered | True | True | False | 0.2 | False | False | 0 | 37.1 |
| q12 | answered | True | True | True | 1.0 | True | False | 0 | 20.3 |
| q13 | answered | True | True | True | 1.0 | True | True | 0 | 58.1 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | False | 0 | 9.1 |
| q15 | answered | True | True | False | 0.5 | False | False | 0 | 21.4 |
| q16 | answered | True | True | False | 0.0 | False | False | 0 | 50.8 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- A Hindi film about college friends who pool their pocket money to watch a new release every Friday, capturing the under-30 audience that drives more than half of box office revenue. [E1]
  - *How to test:* Post a short concept video on Instagram and YouTube targeting users aged 15-30 and measure likes, comments, and shares against a similar video about an older demographic.
- A thriller set on a film's opening day, where the first-day box office—70% of which comes from audiences below 30—depends on a group of teenagers sneaking into a sold-out show. [E1]
  - *How to test:* Run a poll on a film community forum asking respondents under 30 whether they would watch a movie centered on first-day theatrical hype.
- A romantic comedy built around meme culture, since 40% of audiences share film-related memes on social media after watching a film in theatre. [E1]
  - *How to test:* Create three meme templates based on the rom-com premise and track which one gets the most shares on Instagram among users below 30.

### Gaps in the evidence
- The snippets do not provide the share of Hindi box office from audiences under 30 broken down by year, genre, region, or language beyond Hindi.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about two rival ticketing-app employees who compete to promote the same Hindi film on YouTube and Instagram. [E1]
  - *How to test:* Post a 30-second teaser of the short film on YouTube and Instagram and track which platform gets more views and comments over one week.
- A web series set inside a multiplex where in-theatre ads and ticketing-app notifications drive the plot and character decisions. [E1]
  - *How to test:* Release a one-minute trailer on YouTube and Instagram and measure audience recall of the ticketing-app names mentioned through a short poll in the comments.
- A rom-com where the lead characters meet while arguing over which ticketing app to use to book seats for a Hindi film. [E1]
  - *How to test:* Create a short social-media clip featuring BookMyShow and District and run it as an Instagram Reel to see if viewers comment about their own app preference.

### Gaps in the evidence
- The snippets do not provide percentage breakdowns for each marketing source.
- The snippets do not cover non-digital discovery channels such as word of mouth, television, newspapers, or radio.
- The snippets do not indicate which source matters most to specific age groups, regions, or genders.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The biggest barrier preventing people from going to theatres more often to watch Hindi films is overpriced food and beverages, which is a bigger deterrent than high ticket prices.

### What the reports say
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about a group of friends who skip the theatre snack bar and bring their own homemade treats, leading to a humorous confrontation with theatre staff. [E1]
  - *How to test:* Post a 30-second teaser on Instagram and YouTube and measure likes, shares, and comments from Hindi-film audiences.
- A web series episode where a family plans a movie outing but decides to watch at home because the combined cost of tickets and F&B exceeds their budget. [E1]
  - *How to test:* Run a poll on a film community forum asking if F&B prices influence their theatre visits and compare responses.

### Gaps in the evidence
- The snippets do not provide demographic details of those most affected by F&B prices.
- The snippets do not mention other barriers such as travel time, film availability, or OTT competition.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience grew by 11% from 601.2 million in 2025 to 664.9 million in 2026.

### What the reports say
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025. [E1]
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E3]

### Creative hypotheses (ideas to test, not facts)
- A family drama about a household in a small town where the father buys a smart TV to watch online videos with his children, reflecting the growth of CTV audiences. [E1] [E3]
  - *How to test:* Post a short teaser of the family drama concept on social media and track engagement from users in tier-2 and tier-3 cities.
- A romantic comedy set across two different cities, both with OTT audiences of over one million, where the leads connect through their shared love of a specific streaming series. [E1] [E3]
  - *How to test:* Create a poll asking audiences which city-based streaming tropes they find most relatable.
- A thriller about a character who discovers a secret through a free online video, highlighting the reach of OTT to people who do not pay for subscriptions. [E1] [E3]
  - *How to test:* Release a 60-second vertical video pilot on a free video platform and measure completion rates.

### Gaps in the evidence
- The snippets do not provide historical growth rates prior to 2025, so the long-term growth trajectory cannot be determined.
- The snippets do not break down the audience by specific demographics such as age, gender, or region.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E3]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Ormax Cine Sense: 2023 divides 21.6 Million Hindi film-goers into five segments based on movie-going behaviour and content taste, defining regular Hindi theatrical audience as those aged 15 or above in Urban India who watched three or more Hindi films in a theatre in 2022.

### What the reports say
- The Hindi edition of Ormax Cine Sense: 2023 classifies 21.6 Million (2.2 Cr) Hindi film-goers in India into five segments, based on their movie-going behaviour and content taste. [E14]
- In the Hindi language report, 21.6 Million (2.1 Cr) regular Hindi theatrical audience (defined as those who watched 3+ Hindi films in a theatre in 2022, and are of the age 15 years or above, in Urban India) were classified into five segments. [E15]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven story following five friends, each representing one of the five Hindi film-goer segments, as they navigate their different movie-going habits and content tastes. [E14] [E15]
  - *How to test:* Post a short character sketch on a writers' forum and ask readers whether the five segments feel distinct and relatable.
- Develop a film-marketing pitch that tailors promotional materials to each of the five audience segments identified in the report. [E14] [E15]
  - *How to test:* Create two versions of a social-media poster for the same film, each aimed at a different segment, and compare engagement from a small target group.
- Create a web series episode set in a single-screen theatre where the plot is driven by the contrasting motivations of the five types of Hindi film-goers. [E14] [E15]
  - *How to test:* Write a one-page scene and ask five people who match different self-described movie-going habits to identify which character matches them.

### Gaps in the evidence
- The names and definitions of the five audience segments are not provided in the chosen snippets.
- The relative size of each segment is not included in the chosen snippets.

### Sources
- **[E14]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E15]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, falling to 7% in 2025.

### What the reports say
- Dependence on dubbed South films dropped from 31% in 2024 to just 7% in 2025. [E3]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E10]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker who built a career remaking South Indian hits must pivot to original stories after dubbed films lose their Hindi-box-office dominance. [E3] [E10]
  - *How to test:* Post a one-line logline on a screenwriting forum and ask 20 readers whether they would watch the film and why.
- A small-town cinema owner who relied on dubbed South blockbusters faces a revenue crisis when audiences switch to original Hindi films. [E3] [E10]
  - *How to test:* Interview three single-screen theatre owners in one town about how their ticket sales changed between 2024 and 2025.
- A dubbing artist who voiced South Indian stars for Hindi releases struggles to find work as the market for dubbed films shrinks. [E3] [E10]
  - *How to test:* Create a short casting call for Hindi dubbing roles and record how many responses it receives over one week.

### Gaps in the evidence
- The snippets do not provide absolute rupee amounts for dubbed South film contributions in either year.
- The snippets do not explain why the share of dubbed South films fell from 31% to 7%.

### Sources
- **[E3]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E10]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Action Crime Thriller dominates Hindi fiction originals on OTT at 43%, followed by Human Drama at 26%, Feel Good at 20%, and Gen Z at 11%.

### What the reports say
- About 43% of Hindi fiction originals on OTT fall within the ACT (Action Crime Thriller) genre cluster, with Human Drama (26%), Feel Good (20%), and Gen Z (11%) making up the remainder. [E5]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi streaming original that blends Action Crime Thriller with Human Drama to capture the two largest genre clusters. [E5]
  - *How to test:* Draft a pilot script and survey 30 target viewers on genre appeal and watch intent.
- Develop a Feel Good or Gen Z series with a male lead, since non-ACT genres are shifting toward male protagonists. [E5]
  - *How to test:* Create a short teaser and measure completion and share rates among 18-34 viewers on social media.

### Gaps in the evidence
- The snippets do not provide genre data for non-fiction Hindi streaming originals or for regional-language originals.

### Sources
- **[E5]** Streaming has a new bias: The male lead, Ormax Media (2025), page 1 (article). [link](https://www.ormaxmedia.com/insights/stories/streaming-has-a-new-bias-the-male-lead.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical-format series of 60 to 100 episodes, each running 30 to 120 seconds, and they reached 73.2 million viewers in India in less than a year.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E17]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E18]

### Creative hypotheses (ideas to test, not facts)
- Write a 10-episode micro drama in Hindi where each 60-second vertical episode ends on a cliffhanger, targeting mobile-first viewers who watch during short breaks. [E18]
  - *How to test:* Publish the episodes on a short-video app and track completion rates and shares over two weeks.
- Create a regional-language micro drama series with 60 to 100 short episodes to appeal to India's diverse linguistic audience. [E18]
  - *How to test:* Release a pilot in one regional language and measure downloads and viewer retention against a Hindi version.
- Develop a micro drama that complements an existing TV show or film rather than competing with it, offering a crisper vertical storytelling experience. [E18]
  - *How to test:* Launch a companion micro drama alongside a TV show and survey viewers on whether it enhances their engagement with the main property.

### Gaps in the evidence
- The snippets do not define the term 'micro drama' beyond describing its format and audience size.
- The snippets do not provide demographic details of the 73.2 million viewers.
- The snippets do not compare micro drama viewership to other OTT formats in India.

### Sources
- **[E17]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E18]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers decide what to watch through a mix of algorithmic personalization, social recommendations, and content attributes. Up to 80% of viewing decisions on major OTT platforms are driven by AI-driven recommendation engines, while 39% of viewers base their choices on recommendations from friends, family, and influencers; storyline (29%), promos (33%), overall popularity (19%), actors (18%), and genre (17%) also play significant roles.

### What the reports say
- AI-driven recommendation engines are responsible for up to 80% of viewing decisions on major OTT platforms. [E4]
- A substantial 39% of viewers base their content choices on recommendations from friends, family, and influencers. [E5]
- Factors influencing content selection on OTT (%): Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E5]
- Factors influencing content selection on OTT (%): Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E5]
- A notable 19% of viewers are driven by a show's overall popularity, a trend more evident among higher socio-economic classes, where content accessibility contributes to the challenge of excessive choice. [E9]
- The storyline and genre of a series are decisive factors for 29% and 17% of viewers, respectively. [E9]

### Creative hypotheses (ideas to test, not facts)
- A romantic comedy set in a Tier 2 city where two strangers bond over algorithm-recommended OTT content, highlighting how personalized platform suggestions drive up to 80% of viewing decisions. [E4] [E5]
  - *How to test:* Post a short teaser clip on YouTube and track whether viewers mention algorithm-driven discovery in the comments within two weeks.
- A limited series about a Mumbai-based influencer who becomes a trusted content validator for niche OTT shows, exploring how friend and influencer recommendations shape viewing decisions. [E5] [E9]
  - *How to test:* Run a small Instagram poll with 50 followers asking whether they have ever started watching a show because an influencer recommended it, and compare responses to the 39% figure.
- A workplace drama set during office lunch breaks where colleagues discuss trending web series, driven by FOMO and the desire to contribute to casual conversation about popular shows. [E5] [E9]
  - *How to test:* Conduct informal interviews with 10 office workers about whether they watch shows to join lunchtime conversations, and note how many cite popularity as a factor.

### Gaps in the evidence
- The snippets do not specify how these decision factors vary by age, gender, language, or region beyond a passing mention of higher socio-economic classes for popularity.
- They do not explain how viewers combine multiple factors when making a single viewing decision, or which factor tends to dominate when factors conflict.
- There is no data on how decision-making differs between free and paid OTT platforms, or between urban and rural viewers beyond Tier 1 and Tier 2 references.

### Sources
- **[E4]** Press Play: India's OTT Story Goes Global, Primus Partners with Rolling Stone India and Amazon Web Services (2025), page 24. [link](https://primuspartners.in/docs/documents/Press%20Play%20Indias%20OTT%20Story%20Goes%20Global.pdf#page=24)
- **[E5]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)
- **[E9]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 3. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=3)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

People usually watch Hindi films in theatres with friends or siblings, as this group accounts for nearly half of all theatre-goers.

### What the reports say
- According to the 2024 report, 49% of theatre-goers watched Hindi films with friends or siblings, 24% with a spouse or partner, 18% with their entire family, and 9% alone. [E13]

### Creative hypotheses (ideas to test, not facts)
- Write a comedy about a group of siblings who turn every Hindi film release into a weekly ritual, with each sibling playing a distinct role in the outing. [E13]
  - *How to test:* Post a short scene on social media and track comments from viewers who say they watch films with siblings.
- Develop a romance series where a couple meets at the theatre and their relationship grows through repeated film outings with friends. [E13]
  - *How to test:* Run a small poll among theatre-goers asking whether they would watch a series about couples meeting at the movies.
- Create a family drama centred on the minority of viewers who go to the theatre alone, exploring why they prefer solo viewing. [E13]
  - *How to test:* Interview a few solo theatre-goers outside a cinema to learn their reasons for watching alone.

### Gaps in the evidence
- The snippets do not break down accompaniment by age, gender, region, or film genre.

### Sources
- **[E13]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 4 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=4)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Connected TV is shifting family viewing toward long-form content, as larger screens encourage shared watching and significantly more time spent on OTT and linear TV compared to 2024.

### What the reports say
- Connected TV led to more long-form consumption. [E4]
- Absolute time spent on Connected TVs increased to 85 hours per month for OTT viewing and 8 hours for linear TV, which is almost double the 2024 numbers. [E4]
- Connected TV growth is driving higher long-form content consumption due to the larger screen experience on Connected TV. [E4]
- Connected TV growth results in more long-form content consumption. [E4]
- Connected TV growth results in more long-form content consumption due to a larger screen size. [E4]
- On connected TV, 66% of viewers watch together with others, and 70% live with their family. [E6]

### Creative hypotheses (ideas to test, not facts)
- A family drama series where different generations gather around a connected TV to watch long-form content together, exploring how the shared screen experience changes their relationships. [E4] [E6]
  - *How to test:* Create a short pilot scene of a family watching a show on a connected TV and survey 20 viewers on whether the shared-screen dynamic feels authentic and engaging.
- A thriller film designed specifically for the connected TV experience, utilizing the larger screen for visual detail and long-form storytelling to attract family groups. [E4]
  - *How to test:* Produce a 5-minute high-visual-detail opening sequence and test it with small family groups on a TV versus a mobile phone to compare engagement and watch time.
- A comedy series about a household where the connected TV becomes the central hub for family bonding, with each episode focusing on a different long-form show they watch together. [E4] [E6]
  - *How to test:* Develop a series bible and pitch it to a focus group of 10 families to gauge interest in a show centered around shared TV viewing.

### Gaps in the evidence
- The snippets do not specify which types of long-form content families prefer to watch together on connected TV.
- The snippets do not provide data on how connected TV viewing affects conflicts or decision-making within families regarding what to watch.

### Sources
- **[E4]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 38. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=38)
- **[E6]** Connected TV Playbook (press release), JioStar and Ipsos (2025), page 1 (article). [link](https://cdn.jiostar.com/jiostar/wp-content/uploads/2025/08/JIOSTAR-LAUNCHES-CONNECTED-TV-PLAYBOOK-TO-DECODE-INDIAS-PREMIUM-LIVING-ROOM-AUDIENCES.pdf#page=1)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E1]

### Creative hypotheses (ideas to test, not facts)
- 30 वर्ष से कम उम्र के दर्शकों के लिए एक हिंदी फिल्म बनाएं, जिसमें युवा विषय और भाषा हो। [E1]
  - *How to test:* एक छोटे बजट की पायलट फिल्म बनाएं और युवा दर्शकों के बीच एक स्थानीय सिनेमा में स्क्रीनिंग कराकर प्रतिक्रिया लें।
- फिल्म के पहले दिन के बॉक्स ऑफिस को बढ़ाने के लिए 15-30 वर्ष के दर्शकों को लक्षित करके मार्केटिंग अभियान चलाएं। [E1]
  - *How to test:* यूट्यूब और इंस्टाग्राम पर युवा दर्शकों के लिए एक छोटा प्रचार वीडियो जारी करें और टिकट बुकिंग में वृद्धि मापें।

### Gaps in the evidence
- यह नहीं बताया गया कि 30 वर्ष से कम उम्र के दर्शकों में किस आयु समूह का कितना हिस्सा है।

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences theatre kam jaate hain kyunki F&B aur ticket prices bahut zyada hain, content ki quality kharab hai, aur OTT jaise saste aur aasaan options available hain.

### What the reports say
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E2]
- 75% Cinemagoers indicated that the key 55% concern about going to cinema is quality of content [E3]
- 81 % cinemagoers believed streaming releases were within eight weeks of theatrical release 34 % are willing to wait if the streaming window was short 53 % had waited for one or more films to release on streaming platforms in the last three months [E3]
- It's turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E13]
- With a wide range of alternatives to watch movie content being available, including OTT and linear TV channels, there is very little incentive for an average Indian in the Hindi-speaking markets to visit a movie theatre. [E14]

### Creative hypotheses (ideas to test, not facts)
- Ek aisi kahani jahan ek middle-class parivaar cinema jaane ke liye paise bachata hai lekin theatre mein mehenga F&B dekh kar wapas aa jaata hai aur OTT par film dekhne ka faisla karta hai. [E2] [E13]
  - *How to test:* Ek chhota survey karein 20-30 logon se ki kya unhe theatre ka mehenga khana theatre jaane se rokte hai.
- Ek series jisme ek filmmaker apni film ki quality sudhaarne ki koshish karta hai kyunki darshak content ki kharab quality ki wajah se theatre nahi aa rahe. [E3]
  - *How to test:* Ek focus group banayein aur unse poochein ki kya achhi quality ki content unhe theatre le ja sakti hai.
- Ek drama jahan log theatre jaane ke bajaye OTT par film dekhne ka intezaar karte hain kyunki streaming release jaldi aa jaati hai. [E3]
  - *How to test:* Social media poll chalayein ki log kitne hafte OTT release ka intezaar kar sakte hain.

### Gaps in the evidence
- Kya ticket ki price bhi ek bada reason hai?
- Kya theatre ki saaf-safai aur seating bhi ek reason hai?

### Sources
- **[E2]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E3]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E13]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E14]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion (US$32 billion) in 2025, growing 9% or INR232 billion over the previous year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E3]
- The Indian M&E sector grew by INR232 billion to reach INR2.78 trillion (US$32 billion), exceeding India’s nominal GDP per-capita growth of 7.7%. [E3]

### Creative hypotheses (ideas to test, not facts)
- Produce a documentary series tracing how India's M&E sector expanded from INR2.553 trillion in 2024 to INR2.78 trillion in 2025, highlighting the segments that drove growth. [E3]
  - *How to test:* Publish a short teaser on social media and measure views, shares, and audience comments to gauge interest before committing to full production.
- Create a data-driven explainer video comparing the M&E sector's 9% growth in 2025 with India's nominal GDP per-capita growth of 7.7% to show the sector outpacing the broader economy. [E3]
  - *How to test:* Run the explainer as a paid social ad for one week and track click-through rate and watch time against a benchmark video.

### Gaps in the evidence
- The snippets do not provide a breakdown of the INR2.78 trillion total by individual media segment for 2025.

### Sources
- **[E3]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- भारत का डिजिटल वीडियो ब्रह्मांड 664.9 मिलियन उपयोगकर्ताओं का है। [E2]

### Creative hypotheses (ideas to test, not facts)
- एक कहानी लिखें जो 664.9 मिलियन दर्शकों के बीच एक छोटे शहर के पहले ऑनलाइन वीडियो निर्माता के संघर्ष और सफलता को दर्शाती हो। [E2]
  - *How to test:* कहानी का पहला अध्याय सोशल मीडिया पर पोस्ट करें और पाठकों की प्रतिक्रिया व शेयर संख्या देखें।
- एक वेब सीरीज़ बनाएं जो भारत के 45% ऑनलाइन वीडियो दर्शकों के जीवनशैली और मनोरंजन की आदतों पर आधारित हो। [E2]
  - *How to test:* पायलट एपिसोड का एक छोटा क्लिप यूट्यूब पर अपलोड करें और व्यूज तथा कमेंट्स को ट्रैक करें।
- एक डॉक्यूमेंट्री तैयार करें जो भारत में डिजिटल वीडियो क्रांति और 664.9 मिलियन उपयोगकर्ताओं के प्रभाव को दिखाए। [E2]
  - *How to test:* डॉक्यूमेंट्री का टीज़र स्थानीय कॉलेज के छात्रों को दिखाएं और उनकी रुचि का सर्वेक्षण करें।

### Gaps in the evidence
- स्निपेट में ऑनलाइन वीडियो देखने वालों का आयु-विवरण, लिंग-विवरण या क्षेत्रीय वितरण नहीं दिया गया है।

### Sources
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@58669cd2a00f · workflow 0.7.0 · prompt answer-v8</sub>

---
