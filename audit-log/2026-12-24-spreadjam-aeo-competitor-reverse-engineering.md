# jam: Claude Opus 5.6 AEO competitor reverse-engineering — 24 December 2026

## Request, source and placement

Ihusan Telegram 41401 (24 December 2026 16:29 GMT): "Sav and raise prs for agenr seonblueprint repos" with [jam's post](https://x.com/spreadjam/status/2135510535177396297). This PR adds the saved source review and reference playbook.

Source: jam (@spreadjam), X post 22 December 2026 22:59 UTC. 696 likes, 83,781 views, 26 replies, 24 reposts and 1,736 bookmarks at capture. No attached image. It quotes Claude's launch post (@claudeai, 21 December 2026 19:36 UTC, announcing Claude Opus 5.6 and Claude Sonnet 5.6; 16,863,033 views and 102,347 likes at capture).

Placement: a new reference, `references/aeo-competitor-reverse-engineering.md`, next to `references/aeo-operations.md` (which cites jam's earlier 27 November 2026 checklist). One route row in `SKILL.md`. The workflow routes work through the existing GEO audit, AI answer visibility, content, technical, authority and monitoring workflows; no new tracker or schedule.

## Claim

"opus 5.6 is an insane for AEO." Instead of using Claude to write blog posts, have it reverse-engineer competitors' entire AI search presence and implement the changes needed to compete. Five steps:

1. Give Claude access to the business (product documentation, customer research, sales-call transcripts, website analytics, previous marketing campaigns).
2. Build a dataset of actual AI recommendations: have Opus generate 50–100 buyer questions at different purchase stages, run them across the major AI engines, and collect every company recommended, the reasoning behind each recommendation, every website cited, inaccurate information about the product, and questions where the company does not appear.
3. Reverse-engineer why competitors are winning: investigate the sources behind each recommendation. A competitor may be recommended for an integration the product also supports; the cause may be outdated documentation, a stale comparison article, or no mention outside the company site.
4. Give Claude responsibility for the fixes: rewrite incomplete pages, build missing use-case pages, fix crawler access, update docs and code examples, identify publishers, prepare personalised outreach, and create pull requests for review. Priority rule: which changes could improve recommendations across the greatest number of high-value purchasing questions?
5. Make the system recursive: store every prompt, answer, citation and change in the repository, and run a weekly audit that reruns the questions, compares weeks, finds new sources and prepares the next set of changes.

The post ends with a plugin promotion: `/plugin marketplace add wespreadjam/openaeo` and `/plugin install openaeo@jam`, described as free and open source.

## What the evidence does not show

- No dataset, prompt list, engine list, model settings, sample size, before/after result or case study is given.
- "AGI-like results" is promotional language, not a measured claim.
- The author promotes their own plugin; no independent test or comparison is given.
- AI answers may not expose citations or reasoning. A source link is a lead; tracing a recommendation to a page stays a hypothesis until the page is checked.
- The post does not address personalisation, model version, locale, date or repeat sampling; answers can change for reasons unrelated to the fixes.
- "Major AI engines" and "every website cited" are undefined; record visible citations only.
- Crawler-access fixes differ by engine and between search and training; check provider documentation.
- A weekly audit is not bounded here; use the existing review cadence and question panel.
- No image was attached.

## Live check

- X post and quoted launch post fetched 24 December 2026 via FxTwitter. Numbers above are at capture.
- The OpenAEO repository (github.com/wespreadjam/openaeo) is public under MIT: 1,909 stars, 188 forks, created 29 November 2026, last pushed 1 December 2026. Its README shows the same two plugin commands.
- The full edition already covers Jam's earlier OpenAEO posts in `references/openaeo-buyer-audit.md`; this PR adds the separate five-step workflow from the 22 December post and leaves that file unchanged.
- No plugin install, no prompt run, no account, no outreach.

## Disposition

Add `references/aeo-competitor-reverse-engineering.md` as a dated method reference with guardrails, one `SKILL.md` route row, this audit log and the source note. Route the work through existing workflows. Do not install the plugin or treat the method as a measured lever.
