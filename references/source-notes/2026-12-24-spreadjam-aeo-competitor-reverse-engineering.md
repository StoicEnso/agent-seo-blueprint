# jam: Claude Opus 5.6 AEO competitor reverse-engineering workflow (source note)

- X post: https://x.com/spreadjam/status/2135510535177396297 — 22 December 2026 22:59 UTC, jam (@spreadjam; 10,849 followers at capture).
- Captured: 24 December 2026. No attached image.
- Claim review: [audit-log/2026-12-24-spreadjam-aeo-competitor-reverse-engineering.md](../../audit-log/2026-12-24-spreadjam-aeo-competitor-reverse-engineering.md).

## Summary

A post about using Claude Opus 5.6, inside a website repository, to reverse-engineer competitors' AI search presence and implement changes.

1. Give Claude access to the business: product documentation, customer research, sales-call transcripts, website analytics and previous marketing campaigns. Have it work out how customers discover, evaluate and purchase.
2. Build a dataset of actual AI recommendations: ask Opus for 50–100 buyer questions at different purchase stages, run them across the major AI engines, and record every company recommended, the reasoning behind each recommendation, every website cited, inaccurate product information, and questions where the company does not appear.
3. Reverse-engineer why competitors are winning: have Opus investigate the sources behind each recommendation. A competitor may be recommended for an integration the product also supports; the cause could be outdated documentation, a stale comparison article, or no mention outside the company site.
4. Give Claude responsibility for the fixes: rewrite pages with incomplete product information, build pages for missing commercially valuable use cases, fix crawler access, update outdated documentation and code examples, identify publishers, prepare personalised outreach, and create pull requests for review. Priority rule: the changes that could improve recommendations across the greatest number of high-value purchasing questions.
5. Make the system recursive: store every prompt, answer, citation and change in the repository, and run a weekly audit that reruns the original questions, compares weeks, finds new sources and prepares the next changes.

The post closes with a promotion for the author's free open-source OpenAEO plugin (`/plugin marketplace add wespreadjam/openaeo`; `/plugin install openaeo@jam`) and says the post can be pasted into Claude to get an equivalent output.

## What the post shows and does not show

- It describes a method only: no data, sample, engine list, prompt list, model settings or before/after result.
- "AGI-like results" and "insane for AEO" are claims, not measurements.
- The author promotes their own plugin and gives no independent test of it.
- AI answers may not expose citations or reasons; a source link is a lead, not proof of cause.
- It does not discuss personalisation, model version, locale or repeat runs.

## Full post

See the [audit log](../../audit-log/2026-12-24-spreadjam-aeo-competitor-reverse-engineering.md) for the full summary and claim check.
