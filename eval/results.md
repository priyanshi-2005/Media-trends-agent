# Evaluation summary

```
{
 "questions": 15,
 "errors": 0,
 "status_ok": 15,
 "retrieval_hit": "13/14",
 "same_facts": 13,
 "average_fact_overlap": 0.93,
 "repeatable": 14,
 "same_wording": 1,
 "same_retrieval": 15,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 19.8 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 25.2 |
| q03 | answered | True | True | True | 1.0 | True | True | 0 | 34.5 |
| q04 | answered | True | True | True | 1.0 | True | True | 0 | 36.3 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 21.5 |
| q06 | answered | True | True | True | 1.0 | True | True | 0 | 23.5 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 19.0 |
| q08 | answered | True | True | True | 1.0 | True | True | 0 | 38.8 |
| q09 | answered | True | True | False | 0.75 | True | True | 0 | 32.9 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 27.4 |
| q11 | answered | True | True | True | 1.0 | True | True | 0 | 33.0 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 25.1 |
| q13 | answered | True | False | False | 0.2 | False | True | 0 | 29.5 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 6.3 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 13.5 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to TOBAR 2026, 57% of Hindi box office revenue comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- A coming-of-age drama set in a college town where the entire plot revolves around a group of friends under 30 trying to save their local single-screen cinema from closing. [E1]
  - *How to test:* Post a short concept teaser on Instagram and YouTube targeting users aged 15-30 and measure engagement rates and comment sentiment.
- A thriller about a young influencer who uses social media memes to promote a small-budget Hindi film, driving first-day box office success. [E1]
  - *How to test:* Run a small-scale social media campaign for a mock film release using meme content and track ticket pre-sales or sign-ups from the under-30 demographic.
- A romantic comedy focusing on the generational gap in cinema-going habits, contrasting a teenager's digital-first movie experience with their parent's traditional theatre visits. [E1]
  - *How to test:* Conduct informal interviews with 10 people under 30 and 10 people over 30 about their movie-going preferences and barriers.

### Gaps in the evidence
- The snippet does not provide a breakdown of the under-30 audience by specific age brackets (e.g., 15-20 vs 20-30).
- The snippet does not specify how this share has changed over the report years 2022-2026.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about a young couple who discover a Hindi film through a YouTube trailer and an Instagram reel, then book tickets on BookMyShow, showing how digital discovery drives theatre visits. [E1]
  - *How to test:* Create two identical social-media posts for a mock film—one on YouTube and one on Instagram—track clicks to a BookMyShow-style booking page, and compare recall and conversion.
- A series set inside a multiplex where characters notice in-theatre ads after scrolling YouTube and Instagram, exploring how digital and theatre marketing work together to bring audiences in. [E1]
  - *How to test:* Run a small survey among college students asking which source—YouTube, Instagram, ticketing app, or in-theatre ad—first made them aware of a recent film they watched.
- A comedy sketch comparing BookMyShow and District app interfaces, highlighting why BookMyShow has higher recall among ticketing apps. [E1]
  - *How to test:* Show mock screenshots of both apps to a focus group and ask which app they remember more and why.

### Gaps in the evidence
- The snippets do not provide percentage breakdowns for each marketing source.
- They do not cover non-digital sources such as television, print, radio, or word of mouth.
- They do not specify how discovery varies by age, gender, region, or city tier.
- They do not address discovery for OTT or non-theatrical releases.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

People go to theatres less often because the process is socially and logistically cumbersome and expensive, with overpriced food and beverages acting as the largest barrier, even more than ticket prices.

### What the reports say
- Watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E2]
- Theatre-going turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E2]
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E5]

### Creative hypotheses (ideas to test, not facts)
- A short film about a group of friends who plan a theatre outing but keep delaying it because coordinating schedules, transport, and costs feels too exhausting compared to streaming at home. [E2]
  - *How to test:* Post a 30-second teaser of the short film on Instagram and YouTube Shorts targeting Hindi-speaking users aged 18-30, then measure completion rate, shares, and comments mentioning personal theatre-going friction.
- A social-media campaign showing side-by-side comparisons of the effort and cost of a theatre visit versus a home movie night, ending with a call to share personal barriers to cinema-going. [E2] [E5]
  - *How to test:* Run the campaign on Instagram and X for two weeks using a dedicated hashtag, then count user-generated posts, hashtag mentions, and sentiment around cost and effort barriers.
- A comedy series set outside a multiplex where characters debate whether to buy expensive popcorn and soda or skip snacks altogether, highlighting F&B prices as the main reason they rarely visit theatres. [E5]
  - *How to test:* Release the first episode on a free OTT platform and run a poll asking viewers if F&B prices stop them from going to theatres more often, tracking poll responses and watch time.

### Gaps in the evidence
- Whether specific film genres or star power can overcome these barriers
- How barriers differ by city tier, income group, or age beyond the under-30 box office share
- Whether discounted F&B or bundled tickets would actually increase visit frequency

### Sources
- **[E2]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E5]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's OTT audience grew from 423.8 million in 2022 to 664.9 million in 2026, with annual growth rates including 20% from 2021 to 2022, 13.5% from 2022 to 2023, 13.8% from 2023 to 2024, 9.9% from 2024 to 2025, and 11% from 2025 to 2026.

### What the reports say
- India's OTT universe has grown by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E1]
- As per the report, India's OTT audience universe, defined as those who have watched a digital video at least once in the last one month, is now at 423.8 Million (or 42.38 Crore) people. [E2]
- The growth from 2021 to 2022 stands a healthy 20%, with 70.6 Million new audiences entering the universe. [E2]
- As per the report, India's OTT audience universe, defined as those who have watched digital videos at least once in the last one month, is now at 547.3 Million (or 54.73 Crore) people. [E4]
- The growth from 2023 to 2024 stands at 13.8%, which is comparable to the growth from 2022 to 2023 (13.5%). [E4]
- The latest edition of The Ormax OTT Audience Report sizes India’s digital video universe at 601.2 million users. [E5]
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 601.2 million in 2025, i.e., a growth of 9.9% vis-a-vis 2024 [E5]

### Creative hypotheses (ideas to test, not facts)
- A thriller set in one of India's 44 cities with a million-plus OTT audience, where a mysterious streaming algorithm predicts residents' next moves. [E1] [E5]
  - *How to test:* Create a landing page with a trailer and email sign-up; promote via local influencer reels in two tier-2 cities and track conversion over 10 days.
- A rural family drama where a village's first smartphone introduces the community to free digital video, showing how small towns drive OTT growth while metros reach saturation. [E2] [E4]
  - *How to test:* Post a 60-second concept teaser on Instagram and YouTube Shorts targeting Hindi-speaking rural and small-town audiences; measure watch time, shares, and comment sentiment over one week.
- A comedy series about two cousins—one in a metro city with multiple paid subscriptions and one in a small town watching only free YouTube—debating what counts as 'real' entertainment. [E4] [E5]
  - *How to test:* Run a poll on X (Twitter) and a Hindi film forum asking viewers which cousin they relate to more; collect 200 responses in 48 hours.

### Gaps in the evidence
- The snippets do not provide the 2021 base audience size or the exact 2023 audience figure.
- They do not break down audience size by language, gender, age, or specific platform.
- No data is given on paid versus free audience composition for 2022, 2025, or 2026.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)
- **[E4]** A rise in AVOD audience fuels India's OTT growth, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/a-rise-in-avod-audience-fuels-indias-ott-growth.html)
- **[E5]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the Ormax Cine Sense 2023 report and the TOBAR 2026 report identify five types of Hindi movie-goers in India.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India, which have been defined in this article. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India, which have been defined in this article. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven story featuring five distinct Hindi film-goers, each representing one of the audience segments identified by Ormax. [E1] [E2]
  - *How to test:* Draft character sketches for the five types and share them with a small group of Hindi cinema fans to see if they recognize themselves or people they know.
- Create a series of short films where each episode targets one of the five Hindi movie-goer types with genre and content tailored to their taste. [E1] [E2]
  - *How to test:* Produce one pilot episode for a single segment and measure watch time and feedback from a targeted local audience.
- Develop a marketing campaign for a Hindi film that uses five different promotional messages, each designed to appeal to one of the five movie-goer types. [E1] [E2]
  - *How to test:* Run five small social-media ad sets with different messaging and compare click-through rates to see which resonates most.

### Gaps in the evidence
- The specific names and definitions of the five types of Hindi movie-goers are not provided in the chosen snippets.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but only 7% in 2025.

### What the reports say
- 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025. [E2]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E6]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker who built a career remaking South Indian hits struggles to find work as audiences turn exclusively to original Hindi stories. [E2] [E6]
  - *How to test:* Post a one-line logline on a screenwriting forum and ask 20 writers whether they would watch this film.
- A small-town cinema owner who survived by screening dubbed South blockbusters must reinvent his theatre for original Hindi releases. [E2] [E6]
  - *How to test:* Run a poll in a local cinema-owners WhatsApp group asking if they have seen a drop in demand for dubbed South films.
- A star from South Indian cinema tries to launch a Hindi-language original film after dubbed versions lose their box-office dominance. [E2] [E6]
  - *How to test:* Create a mock movie poster and measure engagement with a ₹500 Instagram ad targeted at Hindi-film fans.

### Gaps in the evidence
- Absolute rupee contribution of dubbed South films to Hindi box office in 2024 and 2025
- Total Hindi box office collections for 2024 and 2025

### Sources
- **[E2]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E6]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, holding about 70% of the share since 2022.

### What the reports say
- Since 2022, fiction series continue to be the dominant format, with about 70% share of OTT originals. [E2]

### Creative hypotheses (ideas to test, not facts)
- A Hindi-language fiction series set in a small town focusing on family drama and social conflict. [E2]
  - *How to test:* Post a short pilot script or concept pitch on a writer's forum and track engagement and feedback from Indian readers.
- A multi-season fiction series in Bengali exploring regional myths and contemporary urban life. [E2]
  - *How to test:* Create a mood board and character sketches, then share them on social media to gauge audience interest in Bengali fiction.
- An anthology fiction series featuring standalone stories across different Indian languages. [E2]
  - *How to test:* Write one 10-minute pilot episode and distribute it via a free short-video platform to measure viewership and completion rates.

### Gaps in the evidence
- The snippets do not specify which genres (e.g., thriller, romance, horror) dominate within fiction series.

### Sources
- **[E2]** Supply trends: Indian streaming originals in 2024, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2024.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical short-form series of 60 to 100 episodes, each 30 to 120 seconds long, and they reached 73.2 million viewers in India in under a year.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market. [E2]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E8]

### Creative hypotheses (ideas to test, not facts)
- Create a 60-episode micro drama in a regional Indian language about a family-run roadside dhaba, targeting viewers underserved by mainstream streamers. [E2] [E8]
  - *How to test:* Release a pilot episode on a short-video app and measure views, shares, and follower growth in the first 30 days.
- Write a 90-second vertical micro drama series about a small-town Hindi writer who discovers a mysterious typewriter that types tomorrow's news. [E8]
  - *How to test:* Publish the first three episodes on Instagram Reels and YouTube Shorts and track completion rates and comments over two weeks.
- Develop a micro drama anthology where each 30-to-120-second episode tells a standalone love story set in a different Indian city. [E8]
  - *How to test:* Post one episode daily for a week on WhatsApp Status and ask viewers to vote for their favorite city story via a simple poll.

### Gaps in the evidence
- The snippets do not define the exact demographic profile of the 73.2 million micro drama viewers.
- The snippets do not provide revenue, monetization, or average watch time data for micro dramas in India.

### Sources
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E8]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers decide what to watch primarily through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while 18% choose based on actors.

### What the reports say
- 18% of viewers make OTT content selections based on the actors involved. [E1]
- 39% of viewers base their content choices on recommendations from friends, family, and influencers. [E2]
- Factors influencing content selection on OTT (%): Reviews from friends/family/influencers 39; Promo (Video trailers, Ads) 33; Storyline 29; Overall popularity of the show 19; Actors 18; Number of episodes 18; Country of origin 17; Genre (Action/Thriller/Family/Historical, etc.) 17; Content advisory for Adults only / wider age group 15. [E2]
- Factors influencing content selection on OTT (%): Personalized recommendations from OTT platform 15; Continuation with previous season 15; Director / Production house 14; IMDB ratings 12; Show location Setting 12; Any other 2. [E2]

### Creative hypotheses (ideas to test, not facts)
- A family drama where a group of relatives argues over what to watch on OTT, with each member pushing a different factor like actor loyalty, trailer hype, or influencer suggestions. [E1] [E2]
  - *How to test:* Post a short scene on Instagram Reels and YouTube Shorts and measure comments, shares, and completion rate against a control clip.
- A thriller about an influencer whose OTT recommendations drive viewership, exploring the power of social influence in content discovery. [E2]
  - *How to test:* Run a small poll among 20-30 viewers asking if they would watch a show solely because an influencer recommended it.
- A comedy series centered on a production house whose brand name ('from the makers of') convinces viewers to watch regardless of plot, highlighting director and production house loyalty. [E2]
  - *How to test:* Create two identical trailer descriptions, one with a famous production house name and one without, and ask 30 people which they would watch.

### Gaps in the evidence
- The snippets do not cover regional language preferences, subscription cost, device type, time of day, or demographic breakdowns such as age, gender, or city tier.

### Sources
- **[E1]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The report treats theatre-going as a social experience and collected accompaniment data for 24 post-pandemic Hindi films, asking viewers whether they went with Friends/Siblings, Spouse/Partner, Entire Family, or Alone.

### What the reports say
- Theatre-going offers entertainment deeply rooted in the idea of social experience. [E8]
- Different social groups exist for audiences to partake in theatre-going with, and understanding the nature of social group for a particular film will help in developing a sharper marketing strategy for it. [E8]
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers, post release, where they were asked to pick one out of four options based on whom they went to the theatre to watch the film with. [E8]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, Alone. [E8]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings debates which Hindi film to watch together in a theatre, showing how the social outing itself drives the plot. [E8]
  - *How to test:* Draft a short script and ask a small group of theatre-goers whether the friend/sibling dynamic feels authentic to their own cinema outings.
- Develop a story centered on a couple watching a Hindi film as a date, using the spouse/partner accompaniment option to explore relationship dynamics in a theatre setting. [E8]
  - *How to test:* Create a one-page synopsis and interview a few couples about whether they choose films differently when watching as a pair versus with family.
- Create a family drama where the decision to watch a Hindi film together as an entire family becomes a source of conflict and bonding, reflecting the entire-family accompaniment category. [E8]
  - *How to test:* Outline the family conflict and test it with a focus group of parents and children to see if the theatre outing resonates as a shared family ritual.

### Gaps in the evidence
- The snippets do not provide the actual percentages or numbers of viewers who chose each accompaniment option.
- The snippets do not state which accompaniment option is most common for Hindi films in theatres.
- The snippets do not break down accompaniment by specific film, genre, region, or demographic group.

### Sources
- **[E8]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Connected TVs shift viewing from solo to collective: among CTV users, 66% watch collectively versus 34% solo, and two-thirds of CTV viewers watch with family, pushing SVOD platforms to make content and marketing more age- and family-inclusive.

### What the reports say
- The 43-57 solo vs. collective division changes to 34-66 for the audiences who use Connected TVs. [E2]
- But within the existing SVOD audience base, the growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies, to make them more age and family-inclusive. [E4]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members [E5]

### Creative hypotheses (ideas to test, not facts)
- A multi-generational family drama series designed for CTV co-viewing, with storylines that appeal to grandparents, parents, and children simultaneously. [E2] [E5]
  - *How to test:* Release a pilot episode on a CTV app and track completion rates and repeat viewing by household versus individual profiles.
- An interactive quiz show for CTV where family members compete together using the TV screen and their phones as controllers. [E2] [E4]
  - *How to test:* Prototype one episode and test it with 20 urban families, logging how many members join per session and whether they return for a second episode.
- A family movie night programming block on an SVOD platform, featuring age-inclusive films and themed watch parties promoted to CTV households. [E4] [E5]
  - *How to test:* Run a two-week CTV-only campaign for the block and measure co-viewing incidence and subscription retention among participating households.

### Gaps in the evidence
- How CTV changes viewing in rural India or among non-SVOD/AVOD audiences.
- Specific genres or formats that perform best for family co-viewing on CTV.
- The impact of CTV on linear TV viewing habits beyond general attrition concerns.

### Sources
- **[E2]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E4]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E5]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E8]

### Creative hypotheses (ideas to test, not facts)
- 15-30 वर्ष के युवा दर्शकों पर केंद्रित एक हिंदी फिल्म बनाएं, क्योंकि वे बॉक्स ऑफिस का अधिकांश हिस्सा बनाते हैं। [E8]
  - *How to test:* युवा दर्शकों के लिए एक छोटा ट्रेलर जारी करें और यूट्यूब तथा इंस्टाग्राम पर व्यूज और एंगेजमेंट मापें।
- फिल्म की रिलीज़ के पहले दिन युवा दर्शकों को आकर्षित करने के लिए डिजिटल मार्केटिंग अभियान चलाएं, क्योंकि पहले दिन का 70% बॉक्स ऑफिस इसी आयु वर्ग से आता है। [E8]
  - *How to test:* पहले दिन की टिकट बिक्री में युवा आयु वर्ग के हिस्से को बुकमायशो डेटा से ट्रैक करें।
- रिलीज़ के बाद दर्शकों द्वारा सोशल मीडिया पर मीम शेयर करने को प्रोत्साहित करने वाली सामग्री बनाएं, क्योंकि 40% दर्शक थिएटर में फिल्म देखने के बाद फिल्म से संबंधित मीम शेयर करते हैं। [E8]
  - *How to test:* रिलीज़ के बाद इंस्टाग्राम और यूट्यूब पर फिल्म से संबंधित मीम पोस्ट की संख्या गिनें।

### Gaps in the evidence
- रिपोर्ट में 30 वर्ष से कम आयु के दर्शकों का लिंग, क्षेत्र या शैली के अनुसार विभाजन नहीं दिया गया है।

### Sources
- **[E8]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=False · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Log theatre kam jaate hain kyunki unhe content ki quality ki chinta hoti hai, unhe lagta hai ki film jaldi streaming par aa jayegi, aur piracy ki wajah se woh free mein content dekh lete hain.

### What the reports say
- Cinemagoers indicate the key concern about going to cinema is quality of content. [E8]
- 81% cinemagoers believed streaming releases were within eight weeks of the theatrical release. [E8]
- 51% media consumers access content from pirated sources. [E8]

### Creative hypotheses (ideas to test, not facts)
- Ek aisi kahani jisme ek chhote sheher ka parivaar theatre jaane se katre hai kyunki unhe lagta hai ki film ki quality acchi nahi hai, lekin jab unhe pata chalta hai ki film bahut acchi hai toh unka nazariya badal jata hai. [E8]
  - *How to test:* Ek chhota video ya script likhein aur 10-15 logon ko dikha kar puchte hain ki kya woh theatre jaane ke liye protsahit hote hain.
- Ek series jisme dikhaya jaye ki kaise log film ke theatre release ke baad 8 hafton tak intezaar karte hain taaki woh streaming par dekh sakein, aur is intezaar ke dauran unke jeevan mein kya-kya hota hai. [E8]
  - *How to test:* Social media par ek poll chalayein jisme pucha jaye ki log kitne hafton tak streaming ke liye intezaar kar sakte hain.
- Ek thriller kahani jisme ek group doston ko pata chalta hai ki unki pasandida film ki piracy ho rahi hai aur woh isse rokein ke liye koshish karte hain. [E8]
  - *How to test:* Ek short film ya comic strip banayein aur dekhein ki audience is vishay par kitni dilchaspi leti hai.

### Gaps in the evidence
- Snippets mein ye nahi bataya gaya ki ticket ki keemat, theatre ki safai, ya anya karano se log theatre kam jaate hain ya nahi.

### Sources
- **[E8]** The story of film exhibition in India 2025, EY (2025), page 8. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/pdf/ey-the-story-of-film-exhibition-in-india-2025.pdf#page=8)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025 after growing 9% that year.

### What the reports say
- Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.3.0 · prompt answer-v4</sub>

---
