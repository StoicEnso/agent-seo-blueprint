---
title: Key SEO Metrics & Thresholds — KD, Authority, Volume, CPC
area: research
source_lessons: ["02-07"]
tools: [ahrefs, serp]
---

# Key SEO Metrics & Thresholds — KD, Authority, Volume, CPC

**What it is.** Provider-specific estimates used alongside current SERP evidence and business context. Course thresholds are exploratory heuristics, not ranking, backlink, timing or revenue promises.

**When to use.** When collecting or comparing keyword candidates, selecting project-specific filters, or prioritising a page map.

**Method.**
1. **Keyword Difficulty (KD).** Preserve the provider, definition, market and capture date. Ahrefs KD and another provider's KD are not interchangeable measurements. A low score is a screening signal; it does not specify a required backlink count or time to rank. Inspect the actual competing pages, intent and capabilities.
2. **Authority metrics.** Ahrefs DR/UR and Moz DA/PA are distinct proprietary estimates, not Google ranking scores. Keep domain and page measures separate. Do not convert an authority-score difference into a fixed multiplier of link value. Review relevant editorial links, exact-page competition and user value rather than a score alone.
3. **Search volume.** Record source, period, country, search engine, unit and provider grouping. Estimates are not exact market totals; related variants may overlap. GSC impressions are the property's observed appearances, not all searches in a market. Use the project's actual customer market rather than defaulting to US demand.
4. **CPC and value.** A provider's CPC estimate can be a commercial clue. It is not proof of margin, willingness to pay for this offer or SEO profitability. Low CPC or low search volume does not automatically reject a high-value customer job.
5. **CTR and scenarios.** Use comparable first-party query/page/device evidence where available. Any click/conversion curve is `MODELLED`, with explicit assumptions and a sensitivity range; do not apply fixed rank-to-click percentages as observations. SERP features and intent affect clicks.
6. **Verdict.** Combine live SERP fit, distinct page value, observed customer need, product truth, delivery capacity, conversion path and available evidence. Use volume/KD thresholds only as optional filters with a documented business reason. Keep unknowns and rejected alternatives visible.

**Decision criteria / heuristics.**
- Historical course filters such as KD < 20 are starting views, not universal go/no-go rules.
- A low-volume, high-margin service query can outrank a larger generic query on documented business value.
- A low-DR/UR incumbent is not proof that a newcomer will beat it.
- Do not sum overlapping keyword estimates into market size without a stated deduplication/grouping method and uncertainty.
- An AI assistant may retrieve or classify sourced data; it must not invent volume, KD, CPC, trends or prompt-demand figures.

**Example.** A current buyer query has a small provider-estimated volume, a verified fit to the offer, a useful answer that competitors lack and a working lead path. Retain it for a bounded review rather than rejecting it at an arbitrary volume cutoff. No ranking or revenue outcome is established.

**Pitfalls.** Mixing provider definitions; relabelling estimates as measurements; treating GSC appearances as market volume; assuming authority-score arithmetic determines link value; and calling a scenario a forecast without assumptions.

**Related.** [[keyword-fundamentals]], [[match-and-exceed]], [[competitor-research]], [[finding-and-validating-niches]], [[number-reconciliation]]. Course ref: 02-07 (key SEO metrics). Current source boundary: https://developers.google.com/webmaster-tools/v1/searchanalytics/query.

## Recurring-work provenance boundary

For recurring prioritisation, attach source, capture date, date window, country, search engine, unit and one status: `OBSERVED`, `PROVIDER_ESTIMATE`, `MODELLED`, or `UNKNOWN`. Tool disagreement stays visible. Do not relabel GSC impressions as market demand, sum overlapping estimates without a deduplication method, turn authority scores into fixed link value, or treat optional thresholds as universal rules.
**Related.** [[keyword-fundamentals]], [[match-and-exceed]], [[competitor-research]], [[finding-and-validating-niches]]. Course refs: 02-07 (key SEO metrics).

## Scope of the numerical heuristics

The course thresholds above and the [2023 Figcomponents thread](https://x.com/dannypostma/status/1646368426246680579)
are screening examples, not rank, backlink-count or timing promises. KD is a tool's
estimate; it does not prescribe ten backlinks or a first-page deadline. Inspect the
actual ranking pages, search intent and SERP features with `winnability-and-serp-regimes.md`.
DR/DA/UR are provider metrics, not Google ranking scores; a ten-point increase does
not establish a tenfold increase in link value. CPC is advertiser evidence, not
proof of this product's willingness-to-pay or conversion rate. Low volume can still
serve a high-value niche. Use the target market, not an automatic US preference.
Forecast clicks and paid outcomes separately under `number-reconciliation.md`.
