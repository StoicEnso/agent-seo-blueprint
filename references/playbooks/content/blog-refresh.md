---
title: Blog Refresh
area: content
operational_addition: true
source_scope: Search Console data shape changes; verify metrics at run time
official_source: https://developers.google.com/search/docs/appearance/ai-features
field_lead: https://github.com/Illyism/seo-skills (blog-refresher, commit 805c9c8)
---

# Blog Refresh

Use this before writing anything new. A post on page two with 500 impressions is usually cheaper to move than a new post is to rank. Refresh is the highest-return content work available and the easiest to fake, so the procedure is deliberately boring.

## Phase 1: select by evidence

1. Pull 90 days of Search Console data at page and query level.
2. Shortlist pages with position 4 to 20 and at least 100 impressions. That band is the refresh window: Google already understands the page and the searcher is not satisfied.
3. Exclude pages with a wrong intent match. A pricing query answered by a blog post needs a different page, not a refresh.
4. Rank the shortlist by impressions multiplied by the gap to position 3. Work top to bottom.

Output `seo/refresh-queue.csv` with `url,query,impressions,position,ctr,intent-gap,expected-effort,priority`.

## Phase 2: diagnose

For each page, answer in writing:

- Which query does the page actually answer, versus which it was meant to answer?
- What does the current top three show that the page lacks: a table, a tool, a current date, a first-hand number, a direct answer?
- Is the content still true? Prices, product names, screenshots and legal details rot fastest.
- Does the page answer the question in the first screen, or only after three paragraphs of setup?

## Phase 3: rewrite

1. Fix the answer position first. The direct answer goes in the first paragraph, then the detail.
2. Add the missing evidence type. If competitors show a table, build a better table with sourced numbers.
3. Update every fact that has a date attached. Remove claims that cannot be re-verified.
4. Add internal links to the money pages the reader needs next, placed in the body.
5. Rework headings into questions a buyer would ask, without keyword stuffing.
6. Keep the URL. A refresh that changes the URL is a migration and needs a redirect map.

## Phase 4: ship and measure

- Record the ship date in `seo/log.md` with one dated line.
- Measure at 14 and 28 days: impressions, clicks, position, and which queries changed.
- Compare against the pre-refresh baseline, not against another page.
- If nothing moved after 28 days, the problem is demand, not the page. Stop refreshing it.

## Evidence rules

- Never state that a refresh caused a ranking change. Report the before and after, per query, with dates.
- Do not refresh ten pages at once on one template; you lose the ability to attribute.
- Do not delete sections with backlinks or internal links unless the link is rehomed.
- A refresh that adds words but no evidence is a longer version of the same page.

## Output

`seo/refresh-<slug>.md`: baseline table, diagnosis, change list, evidence added, internal links added, ship date, and the 28-day result once available.

For a short answer-first screen aimed at pages in positions 5–20, load [answer-first refresh](../../answer-first-refresh.md); this file remains the full refresh procedure.
