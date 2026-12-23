# Evaluation summary

```
{
 "questions": 17,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "14/16",
 "same_facts": 10,
 "average_fact_overlap": 0.76,
 "repeatable": 11,
 "same_wording": 2,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 20.1 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 32.6 |
| q03 | answered | True | True | False | 0.75 | False | True | 0 | 43.3 |
| q04 | answered | True | True | False | 0.33 | False | True | 0 | 30.9 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 22.4 |
| q06 | answered | True | True | False | 0.5 | False | True | 0 | 33.2 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 21.4 |
| q08 | answered | True | True | False | 0.12 | False | True | 0 | 35.4 |
| q09 | answered | True | True | False | 0.75 | True | True | 0 | 36.8 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 28.3 |
| q11 | answered | True | True | False | 0.5 | False | True | 0 | 31.6 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 22.9 |
| q13 | answered | True | True | True | 1.0 | True | True | 0 | 53.8 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 5.3 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 13.2 |
| q16 | insufficient_evidence | False | False | False | 0.0 | False | True | 0 | 20.9 |
| q17 | answered | True | False | True | 1.0 | True | False | 0 | 46.7 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to TOBAR 2026, 57% of Hindi box office revenue comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a Hindi film targeting viewers under 30, since they drive the majority of box office revenue. [E1]
  - *How to test:* Run a small social-media ad campaign for a film concept aimed at under-30 viewers and measure engagement and ticket pre-sales.
- Focus marketing on first-day box office, where audiences aged 15-30 account for 70% of revenue. [E1]
  - *How to test:* Launch a first-day-only ticket discount for under-30 viewers and track the share of young ticket buyers.
- Develop meme-worthy moments in a Hindi film, as 40% of theatre audiences share film-related memes after watching. [E1]
  - *How to test:* Release a short clip designed to be meme-friendly and monitor how often it is shared on social media.

### Gaps in the evidence
- The snippet does not provide a breakdown of the under-30 audience by specific age groups, gender, or region.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- Create a short film or series trailer campaign that releases first on YouTube and Instagram, then runs a BookMyShow ad to drive ticket sales. [E1]
  - *How to test:* Run identical trailer teasers on YouTube and Instagram for one week, add a BookMyShow banner ad, and compare click-through and ticket conversion rates against a control film using only in-theatre ads.
- Write a story where characters discover a Hindi film through an Instagram reel and book tickets on BookMyShow, making digital discovery part of the plot. [E1]
  - *How to test:* Publish a 30-second story clip on Instagram with a BookMyShow link and measure how many viewers click through to the booking page within 48 hours.
- Produce a behind-the-scenes series for YouTube and Instagram that ends with an in-theatre ad teaser, mirroring the top discovery sources. [E1]
  - *How to test:* Release the series on YouTube and Instagram, include an in-theatre ad mention in the final episode, and survey theatre-goers on whether they recalled the digital series before seeing the film.

### Gaps in the evidence
- The snippets do not provide the percentage of audiences using each source, so the relative importance of YouTube, Instagram, ticketing apps and in-theatre advertising cannot be ranked beyond the stated order.
- The snippets do not cover non-digital marketing sources such as television, print, radio, or word of mouth.
- The snippets do not break down discovery sources by age group, gender, region, or city tier.
- The snippets do not indicate whether discovery sources differ between first-day and overall box office audiences.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

People go to theatres less often because it is costly and cumbersome compared to free or low-cost options like television or OTT, overpriced F&B is the biggest barrier even more than ticket prices, and unpredictable film quality makes cinema-going feel uncertain rather than habitual.

### What the reports say
- Watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E2]
- Theatre-going turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E2]
- Overpriced F&B at movie theatres is the biggest barrier that prevents higher incidence of movie-going, even more than high ticket prices. [E5]
- The biggest hindrance to cinema-going emerging as a definitive habit in India, is the sizeable variance in the quality of the movies being created. [E9]
- Uncertainty about the quality of films, and the absence of a strong string of films as a given, prevents greater involvement in the activity. [E9]

### Creative hypotheses (ideas to test, not facts)
- A slice-of-life story about a group of friends who plan a theatre outing but keep delaying it because coordinating schedules, transport, and expensive food and tickets makes it feel like too much effort compared to streaming at home. [E2] [E5]
  - *How to test:* Post a short scene or logline on a film-writers forum or social media and ask Hindi-film audiences whether they have postponed or skipped theatre plans for the same reasons, then track which reason gets the most comments.
- A series following a film critic who watches one new Hindi release every week and rates not just the movie but the total theatre cost and experience, highlighting how inconsistent quality and high expenses keep regular audiences away. [E2] [E9]
  - *How to test:* Publish the first two episodes on YouTube or Instagram and measure views, shares, and audience comments about whether cost and quality concerns match their own theatre-going habits.
- A comedy-drama about a small-town cinema that introduces a fixed-price combo ticket and a 'film quality guarantee' refund scheme to draw back audiences who are tired of unpredictable movies and overpriced snacks. [E5] [E9]
  - *How to test:* Run a low-cost poll among local college students or a WhatsApp community asking if cheaper food combos or a money-back offer for bad films would make them visit theatres more often.

### Gaps in the evidence
- The snippets do not provide data on how barriers differ by age, gender, city tier, or language within Hindi-film audiences.
- They do not cover the impact of theatre availability, showtime convenience, piracy, or the theatrical-to-OTT window on attendance decisions.
- No information is given about what specific changes audiences would find most effective in overcoming these barriers.

### Sources
- **[E2]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)
- **[E5]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)
- **[E9]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

India’s OTT audience universe is estimated at 664.9 million in 2026, growing 11% from 2025, and 45% of India’s estimated 2026 population consumes online video content, up from 41% the previous year.

### What the reports say
- India’s OTT audience universe (defined as number of people who have watched online videos at least once in the last month) is estimated at 664.9 million in 2026, i.e., a growth of 11% vis-a-vis 2025. [E4]
- 45% of India’s estimated 2026 population is consuming online video content, up from 41% last year. [E4]

### Creative hypotheses (ideas to test, not facts)
- A family drama about three generations in a small town discovering online video together, with the youngest teaching the elders how to stream shows on a shared phone. [E4]
  - *How to test:* Post a 60-second teaser of the family’s first streaming moment on Instagram and YouTube Shorts, then measure views, shares, and comments over one week.
- A comedy series set in a village where a single smart TV becomes the community hub, reflecting the 60% CTV growth and rising online video penetration. [E4]
  - *How to test:* Run a poll in five WhatsApp community groups asking which device people use most to watch online video, then compare responses to the CTV statistic.
- A romance between two strangers who bond over the same OTT show across different cities, using the 664.9 million audience figure to show how digital video connects people nationwide. [E4]
  - *How to test:* Create a TikTok or Moj clip showing two people in different cities reacting to the same scene, then track completion rate and audience location data.

### Gaps in the evidence
- The snippets do not provide the 2025 audience size or population figure needed to calculate exact growth numbers.
- They do not break down the audience by age, gender, region, language, or device type beyond the CTV mention.
- They do not explain why the audience grew or what content types drove the increase.

### Sources
- **[E4]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the 2023 Ormax Cine Sense Hindi edition and the 2026 TOBAR report identify five types of Hindi movie-goers in India.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India, which have been defined in this article. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India, which have been defined in this article. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi film script featuring five distinct audience archetypes as characters who debate which movie to watch together. [E1] [E2]
  - *How to test:* Post a short scene or character sketches on a writers' forum and ask readers whether the five types feel recognizable and distinct.
- Create a short web series where each episode follows one type of Hindi film-goer deciding whether to see a new release in theatres or wait for OTT. [E1] [E2]
  - *How to test:* Release the first episode on a free video platform and track completion rate and comments from self-identified theatregoers.
- Develop a Hindi film marketing campaign that tailors posters, trailers, and social media messages to each of the five audience segments. [E1] [E2]
  - *How to test:* Run two small social-media ad sets—one generic and one segmented—and compare click-through and engagement rates.

### Gaps in the evidence
- The names and defining traits of the five types of Hindi film-goers are not provided in the chosen snippets.
- The snippets do not state how the five types differ between the 2023 and 2026 reports.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% to the Hindi box office in 2024, but their share fell to 7% in 2025.

### What the reports say
- 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025. [E2]

### Creative hypotheses (ideas to test, not facts)
- A Hindi film director struggles to survive after dubbed South Indian films dominate the market, then pivots to original storytelling as audience tastes shift. [E2]
  - *How to test:* Post a one-line logline on a screenwriting forum and ask 10 writers if they would watch the film.
- A rivalry between a South Indian dubbing studio and a Hindi production house ends when both collaborate on an original bilingual film. [E2]
  - *How to test:* Run a Twitter poll asking followers which premise they prefer: rivalry or collaboration.
- A small-town cinema owner switches from screening dubbed South films to only original Hindi films and watches his audience grow. [E2]
  - *How to test:* Interview three local cinema owners about whether Hindi-only programming would attract more customers.

### Gaps in the evidence
- The snippets do not provide the absolute rupee amounts contributed by dubbed South films in either year.

### Sources
- **[E2]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals, accounting for 71% of those launched in 2025.

### What the reports say
- Fiction series continue to dominate, with 71% share of streaming originals launched in 2025. [E1]

### Creative hypotheses (ideas to test, not facts)
- Develop a fiction series for streaming platforms, as fiction series hold a 71% share of originals launched in 2025. [E1]
  - *How to test:* Create a short pilot episode and measure viewer engagement on a low-cost streaming or social platform.
- Explore non-fiction formats to fill the remaining 29% share of streaming originals launched in 2025. [E1]
  - *How to test:* Produce a short non-fiction pilot and compare its audience response to a fiction pilot.

### Gaps in the evidence
- The snippets do not identify specific genres within fiction series, such as drama, thriller, or romance.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Micro dramas are professionally produced vertical-format series of 60 to 100 episodes, each running 30 to 120 seconds, and they reached 73.2 million viewers in India in less than a year as of July 2025.

### What the reports say
- Micro Dramas amassed 73.2 million viewers in less than a year of existence in the Indian market, as of July 2025. [E2]
- Micro dramas are professionally generated content and may have 60 to 100 episodes, with a per-episode run-time of 30 to 120 seconds; they do not compete with streamers or TV channels, but provide a crisper, vertical-format oriented storytelling and watching experience. [E9]

### Creative hypotheses (ideas to test, not facts)
- Develop a regional-language micro drama series in Hindi and another Indian language to test which language draws more viewers in the Indian market. [E2] [E9]
  - *How to test:* Launch identical-format first episodes in Hindi and one regional language on the same day and compare viewer counts after seven days.
- Write a 90-second vertical micro drama series in Hindi about a small-town romance, releasing one episode daily for 60 days. [E9]
  - *How to test:* Publish the first five episodes on a short-video app and track views, completion rate, and audience comments over two weeks.
- Create a Hindi micro drama about a family sitcom with 100 episodes of 30 to 120 seconds each, targeting mobile-first viewers. [E9]
  - *How to test:* Release a pilot batch of ten episodes on a free platform and measure watch time and repeat viewership.

### Gaps in the evidence
- The snippets do not define the term "micro dramas" beyond describing them as professionally generated vertical content.
- The snippets do not provide audience demographics such as age, gender, or location for micro drama viewers in India.

### Sources
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)
- **[E9]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 54. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=54)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=True · withheld=0

**Status: Answered**

Indian viewers choose OTT content mainly through word-of-mouth recommendations (39%), followed by promos (33%) and storyline (29%), while 18% are influenced by actors.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E1]
- 39% of viewers base OTT content selection on reviews from friends/family/influencers, 33% on promo (video trailers, ads), 29% on storyline, 19% on overall popularity of the show, 18% on actors, 18% on number of episodes, 17% on country of origin, 17% on genre, and 15% on content advisory for adults only/wider age group. [E2]
- 15% of viewers base OTT content selection on personalized recommendations from OTT platform, 15% on continuation with previous season, 14% on director/production house, 12% on IMDB ratings, 12% on show location setting, and 2% on any other. [E2]

### Creative hypotheses (ideas to test, not facts)
- A comedy about an aspiring actor who believes casting is everything, only to learn that storyline and recommendations matter more to viewers than star power. [E1] [E2]
  - *How to test:* Run a quick poll among 10-15 viewers asking whether they would watch a show for a favorite actor or for a strong storyline recommended by a friend.
- A family drama about a group of friends who gather every weekend to decide what to watch based on each other's recommendations, with conflicts arising when influencer suggestions clash with personal taste. [E2]
  - *How to test:* Post a short scene concept on a writers' forum or social media and ask 10-15 target viewers whether they relate to choosing shows through friends' recommendations.
- A thriller series where the protagonist picks shows solely by watching trailers and ads, only to discover that the promotional content hides a real-life mystery. [E2]
  - *How to test:* Create a 30-second teaser trailer for the concept and measure click-through and comment engagement from a small group of OTT viewers.

### Gaps in the evidence
- The snippets do not cover regional language preferences, subscription cost, device type, time of day, or demographic breakdowns (age, gender, city tier) that may shape OTT viewing decisions.

### Sources
- **[E1]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The report does not state which option theatre viewers usually chose; it only lists the four accompaniment options they could pick from.

### What the reports say
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers after release, where they were asked to pick one out of four options based on whom they went to the theatre to watch the film with. [E9]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, and Alone. [E9]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings debates which Hindi film to watch together in a theatre, highlighting their different genre preferences. [E9]
  - *How to test:* Post a short scene draft on a writers' forum and ask readers whether the friend/sibling dynamic feels authentic for a theatre outing.
- Develop a story about a couple going to the theatre as a date, focusing on how their relationship changes during the film. [E9]
  - *How to test:* Share the premise with a small group of potential viewers and ask if they would watch a relationship drama centred on a theatre date.
- Create a comedy about a family watching a Hindi film together in a theatre, with generational clashes over what to watch and how to behave. [E9]
  - *How to test:* Read the opening pages to a few people and ask whether the family theatre setting seems relatable and funny.

### Gaps in the evidence
- The snippets do not provide any percentages or counts for which accompaniment option theatre viewers usually chose.
- The snippets do not break down accompaniment by age, gender, region, or film type.

### Sources
- **[E9]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Connected TV is shifting Indian families from solo to collective streaming, with two-thirds of CTV viewers watching with family members, pushing SVOD platforms to make content and marketing more age- and family-inclusive.

### What the reports say
- For audiences who use Connected TVs, the solo versus collective division is 34-66. [E2]
- Within the existing SVOD audience base, growth in co-viewing, fuelled by higher usage of Connected TV sets, will compel leading SVOD platforms to rethink their content and marketing strategies to make them more age and family-inclusive. [E4]
- 36% of SVOD audiences in urban India regularly use connected TV devices to watch streaming video, and 66% of connected TV viewers watch streaming content with other family members. [E6]

### Creative hypotheses (ideas to test, not facts)
- A family drama series where each episode is designed for co-viewing on a large screen, with storylines that appeal to multiple generations and natural pause points for discussion. [E2] [E4] [E6]
  - *How to test:* Release a pilot episode to a small group of urban Indian families with CTVs and measure co-viewing rates and post-episode discussion through a short survey.
- An anthology series with standalone episodes that different family members can choose from, encouraging collective selection and shared watching on Connected TV. [E2] [E6]
  - *How to test:* Offer free access to three anthology episodes to CTV-owning households and compare solo versus collective viewing behavior using app analytics.
- A multi-generational comedy film marketed specifically for family viewing on Connected TV, with age-inclusive humor and a runtime suited to a living-room setting. [E4] [E6]
  - *How to test:* Run a targeted social-media campaign for the film in urban India and track intent-to-watch-together responses from families who own CTVs.

### Gaps in the evidence
- The snippets do not provide data on how co-viewing patterns differ by age group, genre, or time of day.
- They do not explain which specific content formats or marketing tactics work best for family-inclusive CTV viewing.
- They do not cover rural India or non-SVOD audiences in detail beyond brief mentions.

### Sources
- **[E2]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E4]** Emerging OTT trend: From isolation to inclusion, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/emerging-ott-trend-from-isolation-to-inclusion.html)
- **[E6]** Shape the future: Indian media and entertainment is scripting a new story, FICCI and EY (2025), page 86. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/ey-shape-the-future-indian-media-and-entertainment-is-scripting-a-new-story.pdf#page=86)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E3]

### Creative hypotheses (ideas to test, not facts)
- 30 वर्ष से कम उम्र के दर्शकों के लिए एक हिंदी फिल्म बनाएं जो युवा विषयों पर केंद्रित हो। [E3]
  - *How to test:* युवा दर्शकों के एक छोटे समूह को फिल्म का ट्रेलर दिखाकर उनकी रुचि और प्रतिक्रिया का सर्वेक्षण करें।
- पहले दिन के बॉक्स ऑफिस को ध्यान में रखते हुए 15-30 वर्ष के दर्शकों के लिए मार्केटिंग अभियान तैयार करें। [E3]
  - *How to test:* यूट्यूब और इंस्टाग्राम पर लक्षित विज्ञापनों के साथ एक छोटा प्रचार अभियान चलाकर टिकट बुकिंग प्रतिक्रिया मापें।

### Gaps in the evidence
- रिपोर्ट में 30 वर्ष से कम उम्र के दर्शकों का कोई विस्तृत आयु-विवरण नहीं दिया गया है।

### Sources
- **[E3]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Log theatre kam jaate hain kyunki unki sabse badi chinta content ki quality hai, theatre jaana mehenga hai, aur unhe lagta hai ki Hindi films mein South aur Hollywood ki tulna mein originality ki kami hai.

### What the reports say
- 75% Cinemagoers indicated that the key 55% concern about going to cinema is quality of content. [E2]
- Cinemagoers indicate the key concern about going to cinema is quality of content. [E3]
- Outdoor entertainment, by its very nature, is a luxury item in the budget planning of most Indian families. [E5]
- A single trip to a theatre for a family of four can cost them most than annual subscription of three OTT apps. [E5]
- When asked about whether they felt that Hindi films lacked originality in comparison with South and Hollywood, 70% audience agreed with this statement. [E6]
- Story emerges as the key differentiator for South cinema over Hindi, which is in line with concerns that Hindi cinema faces regarding original and imaginative stories. [E10]

### Creative hypotheses (ideas to test, not facts)
- Ek multiplex manager ki kahani jo content ki quality ki chinta ko door karne ke liye local filmmakers ke saath jura kar small-budget original films screen karta hai. [E2] [E3]
  - *How to test:* Ek chhote screening event ka aayojan karein jahan original content dikhaya jaye aur audience feedback lein ki woh theatre wapas aane ke liye kya chahte hain.
- Ek chhote sheher ki family ki kahani jiske paas ek saal ke OTT subscription ke barabar paise hain aur woh unhe theatre jaane ke beech chunaav karna padta hai. [E5]
  - *How to test:* Ek local community group mein survey karein ki log ek saal ke OTT subscription ya ek theatre trip mein kya chunenge.
- Ek Bollywood writer ki kahani jo South cinema ki safalta ka adhyayan karke apni film ke liye ek original story likhne ki koshish karta hai. [E6] [E10]
  - *How to test:* Target audience ko do story concepts dikhayein—ek star-driven aur ek original concept-driven—aur dekhein kaun sa zyada pasand kiya jata hai.

### Gaps in the evidence
- Snippets mein ye nahi bataya gaya ki ticket ki exact price kya hai ya OTT subscription ki exact cost kya hai.
- Snippets mein ye nahi hai ki log theatre ke bajaye kahan content dekhte hain (mobile, TV, etc.).
- Snippets mein ye nahi hai ki kis umr ke log sabse zyada theatre kam ja rahe hain.

### Sources
- **[E2]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)
- **[E3]** The story of film exhibition in India 2025, EY (2025), page 8. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/pdf/ey-the-story-of-film-exhibition-in-india-2025.pdf#page=8)
- **[E5]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)
- **[E10]** Threat from the South: Bollywood's story problem, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/threat-from-the-south-bollywoods-story-problem.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E1]

### Sources
- **[E1]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q16: OTT par log kaunsi web series sabse zyada dekhte hain?

status_ok=False · retrieval_hit=False · same_facts=False · repeatable=False · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---

## q17: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=False · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

भारत में ऑनलाइन वीडियो देखने वाले कुल 601.2 मिलियन (60.12 करोड़) लोग हैं।

### What the reports say
- रिपोर्ट के अनुसार, भारत का OTT दर्शक ब्रह्मांड, जिसे पिछले एक महीने में कम से कम एक बार डिजिटल वीडियो देखने वाले के रूप में परिभाषित किया गया है, अब 601.2 मिलियन (या 60.12 करोड़) लोगों पर है। [E11]

### Creative hypotheses (ideas to test, not facts)
- एक छोटे शहर के परिवार की कहानी जो पहली बार स्मार्टफोन पर ऑनलाइन वीडियो देखना शुरू करता है और कैसे यह उनके रिश्तों को बदलता है। [E11]
  - *How to test:* एक छोटे शहर में 10-15 परिवारों का सर्वेक्षण करें कि वे कितनी बार ऑनलाइन वीडियो देखते हैं और इसका उनके दैनिक जीवन पर क्या प्रभाव पड़ता है।
- एक वेब सीरीज जो 60.12 करोड़ दर्शकों की विविध भाषा और क्षेत्रीय प्राथमिकताओं को दर्शाती है। [E11]
  - *How to test:* सोशल मीडिया पर एक छोटा पायलट एपिसोड रिलीज करें और विभिन्न क्षेत्रों से व्यूज और कमेंट्स को ट्रैक करें।
- एक डॉक्यूमेंट्री जो भारत में डिजिटल वीडियो देखने की आदतों में 9.9% वृद्धि के कारणों की जांच करती है। [E11]
  - *How to test:* स्थानीय कॉलेज के मीडिया छात्रों से 20-30 दर्शकों के छोटे इंटरव्यू रिकॉर्ड करें और सामान्य विषयों की पहचान करें।

### Gaps in the evidence
- रिपोर्ट में यह निर्दिष्ट नहीं है कि 601.2 मिलियन आंकड़ा किस वर्ष का है, हालांकि यह 2025 की रिपोर्ट से है।
- रिपोर्ट में ऑनलाइन वीडियो देखने वालों का महीनेवार या दैनिक विवरण नहीं दिया गया है।

### Sources
- **[E11]** The Ormax OTT Audience Report: 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2025.html)

<sub>snapshot v1@69df1f44fbb2 · workflow 0.4.0 · prompt answer-v5</sub>

---
