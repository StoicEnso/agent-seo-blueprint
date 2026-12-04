# First, daily, weekly and monthly search reviews

This is a checklist for the existing Site Audit, Monitoring, Content Production, and Technical SEO Maintenance workflows. It is not a new job or a requirement to install a tool. Use existing authorised inputs and the same project board. A stand-alone SEO review can use this without running the backlink pilot.

## First review: choose the next action

1. Record the buyer task, commercial page and conversion event, page types, property/host/locale, data access, latest complete window and most recent releases. Save the baseline and a small set of stable issue IDs in the existing board. Prefer this order: collect missing evidence → unblock an important live page → improve an existing relevant page → investigate a genuinely missing page, tool or editorial link. Leave out steps that do not apply. Return one next action or a clear no-change reason, its evidence, owner and next check.
2. Start the indexing sample with important pages that lost clicks and still should be indexed, then high-value search pages, then representative sitemap/template URLs. Mark intentional noindex, canonical alternates, or removed URLs as expected when appropriate. Keep a fixed comparison cohort and a separately labelled rotating sample. Record intended state, inspection source, reason, inspection timestamp/cache age, and current live HTTP/canonical/directive. A live fetch is not proof of Google index state. Stay within authorised inspection scope and quota; mark missing, partial and stale inputs explicitly.
3. For programmatic templates, sample a representative mix of variants before expansion (including sparse, near-duplicate and edge cases). Check a distinct buyer task, useful original or licensed evidence, crawlable navigation, canonical/indexability and a working user path. Hold thin or empty variants. Do not copy a creator’s page count, request indexing or buy credits as a substitute for these checks.

## Daily: only new material signals

Use the existing board and normal Monitoring pass. Check source freshness and only material changes to priority pages, conversion paths, releases, or timely eligible expert requests. Inspect a flagged URL rather than rerunning the whole crawl. Distinguish outage, intentional removal, stale data and change in search behaviour. Log the evidence, issue ID, owner and next check, or `no_change`. Do not run the AI panel or request indexing daily.

## Weekly: compare, diagnose and pick one action

- **Indexing transitions:** Compare the same cohort with the same scope. Key on exact stable URL; record previous → current Google inspection reason, freshness, and expected intent. Brief a fix for a fresh, unexpected change that affects a priority URL or common template. Keep intentional exclusions and aged/unknown findings aside; a new rotating URL has no prior state. Stop at a draft or an existing approved handoff. No new routine or URL submission.
- **Query and page opportunities:** Use the existing GSC review. Compare complete matched windows by query + page, country and device where useful; check intent, SERP features, impressions and position before interpreting CTR (click-through rate). Select one intervention: test the title/snippet when visibility and intent are comparable, improve the answer/design when the page misses the task, or brief a new page only when no existing answer fits. Note what changed, date and first eligible read. Normally avoid another material edit to that same page before the first comparable 28-day result; break the hold for technical, factual or conversion regressions, note the exception, and restart or split measurement. Use 56 days if traffic is sparse and label seasonal or release confounds. Do not call a Google update causal because the dates match.
- **AI and backlinks:** Run the existing fixed buyer panel only when due. Report Google’s dedicated generative AI Search impressions and, only when visible for the same property and window, its clicks and report CTR. Google announced the additional metrics on [1 December 2026](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights); do not infer them from ordinary Search clicks or treat missing fields as zero. Keep Google Search, Discover, other assistants and first-party conversions separate. If backlinks are in scope, use [Backlink Operations](backlink-operations.md#7-cadence-what-the-agent-checks-and-when).

**Article refresh:** When current evidence warrants a material revision, use the [article refresh checklist](article-refresh-dates.md) for the `article-refresh` tag, date handling, weekly communication and outcome review.

## Monthly: check internal click depth

Reuse a saved crawl or an authorised bounded crawl. Measure the fewest navigable same-site HTML link hops from the canonical home page (home = 0). Traverse followed page links level by level; keep navigation/footer edges separate from contextual links. Normalise verified redirects and aliases to the final canonical. Compare reachable pages with the sitemap and inventory of intended indexable URLs. A sitemap URL with no observed path is an orphan *candidate*; a blocked or incomplete crawl leaves depth unknown. Record the observed path or missing edges, capture date and prior depth, page role and priority. Use **more than four clicks** as a review flag for important pages, not a Google rule or a target for every URL. Propose a genuinely useful hub, nav or contextual route with a reader reason; do not force sitewide links. After an approved change, recheck the same scoped graph and report route improvement separately from ranking/traffic.

## External skill review: reuse and gaps

Reviewed Ian Nuttall’s [case study](https://x.com/iannuttall/status/2128478866847199235) and the official [SEO Skill instructions at a pinned revision](https://github.com/iannuttall/seo/blob/155d097546e7618e6c05582300710544df65c42c/skills/seo/SKILL.md) as text only. The site screenshot reports 7.9% CTR for one property’s dedicated Google AI report. It is not a cross-provider benchmark or proof that a vendor caused indexing or traffic. `llms.txt` or a Markdown mirror is not a prerequisite for this Google workflow.

| Already in Blueprint | What this adds or makes explicit |
|---|---|
| GSC opportunity reviews, workspace/issue continuity, technical audits and approval-gated changes | A short next-action order at first audit and a weekly fixed-cohort index-reason transition check rather than a new full crawl. |
| Existing page reviews and 28/56-day measurement | Hold another material revision until its first comparable read unless a real regression requires action. Log the exception. |
| Internal-link ledgers, crawl-depth and orphan checks | A monthly shortest-path method and priority review flag, with `unknown` kept separate from unreachable. |
| AI visibility, fan-out evidence and programmatic SEO | No new pipeline. Keep exposed fan-out and inferred ideas separate, and gate template expansion on distinct buyer value and evidence. |

Do **not** copy or run the external skill’s install, hosted connection, indexing or autopilot instructions. No new dependency, account, tool execution, index submission, credentials, spend or scheduling is required by these changes.
