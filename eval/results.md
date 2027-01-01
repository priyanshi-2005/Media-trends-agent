# Evaluation summary

```
{
 "questions": 16,
 "errors": 14,
 "status_ok": 2,
 "retrieval_hit": "2/2",
 "same_facts": 1,
 "average_fact_overlap": 0.75,
 "repeatable": 2,
 "same_wording": 0,
 "same_retrieval": 2,
 "degraded_runs": 0
}
```

| id | status | status ok | right source | same facts | fact overlap | repeatable | same passages | withheld | s |
|---|---|---|---|---|---|---|---|---|---|
| q01 | answered | True | True | True | 1.0 | True | True | 0 | 10.6 |
| q02 | answered | True | True | False | 0.5 | True | True | 0 | 27.8 |
| q03 | ERROR |  |  |  |  |  |  |  |  |
| q04 | ERROR |  |  |  |  |  |  |  |  |
| q05 | ERROR |  |  |  |  |  |  |  |  |
| q06 | ERROR |  |  |  |  |  |  |  |  |
| q07 | ERROR |  |  |  |  |  |  |  |  |
| q08 | ERROR |  |  |  |  |  |  |  |  |
| q09 | ERROR |  |  |  |  |  |  |  |  |
| q10 | ERROR |  |  |  |  |  |  |  |  |
| q11 | ERROR |  |  |  |  |  |  |  |  |
| q12 | ERROR |  |  |  |  |  |  |  |  |
| q13 | ERROR |  |  |  |  |  |  |  |  |
| q14 | ERROR |  |  |  |  |  |  |  |  |
| q15 | ERROR |  |  |  |  |  |  |  |  |
| q16 | ERROR |  |  |  |  |  |  |  |  |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

status_ok=True · retrieval_hit=True · same_facts=True · repeatable=True · withheld=0

**Status: Answered**

According to the 2026 report, 57% of Hindi box office comes from audiences below the age of 30.

### What the reports say
- 57% Hindi box office comes from audiences below the age of 30. [E1]

### Creative hypotheses (ideas to test, not facts)
- Write a coming-of-age Hindi film centered on college friends who plan their lives around first-day movie releases. [E1]
  - *How to test:* Post a short concept teaser on Instagram and YouTube targeting users aged 15-30 and measure engagement and comment sentiment.
- Create a series where each episode follows a different under-30 audience member deciding which Hindi film to watch on opening weekend. [E1]
  - *How to test:* Run a small poll among college students asking which opening-weekend film factors matter most to them.

### Gaps in the evidence
- The snippet does not provide a breakdown of the under-30 share by specific age bands, region, or genre.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

status_ok=True · retrieval_hit=True · same_facts=False · repeatable=True · withheld=0

**Status: Answered**

Hindi film audiences discover new films mainly through digital channels, with YouTube, Instagram, and online ticketing apps as the top three sources, followed by in-theatre advertising; among ticketing apps, BookMyShow has the highest recall, followed by District.

### What the reports say
- Film marketing sources are dominated by digital, with YouTube, Instagram and online ticketing apps being the top 3 sources, followed by in-theatre advertising. [E1]
- Among ticketing apps, BookMyShow has the highest recall, followed by District. [E1]

### Creative hypotheses (ideas to test, not facts)
- A short film about a young filmmaker who promotes their debut movie exclusively through YouTube and Instagram teasers, then watches BookMyShow become the main driver of ticket sales. [E1]
  - *How to test:* Release two identical micro-trailers for a short film—one on YouTube/Instagram and one only via in-theatre posters—and compare which channel drives more BookMyShow ticket clicks over one week.
- A series following two rival theatre marketers, one betting everything on Instagram influencers and the other on BookMyShow banner placement, racing to fill seats for the same Friday release. [E1]
  - *How to test:* Run a small A/B test with two similar indie films: promote one through Instagram reels and the other through BookMyShow app banners, then track ticket sales and audience recall after two weeks.
- A rom-com where two strangers keep meeting at the cinema because they both saw the same film’s YouTube trailer and booked through BookMyShow, eventually falling in love while arguing over which app is better. [E1]
  - *How to test:* Post a concept poll on Instagram asking followers which discovery source—YouTube, Instagram, or ticketing app—most influenced their last theatre visit, and compare responses to BookMyShow recall.

### Gaps in the evidence
- The snippets do not provide percentage breakdowns or relative importance of each marketing source.
- They do not cover non-digital discovery channels such as word of mouth, television, newspapers, or radio.
- They do not specify how discovery sources differ by age group, gender, or region.
- They do not explain why BookMyShow has higher recall than District or how recall translates into actual ticket purchases.

### Sources
- **[E1]** The Ormax Bollywood Audience Report (TOBAR) 2026, Ormax Media (2026), page 1 (public highlights). [link](https://www.ormaxmedia.com/insights/stories/the-ormax-bollywood-audience-report-tobar-2026.html)

<sub>snapshot v1@093bfff818dd · workflow 0.9.0 · prompt answer-v9</sub>

---

## q03: What stops people from going to theatres more often to watch Hindi films?

**ERROR** RateLimitError: Error code: 429

## q04: How big is India's OTT audience and how fast has it grown?

**ERROR** RateLimitError: Error code: 429

## q05: What are the different types of Hindi film-goers?

**ERROR** RateLimitError: Error code: 429

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

**ERROR** RateLimitError: Error code: 429

## q07: Which genres dominate Indian streaming originals?

**ERROR** RateLimitError: Error code: 429

## q08: What are micro dramas and how large is their audience in India?

**ERROR** RateLimitError: Error code: 429

## q09: How do Indian viewers decide what to watch on OTT platforms?

**ERROR** RateLimitError: Error code: 429

## q10: Who do people usually watch Hindi films with in theatres?

**ERROR** RateLimitError: Error code: 429

## q11: How is connected TV changing how families watch shows and films?

**ERROR** RateLimitError: Error code: 429

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

**ERROR** RateLimitError: Error code: 429

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

**ERROR** RateLimitError: Error code: 429

## q14: Which team won the IPL cricket final in 2026?

**ERROR** RateLimitError: Error code: 429

## q15: How large was India's media and entertainment sector in 2025?

**ERROR** RateLimitError: Error code: 429

## q16: भारत में ऑनलाइन वीडियो देखने वाले कुल कितने लोग हैं?

**ERROR** RateLimitError: Error code: 429
