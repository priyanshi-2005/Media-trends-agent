# Evaluation summary

```
{
 "questions": 15,
 "errors": 14,
 "status_ok": 1,
 "retrieval_hit": "1/1",
 "repeatable": 0
}
```

| id | status | status ok | right source | repeatable | withheld | s |
|---|---|---|---|---|---|---|
| q01 | ERROR |  |  |  |  |  |
| q02 | ERROR |  |  |  |  |  |
| q03 | ERROR |  |  |  |  |  |
| q04 | ERROR |  |  |  |  |  |
| q05 | ERROR |  |  |  |  |  |
| q06 | ERROR |  |  |  |  |  |
| q07 | ERROR |  |  |  |  |  |
| q08 | ERROR |  |  |  |  |  |
| q09 | ERROR |  |  |  |  |  |
| q10 | partial | True | True | False | 0 | 118.4 |
| q11 | ERROR |  |  |  |  |  |
| q12 | ERROR |  |  |  |  |  |
| q13 | ERROR |  |  |  |  |  |
| q14 | ERROR |  |  |  |  |  |
| q15 | ERROR |  |  |  |  |  |

# Evaluation results

## q01: What share of Hindi box office comes from audiences under 30?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q02: Where do Hindi film audiences discover new films, and which marketing sources matter most?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: '{"summary": "Hindi film audiences discover new films primarily through digital channels, with YouTube, Instagram, and on'

## q03: What stops people from going to theatres more often to watch Hindi films?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q04: How big is India's OTT audience and how fast has it grown?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q05: What are the different types of Hindi film-goers?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q06: How much did dubbed South Indian films contribute to Hindi box office in 2024 compared with 2025?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q07: Which genres dominate Indian streaming originals?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q08: What are micro dramas and how large is their audience in India?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q09: How do Indian viewers decide what to watch on OTT platforms?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q10: Who do people usually watch Hindi films with in theatres?

status_ok=True · retrieval_hit=True · repeatable=False · withheld=0

**Status: Partly answered**

Hindi theatregoers most commonly watch films with friends or siblings, followed by spouse/partner, entire family, or alone.

### What the reports say
- On average across 24 post-pandemic Hindi films, 49% of theatre viewers went with friends or siblings. [E5]
- Spouse/partner accounted for 24%, entire family for 18%, and alone for 9% of accompaniment. [E5]
- 73% of audiences watch with friends, siblings, or spouse/partners, making theatre-going a social activity unlike family-centric TV or solo streaming. [E5]

### Creative hypotheses (ideas to test, not facts)
- Story idea: a Hindi film centred on a friend or sibling group's theatre outing, since this is the dominant accompaniment. [E5]
  - *How to test:* Run an Instagram poll among urban Hindi-film audiences asking who they usually watch movies with, and compare friend/sibling responses to other options.
- Story idea: a romance or date-night film marketed to couples, tapping the 24% spouse/partner segment. [E5]
  - *How to test:* Target married or partnered urban adults with a social-media ad for a couple-centric film concept and measure intent-to-watch clicks against a generic film ad.
- Story idea: position a family film as niche because only 18% watch with entire family; test family ticket demand before greenlighting. [E5]
  - *How to test:* Hold one family-oriented multiplex screening and track the share of family tickets sold versus friends or couples tickets.

### Gaps in the evidence
- Evidence does not show how accompaniment varies by film genre, region, city tier, or age group.
- No year-wise trend data for accompaniment within 2022-2026.

### Sources
- **[E5]** The Bollywood Accompaniment Report 2024, Ormax Media (2024), page 4 (public highlights). [link](https://ormaxmedia.com/data/insights/library/TheBollywoodTheatricalAccompanimentReport2024-OrmaxMedia.pdf#page=4)

<sub>snapshot v1@8ef1cf7747c9 · workflow 0.1.0 · prompt answer-v1</sub>

---

## q11: How is connected TV changing how families watch shows and films?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q12: हिंदी फिल्मों के बॉक्स ऑफिस में 30 साल से कम उम्र के दर्शकों का कितना हिस्सा है?

**ERROR** RuntimeError: Model did not return valid JSON: Expecting ',' delimiter: line 1 column 416 (char 415)

## q13: Hindi filmon ke liye log theatre kyun kam jaate hain?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q14: Which team won the IPL cricket final in 2026?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''

## q15: How large was India's media and entertainment sector in 2025?

**ERROR** RuntimeError: Model did not return valid JSON: no JSON object in reply: ''
