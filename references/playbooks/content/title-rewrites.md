---
title: Title Tag Rewrites
area: content
operational_addition: true
source_scope: SERP display rules change; verify against live results for the target query set
official_source: https://developers.google.com/search/docs/appearance/title-link
field_lead: https://github.com/Illyism/seo-skills (seo-title-optimization, commit 805c9c8)
---

# Title Tag Rewrites

Use this when pages rank lower than their content deserves, when titles were written without the query set in view, or as the second step of a repo SEO pass. Titles are the highest-leverage string on the page and the easiest to make worse.

## Before writing

1. Pull the query set per page from Search Console: impressions, clicks, CTR, average position, 90 days. A page with no impressions has no title problem; it has a demand or indexation problem.
2. Pull the live SERP for the primary query. Record what the top five results actually promise. The title competes with those, not with a style guide.
3. Write the intent of the query in one sentence. If the sentence and the page's job differ, fix the page, not the title.

## Rules

- Front-load the words a buyer would search. Brand suffix goes last, separated by a pipe or a dash, and is optional on long titles.
- Match the query's noun. If the searcher writes "pricing", the title says pricing, not "plans and packages".
- One clear promise. Two compound benefits read as noise in a 60-character window.
- Keep the primary phrase within roughly the first 60 characters. Google rewrites long titles, and a rewritten title is a guess at your intent.
- No clickbait the page cannot keep. A title that oversells raises bounce and lowers the next impression's value.
- Sentence case or title case, chosen once per site. Consistency is a trust signal, not a ranking factor.
- Every title in the set must be unique. Duplicate titles across templates are a template bug, not an editorial one.

## Rewrite procedure

1. Group pages by template. Rewrite the template rule first, then the exceptions.
2. Draft three variants per page in `seo/title-rewrites.csv`: `url,current,query,intent,variant_a,variant_b,variant_c,chosen,reason`.
3. Check length and duplication with a script or a sort, not by eye.
4. Ship in one release per template so the measurement window is clean.
5. Record the ship date per page. Measure at 14 and 28 days; a title change needs at least two weeks before any claim.

## What to do with the result

- CTR up, position flat: the title worked.
- Position up, CTR flat: the content or the query set moved, not the title.
- Both flat: revert or try variant B. Do not stack a second change in the same window.
- Position down after a rewrite: revert. Google sometimes re-evaluates the page against the new promise.

## Evidence rules

- Do not claim a CTR lift from a title change without a before and after window of equal length, per page, with the ship date recorded.
- Do not invent benchmark CTRs. Use the site's own baseline.
- Do not rewrite titles on pages with no impressions and call it SEO work. Fix demand first.
- Keep the old title in the CSV. A rewrite without a revert path is a one-way door.
