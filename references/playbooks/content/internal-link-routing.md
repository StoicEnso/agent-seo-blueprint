---
title: Internal Link Routing
area: content
operational_addition: true
source_scope: Internal crawl and Search Console data only; route lists and position checks must be rebuilt per site
official_source: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
field_lead: https://github.com/Illyism/seo-skills (internal-linking, commit 805c9c8); field-tested on a live site 2026-11-13
---

# Internal Link Routing

Use this when informational pages have relevant search exposure and commercial pages can serve the reader's next step. Exposure is not necessarily traffic. We control link placement on our site, not search-engine crawling, indexing, ranking outcomes or their timing. This work needs no outreach or link purchase.

Route traffic to money. Do not sprinkle "related posts".

**This is the supporting playbook for the main ongoing internal-link path.** `workflows/internal-link-tiering.md` is the default route for an ongoing internal-link programme; use this playbook for the route map, page roles and single-link audits that the programme consumes. The evidence rules below still apply.

## Two modes, named before any work starts

- **Audit-only.** Read, measure, write drafts and evidence files. Change no page, source file, account or configuration. Validate proposed text in memory or in prepared copies under the report directory, never by editing the source tree. Record a before/after source inventory with source paths and byte SHA-256 hashes; the relevant source bytes must be unchanged. List evidence paths separately from source paths. Report live and draft-only counts separately: the audit makes no live writes, and draft counts are not an "after" improvement.
- **Apply.** Edit pages only after the existing editorial review and owner approval of the specific drafts. Drafts are not counted as improvements until they are live and recrawled. A merge of this playbook does not approve any site draft.

State the mode at the top of the output. A report that mixes drafts into an "after" count is wrong. Record capture times and distinguish a change made by this run from local/live drift or another publisher's concurrent change. Retain the reviewed report revision and its manifest; a later annotation is a new version, not the same bytes under the old checksum.

## The model

Three page roles:

- **Earners.** Informational pages with search exposure.
- **Money pages.** Pricing, product, generator, use-case, comparison and tool/calculator pages with a verified commercial reader purpose; do not assume that every tool page converts.
- **Supporters.** Documentation, glossary, integrations, templates that answer a step in the buyer's task.

The job is to move a reader from an earner to a money page at the moment their question turns commercial, in one click, with anchor text that describes the destination.

## Step 1: build the route map before counting anything

Do not rely on an example path list. Every site names its money routes differently. Build the map from evidence:

1. Fetch the sitemap and expand every entry to a live URL.
2. Read the framework's route table or router file for dynamic and nested routes, including generators, location pages and flat tool URLs.
3. Add money routes that exist but are missing from the sitemap. Treat the sitemap as a starting point, not the truth.
4. Classify each URL into a role, and record the rule used so another run can reproduce it. Explicitly consider `/calculators/*`, flat calculator URLs and product/generator routes such as `/ai-landscape-generator` when the site's evidence supports them. These are examples, not a complete matcher.
5. Save an explicit source-to-URL map: `canonical_url, role, source_path, route_rule, route_params, renderer, evidence_path`. Map `content/blog/posts/` filenames using the actual slug/frontmatter/router rule, not the basename by assumption. For dynamic pages, record the template source path and the concrete parameters that produce each URL; record a rendered-only URL as source-unknown if local source is unavailable. Never invent a local filename from a live slug.
6. Confirm every candidate returns HTML 200 before it enters the graph. Record redirects and canonical evidence; a wildcard route is not a verified concrete page.

A route the matcher does not know is not a gap. It is a missing route. Report route coverage as a number: URLs discovered, classified, and unclassified. Keep unknown source mappings visible rather than silently omitting their URLs.

### Route rules you must record

A router file is evidence only when you state the rule it proves. Record, per template:

- framework route groups and rewrite rules;
- explicit dynamic enumerations and the parameter space each one covers;
- frontmatter, filename and slug constraints, with the actual transform;
- static over dynamic precedence where both can answer one URL.

A nearby slug literal is not route evidence. If a URL cannot be tied to a rule, mark it source-unknown rather than inventing a path.

### Coverage is three numbers, never one

- **Mapping coverage** — routes discovered and classified.
- **Capture coverage** — URLs that returned a successful HTML response.
- **Search Console coverage** — GSC rows fetched, or explicitly missing.

A route template does not verify every concrete parameter. When a host rate-limits or the crawl budget ends, stop cleanly, record the threshold and the unvisited set, and carry the gap into the report. A bounded partial capture is a valid audit outcome; an unbounded fetch is not.

### Eligibility before the graph

Declare indexability and task purpose, with a reason per class, before any counting: noindex pages and acquisition steps, downloads, app and auth paths, search and utility endpoints, and parameterised views that are not pages. Excluded URLs stay in the inventory as excluded, never silently dropped.

## Step 2: build the graph with a named definition of contextual

A contextual link is a link a reader follows inside the argument. Count it only when it appears in:

- running body prose (`p`, `li`, blockquote),
- a meaningful table or definition cell,
- a narrative answer in `div`, `details` or `summary` used as FAQ content.

Keep narrative, repeated template, related-module and CTA-module links in separate classes. Do not count header, navigation, footer, sidebar, breadcrumb, related-post module, hub listing, product card, repeated template or standalone button links as narrative contextual links. A CTA module remains a separate class even when it sits inside a `p`, `div` or FAQ container. A genuine editorial sentence at the commercial turn may qualify as narrative: explain its reader reason instead of deciding from its tag alone.

**Module classification must be operational, not stylistic.** A link is not narrative because it sits in a `p` or a `table`. Real directory and listing tables, product cards, comparison widgets and renderer-injected calls to action are template output and stay out of the narrative class even when they use prose tags. Maintain positive and negative fixtures: a small set of links that must count and a set that must not. Fail the run when either fixture changes verdict, and attach the fixture results to the report.

Canonical normalisation happens before counting. Resolve duplicate trailing slashes, case, percent-encoding and default documents, and keep the raw declaration, the redirect chain and the query-bearing request as separate evidence rows. Two declarations that normalise to one canonical are one source.

Count **distinct canonical source URLs**, not repeated occurrences. Publish exclusion counts by class and a sample with `source_url, target_url, container, class, reason, evidence_path`. Count each classified occurrence once; then deduplicate qualifying source URLs per target. Do not turn a frequently repeated template or button into many editorial sources.

## Step 3: cover GSC pages before claiming absence

1. Pull Search Console rows for the reporting window.
2. Fetch every GSC page that the sitemap crawl did not reach. A complete sitemap does not mean a complete crawl.
3. Only then count inbound links.

Apply the same eligibility rules to GSC rows: a noindex acquisition step, a download, an app or auth path, or a utility endpoint is not a missing money page. State the exclusion before the gap list, not after a reader asks. Report the GSC coverage number next to the mapping and capture numbers.

Language that survives review:

- "no verified contextual inbound source in this capture"
- "0 observed, coverage bounded by the captured set"

Never write "orphan" from one crawl. An empty inbound table is 0 observed, not a proven orphan. A true orphan has zero internal inbound links of any kind within the stated verified scope, not merely zero editorial sources. An orphan claim needs a full crawl, a sitemap check, an internal search and a log check, including non-contextual links.

If a programme uses `<3` distinct contextual sources as a review threshold, separate **0 observed** from **1–2 observed**. Neither label proves orphanhood. This threshold is an editorial review aid, not a search-engine requirement or an instruction to force three links.

## Step 4: define the scoring inputs

Write the definition next to the number:

- source of each metric (GSC, analytics, crawl log), property/engine, filters, capture time and exact inclusive date window; record the source's final/partial data state, or unknown when it is not established;
- aggregation: page-level rows versus property totals; keep them separate and never add them; disclose row limits and missing coverage;
- clicks as well as impressions: impressions show exposure, not traffic. Zero clicks alone diagnose neither a content problem nor a link problem; inspect query fit, position, click-through rate and the search result before proposing a cause;
- missing rows are not zeros; mark them unknown. An impression-ranked zero-click candidate has potential exposure, not measured visitor flow or revenue.

**Topical proximity** needs a written, versioned rule: shared intent, shared entity, or shared task step, with an example set and a reason per pair. An illustrative 0–1 rubric is 0 for unrelated (reject), 0.5 for a relevant step in the same buying task, and 1 for a direct next step for the same intent/entity. A site may declare another rubric, but must not silently rescale a saved audit. Score is editorial proximity multiplied by impressions. Scores from pairs that share one source are not additive, and a score is not a visit, a conversion, or revenue.

When current Search Console data is missing, do not force a numerical gap ranking. Rank by editorial proximity alone, label it as proximity-only, and keep the missing metric visible. A rank that hides missing data is a false precision.

## Step 5: draft placements

For each money page, list the earners that should link to it and do not. Rank by impressions times proximity, then by how natural the sentence is.

Rules:

- **Placement.** Review a relevant money-page link in the top 40 percent of the body using the declared offset basis below. Treat this as a placement heuristic, not a ranking weight published by any search engine. Do not force an unrelated link into an opening paragraph just to pass it.
- **Anchor text.** Describe the destination in the words a buyer would use.
- **Sentence context.** The link is the next step in the sentence. If the sentence must be bent, the page is wrong.
- **Density.** A handful of contextual links per page.
- **Optional context.** A money page may include at most one contextual return link to its strongest relevant earner when it helps the reader; never require a reciprocal link or treat this cap as a quota. Do not build a ring.
- **No forced hubs, callouts, reciprocal schemes or paid placements.** A draft that needs one is out of scope.

## Step 6: verify each exact draft, not the first match

A position check that reports the first recognized link proves nothing about the drafts you proposed.

1. For every draft, use the prepared/in-memory proposed text in audit-only mode, or the specifically approved edited file in apply mode. Give it a `draft_id` and bind it to the source path, canonical source URL, original byte SHA-256 and proposed-body SHA-256.
2. Identify the **new occurrence**, not just its destination: record the exact `target_url`, `anchor_text`, inserted span and unique surrounding context. An earlier same-target link cannot satisfy a new draft. Defer an ambiguous duplicate rather than selecting the first match.
3. Declare an exact offset basis. For this recipe, normalise CRLF and bare CR to LF, strip only the leading frontmatter block through its closing delimiter and following newline, and preserve later body whitespace. Count zero-based UTF-16 code units from the body start to the opening `[` of the exact new Markdown link. Divide by the UTF-16 length of that same prepared body and multiply by 100. This is a Markdown-source position, not a rendered-page position. A checker using Unicode code points or rendered text must name that different basis and must not mix offsets or denominators. Report raw-source and rendered-text positions separately when both are available: template padding and unresolved tokens change the denominator.
4. Report `draft_id, source_path, source_url, target_url, anchor_text, occurrence_start, occurrence_end, body_length, offset_basis, percent, pass|fail|defer` with body hashes and evidence paths. Reparse frontmatter/newlines before calculating; reject an unclosed frontmatter block or an empty body.
5. Fail when the exact new occurrence is absent, its anchor/href differs, its body/hash is stale, or its percent exceeds 40. Do not let an old or different recognised link stand in for the proposed one; the mere presence of other valid links is not a failure.
6. Compare local file state and the proposed paragraph with the captured live page when both exist. State the equivalence level you used — paragraph, section or whole body — and use the weakest level that still supports the claim. Record drift and capture timestamps explicitly; defer a paragraph that does not match live context. Generated sites need a named HTML-source alternative, not an invented Markdown source path. A draft checked only locally is labelled local-only, not live-verified.
7. Re-run after any edit or source change. A draft that moved or whose hashes changed needs a fresh check and editorial review. A position pass is not permission to publish.

## Step 7: output

`seo/internal-links-report.md` plus JSON evidence:

- mode, capture timestamps, the three coverage numbers (mapping, capture, Search Console), route map counts and the source-to-URL map;
- fixture results: positive and negative link-classification cases with verdicts;
- money pages with contextual inbound before (and after only in apply mode), with coverage limits and 0 versus 1–2 observed sources kept separate;
- gaps ranked, each with its metric provenance, final/partial window, clicks, impressions, missing-row state and proximity rationale;
- draft-only placements with exact anchor, target, occurrence, offset basis, hashes, percent and local/live drift state;
- exclusions and classifier notes, including separate template, related and CTA-module evidence;
- unclassified routes, unknown source mappings and unvisited candidates;
- the before/after source inventory and unchanged byte hashes for audit-only mode, plus explicit evidence artifact paths;
- the date of the run, the playbook version used and any report/manifest revision.

## Gates

- Never link from a page that ranks for an unrelated intent.
- Never buy, trade or automate a link inside another site's body copy.
- Never add a link inside a quotation, a legal notice or a price table.
- Do not mass-edit hundreds of pages in one release. Ship per cluster so measurement stays possible.
- Audit-only mode changes nothing, including "obvious" fixes.
