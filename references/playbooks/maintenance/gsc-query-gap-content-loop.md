---
title: GSC Query-Gap Content Loop
area: maintenance
operational_addition: true
---

# GSC Query-Gap Content Loop

Use this when a site already earns impressions for queries that **no dedicated page answers**. The
goal is to find missing-content gaps and brief new content — not to re-optimize pages that already
cover the intent. This complements `gsc-position-4-20-opportunity-mining.md` (improve existing pages)
and can feed `content-opportunity-audit-and-measurement.md` when a joined recurring audit is wanted.

Source: Hridoy Reh's "find queries you rank for but have no content for" loop (X, Nov 2026),
operationalized and validated in a four-property fleet run on 2026-11-24 (API and browser-fallback
routes; new-property and hidden-row cases exercised). See
`references/audit-log/2026-11-25-gsc-query-gap-content-loop.md`.

## Inputs

- Google Search Console property and search type, usually `web`.
- A long discovery window (up to 12 months) **and** the latest complete final 28-day window.
- `query`, `page`, and `query+page` dimension pulls. API if credentials exist, else an authenticated
  read-only browser fallback (`references/integrations/gsc.md`).
- Live access to each ranking page and the current SERP.

## Procedure

1. Pull long-window `query` rows. Pull `query+page` rows and join them so every query has an observed
   ranking URL. Pull `page` rows to build the site's page inventory.
2. Confirm each candidate in the current final window. A long-window-only row is a recovery/decay
   lead, not a quick win, unless current data confirms the signal.
3. Classify every candidate with the taxonomy below. Verify the live page and the current SERP before
   calling anything "missing" — a page that already answers the intent is not a gap.
4. Prioritize average position 5–20 with real current impressions (quick wins). Deeper positions are
   builds, not quick wins.
5. Look for structural patterns (below) that justify a programmatic or template response rather than
   one-off pages.
6. Brief the top 3–5 `MISSING_CONTENT` / `INTENT_MISMATCH` opportunities. Drafts only.
7. Save the opportunity records, route implementation briefs to `workflows/content-production.md`,
   and hold publication for explicit approval.

## Gap taxonomy

- `MISSING_CONTENT` — no dedicated page answers the query intent; a generic or unrelated page ranks.
  → new-page brief.
- `INTENT_MISMATCH` — a page ranks but answers a different intent (a how-to guide ranks for a
  tool/check query; a workflow article ranks for a software-buying query; the wrong city/region page
  ranks). → new page/format or a targeted rework.
- `CANNIBALIZATION_CTR` — a comprehensive page already exists; low clicks are a ranking/snippet
  problem, not missing content. → route to 4–20 mining / on-page work. Do not create a duplicate page.
- `WRONG_GEO` / `IRRELEVANT` / `ACCIDENTAL` — reject.
- `HISTORICAL_ONLY` — a long-window spike absent from the current final window. → recovery lead.

## Structural patterns worth a programmatic response

- **Regional cluster:** many localized queries land on one generic page while the site's existing
  regional template ranks well elsewhere. Replicate the proven regional template per area/region.
- **Brand-form mismatch:** provider/brand pages rank for exact brand aliases that are absent from the
  title, H1, or FAQ. Add the exact brand forms and a short FAQ; verify services with the provider first.
- **Tool intent on a guide:** check/search/finder queries land on a how-to article. Brief a dedicated
  tool page and keep the guide as supporting content.

## Required opportunity record

```json
{
  "property": "sc-domain:example.com",
  "date_range": ["YYYY-MM-DD", "YYYY-MM-DD"],
  "query": "...",
  "ranking_page": "https://example.com/...",
  "clicks": 0,
  "impressions": 0,
  "ctr": 0.0,
  "position": 0.0,
  "current_signal": true,
  "gap_type": "MISSING_CONTENT|INTENT_MISMATCH|CANNIBALIZATION_CTR|WRONG_GEO|HISTORICAL_ONLY|REJECTED",
  "intent_fit": "confirmed|rejected|uncertain",
  "recommended_action": ["..."],
  "caveats": ["..."],
  "status": "VALID|REJECTED|RECOVERY_ONLY"
}
```

## Evidence rules

- Current final-window data wins. A historical spike never becomes a quick win without current
  confirmation.
- Named-query table totals are a FLOOR, not the property total. Search Console withholds
  anonymized/hidden query rows; state the table-vs-card coverage gap and never reconstruct hidden rows.
- New properties may have less than the requested history. Report the actual available window and
  never fabricate earlier data.
- Property type matters: a domain property (`sc-domain:`) and a URL-prefix property can have different
  access. Use the one that verifies.
- Browser fallback: state the route and its limits (for example, a per-query URL inferred from a
  sitemap slug, not a page-level export). Stay read-only and release any browser lock.
- Average position is an aggregate, not a stable rank; preserve device/country/date scope.
- Missing content is not the same as low CTR. Reclassify cannibalization/CTR to on-page work.
- Search Console rows are evidence of observed performance, not proof that one edit will cause a
  ranking gain.
- Drafts only. No publication or live-site write without explicit approval.

## Fleet execution (multiple sites)

- Dispatch one bounded brief per site-owning agent; each writes findings to a shared report directory.
- Use durable file handoffs so the task survives session or restart failures.
- Compile ONE report. Mark a non-reporting lane `NOT RECEIVED`; never invent its results.
- Keep each site's protected/revenue pages untouched unless explicitly named.

## Done condition

A prioritized list of validated `MISSING_CONTENT` / `INTENT_MISMATCH` gaps, each with current GSC
evidence, a verified ranking page, a live intent/SERP check, a precise new-content brief, and caveats;
plus explicit rejected, recovery-only, and cannibalization rows and an owner-approval list.
