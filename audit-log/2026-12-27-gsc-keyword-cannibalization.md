# Keyword cannibalization via Search Console — 27 December 2026

## Request, source and placement

Ihusan Telegram 42609 (27 December 2026 00:03 GMT) sent two X posts with the note "Agen seo repo prs": Hridoy Reh (25 December) and 虹安 (26 December). This continues the agent-seo-blueprint lane: read the source, check what it says, save it in the skill with limits, and raise PRs.

- Hridoy Reh (@hridoyreh), 25 December 2026 09:40 UTC: "Most SEOs optimize pages individually. Instead, find keywords where YOUR OWN pages compete against each other." Six steps, one GSC screenshot. At capture 27 December 2026 00:05 GMT: 3,008 views, 30 likes, 3 reposts, 10 replies, 22 bookmarks.
- 虹安 (@yaohongan2025), 26 December 2026 10:44 UTC: a Chinese quote-post of Hridoy's post, adding the GSC data-pull step. At capture: 600 views, 7 likes, 2 replies, 6 bookmarks.

Placement: new reference `references/gsc-keyword-cannibalization.md`; one `SKILL.md` route row. It links `workflows/site-audit.md` and `workflows/technical-seo-maintenance.md`. No new workflow, script or schedule.

## What the posts say

- Hridoy: (1) open Search Console; (2) export the last 3 months of queries; (3) find queries that trigger more than one URL; (4) check which URL gets more clicks; (5) redirect the weaker page if it is genuinely redundant; (6) strengthen internal links. "You're not creating more content. You're making existing content work harder."
- 虹安: as inner pages grow, two pages can compete for one query. Hridoy's method works, but step one is awkward: the export gives queries in one file and pages in another, so they do not match. Options: for a few queries, click the query in Search Console and switch to the Pages view; for many, use the Search Console API to pull query + page together. Then prompt: "Find queries where two or more pages have impressions, list clicks and position per page, and judge whether they answer the same question. List first; do not change anything." Merge or redirect only if the answer is the same question; otherwise leave both.

## Checks on 27 December 2026

- Google's Search Analytics API docs confirm that `dimensions[]` can group by query and page; `rowLimit` is 1–25,000 (default 1,000) and `startRow` pages through results.
- The web UI "click a query then open Pages" step is described by 虹安 and shown in Hridoy's screenshot; not tested here on a live property.
- Hridoy's screenshot is a GSC table (74 rows, 10 per page) with no site named; it illustrates the columns, not a dataset.
- No dataset, test or ranking result in either post.

## Limits to carry into the reference

- Two practitioner posts, not a study. GSC query data shows correlation, not intent.
- Only merge or redirect when the two pages answer the same question; otherwise leave both.
- Read the pages and check intent before any merge, redirect or internal-link change.
- No redirect, delete, publication or site change without the owner's approval.

## Disposition

Add `references/gsc-keyword-cannibalization.md`; one `SKILL.md` route row; this audit log and the source note with Hridoy's screenshot. Route to site-audit and technical-seo-maintenance workflows. Do not treat the posts as proof of ranking gains.
