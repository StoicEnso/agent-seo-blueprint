# SpreadJam — ChatGPT search ranking and personalization (source note)

- X post: https://x.com/spreadjam/status/2137259156029767964 — 27 December 2026 18:47 UTC. At capture 28 December 2026 06:51 GMT: 57,899 views, 333 likes, 998 bookmarks, 18 reposts, 29 replies.
- Author: jam (@spreadjam); bio sells spreadjam.com (an AEO tool). The post ends with a 14-day free-trial link.
- Image: one screenshot of the OpenAI help page (804×868), read at capture; kept in the knowledge base, not copied into this repo.
- OpenAI page: https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization — fetched 28 December 2026 06:54 GMT; page said "Updated: 3 days ago"; headings "How ChatGPT search recommends and ranks results", "How Memory can change your results", "What can still affect results when Memory is off?".
- Claim review: [audit-log/2026-12-28-spreadjam-chatgpt-search-ranking.md](../../audit-log/2026-12-28-spreadjam-chatgpt-search-ranking.md).

## Summary

The post says OpenAI published a guide to how ChatGPT ranks and personalizes search, and draws six AEO lessons: query fan-out; three factors (relevance, recency, intent); personalization from Memory and other context; memory-off is not neutral; other search providers influence the Sources order; and a segment-by-segment test plan. The OpenAI page confirms query fan-out ("may turn your request into one or more search queries"), the three factors with examples, other providers influencing the Sources order, the Memory data sources, the limits when Memory is off, and the Temporary Chat unpersonalized option. It gives no weights. The post's own promise of a documentation link is missing.

## Checks on 28 December 2026

- Tweet text and stats from fxtwitter; the screenshot read.
- OpenAI page fetched (HTTP 200) and quoted in the reference.
- Not verified: that the OpenAI page was "just published" (page says updated three days ago); the platform frequency of any factor; the vendor's "autopilot" claim.

## Limits

- OpenAI's wording is "may" throughout. This is a description of factors, not a ranking formula.
- The poster sells an AEO tool. The action list is a sensible test plan, not proof.
- Personalization makes single observations weak. Use clean and context passes separately.
