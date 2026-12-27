# Keyword cannibalization: find GSC queries where your own pages compete

Sources: [Hridoy Reh (@hridoyreh), 25 December 2026](https://x.com/hridoyreh/status/2136396532882805024) and [虹安 (@yaohongan2025), 26 December 2026](https://x.com/yaohongan2025/status/2136775026179461151), who quotes Hridoy and adds a way to pull query-plus-page data. See the [audit log](../audit-log/2026-12-27-gsc-keyword-cannibalization.md) and [source note](source-notes/2026-12-27-gsc-keyword-cannibalization.md).

**What it is.** A six-step Search Console routine for finding queries where two or more of your own pages appear, then deciding whether to merge, redirect or keep both. 虹安's post adds the data step: the standard export gives queries and pages in separate files, so use the GSC query → Pages view for a few queries, or the Search Analytics API with both dimensions for many.

**When to use.**
- Several of your pages get impressions for the same query.
- You are deciding whether a weak page should be merged or redirected.
- You want a check that uses Search Console data you already have.

**Do not use it to** redirect pages that answer different questions, delete content as a default, or promise a ranking gain. Check intent before any merge or redirect. No live-site change without the owner's approval.

## The six steps (Hridoy Reh)

1. Open Google Search Console.
2. Export your last three months' queries.
3. Find queries that trigger more than one URL.
4. Check which URL gets more clicks.
5. Redirect the weaker page if it is genuinely redundant.
6. Strengthen internal links.

His point: "You're not creating more content. You're making existing content work harder."

## The step the export does not give you (虹安)

The export lists queries in one file and pages in another; they do not line up. Two ways to get both:

1. **Few queries:** in Search Console, click the query, then open the **Pages** view to see how many pages show for it.
2. **Many queries:** use the Search Console API and pull **query + page** together (dimensions `["query","page"]`).

The prompt he gives (Chinese, then English):

> 找出同一个词有两页以上都有展示的，列出每页的点击和排名，判断它们回答的是不是同一个问题。先列表，别改。

"Find queries where two or more pages have impressions. List clicks and position for each page, and judge whether they answer the same question. List first; do not change anything."

Rule: merge or redirect only if they answer the same question. If they do not, leave both pages.

## Check with Google's API docs (27 December 2026)

- The Search Analytics `query` method takes `dimensions[]`: "You can use any dimension name … as well as date and hour". Grouping by both query and page is allowed.
- `rowLimit` is 1–25,000 (default 1,000); `startRow` pages through results.
- The web UI "click the query → Pages" step is from 虹安's post and Hridoy's screenshot; it was not tested here on a live property.

## What to record

For each query: query text; page URL; clicks; impressions; CTR; position; date range; decision (keep, merge, redirect); reason (same intent or not); change date; check date.

## Limits

- Two practitioner posts, no dataset or test. The screenshot in Hridoy's post is a GSC table with 74 rows; the site is not named.
- Export and API limits change; check Google's current docs before relying on them.
- A GSC query report is not proof of intent. Read the pages before a merge or redirect.
- No redirect, delete, publication or site change without the owner's approval.
