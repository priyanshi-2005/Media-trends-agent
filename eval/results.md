# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "15/15",
 "same_facts": 15,
 "average_fact_overlap": 0.97,
 "repeatable": 15,
 "same_wording": 1,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 15.0 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 27.6 |
| q03 | answered | True | True | True | 1.0 | True | True | 0 | 23.4 |
| q04 | answered | True | True | True | 1.0 | True | True | 0 | 33.1 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 84.8 |
| q06 | answered | True | True | False | 0.5 | False | True | 0 | 28.7 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 19.8 |
| q08 | answered | True | True | True | 1.0 | True | True | 0 | 23.8 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 35.3 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 25.7 |
| q11 | answered | True | True | True | 1.0 | True | True | 0 | 23.2 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 30.6 |
| q13 | answered | True | True | True | 1.0 | True | True | 0 | 46.1 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 5.4 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 10.9 |
| q16 | answered | True | True | True | 1.0 | True | True | 0 | 33.8 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a coming-of-age Hindi film centered on college friends who plan their lives around first-day movie releases. [E1]
  - *How to test:* Post a short concept reel on Instagram and YouTube targeting 15-30 year olds and measure engagement and comments.
- Create a series about a young influencer whose meme reviews drive first-day box office for Hindi films. [E1]
  - *How to test:* Run a small poll among cinema-goers under 30 asking if social media memes influence their decision to watch a film on day one.
- Develop a marketing campaign for a Hindi film that uses only YouTube, Instagram, and online ticketing apps to reach under-30 audiences. [E1]
  - *How to test:* Launch a micro-budget digital-only campaign for a short film and track ticket sales by age group through the ticketing app.

### Gaps in the evidence
- The snippets do not provide the share of Hindi box office from audiences aged 30 and above.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram, and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about a young filmmaker who promotes their debut movie exclusively through YouTube and Instagram teasers, then watches ticket sales spike after BookMyShow features the film. [E1]
  - *How to test:* Release two identical micro-trailers for a short film—one promoted only on YouTube/Instagram and one with no digital push—and compare ticket clicks on BookMyShow over one week.
- A series following a theatre owner who relies on in-theatre advertising to attract audiences, only to discover that most viewers first heard about the films through Instagram and online ticketing apps. [E1]
  - *How to test:* Survey 30 theatre-goers after a screening asking where they first heard about the film, then rank the sources to see if digital beats in-theatre ads.
- A comedy about two rival ticketing apps, one with high recall and one struggling, competing for the attention of Hindi film audiences planning their next movie outing. [E1]
  - *How to test:* Run a small poll among 50 college students asking which ticketing app they remember first when booking a movie, and compare recall between BookMyShow and District.

### Gaps in the evidence
- The snippets do not provide the percentage of audiences who use each marketing source.
- The snippets do not cover non-digital sources such as television, newspapers, radio, or word of mouth.
- The snippets do not break down discovery sources by age group, gender, or region.
- The snippets do not indicate which source drives the most ticket purchases versus mere awareness.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

People go to theatres less often because it is costly and cumbersome, and overpriced food and beverages are the biggest barrier, even more than ticket prices.

### What the reports say
- Watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E2]
- Theatre-going turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E2]
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E5]

### Creative hypotheses (ideas to test, not facts)
- A comedy about a group of friends who spend more time coordinating showtimes, transport, and money than actually watching the film. [E2]
  - *How to test:* Post a short social-media poll asking Hindi-film audiences whether coordinating with friends or cost stops them from going to theatres more often.
- A drama set around a family that skips the movies because theatre snacks cost more than the tickets. [E5]
  - *How to test:* Run a small focus group of college students asking if they would visit theatres more often if F&B prices were halved.

### Gaps in the evidence
- Whether high ticket prices alone deter audiences when F&B is affordable.
- Whether the barriers differ by city tier, age group, or gender.

### Sources
- **[E2]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E5]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience grew from 423.8 million in 2022 to 664.9 million in 2026, with annual growth rates ranging from 9.9% to 20% across the period.

### What the reports say
- India's OTT universe grew by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E1]
- As per the report, India's OTT audience universe, defined as those who have watched a digital video at least once in the last one month, is now at 423.8 Million (or 42.38 Crore) people. [E2]
- The growth from 2021 to 2022 stands a healthy 20%, with 70.6 Million new audiences entering the universe. [E2]
- As per the report, India's OTT audience universe, defined as those who have watched digital videos at least once in the last one month, is now at 547.3 Million (or 54.73 Crore) people. [E4]
- The growth from 2023 to 2024 stands at 13.8%, which is comparable to the growth from 2022 to 2023 (13.5%). [E4]
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 601.2 million in 2025, i.e., a growth of 9.9% vis-a-vis 2024 [E5]

### Creative hypotheses (ideas to test, not facts)
- A multi-generational household argues over what to watch on their new connected TV, capturing the rapid CTV adoption that accompanied the universe reaching 664.9 million in 2026. [E1]
  - *How to test:* Create a short scene and track shares and completion rates on a short-video platform.
- A rural family discovers free streaming on a shared smartphone and becomes the first in their village to binge-watch regional series, reflecting the small-town and rural growth driving OTT expansion. [E2]
  - *How to test:* Post a 60-second concept video on regional social media groups and measure comment intent to watch such a story.
- A city dweller cancels paid streaming and switches to free YouTube and social media videos, mirroring the shift where AVOD growth alone expanded the universe while paid segments declined. [E4]
  - *How to test:* Run a poll among 50 urban viewers asking if they dropped a paid OTT subscription in the past year.

### Gaps in the evidence
- The snippets do not provide the 2021 audience base figure, only the 20% growth and 70.6 million new audiences from 2021 to 2022.
- They do not break down audience size by age, gender, language, or device beyond the general CTV figures mentioned in context.
- They do not explain the specific reasons behind year-to-year growth rate changes.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)
- **[E4]** A rise in AVOD audience fuels India's OTT growth, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/a-rise-in-avod-audience-fuels-indias-ott-growth.html)
- **[E5]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)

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
- Write a Hindi film script featuring five distinct audience archetypes as characters who debate which movie to watch together. [E1] [E2]
  - *How to test:* Post a short scene on social media and track which archetype viewers say they identify with most.
- Create a short series where each episode follows one of the five Hindi film-goer types choosing a theatre film. [E1] [E2]
  - *How to test:* Release the first episode on a free video platform and measure completion and comment engagement.
- Develop a quiz for Hindi cinema fans that matches them to one of the five movie-goer types. [E1] [E2]
  - *How to test:* Publish the quiz on a film community page and count shares and type distribution.

### Gaps in the evidence
- The names and defining traits of the five types are not provided in the chosen snippets.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but only 7% in 2025.

### What the reports say
- 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025. [E2]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E6]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker who built a career remaking South Indian hits must pivot to original storytelling after dubbed films lose their grip on the Hindi box office. [E2] [E6]
  - *How to test:* Post a one-line logline on a screenwriting forum and ask 20 Hindi-film fans whether they would watch it and why.
- A small-town cinema owner who relied on dubbed South blockbusters to fill seats faces a crisis when audiences suddenly demand original Hindi films. [E2] [E6]
  - *How to test:* Run a poll in a local movie-goers WhatsApp group asking how often they watch dubbed South films versus original Hindi films.
- A dubbing studio in Hyderabad that supplied Hindi versions of South films diversifies into producing original Hindi content as demand collapses. [E2] [E6]
  - *How to test:* Interview three dubbing artists or studio owners about whether they have noticed a drop in Hindi-dubbing work since 2024.

### Gaps in the evidence
- The absolute rupee value of dubbed South film contributions to Hindi box office in 2024 and 2025.
- Whether the 2024 figure of 31% applies to all of Hindi cinema’s collections or only to a subset.

### Sources
- **[E2]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E6]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding a 71% share of those launched in 2025.

### What the reports say
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E1]

### Creative hypotheses (ideas to test, not facts)
- Develop a fiction series for Indian streaming platforms, as fiction series account for 71% of originals launched in 2025. [E1]
  - *How to test:* Create a short pilot episode and measure audience engagement on a low-cost digital platform.
- Explore non-fiction formats for Indian streaming originals, since fiction series held 71% of the 2025 share, leaving a smaller portion for other genres. [E1]
  - *How to test:* Produce a short non-fiction pilot and compare its viewer response to a fiction pilot on social media.

### Gaps in the evidence
- The snippets do not identify specific genres within fiction series or provide data for years other than 2025.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical-format series of 60 to 100 episodes, each running 30 to 120 seconds, and they reached 73.2 million viewers in India in less than a year.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E2]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E8]

### Creative hypotheses (ideas to test, not facts)
- Create a romance or sitcom micro drama with 60 to 100 short episodes designed for high-frequency individual viewing moments. [E2] [E8]
  - *How to test:* Release a pilot batch of episodes and measure viewer growth against the 73.2 million micro drama audience benchmark.
- Write a 10-episode micro drama series in a regional Indian language, with each episode under two minutes, targeting mobile-first viewers. [E8]
  - *How to test:* Publish the series on a short-video app and track downloads and completion rates over four weeks.

### Gaps in the evidence
- The snippets do not define the exact audience demographics for micro dramas in India.
- They do not state how many of the 73.2 million viewers are active or repeat viewers versus one-time viewers.

### Sources
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E8]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers decide what to watch mainly through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while 18% choose based on actors.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E1]
- Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E2]
- Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E2]

### Creative hypotheses (ideas to test, not facts)
- A family drama about a group of relatives who gather every weekend to pick a show using a voting system based on actor loyalty, trailer hype, and influencer reels. [E1] [E2]
  - *How to test:* Post a short concept video on Instagram and YouTube asking viewers which selection factor—actor, trailer, or influencer recommendation—would make them watch a new family show, and track poll responses and comments.
- A thriller series set in a small Indian town where the plot hinges on a mysterious show whose popularity, IMDB rating, and adult content advisory drive curious viewers to binge it. [E2]
  - *How to test:* Create a mock landing page for the fictional show listing its popularity, IMDB score, and advisory, then run a small targeted ad to measure click-through intent.
- A rom-com about an aspiring influencer whose OTT recommendations help friends choose shows, until her own watchlist is dictated by personalized platform algorithms and director loyalty. [E2]
  - *How to test:* Run a WhatsApp or Telegram poll among a friend circle asking whether they trust influencer picks, platform recommendations, or director names more when choosing what to watch.

### Gaps in the evidence
- The snippets do not cover regional language preferences, subscription cost, device type, time of day, or viewing context (solo vs. group).
- They do not explain how these factors vary by age, gender, city tier, or platform.

### Sources
- **[E1]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The report collected accompaniment data for 24 post-pandemic Hindi films by asking theatre viewers to choose among four options: Friends/Siblings, Spouse/Partner, Entire Family, or Alone.

### What the reports say
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers, post release, where they were asked to pick one out of four options based on whom they went to the theatre to watch the film with. [E8]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, and Alone. [E8]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings debates which Hindi film to watch together in a theatre, highlighting how their individual tastes shape the group decision. [E8]
  - *How to test:* Post a short poll on social media asking Hindi film viewers whether they usually pick a film themselves or let friends/siblings decide, and compare responses.
- Develop a story about a couple navigating relationship tensions while watching a Hindi film as spouse/partner in a theatre, using the shared social experience as a backdrop. [E8]
  - *How to test:* Interview five couples who recently watched a Hindi film together in a theatre about what they discussed before and after the screening.
- Create a family drama centered on an entire family watching a Hindi film together in a theatre, exploring generational differences in reactions to the same scenes. [E8]
  - *How to test:* Observe or record reactions of family groups (parents with children) during a Hindi film screening and note which moments spark shared laughter or discussion.

### Gaps in the evidence
- The snippets do not state which of the four accompaniment options theatre viewers usually choose, so they do not answer who people usually watch Hindi films with in theatres.
- The snippets do not provide percentages, rankings, or any results from the accompaniment data collected for the 24 films.

### Sources
- **[E8]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Connected TV is shifting Indian families from solo to collective streaming, with two-thirds of CTV viewers watching with family, pushing SVOD platforms to make content and marketing more age- and family-inclusive.

### What the reports say
- For audiences who use Connected TVs, the solo versus collective division is 34-66. [E2]
- Within the existing SVOD audience base, growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies to make them more age and family-inclusive. [E4]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E5]

### Creative hypotheses (ideas to test, not facts)
- A family drama series built around a single Connected TV in a multigenerational home, where each episode centers on a different family member choosing what to watch together. [E2] [E5]
  - *How to test:* Post a short pilot scene on social media and track comments, shares, and completion rates from family groups versus solo viewers.
- A thriller in which a family's secrets are exposed through their shared Connected TV watch history and recommendations. [E2] [E5]
  - *How to test:* Create a teaser trailer and measure engagement from urban Indian audiences who identify as CTV users.
- A comedy about an SVOD platform that launches a 'family night' content bundle after realizing its viewers are watching together on Connected TVs. [E4] [E5]
  - *How to test:* Run a small survey with urban Indian SVOD subscribers asking if they would subscribe to a curated family-inclusive package.

### Gaps in the evidence
- How Connected TV viewing habits differ across age groups within families.
- Specific genres or content types that families prefer to watch together on Connected TVs.
- Whether co-viewing on Connected TVs is replacing linear TV or supplementing it.

### Sources
- **[E2]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E4]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E5]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E3]

### Creative hypotheses (ideas to test, not facts)
- 30 वर्ष से कम उम्र के दर्शकों के लिए एक हिंदी फिल्म बनाएं और रिलीज के पहले दिन उनके लिए विशेष ऑफर दें। [E3]
  - *How to test:* एक छोटे बजट की फिल्म बनाएं, युवा दर्शकों को लक्षित करके सोशल मीडिया पर प्रचार करें और पहले दिन की टिकट बिक्री का विश्लेषण करें।
- 15-30 वर्ष के दर्शकों को आकर्षित करने के लिए यूट्यूब, इंस्टाग्राम और ऑनलाइन टिकटिंग ऐप्स पर मार्केटिंग अभियान चलाएं। [E3]
  - *How to test:* एक छोटे प्रोमो वीडियो के साथ यूट्यूब और इंस्टाग्राम पर विज्ञापन चलाएं और टिकट बुकिंग में वृद्धि को मापें।

### Gaps in the evidence
- हिंदी बॉक्स ऑफिस में 30 वर्ष से कम उम्र के दर्शकों के हिस्से का क्षेत्रीय या भाषा-वार विवरण नहीं दिया गया है।

### Sources
- **[E3]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Log theatre kam jaate hain kyunki unki sabse badi chinta content ki quality hai, theatre jaana mehenga hai, aur 70% darshak maante hain ki Hindi films mein South aur Hollywood ki tulna mein originality ki kami hai.

### What the reports say
- 75% Cinemagoers indicated that the key 55% concern about going to cinema is quality of content [E2]
- Cinemagoers indicate the key concern about going to cinema is quality of content [E3]
- Outdoor entertainment, by its very nature, is a luxury item in the budget planning of most Indian families. [E5]
- A single trip to a theatre for a family of four can cost them most than annual subscription of three OTT apps. [E5]
- When asked about whether they felt that Hindi films lacked originality in comparison with South and Hollywood, 70% audience agreed with this statement, highlighting a core issue the Hindi film industry is currently facing - that of a dearth of original ideas that can capture the audience's imagination. [E6]

### Creative hypotheses (ideas to test, not facts)
- Ek multiplex manager ki kahani jo darshakon ki quality content ki chinta ko door karne ke liye sirf hit films ke bajaye alag-alag kishton ki chhoti aur acchi films screen karne ka prayas karta hai. [E2] [E3]
  - *How to test:* Ek chhote cinema hall ya community screening mein do alag-alag tarah ki films (ek badi hit aur ek chhoti content-driven film) dikhayein aur darshakon ka feedback lein.
- Ek chhote sheher ki family ki kahani jiske paas ek saal ke OTT subscription ke barabar paas ek baar theatre jaane ke paise hain, aur wo yeh decide karte hain ki kya dekhna zyada zaroori hai. [E5]
  - *How to test:* Ek local community group mein 10-15 parivaaron se poochein ki wo ek saal ke OTT subscription aur ek baar theatre jaane mein se kya chunenge aur kyun.
- Ek Bollywood screenwriter ki kahani jo South aur Hollywood films se inspired hokar original kahani likhne ki koshish karta hai kyunki 70% darshak Bollywood ki originality par sawal uthate hain. [E6]
  - *How to test:* Ek short script likhein aur 10-15 Hindi film darshakon ko dikha kar unse poochein ki kya unhe yeh South/Hollywood films se alag aur original lagta hai.

### Gaps in the evidence
- Theatre jaane ke baare mein darshakon ki umar, sheher-gaon ka vibhajan, aur ticket ki exact keemat jaise vivaran nahi diye gaye hain.
- Snippets mein yeh nahi bataya gaya ki darshak theatre ke bajaye kya khaas OTT content dekhna pasand karte hain.

### Sources
- **[E2]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E3]** The story of film exhibition in India 2025, EY (2025), page 8. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/pdf/ey-the-story-of-film-exhibition-in-india-2025.pdf#page=8)
- **[E5]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)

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

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% from the previous year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a documentary series tracing the growth of India's media and entertainment sector to INR2.78 trillion in 2025. [E1]
  - *How to test:* Publish a short teaser on social media and measure audience engagement and comments to gauge interest before producing the full series.

### Gaps in the evidence
- The snippets do not provide a breakdown of the INR2.78 trillion total by individual media segment for 2025.

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

2026 की रिपोर्ट के अनुसार, भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- भारत में ऑनलाइन वीडियो देखने वाले दर्शकों की संख्या 2025 में 601.2 मिलियन से बढ़कर 2026 में 664.9 मिलियन हो गई है। [E2]

### Creative hypotheses (ideas to test, not facts)
- एक ऐसी कहानी लिखें जो एक छोटे शहर के परिवार के इर्द-गिर्द घूमे, जो पहली बार अपने घर में इंटरनेट कनेक्शन लगवाकर ऑनलाइन वीडियो की दुनिया से जुड़ता है। [E2]
  - *How to test:* छोटे शहरों में रहने वाले उन परिवारों से बात करें जिन्होंने हाल ही में इंटरनेट कनेक्शन लगवाया है और जानें कि वे ऑनलाइन वीडियो का उपयोग कैसे करते हैं।
- एक सीरीज़ बनाएं जो भारत के 44 उन शहरों पर केंद्रित हो जहां दस लाख या उससे अधिक OTT दर्शक हैं, और दिखाए कि डिजिटल मनोरंजन वहां के लोगों के दैनिक जीवन को कैसे प्रभावित करता है। [E2]
  - *How to test:* इन 44 शहरों में से किसी एक शहर के स्थानीय लोगों का एक छोटा सर्वेक्षण करें ताकि उनके पसंदीदा ऑनलाइन वीडियो प्लेटफॉर्म और देखने की आदतों के बारे में जानकारी मिल सके।
- एक पात्र की कहानी तैयार करें जो मुफ्त ऑनलाइन वीडियो देखता है और देखता है कि कैसे डिजिटल कंटेंट उसकी आकांक्षाओं और जीवनशैली को बदलता है। [E2]
  - *How to test:* मुफ्त ऑनलाइन वीडियो देखने वाले दर्शकों के एक छोटे समूह से बात करें ताकि यह समझा जा सके कि यह कंटेंट उनके जीवन को कैसे प्रभावित करता है।

### Gaps in the evidence
- रिपोर्ट में यह स्पष्ट नहीं किया गया है कि 664.9 मिलियन दर्शकों में कितने लोग केवल मुफ्त वीडियो देखते हैं और कितने पेड़ सब्सक्रिप्शन लेते हैं।

### Sources
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v6</sub>

---
