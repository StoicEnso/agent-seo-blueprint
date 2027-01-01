---
title: Competitor Ad-Spend Question Mining
area: research
---

# Competitor Ad-Spend Question Mining

**What it is.** A way to choose the buyer questions for an AEO programme from competitors' paid search spend instead of inventing them. If five competitors have paid for the same searches for six months, those searches are evidence of commercial value. SpreadJam's jam posted the method on 1 January 2027 ([source post](https://x.com/spreadjam/status/2138852968531210257), [source note](../../source-notes/2027-01-01-spreadjam-competitor-ad-spend-questions.md), [audit log](../../../audit-log/2027-01-01-spreadjam-competitor-ad-spend-questions.md)).

**When to use.**
- Before an [AI answer visibility loop](../../../workflows/ai-answer-visibility-loop.md), when the question set would otherwise be guesswork.
- You have a paid-search intelligence tool that shows competitors' ads and the searches behind them.
- You can run the resulting questions across the approved AI engines.

**Do not use it to** claim a question is asked of AI just because a competitor bids on it, to promise demand, or as a second visibility tracker. Keep the output in the existing question panel and record format.

## Method

1. **Pick five competitors** who are winning the customers you want.
2. **Enter their domains in Semrush** (or the equivalent you are licensed for) and open their paid-search view.
3. **Find the searches they pay to appear for** on Google.
4. **Keep the consistent ones.** Filter to searches they have paid for over the last six months or more — continuity is the signal, not a short test.
5. **Study the landing pages, offers and products** behind those ads.
6. **Give that data to Claude with this prompt** (verbatim from the post):

   ```text
   analyze this data to understand which customers my competitors are paying to acquire.

   identify their most commercially valuable use cases, recurring customer problems and reasons someone would purchase their products.

   turn these findings into 100 natural questions potential customers would ask AI before making a purchase.

   group them by customer type, purchasing intent and relevance to my product.

   prioritize the questions based on how consistently competitors advertise against the underlying searches.
   ```

7. **Check the questions before using them.** Read the 100 for duplicates, brand-specific or unservable ones, and whether each maps to a use case or page you can actually satisfy. Cut or rewrite before they enter the panel.
8. **Run them across ChatGPT, Gemini, Claude and Perplexity**, using the same engine set, locale and record fields as the [AI answer visibility loop](../../../workflows/ai-answer-visibility-loop.md).
9. **Read the results for four things:** which competitors AI recommends for those questions, which customer segments you are invisible to, which websites influence the answers, and which searches to work on first.

## Decision criteria

- A question is a **priority** when several competitors advertise against its underlying search consistently and you are absent or misdescribed in AI answers for it.
- A question is a **later test** when the search is expensive or the segment is small.
- A question is **out of scope** when you cannot serve it truthfully even if you rank.
- Paid search spend is a proxy for commercial intent, not proof that buyers ask AI the same question. Record the paid-search input and the AI answer separately.

## Pitfalls

- Using every current ad instead of the ones with six months of history.
- Treating the generated questions as final without checking relevance, brand terms and fit with real pages.
- Assuming a bid proves AI demand or that ranking in AI answers will win the customer.
- Running one engine, one locale or one account state and treating the result as the market.
- Copying competitor ad copy or landing-page claims into your pages.
- Second-guessing a small sample. The method gives a shortlist, not statistical proof.

## Related

[[aeo-competitor-reverse-engineering]], [[competitor-research]], [[question-research-and-youtube]], [[search-intent]].
