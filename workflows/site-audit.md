---
title: Site Audit
goal: Audit a live site across technical, on-page, and content dimensions, then emit a prioritized, severity-ranked fix list.
playbooks:
  - references/playbooks/content/on-page-optimization.md
  - references/playbooks/content/internal-linking-optimisations.md
  - references/playbooks/content/image-search-optimization.md
  - references/playbooks/content/content-what-not-to-do.md
  - references/playbooks/content/content-fundamentals.md
  - references/playbooks/content/content-types-overview.md
  - references/playbooks/content/organization-entity-reconciliation.md
  - references/playbooks/content/schema-types-reference.md
  - references/playbooks/research/match-and-exceed.md
  - references/playbooks/research/research-for-existing-sites.md
  - references/playbooks/maintenance/keyword-intent-evolution.md
  - references/playbooks/maintenance/seo-operational-checklist.md
  - references/playbooks/maintenance/google-quality-signals-and-content-scaling.md
  - references/playbooks/maintenance/local-business-profile-audit.md
  - references/playbooks/maintenance/contextual-internal-link-architecture.md
  - references/playbooks/maintenance/ai-crawler-access-and-robots.md
  - references/playbooks/maintenance/domain-migration.md
  - references/playbooks/content/title-rewrites.md
  - references/playbooks/authority/understanding-authority.md
  - references/playbooks/authority/linkbuilding-what-not-to-do.md
scripts:
  - scripts/workspace.py
  - scripts/pagespeed_run.py
  - scripts/serp_capture.py
  - scripts/gsc_pull.py
  - scripts/ahrefs_client.py
  - scripts/report.py
integrations: [pagespeed, gsc, serp, ahrefs]
outputs:
  - audits/<date>_sitemap-cohort-evidence.csv  # optional material sitemap question; same linked workspace evidence
  - audits/<date>_audit.md            # severity-ranked fix list (via report.py audit)
  - audits/<date>_audit-findings.json # raw findings payload
  - audits/<date>_organization-entity-identity-audit.csv # optional, for entity/schema reconciliation
  - audits/<date>_structured-data-verification-ledger.csv # optional schema evidence
  - audits/<date>_internal-link-architecture.json # optional edge-level contextual-link evidence
---

# Site Audit

If the trigger is a sharp fall in Search Console impressions, first use [Search impression drop diagnosis](search-impression-drop.md) to verify the data and triage indexing, crawling, enforcement, demand, and ranking. Then use this audit where the evidence warrants it.

**When to run this.** The user has a live site and asks "why isn't this ranking / converting", wants a health check before investing in content or links, or a page that used to rank has slipped. Read-only and safe — it inspects and reports; it changes nothing on the site.

**Prerequisites.**
- **Workspace** resolved (`python3 scripts/workspace.py status --path <DIR>`; ASK before creating if absent). The domain(s) should be in `project.json`.
- **From the user:** the domain + the key pages/keywords that matter most; ideally GSC property access.
- **Data sources:** PageSpeed/Lighthouse (`pagespeed_run.py`), live SERP + page scraping (`serp_capture.py`), Google Search Console (`gsc_pull.py`), Ahrefs (`ahrefs_client.py`). Each has a browser-MCP fallback in `references/integrations/<src>.md` when no API key/credentials are present. GSC/GA4 OAuth must be done by the user — the skill guides, never auto-auths.

**Local business scope.** If an eligible local business has a Google Business Profile in scope, load `references/playbooks/maintenance/local-business-profile-audit.md` and its evidence-quality reference. Copy `assets/local-business-profile-audit.csv` into the private audit workspace. Keep profile work read-only; exact approval is required for listing edits, posts, uploads or public replies. Route real website opportunities to the existing site/GSC playbooks.

**First review:** Use the [search baseline checklist](../references/search-review-cadence.md#first-review-choose-the-next-action) for the buyer task, priority URL sample, and one next action. For large templates, check useful unique evidence and representative edge cases before recommending expansion.

**Steps.**

0. **Process-first check when business workflow or automation is in scope.** Load the “Process-first audit before acquisition or automation” section of `references/playbooks/research/research-for-existing-sites.md`. Name the completed customer job, map cross-team handoffs and exceptions, state whether the evidence is public-only or first-party validated, and record missing baselines as unknown. Remove/simplify steps before proposing code or agents. Choose one read-only/shadow pilot with quality and stop conditions, not an assumed revenue or labour-saving result. Use `assets/process-first-audit-input.json` and the offline `scripts/audit_evidence_review.py` helper if a structured evidence summary helps. Do not run a transformation programme during an ordinary technical SEO check.

1. **Scope the audit.** List the URLs to inspect (priority pages from the user; or pull the top traffic pages via `ahrefs_client.py` Top Pages / `gsc_pull.py`). Decide how deep (single page, key templates, or whole site sample). Load `references/playbooks/maintenance/seo-operational-checklist.md`, create a 37-row coverage ledger, and record which URLs/templates represent each applicable check. Do not infer whole-site coverage from the homepage.

2. **Technical audit — speed & Core Web Vitals.** Load `references/playbooks/content/on-page-optimization.md` (page-speed section). Run `python3 scripts/pagespeed_run.py <url>` for each priority URL (browser-Lighthouse fallback in `references/integrations/pagespeed.md`). Flag slow loads (5–10s), poor CWV, and non-static pages that should be statically generated. Severity by impact on rankings/conversion.

3. **Technical audit — indexation & duplication.** From `on-page-optimization.md` (canonicals) and `references/playbooks/content/content-what-not-to-do.md` (duplicate content, crawl budget): check for parameterized/near-duplicate URLs without canonicals, duplicate meta titles/descriptions across templated pages, and evidence of discovery/server-capacity bottlenecks, using crawl and GSC observations rather than a presumed monthly crawl quota. Use `gsc_pull.py` coverage/indexation signals where available. A `site:` query via `serp_capture.py` is directional discovery evidence only, never an authoritative indexed-page count.

   If pages are excluded or not indexed, or publishing volume is high relative to authority and brand, load `references/playbooks/maintenance/google-quality-signals-and-content-scaling.md` and record `audits/<date>_quality-signals-review.csv`. The conditions are dated practitioner heuristics, not Google-published ranking factors.

4. **On-page and internal-architecture audit.** Per priority page, scrape it with `serp_capture.py` and check against `on-page-optimization.md`: meta title contains the main keyword AND matches search intent (no obscure titles that cause bounces); meta description uses variants; internal links present and pointing at related pages; H1/H2 structure sane. When internal-linking weakness is in scope, load `contextual-internal-link-architecture.md`, preserve source→destination edges, separate contextual links from navigation/footer/template candidates, reconcile crawl-observed orphans against sitemap/GSC/inventory, review destination concentration by page role, and save `audits/<date>_internal-link-architecture.json`. Do not enforce four contextual links or mechanically vary anchors; those are not universal ranking rules. When the page or SERP is meaningfully visual, load `image-search-optimization.md` and sample priority images for HTML discovery, contextual/accessible alt behavior, stable URLs, responsive sizing, transfer cost/CWV impact, image-sitemap need, and truthful conditional metadata. Record each gap as a finding; do not infer image indexation or traffic from markup alone.

   If a priority calculator, lookup, comparison or demo has a key user action, use the [interactive page QA check](../references/interactive-page-qa.md). Keep this optional pass read-only in production; record task completion and recovery separately from search evidence.

   When Organization, LocalBusiness, Person, Product, or ProfilePage identity is in scope, load `organization-entity-reconciliation.md` and copy `assets/organization-entity-identity-audit.csv` to the workspace. Audit stable `@id` use, duplicate/conflicting nodes, visible fact consistency, and every `sameAs` candidate. Include a URL only when it unambiguously identifies the exact schema subject. Keep products, founders, repositories, reviews, mentions, and organizations as separate subjects. Do not create, claim, or repair external profiles during this read-only audit, and do not report validator success as ranking, Knowledge Panel, backlink, or AI-citation proof.
   When structured data is in scope, load `schema-types-reference.md` and copy `assets/structured-data-verification-ledger.csv` to the workspace. Sample each material template. Record source/rendered delivery, initial-HTML posture, visible-content parity, current Google feature support, required/recommended property completeness, Rich Results Test status, Schema.org vocabulary status, and live Search Console evidence where available. Keep validator output, Search appearance, ordinary Search performance, named AI-provider observations, referrals, conversions, and revenue separate. The audit stays read-only and does not treat clean syntax as ranking, rich-result, or AI-citation proof.

   For local service websites, check [service-area footers and location pages](../references/playbooks/maintenance/local-business-profile-audit.md#service-area-footers-and-location-pages) even when no business profile is in scope. Review the shared template and the destinations before recommending any change.

   For local service websites, check [service-area footers and location pages](../references/playbooks/maintenance/local-business-profile-audit.md#service-area-footers-and-location-pages) even when no business profile is in scope. Review the shared template and the destinations before recommending any change.

5. **Content/intent audit.** Load `references/playbooks/content/content-fundamentals.md`, `content-types-overview.md`, and `references/playbooks/maintenance/keyword-intent-evolution.md`. For each key page, capture the live SERP for its target keyword (`serp_capture.py`) and check: does the page's **content type match the format Google now rewards**? An intent/format mismatch (e.g. a landing page where reviews now rank) is a high-severity finding with the fix "reformat to the now-preferred type." Also scan for thin content, keyword stuffing, AI-spam pages, and keyword cannibalization (two pages chasing one keyword) per `content-what-not-to-do.md`.

6. **Opportunity audit (gaps).** Load `references/playbooks/research/research-for-existing-sites.md`. Via `ahrefs_client.py`, surface low-effort wins: add-a-phrase Organic-Keyword wins, Content-Gap keywords, and competitor Top Pages worth building. These become positive "opportunity" findings (lower severity than breakage, but high ROI). For an established product-category or commercial page, use the [existing category-page recovery review](../references/playbooks/research/research-for-existing-sites.md#existing-category-page-recovery-review) before proposing new URLs. Keep same-intent variants with the existing owner; missing split evidence means HOLD. Record exact proposed changes in the existing findings and content brief; this read-only audit grants no site-write, redirect, deletion, outreach or schedule authority.

7. **Authority sanity check.** Load `references/playbooks/authority/understanding-authority.md` and `linkbuilding-what-not-to-do.md`. Via `ahrefs_client.py`, eyeball the backlink profile: is page-level authority too thin to rank the target keyword? Any toxic/spammy referring domains worth disavowing? Note as findings (deep link work routes to `authority-and-links.md`).

8. **Close the operational coverage ledger.** For every row in `seo-operational-checklist.md`, record `pass | partial | fail | blocked | not_applicable` plus evidence. Route research, content, authority, local, and monitoring opportunities to their owning workflows. Write `audits/<date>_operational-seo-coverage.csv`; `not_applicable` requires a reason.

9. **Score, rank, and emit the report.** Assign each finding a severity (`critical | high | medium | low`), an area (technical / on-page / content / intent / opportunity / authority), the issue, and the recommended fix (with evidence). Assemble `{summary, score?, findings:[...]}` and run `python3 scripts/report.py audit --workspace <DIR> --title "Site audit: <domain>" --data <findings.json>`. `report.py` sorts findings by severity into a prioritized table → `audits/<date>_audit.md`. Save the raw payload too (`report.py note ... --subdir audits --name audit-findings`).

## Optional Brave Search coverage and approved re-fetch

For Brave-specific discovery or URL-submission requests, follow the [supplemental Brave procedure](../references/playbooks/maintenance/seo-operational-checklist.md#brave-search-url-submission-and-re-fetch-supplemental). Copy `assets/brave-url-submission-tracker.csv` into the workspace as `audits/<date>_brave-url-submissions.csv`. Check canonical/crawl directives and prior receipts first. This audit stays read-only: an actual Submit action requires explicit approval for the named URLs. Save provider acceptance separately from dated search visibility and independently measured referrals/conversions/revenue. Do not turn an audit or recurring pass into automatic submission, resubmission or a new schedule.

**Decision points.**
- **Drop with a confirmed Google update** → treat as a content-quality/value finding (audit helpfulness) per `keyword-intent-evolution.md` / maintenance.
- **Drop with no update** → suspect intent/format shift (step 5) or competitor backlink momentum (step 7) before anything else.
- **Severity calls:** site-breaking/indexation issues = critical; intent mismatch on a money page = high; thin/missing metadata = medium; nice-to-have opportunities = low.
- **Found toxic links?** Flag for disavow but route the actual disavow workflow to `authority-and-links.md` (it touches Search Console).

**Outputs.**
- `audits/<date>_audit.md` — prioritized, severity-ranked fix list (Markdown table from `report.py`).
- `audits/<date>_audit-findings.json` — raw findings for re-rendering or diffing against the next audit.
- `audits/<date>_organization-entity-identity-audit.csv` — optional exact-subject, public-access, control, indexability, and `sameAs` decision evidence.
- `audits/<date>_structured-data-verification-ledger.csv` — optional template-level schema, validation, deployment, and measurement evidence.
- `audits/<date>_operational-seo-coverage.csv` — evidence/status for all 37 operational checks.

**Done when.** Every priority URL has been checked across technical, on-page, content/intent, opportunity, and authority dimensions; all 37 operational checks have evidence-backed statuses or explicit `not_applicable` reasons; all findings carry a severity + concrete fix; and the ranked report plus coverage ledger are written to the workspace. Hand high-ROI content fixes to `content-production.md`, link findings to `authority-and-links.md`, and set a re-audit cadence in `monitoring.md`.

## Local AI first-party evidence

For an eligible local-business task, load `references/playbooks/maintenance/local-ai-first-party-evidence.md`. Copy
`assets/local-ai-evidence-ledger.json` and run `python3 scripts/local_ai_evidence_check.py <ledger.json>` against saved
records only. Keep unique-domain share separate from citation volume and Maps separate from AI Overviews, AI Mode,
and ChatGPT. Capture exact prompt/location/locale/account/panel/time; keep no-answer checks separate from unavailable
retrieval. Map verified facts to existing pages before proposing a new local page. All changes remain draft-only until
explicit approval; saved observations do not prove traffic, revenue, or causality.
## Recurring delivery handoff

When recurring review identifies a technical or conversion-path concern, create a reviewable row through [`recurring-work-delivery.md`](recurring-work-delivery.md). Retain observed evidence, reproduction, alternatives, confidence reason, owner, approval, exact proposed change, rollback, receipt and outcome check. Robots are not deindexing; redirects need relevant replacements; canonicals require duplicate relationships; rendered and source HTML need separate inspection; valid schema does not prove eligibility or performance.

A `noindex` directive needs crawler access to be seen; do not use robots blocking as a substitute for deindexing.
### Sitemap cohort routing

When a sitemap/indexation issue is in scope, route it to `technical-seo-maintenance.md` and use `assets/sitemap-cohort-evidence.csv` for the bounded evidence row. Retain property scope, exact index/child URL, membership source, filter, timestamps, canonical eligibility/exclusions, overlap handling, representative inspection, unknown/partial states, and confidence/alternatives. Do not infer indexation from sitemap processing, or derive a whole-site diagnosis from one status. A submission proposal requires an observed filter/report gap; an already usable cohort filter needs no extra submission. Any later execution requires exact valid owner approval, fresh target/scope checks and an actual receipt. Copy the empty template to `audits/<date>_sitemap-cohort-evidence.csv` in the project workspace and link its row IDs from the audit.
## Existing-page internal-linking optimisation branch

For Google-assisted or programmable missing-link discovery, load `references/playbooks/content/internal-linking-optimisations.md` and use `scripts/internal_link_opportunities.py` on a bounded saved-HTML manifest. Copy `assets/internal-link-opportunity-review.csv`; keep retained links in the existing `assets/internal-link-ledger.csv`. Resolve the keyword owner, protected/revenue pages and overlapping PRs first. Reject footer-only matches, aliases, duplicates and already-useful links. Read-only candidates are not approval to edit, merge, deploy, request indexing or schedule work.
