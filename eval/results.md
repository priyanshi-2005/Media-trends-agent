# Evaluation summary

```
{
 "questions": 16,
 "errors": 0,
 "status_ok": 16,
 "retrieval_hit": "14/15",
 "same_facts": 12,
 "average_fact_overlap": 0.89,
 "repeatable": 12,
 "same_wording": 1,
 "same_retrieval": 16,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 13.8 |
| q02 | answered | True | True | True | 1.0 | True | True | 0 | 22.2 |
| q03 | answered | True | True | True | 1.0 | True | True | 0 | 27.1 |
| q04 | answered | True | True | False | 0.25 | False | True | 0 | 29.1 |
| q05 | answered | True | True | True | 1.0 | True | True | 0 | 14.6 |
| q06 | answered | True | True | True | 1.0 | True | True | 0 | 17.3 |
| q07 | answered | True | True | True | 1.0 | True | True | 0 | 19.6 |
| q08 | answered | True | True | False | 0.33 | False | True | 0 | 22.0 |
| q09 | answered | True | True | True | 1.0 | True | True | 0 | 34.5 |
| q10 | answered | True | True | True | 1.0 | True | True | 0 | 29.2 |
| q11 | answered | True | False | False | 0.8 | False | True | 0 | 23.8 |
| q12 | answered | True | True | True | 1.0 | True | True | 0 | 20.8 |
| q13 | answered | True | True | False | 0.8 | False | True | 0 | 51.5 |
| q14 | insufficient_evidence | True | None | True | 1.0 | True | True | 0 | 4.8 |
| q15 | answered | True | True | True | 1.0 | True | True | 0 | 12.0 |
| q16 | answered | True | True | True | 1.0 | True | True | 0 | 22.2 |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a coming-of-age Hindi film targeting viewers under 30, since they drive the majority of box office revenue. [E1]
  - *How to test:* Release a short teaser on YouTube and Instagram and track engagement from users under 30.
- Plan a first-day box office campaign focused on the 15-30 age group, as they account for 70% of first-day collections. [E1]
  - *How to test:* Run a targeted social media ad campaign for a new release and measure first-day ticket sales by age group.

### Gaps in the evidence
- The snippets do not provide a breakdown of the under-30 audience by specific age brackets, gender, or region.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram, and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A Hindi film campaign that releases a teaser first on YouTube and Instagram, then drives viewers to BookMyShow for ticket booking, using in-theatre ads as a final reminder. [E1]
  - *How to test:* Run a small-budget digital ad campaign on YouTube and Instagram for an upcoming Hindi film, track clicks to BookMyShow, and compare ticket sales against a similar film promoted only through in-theatre ads.
- A story about a young filmmaker who relies on Instagram reels and YouTube shorts to promote their debut Hindi film because they cannot afford traditional marketing. [E1]
  - *How to test:* Create short-form video content for an unreleased short film on Instagram and YouTube, measure engagement and ticket or view conversions, and compare with a control group using no digital promotion.
- A series plot where a theatre chain negotiates exclusive in-theatre ad slots after discovering that digital ticketing apps dominate film discovery. [E1]
  - *How to test:* Survey a small group of Hindi film audiences about which source—YouTube, Instagram, ticketing apps, or in-theatre ads—last made them aware of a film they watched.

### Gaps in the evidence
- The snippets do not provide the percentage of audiences who use each marketing source.
- The snippets do not compare the relative importance or effectiveness of each source beyond ranking them.
- The snippets do not cover non-digital or offline discovery methods such as word of mouth, television, newspapers, or radio.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Hindi-speaking audiences have little incentive to visit theatres because OTT and linear TV offer alternatives, and theatre-going is a costly, cumbersome social activity compared to free or low-cost home viewing.

### What the reports say
- With a wide range of alternatives to watch movie content being available, including OTT and linear TV channels, there is very little incentive for an average Indian in the Hindi-speaking markets to visit a movie theatre. [E1]
- Additionally, given the social nature of the activity, watching a film in the theatre demands more effort, including multiple steps like coordinating with social groups, identifying showtimes, finding transportation, and incurring a significant expense. [E4]
- It's turns out to be a costly and cumbersome activity, compared to free or low-cost entertainment options like television or OTT viewing. [E4]

### Creative hypotheses (ideas to test, not facts)
- Develop a series where characters choose between watching a new Hindi film at home on OTT or making the effort to go to a theatre, showing what each option costs and gains them. [E1] [E4]
  - *How to test:* Create a one-page pitch and share it with a small group of Hindi-film viewers to see which viewing choice they find more compelling.
- Write a story about a group of friends in a Hindi-speaking town who try to revive their weekly cinema habit despite the hassle of coordinating schedules, transport, and ticket costs. [E4]
  - *How to test:* Post a short synopsis on a writers' forum or social media and ask readers if the friction points feel relatable and whether they would watch such a film.
- Create a short film about the moment a cinema-going habit breaks and how hard it is to restart, triggered by a major release or festival. [E4]
  - *How to test:* Shoot a 60-second scene on a phone and show it to five people to ask if the effort of going to a theatre feels realistic to them.

### Gaps in the evidence
- The snippets do not mention specific ticket-price amounts, travel costs, or OTT subscription prices.
- They do not cover non-social barriers such as theatre availability, screen count, language dubbing, or film quality.
- They do not identify which demographic groups within Hindi-speaking markets are most affected.

### Sources
- **[E1]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E4]** Is cinema-going a 'habit' in India?, Ormax Media (2024), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/is-cinema-going-a-habit-in-india.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q04: How big is India's OTT audience and how fast has it grown?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

India's OTT audience reached 664.9 million in 2026 after growing 11% from 601.2 million in 2025, while the 2022 report recorded 423.8 million viewers following a 20% increase from 2021.

### What the reports say
- India's OTT universe grew by 11% this year, from 601.2 million audiences in 2025 to 664.9 million audiences in 2026. [E1]
- As per the report, India's OTT audience universe, defined as those who have watched a digital video at least once in the last one month, is now at 423.8 Million (or 42.38 Crore) people. [E2]
- The growth from 2021 to 2022 stands a healthy 20%, with 70.6 Million new audiences entering the universe. [E2]

### Creative hypotheses (ideas to test, not facts)
- A drama about two siblings, one in a metro city and one in a village, who bond over the same OTT show despite different access to technology. [E1] [E2]
  - *How to test:* Run a poll in a Hindi filmmakers' WhatsApp group asking which sibling's story feels more relatable.
- A comedy series set in one of the 44 cities with a million-plus OTT audience, focusing on neighbors arguing over what to stream. [E1]
  - *How to test:* Publish a two-minute pilot clip on YouTube and track watch time and likes from viewers in those cities.
- A rural family in a small town discovers OTT for the first time and their viewing habits reshape family conversations. [E2]
  - *How to test:* Post a short concept video on a regional social media page and measure comments and shares from small-town users.

### Gaps in the evidence
- The snippets do not provide the 2021 audience figure used to calculate the 20% growth to 2022.
- They do not break down the audience by age, gender, or platform type.
- They do not explain why growth slowed from 20% in 2022 to 11% in 2026.

### Sources
- **[E1]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)
- **[E2]** India's OTT universe: The growth story, Ormax Media (2022), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/indias-ott-universe-the-growth-story.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q05: What are the different types of Hindi film-goers?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Both the Ormax Cine Sense report and TOBAR 2026 identify five types of Hindi movie-goers in India.

### What the reports say
- The Hindi edition of Ormax Cine Sense identified five types of movie-goers in India. [E1]
- TOBAR 2026 also identifies five types of Hindi movie-goers in India. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a character-driven story featuring five friends, each representing one of the five Hindi film-goer types, who plan a movie outing together. [E1] [E2]
  - *How to test:* Draft character sketches for each type and share them with a small group of Hindi film viewers to see if they recognize themselves.
- Create a short comedy series about a cinema owner trying to satisfy all five types of Hindi movie-goers with a single film schedule. [E1] [E2]
  - *How to test:* Write a pilot scene and test it with a focus group of regular theatregoers.
- Develop a quiz for audiences to discover which of the five Hindi film-goer types they belong to, tied to a new film release. [E1] [E2]
  - *How to test:* Build a simple online quiz and measure completion and sharing rates among social media followers.

### Gaps in the evidence
- The specific names and definitions of the five types of Hindi film-goers are not provided in the chosen snippets.

### Sources
- **[E1]** Cine Sense: Five types of Hindi film-goers in India, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cine-sense-five-types-of-hindi-film-goers-in-india.html)
- **[E2]** TOBAR 2026: Five types of Hindi theatregoers in India, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/tobar-2026-five-types-of-hindi-theatregoers-in-india.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Dubbed South Indian films contributed 31% of Hindi cinema’s collections in 2024, but only 7% in 2025.

### What the reports say
- 93% of Hindi box office collections came from only original Hindi language films, with dependence on dubbed South films dropping from 31% in 2024 to just 7% in 2025. [E2]
- 31% of Hindi cinema’s collections came from dubbed versions of South Indian films. [E4]

### Creative hypotheses (ideas to test, not facts)
- A Hindi filmmaker who built a career remaking South Indian hits must pivot to original stories after dubbed films lose their grip on the Hindi box office. [E2] [E4]
  - *How to test:* Post a one-page logline on a screenwriting forum and ask readers whether they would watch the film and why.
- A small-town cinema owner who relied on dubbed South blockbusters faces ruin when Hindi audiences switch to original Hindi films. [E2] [E4]
  - *How to test:* Interview three single-screen theatre owners in one town about their 2024 versus 2025 ticket sales by film language.
- A dubbing studio in Mumbai reinvents itself as a creator of original Hindi content after demand for South Indian dubs collapses. [E2] [E4]
  - *How to test:* Run a short poll among Hindi film viewers asking if they prefer original Hindi films or dubbed South Indian films.

### Gaps in the evidence
- The snippets do not provide absolute rupee amounts for dubbed South Indian film contributions in either year.
- The snippets do not explain why the share of dubbed South films fell from 31% to 7%.

### Sources
- **[E2]** The Ormax Box Office Report: 2025, Ormax Media (2026), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2025.pdf#page=2)
- **[E4]** The Ormax Box Office Report: 2024, Ormax Media (2025), page 2 (public highlights). [link](https://www.ormaxmedia.com/data/library/TheOrmaxBoxOfficeReport-2024.pdf#page=2)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q07: Which genres dominate Indian streaming originals?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Fiction series dominate Indian streaming originals with a 71% share, and within Hindi fiction originals, Action Crime Thriller leads at 43%, followed by Human Drama at 26%, Feel Good at 20%, and Gen Z at 11%.

### What the reports say
- There hasn't been a fundamental shift in the format breakup since 2023, with fiction series dominating, at 71% share. [E1]
- About 43% of Hindi fiction originals on OTT fall within the ACT (Action Crime Thriller) genre cluster, with Human Drama (26%), Feel Good (20%), and Gen Z (11%) making up the remainder. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a Hindi fiction series in the Action Crime Thriller genre featuring a male lead, as this genre cluster holds the largest share of Hindi fiction originals. [E2]
  - *How to test:* Draft a pilot episode and survey a small group of Hindi-speaking viewers to gauge interest in a male-led Action Crime Thriller series.
- Create a Human Drama series with a male protagonist, since Human Drama accounts for 26% of Hindi fiction originals and male-led stories are rising in non-ACT genres. [E2]
  - *How to test:* Develop a series concept and run a low-cost social media poll among target viewers to measure appeal.
- Develop a Feel Good or Gen Z series, as these genres together make up 31% of Hindi fiction originals and offer space for new stories. [E2]
  - *How to test:* Write a short treatment and test it with a focus group of young adult viewers.

### Gaps in the evidence
- The snippets do not provide genre shares for non-Hindi language originals or for direct-to-OTT films, reality shows, and documentaries.

### Sources
- **[E1]** Supply trends: Indian streaming originals in 2025, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/supply-trends-indian-streaming-originals-in-2025.html)
- **[E2]** Streaming has a new bias: The male lead, Ormax Media (2025), page 1 (article). [link](https://www.ormaxmedia.com/insights/stories/streaming-has-a-new-bias-the-male-lead.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q08: What are micro dramas and how large is their audience in India?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Micro-dramas are scripted video series told in bite-sized episodes lasting just a few minutes each, and they reach an audience of 73.2 million in India.

### What the reports say
- Micro-dramas, also called short-form serials, are scripted video series told in bite-sized episodes lasting just a few minutes each. [E1]
- Micro Dramas have an audience size of 73.2 million. [E2]

### Creative hypotheses (ideas to test, not facts)
- Write a rural micro-drama series with short, mobile-first episodes aimed at small-town and village viewers. [E1] [E2]
  - *How to test:* Produce a pilot micro-drama episode and release it on a free short-video platform in one Hindi-speaking small town, then track views and completion rates over two weeks.
- Create a brand-sponsored micro-drama that weaves a product into the story for a time-sensitive awareness campaign. [E1] [E2]
  - *How to test:* Partner with a local brand to fund a three-episode micro-drama, publish it on social media, and measure brand recall through a short viewer poll.
- Develop a low-budget micro-drama by new creators to compete with established studios on short-form platforms. [E1] [E2]
  - *How to test:* Produce a six-episode micro-drama with a small crew and fresh talent, release it weekly, and compare audience growth against an established series in the same genre.

### Gaps in the evidence
- The snippets do not define the exact episode length range beyond 'a few minutes each'.
- The snippets do not provide audience demographics such as age, gender, or language breakdown for micro-drama viewers.
- The snippets do not state how many people regularly watch micro-dramas versus the total audience size.
- The snippets do not give revenue figures or growth rates for micro-dramas in India.

### Sources
- **[E1]** TMT Predictions 2026: India chapter (video podcasts and micro-dramas), Deloitte India (2026), page 45. [link](https://www.deloitte.com/content/dam/assets-zone1/in/en/docs/industries/technology-media-telecommunications/2026/in-tmt-predictions-2026-india-revised.pdf#page=45)
- **[E2]** From CTV to Micro Dramas: India's fascinating OTT spectrum, Ormax Media (2025), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/from-ctv-to-micro-dramas-indias-fascinating-ott-spectrum.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q09: How do Indian viewers decide what to watch on OTT platforms?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

Indian OTT viewers decide what to watch mainly through recommendations from friends, family, and influencers (39%), followed by promos (33%) and storyline (29%), while 18% choose based on actors.

### What the reports say
- 18% of viewers make OTT selections based on the actors involved. [E2]
- 39% of viewers base content choices on reviews from friends/family/influencers, 33% on promos (video trailers, ads), 29% on storyline, 19% on overall popularity of the show, 18% on actors, 18% on number of episodes, 17% on country of origin, 17% on genre, and 15% on content advisory for adults only/wider age group. [E5]
- 15% of viewers are influenced by personalized recommendations from OTT platform, 15% by continuation with previous season, 14% by director/production house, 12% by IMDB ratings, 12% by show location setting, and 2% by any other factor. [E5]

### Creative hypotheses (ideas to test, not facts)
- A family drama about three generations who gather every weekend to pick a show, with each member relying on a different decision factor—grandparents on actors, parents on trailers, and teens on influencer reels—causing comic conflict before they settle on a series. [E2] [E5]
  - *How to test:* Post a short video of this family disagreement scenario on Instagram and YouTube Shorts, then measure comments, shares, and completion rates against a standard trailer-style promo for the same show.
- A thriller series where each episode ends with a cliffhanger designed to trigger platform personalized recommendations and 'continue with previous season' behavior, while casting a director with a recognizable brand to pull in loyalty-based viewers. [E5]
  - *How to test:* Release the pilot on a small OTT platform and track whether viewers who finish episode one return for episode two within 48 hours, comparing return rates between users who received a platform push notification and those who did not.
- A romance anthology where each story is promoted exclusively through micro-influencers in specific cities, testing whether word-of-mouth from friends and family can outperform paid trailers in driving viewership. [E5]
  - *How to test:* Run two equal-budget campaigns for the same anthology—one using paid video ads and one seeding the show with 20 local influencers—then compare sign-ups and first-episode completions from each city.

### Gaps in the evidence
- The snippets do not explain how viewers combine multiple factors when making a final choice, or which factor is most decisive when factors conflict.
- The snippets do not cover regional language differences, age-group variation, or urban versus rural viewing behavior.
- The snippets do not address subscription cost, free versus paid content, or device type as decision factors.

### Sources
- **[E2]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 4. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=4)
- **[E5]** Navigating the Labyrinth of OTT Content Selection, Ipsos India (2025), page 2. [link](https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Navigating%20the%20Labyrinth%20of%20OTT%20Content%20Selection_1.pdf#page=2)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

The report treats theatre-going as a social experience and collected accompaniment data for 24 post-pandemic Hindi films, asking theatre viewers whether they went with Friends/Siblings, Spouse/Partner, Entire Family, or Alone.

### What the reports say
- Theatre-going offers entertainment deeply rooted in the idea of social experience. [E7]
- Different social groups exist for audiences to partake in theatre-going with, and understanding the nature of social group for a particular film will help in developing a sharper marketing strategy for it. [E7]
- Accompaniment data was collected for 24 post-pandemic Hindi films among theatre viewers, post release, where they were asked to pick one out of four options based on whom they went to the theatre to watch the film with. [E7]
- The four options were Friends/Siblings, Spouse/Partner, Entire Family, Alone. [E7]

### Creative hypotheses (ideas to test, not facts)
- Write a scene where a group of friends or siblings debates which Hindi film to watch together in a theatre, showing how the social outing itself drives the plot. [E7]
  - *How to test:* Post a short scene draft on a writers' forum and ask readers whether the friends/siblings dynamic feels authentic and motivates them to watch the film in theatres.
- Develop a romantic storyline in which a couple decides between watching a Hindi film alone or with family, using the accompaniment choice as a turning point in their relationship. [E7]
  - *How to test:* Run a quick poll among a small group of moviegoers asking which accompaniment option they would pick for a romantic film and compare results to the story's choice.
- Create a family drama centred on an entire family's trip to the theatre to watch a Hindi film, highlighting generational differences during the shared social experience. [E7]
  - *How to test:* Stage a table read with friends or family and observe which moments spark discussion about watching films with relatives.

### Gaps in the evidence
- The snippets do not state which accompaniment option people usually choose or the percentage of viewers for each group.
- The snippets do not identify any single most common accompaniment for Hindi films in theatres.

### Sources
- **[E7]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 2 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=2)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q11: How is connected TV changing how families watch shows and films?

status_ok=True · retrieval_hit=False · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Connected TV has brought families back to the living room to watch together on a big screen, ending the era of solo mobile viewing; on CTV, 66% of viewers watch with others, 70% live with family, and an average of 3.1 people share one screen, with JioHotstar viewing lasting more than 100 minutes a day—1.5 times longer than on mobile.

### What the reports say
- Content consumption moved to small screen when people took to mobile phones for solo viewing, from an era of 10 people in a family being huddled over a tiny television set. [E2]
- Content consumption became increasingly individual and personalized. [E2]
- As Smart TVs started to become more accessible at better prices, internet-based content consumption picked up on it, leading to a growth in CTV as an entertainment source. [E2]
- The CTV phenomenon has heralded a new era, as families emerged from their mobiles and tablets to re-enter their living rooms and enjoy watching content together on the big screen. [E2]
- This shifted away from solo viewing. [E2]
- On connected TV, 66% of viewers watch together with others, and 70% live with their family. [E4]
- On average 3.1 people watch one screen together. [E4]
- People watch JioHotstar on a connected TV for more than 100 minutes a day, 1.5 times as long as on a mobile phone. [E4]

### Creative hypotheses (ideas to test, not facts)
- A family drama series set in a single living room where three generations negotiate what to watch on the big screen each night, turning remote-control battles into a window on changing family dynamics. [E2] [E4]
  - *How to test:* Post a 60-second pilot clip on social media and measure comments, shares, and completion rate against a similar solo-viewing clip.
- A co-viewing comedy feature about a family that must agree on one film for a 100-minute CTV session, using the longer big-screen watch time as the story's ticking clock. [E2] [E4]
  - *How to test:* Run a short survey with 20 families asking how long they typically watch together and what causes them to stop.
- A Hindi-language anthology for CTV that releases episodes designed for 3.1 viewers, with plot points meant to spark post-episode family discussion. [E4]
  - *How to test:* Release one episode free on a CTV app and track average watch time and re-watches per household.

### Gaps in the evidence
- The snippets do not say how CTV affects content genres, advertising, or subscription choices.
- They do not cover non-JioHotstar platforms or rural households outside the top 8 metros.
- They do not explain how viewing time is split across different family members or age groups.

### Sources
- **[E2]** India CTV Report 2022, mediasmart (2022), page 4. [link](https://info.mediasmart.io/hubfs/mediasmart/CTV%20Report%202022.pdf#page=4)
- **[E4]** Connected TV Playbook (press release), JioStar and Ipsos (2025), page 1 (article). [link](https://cdn.jiostar.com/jiostar/wp-content/uploads/2025/08/JIOSTAR-LAUNCHES-CONNECTED-TV-PLAYBOOK-TO-DECODE-INDIAS-PREMIUM-LIVING-ROOM-AUDIENCES.pdf#page=1)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

हिंदी बॉक्स ऑफिस का 57% हिस्सा 30 वर्ष से कम आयु के दर्शकों से आता है।

### What the reports say
- 57% हिंदी बॉक्स ऑफिस 30 वर्ष से कम आयु के दर्शकों से आता है। [E1]

### Creative hypotheses (ideas to test, not facts)
- 15-30 वर्ष के युवा दर्शकों पर केंद्रित एक हिंदी फिल्म बनाएं, क्योंकि वे बॉक्स ऑफिस का बड़ा हिस्सा बनाते हैं। [E1]
  - *How to test:* युवा दर्शकों के लिए एक छोटा ट्रेलर रिलीज करें और सोशल मीडिया पर उनकी प्रतिक्रिया और एंगेजमेंट मापें।
- फिल्म की रिलीज के पहले दिन युवा दर्शकों को आकर्षित करने के लिए डिजिटल मार्केटिंग अभियान चलाएं। [E1]
  - *How to test:* पहले दिन की टिकट बिक्री में युवा आयु वर्ग के हिस्से को बुकिंग ऐप डेटा से ट्रैक करें।

### Gaps in the evidence
- 30 वर्ष से कम आयु के दर्शकों का कोई विस्तृत आयु-वार विभाजन नहीं दिया गया है।

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=False · withheld=0

**Status: Answered**

Hindi film audiences are shrinking because theatre visits are expensive and selective, while OTT and TV provide cheap alternatives; many viewers also worry about content quality and prefer to wait for short digital windows to watch films at home.

### What the reports say
- While box office looked healthy because a few films outperformed, the Hindi film-going audience universe was actually shrinking. [E4]
- Audiences had already become extremely selective about their theatre visits. [E4]
- The COVID-led lockdown, and the related growth of streaming, just accelerated this audience change to its tipping point. [E4]
- With a wide range of alternatives to watch movie content being available, including OTT and linear TV channels, there is very little incentive for an average Indian in the Hindi-speaking markets to visit a movie theatre. [E5]
- Outdoor entertainment, by its very nature, is a luxury item in the budget planning of most Indian families. [E6]
- A single trip to a theatre for a family of four can cost them most than annual subscription of three OTT apps. [E6]
- 75% Cinemagoers indicated that the key 55% concern about going to cinema is quality of content [E7]
- 5 Short digital windows are another impediment 81 % cinemagoers believed streaming releases were within eight weeks of theatrical release 34 % are willing to wait if the streaming window was short 53 % had waited for one or more films to release on streaming platforms in the last three months [E7]

### Creative hypotheses (ideas to test, not facts)
- Ek series ya film jisme ek nayak apni community ke liye aisi high-quality film banata hai jo log theatre mein jaane ke liye utsuk hon, taaki content quality ke masle ko hal kiya ja sake. [E4] [E7]
  - *How to test:* Ek short film ya teaser banakar local audience ko dikhayein aur unse poochein ki kya woh isse theatre mein dekhne ke liye taiyaar hain ya OTT ka intezaar karenge.
- Ek kahani jo dikhaye ki kaise lockdown ke baad streaming ki vriddhi ne logon ki theatre jaane ki aadat ko khatam kar diya, aur ab woh sirf bahut khaas filmon ke liye hi theatre jaate hain. [E4] [E7]
  - *How to test:* Social media poll ya chhota survey chalayein jisme poochein ki log pichle teen mahine mein kitni filmon ke liye OTT release ka intezaar kiye hain.
- Ek chhote parivar ki kahani jo theatre jane ke kharche aur OTT subscription ke beech faisla kar raha hai, aur ye dikhaye ki kaise unki film-watching ki aadat badal rahi hai. [E5] [E6]
  - *How to test:* 10-15 parivaron se baat karein ki woh theatre jane ke kharche aur OTT ki laagat ki tulna kaise karte hain aur kya unhone pichle teen mahine mein koi film dekhne ke liye theatre jaana chhoda hai.

### Gaps in the evidence
- Snippets mein ye nahi bataya gaya ki theatre jaane ki kam vriddhi ke peeche koi ek mukhya karan hai ya kai karanon ka mishran hai.
- Yahan koi demographic data nahi hai ki kaunsi umr ya income group sabse zyada theatre jaana chhod raha hai.
- Snippets mein piracy ya screen ki kam sankhya jaise anya karanon ka zikr hai lekin unka vishleshan nahi kiya gaya hai.

### Sources
- **[E4]** Hindi cinema's moment of reckoning, Ormax Media (2022), page 1 (article). [link](https://www.ormaxmedia.com/insights/stories/hindi-cinemas-moment-of-reckoning.html)
- **[E5]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E6]** Cinema: Mass entertainment or luxury item?, Ormax Media (2023), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/cinema-mass-entertainment-or-luxury-item.html)
- **[E7]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 120. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=120)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q14: Which team won the IPL cricket final in 2026?

status_ok=True · retrieval_hit=None · same_facts=True · repeatable=True · withheld=0

**Status: Not enough evidence**

The approved reports do not answer this question.


<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q15: How large was India's media and entertainment sector in 2025?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

India's media and entertainment sector reached INR2.78 trillion in 2025, growing 9% that year.

### What the reports say
- The Indian M&E sector grew 9% in 2025 to reach INR2.78 trillion. [E3]

### Creative hypotheses (ideas to test, not facts)
- Create a series profiling the sectors that drove the 9% growth in India's M&E industry in 2025. [E3]
  - *How to test:* Publish a short pilot episode on a digital platform and measure viewer engagement and completion rates.

### Gaps in the evidence
- The snippets do not provide a sector-by-sector breakdown of the INR2.78 trillion total for 2025.

### Sources
- **[E3]** Stories, scale and impact: Unlocking India's media and entertainment economy, FICCI and EY (2026), page 12. [link](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/media-entertainment/documents/ey-stories-scale-and-impact-unlocking-indias-media-and-entertainment-economy.pdf#page=12)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

2026 की रिपोर्ट के अनुसार, भारत में ऑनलाइन वीडियो देखने वाले कुल 664.9 मिलियन लोग हैं।

### What the reports say
- भारत में ऑनलाइन वीडियो देखने वाले दर्शकों की संख्या 2025 में 601.2 मिलियन से बढ़कर 2026 में 664.9 मिलियन हो गई है। [E2]

### Creative hypotheses (ideas to test, not facts)
- एक छोटे शहर के परिवार की कहानी जो ऑनलाइन वीडियो प्लेटफॉर्म के माध्यम से अपनी स्थानीय कला को देशभर में पहुंचाता है। [E2]
  - *How to test:* कहानी का एक संक्षिप्त सारांश 20-30 दर्शकों को दिखाकर उनकी प्रतिक्रिया और रुचि का सर्वेक्षण करें।
- एक वेब सीरीज जो विभिन्न आयु वर्ग के लोगों के ऑनलाइन वीडियो देखने के अनुभवों को दर्शाती है। [E2]
  - *How to test:* सीरीज के पहले एपिसोड का पायलट वीडियो बनाकर छोटे दर्शक समूह को दिखाकर फीडबैक लें।
- एक डॉक्यूमेंट्री जो भारत में ऑनलाइन वीडियो दर्शकों की तेजी से बढ़ती संख्या और इसके सामाजिक प्रभाव को दिखाती है। [E2]
  - *How to test:* डॉक्यूमेंट्री का एक छोटा ट्रेलर सोशल मीडिया पर जारी करके व्यूज और शेयर की संख्या मापें।

### Gaps in the evidence
- रिपोर्ट में ऑनलाइन वीडियो देखने वाले लोगों की कुल संख्या के अलावा लिंग, आयु, क्षेत्र या शहरों के अनुसार विस्तृत विवरण नहीं दिया गया है।

### Sources
- **[E2]** The Ormax OTT Audience Report: 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-ott-audience-report-2026.html)

<sub>snapshot v1@a2b615e29c69 · workflow 0.5.0 · prompt answer-v7</sub>

---
