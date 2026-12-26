---
title: Programmatic SEO (pSEO)
area: content
source_lessons: ["03-03","03-04","03-05","03-06"]
tools: [ahrefs, serp, dataforseo, openai, mongodb, screenshot-api, google-maps-api]
---

# Programmatic SEO (pSEO)

**What it is.** Using code to generate many SEO pages from a structured dataset: identify a repeatable demand pattern, acquire and shape trustworthy data, then template pages that each satisfy a specific search intent. It is not permission to clone a page and swap one token.

**When to use.**
- A keyword family has a repeatable shape and enough validated long-tail demand to justify a page system.
- The product can supply useful data, utility, examples, comparisons, or other page-level value at scale.
- The page family has a credible conversion path and a sustainable update owner.
- Skip pSEO when there are only a handful of valuable pages, the source data is weak, or every page would say essentially the same thing.

## Method

1. **Identify the opportunity.** Validate the head term and long-tail family with live SERPs plus DataForSEO/Ahrefs. Count plausible pages after deduplication; do not confuse every combinatorial variation with real demand.
2. **Choose a demand pattern.** Load `programmatic-pattern-library.md`. Classify the opportunity as one primary pattern: curation, comparison, use case, integration, template, converter, examples, directory, glossary, localization, location, or profile. Select from observed search behavior, not trend lists.
3. **Design the page structure first.** Lock hub, category, and leaf URL/keyword rules before generation. Define canonical and cannibalization rules. Estimate crawl/indexation load and generation cost.
4. **Create a unique-data ledger.** For every page family define the fields that make each leaf genuinely different: source, provenance, freshness, first-party element, user utility, and update cadence. At least one page-specific field is mandatory; high-risk families need several.
5. **Gather raw data.** Acquire source data from first-party product usage, user contributions, APIs, vetted datasets, or controlled scraping. Keep source URLs/timestamps and respect rights/terms.
6. **Shape the data into content.** Normalize, deduplicate, classify, summarize, and calculate. AI may transform records but must not invent missing facts. Add quality thresholds that prevent empty/thin leaves from publishing.
7. **Build hub and leaf templates.** Inject data into titles, H1/H2s, body, visuals, answer blocks, internal links, schema, and conversion modules. Every page must resolve its query independently and offer value beyond the raw source.
8. **Layer only after one pattern works.** Combining dimensions can create useful narrow queries, but it also creates combinatorial spam. Require live demand, distinct intent, enough unique data, and a hard page-count cap for each layered family.
9. **Launch in cohorts.** Publish a small validation cohort first, inspect crawl/indexation/rank/engagement/conversion and quality failures, then expand. Do not dump thousands of unproven URLs into the index. A reported six-day directory win is not a rollout target: retain the underlying data provenance, leaf-level usefulness and matched measurement windows before expansion.
10. **Inject the offer without breaking intent.** Place contextual CTAs, product modules, or tool actions where they help the searcher. Do not turn an informational page into a disguised checkout page.
11. **Monitor and prune.** Track indexation, impressions, ranking, conversions, stale data, near-duplicates, and orphan pages. Refresh useful pages; consolidate, noindex, or retire pages that cannot earn their place.

## Required pSEO brief fields

Add these to every pSEO plan:

- `primary_pattern`
- `query_formula`
- `dimensions[]`
- `validated_keyword_examples[]`
- `estimated_unique_pages_after_dedupe`
- `hub_category_leaf_model`
- `data_sources[]` with provenance/freshness
- `unique_data_ledger[]`
- `minimum_publish_threshold`
- `canonical_and_cannibalization_plan`
- `internal_link_graph`
- `conversion_path`
- `indexation_cohorts[]`
- `update_cadence_and_owner`
- `kill_or_consolidate_rules`

## Decision gates

- **Demand gate:** repeated query shape is visible in live keyword/SERP data.
- **Value gate:** each leaf does something the raw data source or generic search results do not.
- **Data gate:** unique data is trustworthy, attributable, maintainable, and present before publish.
- **Intent gate:** the template format matches the exact SERP intent.
- **Scale gate:** the useful page count is large enough to justify code, but capped below combinatorial nonsense.
- **Quality gate:** leaves below the data/content threshold do not publish.
- **Operations gate:** there is an owner and cadence for refresh, monitoring, and pruning.

## One-template launch and weekly review

Start with one buyer intent, one template, and up to ten offline or staging rows, at £0 in new spend. Ten is a rehearsal cap, not a Google rule or a minimum. Review every pilot row, including intentionally thin, stale, and duplicate examples. Do not start a new job, buy data, connect an account, publish, or submit URLs as part of this review.

| Gate | What to keep in the existing pSEO brief |
|---|---|
| Repeated demand and distinct intent | Group real query modifiers. Record source, market, date, and any estimated volume/difficulty separately from observed demand. Compare several live result pairs and document overlap, page type, buyer task and source coverage. Merge aliases when they solve the same task; shared results are a clue rather than a fixed threshold. If only a few pages are useful, build them individually. Locations, comparisons, alternatives, integrations, converters, profiles, template categories and glossaries are hypotheses, not a build list. |
| Data and editorial proof | Record row ID, source, reuse rights, captured/valid date, required fields and minimum useful blocks. Hide missing optional blocks instead of padding them. For computed comparisons and ranks, record formula, units, cohort, source dates and missing-data behavior. If AI drafts from an approved row, verify every claim and reject unsupported output across body, title, description, structured data and alt text. Verify examples with a reader who was not on the build when practical. |
| URL and release decision | Assign each row one outcome: `indexable candidate`, `available to users / noindex`, `not generated`, or `duplicate / fold into canonical`. A genuinely absent URL can return 404 (or 410 for deliberate removal where appropriate). Do not serve an empty error shell as 200. A valid user-only page can return 200 with `noindex`; do not block crawlers from reading the directive. Keep non-indexable, redirected and duplicate URLs out of the sitemap. Review existing links, usage and valid replacements before any retirement; use redirects only to a relevant successor. |
| Technical readback | Compare the intended indexable cohort against reachable, crawlable HTML links and sitemap entries. List unexpected URLs and orphans separately; check parent links and useful sibling links. On representative URLs verify HTTP status, rendered payload, directives, canonical, sitemap membership, meaningful `lastmod` and the user task or conversion path. Choose one canonical order for truly symmetric combinations; do not merge directional intents. Check representative HTML size and placement of key content if payloads are large; raw bytes alone do not prove rendering or indexing. |
| First release and weekly review | Before an approved release, pin the template/dataset revision, fixed URL list, page cap, owner, cost/stop rule, rollback and baseline. After release record what actually shipped and read back the live sample. In [Monitoring](../../../workflows/monitoring.md#daily-weekly-and-release-checks), record intended, reachable, eligible and observed indexed URLs separately, along with complete window, sample size and unknowns. Review clicks and qualified actions separately. Expand only after human review of the fixed cohort once evidence is mature enough; hold when evidence is missing, page value is weak, or material defects persist. No expansion just because the sitemap was accepted. |

Use [Technical SEO Maintenance](../../../workflows/technical-seo-maintenance.md#recurring-maintenance-tasks) for release and regression checks. Use an existing sitemap-cohort record if the edition provides one; otherwise retain the fixed URL list and evidence on the existing board.

### Technical claims to check, not copy blindly

- **Not indexed:** For `Discovered – currently not indexed`, check discovery links, eligibility and host health; the label does not prove overload. For `Crawled – currently not indexed`, inspect the live and last-observed page, answer quality, rendering and duplication; the label does not prove poor content. For a different Google-selected canonical, inspect both URLs and reconcile redirects, canonicals, internal links and sitemap entries. URL Inspection and the aggregate report have different coverage and may lag.
- **Sitemaps:** Separate templates only where it makes review easier. Keep each file within 50,000 URLs and 50 MB uncompressed; check placement and submission scope against [Google's sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). Submit only under exact approval. Do not use the retired Google sitemap ping or use Google's Indexing API for ordinary programmatic pages.
- **Crawling:** Use [Googlebot's current documentation](https://developers.google.com/search/docs/crawling-indexing/googlebot) for fetch limits (currently the first 2 MB of uncompressed HTML for Googlebot). For large or genuinely crawl-constrained sites, use Crawl Stats and authorized logs to check latency, 429/5xx, discovery and refresh. Validate the crawler by the published method, not User-Agent alone. Return 304 only for a valid conditional request when the representation is unchanged. No crawler-policy edits from this checklist.
- **Evidence and cost:** Use existing Search Console data first. Exports and APIs can be capped, delayed and omit anonymized query strings. Extra URL-prefix properties and BigQuery bulk export are optional; record scope, lag, access and cloud costs before requesting approval. IndexNow is an optional notification to participating engines, not Google submission or an indexation guarantee. A clean crawl, click movement or a provider citation is not proof of incremental leads or revenue.

Source note: [Ethan's guide and slides](https://x.com/ethanplusai/status/2128554870391161173) are examples, not evidence that a specific volume, difficulty, template size or pace earns results. The launch gates above stand alone.

## Evidence-safe AI-search guidance

Structured, answerable pages can improve extractability for answer engines, but search/citation performance must be measured rather than promised. Include:

- a direct answer near the top when the query warrants it
- explicit “who this is for” or selection guidance on decision pages
- clean entity names, attributes, comparisons, and cited facts
- first-party screenshots/data/examples where lawful
- section-level standalone clarity
- visible freshness and source provenance

Do not repeat vendor traffic, revenue, or citation percentages as guarantees. Treat them as case-study leads to verify independently.

### Reported AI-search location-page claim — 23 December 2026

A [23 December 2026 post](https://x.com/searchforryan/status/2135659596396011969) reported two unnamed location-page sites built on `state/city/neighborhood` URLs, 500+ pages each and a 48-hour refresh loop, with 1,400+ "queries" and 10 leads from ChatGPT. Two "AI prompts" dashboard screenshots show 1,645 prompts and 554 pages in total; they name no site, tool or date range. Treat the figures as a self-reported lead. An LLM-generated fan-out list is a content-planning hypothesis, not an observed query (see [query fan-out checking](../../query-fanout-checking.md)); the demand, unique-data, cohort and owner gates above still apply.

## Worked lessons

- **TattoosAI:** first-party/user-generated visual data can sustain many category leaves when taxonomy and page-depth thresholds are real.
- **Landingfolio:** a curated screenshot dataset plus useful filters/counts can outperform raw listings and open adjacent page families.
- **HeadshotPro near-me failure:** reformatting Google Maps data without enough new value produced shallow pages that did not rank. This remains the most important negative example.

## Pitfalls

- token-swapped pages with no unique data
- combinatorial layering before validating one primary pattern
- keyword/URL structure chosen after expensive generation
- fabricated or stale facts
- duplicate metadata, canonicals, or overlapping intent
- mass publishing without crawl/indexation cohorts
- no owner for refresh/pruning
- projecting vendor case-study results onto a new site

**Related.** [[programmatic-pattern-library]], [[content-fundamentals]], [[free-tools-strategy]], [[content-pages]], [[content-what-not-to-do]], [[on-page-optimization]] · course refs 03-03 through 03-06.
