---
title: Internal Link Tiering
goal: Run the main ongoing internal-link programme: tier pages by money value, build contextual up-tier links, and review every 14 days with Search Console evidence.
playbooks:
  - references/playbooks/content/tiered-internal-link-programme.md
  - references/playbooks/content/internal-link-routing.md
  - references/playbooks/content/topic-architecture-and-internal-link-ledger.md
  - references/playbooks/content/internal-linking-optimisations.md
  - references/playbooks/maintenance/contextual-internal-link-architecture.md
scripts:
  - scripts/workspace.py
  - scripts/gsc_pull.py
  - scripts/sitemap_snapshot.py
  - scripts/ahrefs_client.py
  - scripts/dataforseo_client.py
  - scripts/internal_link_opportunities.py
  - scripts/report.py
integrations: [gsc, ahrefs, dataforseo]
outputs:
  - research/<date>_internal-link-tiers.csv
  - research/<date>_internal-link-ledger.csv
  - monitoring/<date>_internal-link-tier-review.md
---

# Internal Link Tiering

The main ongoing internal-link path. Use it for any request about internal links, internal linking or an internal-link programme that is not a one-off audit. The method is adapted from Ryan Darani's 26 December 2026 post (see `references/playbooks/content/tiered-internal-link-programme.md` and `raw-posts/2026-12-26-ryan-darani-internal-link-tiering.md`). It is a practitioner method with no measured evidence; treat it as a structured hypothesis and measure it.

**Mode first.** Audit-only is the default: write plans, ledgers and review notes into the project workspace. **Apply** (editing live pages) happens only after editorial review and exact owner approval of each draft. A merged runbook approves nothing live.

## Procedure

1. **Pull the Search Console baseline.** Use `scripts/gsc_pull.py` for page-level and query-level rows over the longest available window (up to 16 months). Record property, exact date range, filters, capture time and final/partial state. Group queries into intent clusters. If GSC access is missing, say so and continue with the evidence available. Read `references/playbooks/content/tiered-internal-link-programme.md` first for the full method and its evidence boundary.
2. **Inventory the pages and the existing links.** Expand the sitemap and run a bounded crawl (`scripts/sitemap_snapshot.py` or a saved-HTML manifest). Record the coverage numbers (discovered, captured, unvisited) and classify each link by placement: running body prose, meaningful table/definition cell or narrative FAQ answer counts as contextual; navigation, footer, sidebar and related-post modules do not. Copy `assets/internal-link-tiers.csv` and `assets/internal-link-ledger.csv` into the workspace.
3. **Name the primary money page and overlay GSC.** State the one primary money page per cluster (plus any secondary money page with its reason). Record its impressions, query clusters and CTR. A money page with no impressions for a cluster is a content/intent question to resolve before any link plan.
4. **Size the query clusters and choose page or map.** Pull search volume for each cluster with Ahrefs or DataForSEO (`scripts/ahrefs_client.py`, `scripts/dataforseo_client.py`), recording provider, location, date and that the figure is an estimate. Map each cluster to existing supporting content, or route a genuine missing page to `workflows/content-production.md` as a gated brief. Do not create pages merely to be link targets.
5. **Tier the pages; set the edge rules.** Assign tier 1 (money), tier 2 (supporting) and tier 3 (long-tail) from conversion value, search volume and anchor intent, with a reason per page. Planned edges: tier 3 ↔ tier 3, tier 3 → tier 2, tier 2 ↔ tier 2, tier 2 → tier 1. Record each proposed edge in the ledger with source, target, reader reason, anchor, planned sentence and (when available) a similarity score. No link without a reader reason; no link quota.
6. **Place contextually; no verticalisation.** Add no link back down a lower tier in the new links. Do not remove existing useful navigation, breadcrumb, footer or inline links to satisfy this; record any reader-useful down-tier link as an exception. Rank candidate placements with a semantic similarity score (`scripts/internal_link_opportunities.py` on a saved HTML manifest, or an approved embedding model) and read the passage before accepting it. Anchors describe the destination and vary naturally.
7. **Work backlinks at tier 2.** Use `workflows/authority-and-links.md` on the tier 2 pages. This is a hypothesis to test; it never authorises outreach, payment or placement without exact approval, and it adds no link-exchange or paid-link tactics.
8. **Review every 14 days and loop.** Rerun the same pull and tier map; compare equal-length periods with the same filters and property. Record live links (verified in the rendered page), draft-only links and approvals pending, then choose: add internal links, work backlinks, fix content/intent, or stop. If two consecutive reviews show no movement in the chosen measure, change the hypothesis or stop. An observed change is not proof of cause.

## Done condition

The workspace holds the tier map, the edge ledger, the GSC evidence with its scope, and the next 14-day review date with an owner. Any live change has exact approval and a verified readback. The review note separates link changes, observations and outcomes, and states which claims from the source remain unverified.

## Guardrails

- No link quotas, no mechanical exact-match anchors, no links without a reader reason.
- Similarity score, GSC row and provider volume are review aids, not ranking proof.
- Personal data, protected pages and existing approvals stay as they are; apply `references/playbooks/content/internal-link-routing.md` exclusion rules.
- Outside one calendar quarter, hand the cadence to `workflows/monitoring.md`; this runbook creates no timer and no schedule.
