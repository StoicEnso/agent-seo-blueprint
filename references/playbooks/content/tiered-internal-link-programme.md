---
title: Tiered Internal-Link Programme
area: content
operational_addition: true
sources:
  - https://x.com/searchforryan/status/2136773531077599253
official_guidance:
  - https://developers.google.com/search/docs/crawling-indexing/links-crawlable
  - https://support.google.com/webmasters/answer/7576553
---

# Tiered Internal-Link Programme

The main ongoing internal-link method for this skill: tier pages by business value, point contextual links up the tiers, and review every 14 days.

Use it as the default route for "internal links", "internal linking" or an ongoing internal-link programme. Use the narrower playbooks only for the specific jobs listed under "When another playbook fits better".

## Evidence boundary

The source is Ryan Darani's 26 December 2026 X post with a 14-second video (captured 28 December 2026; full text and video in `raw-posts/2026-12-26-ryan-darani-internal-link-tiering.md`).

- The author reports 10+ years of use and says AI tools make it "100x faster". He provides no data, no control, and no measured outcome. "Traffic climbing like nothing you've ever seen" is a marketing line.
- The video is a screen recording of the author's own tool ("Astra", demo site "Billfold"). Its numbers — 1.84M impressions, 86,480 clicks, 4.70% CTR, 2,162 sign-ups, "7.8% CVR", 18 and 11 referring domains, similarity scores such as 0.98 — are demo values, not evidence that the method produced them.
- Google's public guidance says crawlable links help discovery and pass signals. Google publishes no tier mechanism, no direction rule for internal links and no weights. "No verticalisation" is the author's tactic, not a Google rule.
- Search Console keeps 16 months of performance data. That is a data-source limit, not a strategy claim.
- "Astra 6.3", "Opus 5.6", "Google MCP", "Ahrefs MCP" and "Screaming Frog" are the author's tool stack. This skill uses its own scripts and integrations (`gsc_pull.py`, `sitemap_snapshot.py`, `ahrefs_client.py`, `dataforseo_client.py`, `internal_link_opportunities.py`) and its own browser routes.
- "Vector embeddings" and the "Similarity" column describe semantic similarity. A high score is a review aid, not an indexing, ranking or conversion fact.

Treat the method as a structured hypothesis to run and measure, not a proven causal sequence.

## The tier model

| Tier | Role | Typical pages | Links allowed from it (added links) |
|---|---|---|---|
| **Tier 1** | Money page: the page that converts | Product, pricing, signup, checkout, demo, generator or service page with a verified commercial reader purpose | Receives from tier 2 (and tier 3 where it is the natural next step); may link to its own sub-pages |
| **Tier 2** | Supporting pages that serve the buying task | Comparison, template, how-to, calculator, integration, alternatives | Lateral to tier 2; up to tier 1 |
| **Tier 3** | Long-tail pages: specific answers | Narrow how-tos, glossary entries, variant templates, single-question pages | Lateral to tier 3; up to tier 2 (then tier 1 through tier 2) |

Tier membership is set by **conversion value** (what the page is for, plus measured sign-ups, leads, orders or revenue when available), **search volume** for its query cluster, and **anchor intent** — not by traffic alone. A high-traffic page that cannot convert is not tier 1.

Record per page in `assets/internal-link-tiers.csv`: cluster, tier, URL, role, primary query, 16-month impressions/clicks/CTR, monthly volume with provider and date, conversion measure with its window, evidence path, tier reason, owner and review date. If conversion data is missing, record `unknown`, assign the tier from the page's purpose and task proximity, and say the tier is provisional. Missing data is not zero.

## The loop

### 1. Pull the 16-month Search Console baseline

Pull page-level and query-level rows for the longest available window (up to 16 months) with `scripts/gsc_pull.py`. Record the property, exact inclusive date range, filters, capture time and whether the export is final or partial. Keep clicks, impressions, CTR and position as separate columns. Group queries into intent clusters by the page or answer they imply; the author's cluster view is a reading aid, not a fixed taxonomy. No GSC property or access is assumed — if it is missing, say so and continue with the evidence you have.

### 2. Inventory every page and its current links

Expand the sitemap and run a bounded crawl (`scripts/sitemap_snapshot.py`, or a saved-HTML manifest) to list every page and where links sit (in-body, navigation, footer, related modules). Record coverage as three numbers: URLs discovered, URLs captured, URLs unvisited. Keep the unvisited set visible; a bounded partial crawl is a valid outcome. Third-party crawlers such as Screaming Frog are optional, not required. Classify link placement exactly as `internal-link-routing.md` requires: only running body prose, meaningful table/definition cells or narrative FAQ answers count as contextual.

### 3. Name the primary money page and overlay GSC

State the one primary money page per cluster (and any secondary money pages with a reason). Overlay its page and query rows: impressions, query clusters, CTR. CTR is a page-and-query property; do not attribute it to links. If a money page has no impressions for a cluster, that is a content/intent finding to investigate before any link plan.

### 4. Size the query clusters and decide page or map

Get search volume for each query cluster from Ahrefs or DataForSEO (`scripts/ahrefs_client.py`, `scripts/dataforseo_client.py`). Record provider, location, date and whether the figure is an estimate. Then choose per cluster:

- **map to existing supporting content** — the page exists and serves the intent; plan links to it;
- **needs a new dedicated page** — no page serves the intent; this leaves the link job and becomes a `content-production.md` brief, which stays approval-gated.

Never create a page just to have a link target. A cluster with no volume is not automatically useless, and a volume figure is an estimate, not demand proof.

### 5. Tier the pages and set the edge rules

Assign tiers 1–3 per the table above. Then plan edges: tier 3 ↔ tier 3, tier 3 → tier 2, tier 2 ↔ tier 2, tier 2 → tier 1. For each proposed edge record source URL, target URL, the reader reason, the anchor text, the planned sentence or paragraph, and a similarity score if one exists. Prefer links where the reader's next step is the target page. No link quotas, no fixed number of links per page, and no link without a reader reason. Navigation, breadcrumb and footer links are discovery aids; they do not count as contextual edges and are not part of the added-link count.

### 6. No verticalisation, and contextual, semantic placement

"No verticalisation" in the source means: do not add links back down to a lower tier (tier 1 → tier 2, tier 2 → tier 3). Apply it to **new** links you add. Do not strip existing inline, navigation, breadcrumb or footer links that help the reader just to satisfy it; if a reader-useful down-tier link exists, leave it and record it as an exception with the reason.

Place each link in running prose at the point where the reader would want it. Use an embedding model or the offline similarity scoring in `scripts/internal_link_opportunities.py` to group pages that discuss the same semantic cluster and to rank candidate placements; read the passage yourself before accepting. Anchor text must describe the destination and vary naturally. Do not repeat one exact-match anchor mechanically. A similarity score above a threshold never by itself justifies a link.

### 7. Earn backlinks at tier 2

The source says to build backlinks to tier 2 pages so they pass more equity up to tier 1. Treat this as a hypothesis to test with the ordinary authority programme. Load `workflows/authority-and-links.md` and run it against the tier 2 pages. This skill does not do link exchanges, paid link placement, undisclosed sponsorships or PBNs. Any outreach or purchase is approval-gated, and a backlink is not a ranking guarantee.

### 8. Review every 14 days and loop

Rerun the same GSC pull and tier map every 14 days. Compare like-for-like periods (the same date range length, same filters, same property) and keep page-level metrics separate from property totals. Record which links are live (verified in the rendered page), which are draft-only, and which are waiting for approval. Then choose one of: add internal links, work backlinks, fix a content/intent problem, or stop. If two consecutive cycles show no movement in the chosen measure, change the hypothesis or stop; do not keep adding links. Movement after a change is not proof of cause.

## Measuring, honestly

Track separate measures: GSC impressions and clicks for the tier pages and their query clusters; indexation and crawl of the linked URLs; conversions in the ordinary analytics; and the count of verified live added links. A link add is a change, not a result. A "traffic climb" is an outcome claim for a control group you do not have; say "observed change", not "caused by".

## When another playbook fits better

- A single link or a route map for an audit: `references/playbooks/content/internal-link-routing.md`.
- Building or validating a topic cluster from scratch: `references/playbooks/content/topic-architecture-and-internal-link-ledger.md`.
- Finding missing links in saved HTML with a keyword scan: `references/playbooks/content/internal-linking-optimisations.md`.
- A one-off contextual-link/orphan audit of a large site: `references/playbooks/maintenance/contextual-internal-link-architecture.md`.

Use those playbooks as inputs to this loop, not as competing programmes.

## Outputs and records

- `research/<date>_internal-link-tiers.csv` — the tier map (copy `assets/internal-link-tiers.csv`).
- `research/<date>_internal-link-ledger.csv` — the existing edge ledger (copy `assets/internal-link-ledger.csv`).
- `monitoring/<date>_internal-link-tier-review.md` — the 14-day review note.

## Fail the run when

- a tier is assigned with no purpose, volume or conversion basis and marked as if it were measured;
- links are added without a reader reason, or anchors are repeated mechanically;
- a similarity score, a GSC row or a provider volume is presented as proof of ranking;
- an existing useful link is removed to satisfy "no verticalisation";
- a page is created to serve as a link target without the content-production route;
- a schema or page is changed live without exact owner approval;
- a "traffic climb" is claimed from a before/after observation without a control.
