# Integration: Google Search Console (GSC)

## What it provides
First-party Google search performance for a property you own/verify:
- **Search results:** clicks, impressions, CTR, average position, with query/page/date/country/device breakdowns.
- **Generative AI report (where available):** impressions, clicks and CTR from Google AI Overviews and AI Mode, grouped by canonical page, country, date, or device.
- Used to spot per-keyword position switches, intent shifts, Google-update impact, and Google AI-search visibility changes.

**Consumed by:**
- `references/playbooks/maintenance/measuring-seo-results.md` — clicks/impressions/avg position + per-keyword movement at review time.
- `references/playbooks/maintenance/navigating-google-updates.md` — detect drops aligned with update dates.
- `references/playbooks/maintenance/keyword-intent-evolution.md` — watch a keyword's clicks/position change as intent shifts.
- `references/playbooks/maintenance/google-generative-ai-visibility.md` — Google AI impression collection, inclusion-control audit, limitations, and response matrix.
- `references/playbooks/maintenance/gsc-query-gap-content-loop.md` — long-window query discovery joined to ranking pages; missing-content vs intent-mismatch vs cannibalization classification, hidden-row floor, and new-property window honesty.
- Workflows: `monitoring.md`, `site-audit.md`.

## Optional Bing query-discovery supplement

For page-level coverage reviews, use `references/integrations/bing.md` and the optional Google + Bing branch in `references/playbooks/maintenance/content-opportunity-audit-and-measurement.md`. Preserve raw exports, page filters, reporting scope and missing-query limits. Union discovery only: never blend engine positions/CTR or interpret absent Google rows as zero demand.

## Auth — API path (documented; stub is dependency-free)
- **Script:** `scripts/gsc_pull.py` — checks for creds, prints the target output shape, and (when creds exist) reports what it *would* query. It intentionally does **not** import Google libraries (none are installed).
- **Env var:** `GSC_CREDS` = path to a service-account JSON (recommended) or an OAuth token file.
- **Endpoint:** `POST https://searchconsole.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`
- **Scope:** `https://www.googleapis.com/auth/webmasters.readonly`
- **Setup the user does (skill guides, never auto-auths):** create a service account in Google Cloud, enable the Search Console API, then **add the service-account email as a user on the GSC property** (Settings → Users and permissions). Or run an OAuth flow once and save the token to `GSC_CREDS`.
- **Optional libs (NOT installed; note only):** `google-api-python-client`, `google-auth`.
- Request body example:
  ```json
  { "startDate": "2026-04-22", "endDate": "2026-05-20",
    "dimensions": ["query"], "rowLimit": 100 }
  ```

What the agent runs:
```bash
python3 scripts/gsc_pull.py --site https://example.com/ --days 28 --dimension query
python3 scripts/gsc_pull.py --print-shape          # show the JSON shape to produce
```
With no `GSC_CREDS`, the script prints the browser-fallback steps + output shape and exits 2.

## Auth — browser fallback path (primary if no creds)
The user must already be logged into the Google account that owns the property. The skill never logs in or completes OAuth.
1. `mcp__claude-in-chrome__navigate` → `https://search.google.com/search-console`.
2. Select the property (top-left switcher). Open **Performance → Search results**.
3. Set the date range (e.g. **Last 28 days**) and toggle on all four metrics (Total clicks, Total impressions, Average CTR, Average position).
4. `mcp__claude-in-chrome__get_page_text` to read the four summary cards.
5. Switch the table tab to **Queries** (and/or **Pages**); `get_page_text` / `mcp__claude-in-chrome__javascript_tool` to extract rows (query/page, clicks, impressions, CTR, position). The table is paginated/JS-rendered — wait for load; pull the top N you need.
6. For update analysis, compare two date ranges (use the "Compare" date option) and read the deltas.

If a login or consent screen appears, STOP and ask the user to sign in.

## Generative AI performance report — browser path

Official report: `https://search.google.com/search-console/performance/search-analytics/ai`

1. Select the exact verified property and open the report URL.
2. If the report is absent, record `not available`; Google is rolling it out to a subset of properties and may also withhold it when impressions are insufficient. Absence is not proof of zero AI visibility.
3. Choose a date range and capture/export the chart total plus each available dimension: **Pages, Countries, Dates, Devices**.
4. Preserve the property-level chart total separately from page rows; totals can differ because aggregation differs.
5. Record whether newest values are preliminary and note that dates use Pacific Time.
6. Store the raw export/snapshot and interpret it with `references/playbooks/maintenance/google-generative-ai-visibility.md`.

### Evidence limits

- Capture reported AI clicks, impressions and CTR when exposed. Read Insights query groups and share bands separately from performance data, and check verified platform properties/property groups only when in scope. Use the UI for Insights cards and an approved report or API read for performance data. Do not invent exact AI queries, position, leads, or revenue.
- Do not divide ordinary Search clicks by Generative AI impressions and label the result `AI CTR`.
- Do not claim the report measures ChatGPT, Claude, Perplexity, Grok, or Google Discover. Discover has a separate report.
- Do not claim separate AI Overview versus AI Mode performance unless the live report exposes a documented feature filter.
- The usual 1,000-row table limit and aggregation discrepancies apply.

### Search generative AI inclusion control

Audit `Settings → Search generative AI` (direct: `https://search.google.com/search-console/settings/search-gen-ai`) and record `included`, `excluded`, or `inherited`. This control governs eligibility for Google Search generative AI links/content. It is distinct from `Google-Extended` (training control) and `noindex` (Search exclusion). Changing it requires explicit owner approval; do not toggle it during a read-only audit.

For an approved [Search Analytics read](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms), use `"scope": "generativeAi"` with the appropriate type (for example `"type": "web"`). History starts no earlier than 18 May 2026. Query and average position are unavailable. Keep each type separate. This does not expose Insights share bands or change inclusion settings. Check client support before relying on a local helper.

## Reported remote MCP (not a default collection path)

See the [Search Console MCP field note](../field-notes/gsc-mcp-field-note.md) for the community report, a read-only evaluation checklist and SEO review examples. Use the documented API, UI or an authorized export by default.

## Rate limits / gotchas
- **Property type matters:** URL-prefix (`https://example.com/`) vs Domain (`sc-domain:example.com`) report differently — match what the user verified.
- Verify freshness and final/incomplete state instead of assuming a fixed lag. A UI top-N capture is a bounded sample. Privacy filtering and internal top-row limits can omit query/page rows; do not describe every limitation as random sampling. Average position is an aggregate, not every observed rank.
- API: `rowLimit` is 1–25,000 per request (default 1,000); paginate with `startRow` and record errors, returned rows and the exposed end. Internal top-row limits remain even after pagination. Keep property totals, page aggregation and query/page rows separate; preserve requested and returned aggregation. Dates and incomplete-data metadata use America/Los_Angeles. Record `dataState` (`final`, `all`, or `hourly_all`) and any incomplete boundary.
- A zero CTR row with impressions is a measured observation, not a confirmed snippet/title diagnosis. Check position, query intent, SERP features, window and filters before proposing a change.
- Generative AI data has different metrics and dimensions from ordinary Search results; keep the snapshots separate and join only in a clearly labeled analysis layer.

## Output shape
Produce this (API or browser) so it feeds `scripts/report.py monitoring` and the measuring playbook (`--print-shape` prints it):
```json
{
  "site": "https://example.com/",
  "period": "2026-04-22..2026-05-20",
  "metrics": { "clicks": 5230, "impressions": 142000, "ctr": 0.037, "avg_position": 14.2 },
  "rows": [
    { "key": "ai headshot generator", "clicks": 410, "impressions": 9800, "ctr": 0.042, "position": 6.3 }
  ],
  "dimension": "query"
}
```
For `scripts/report.py monitoring`, map `metrics` → its `metrics` block and the top `rows` → its `keywords` list (`{keyword, position, change}` after diffing against the previous snapshot).

For the Generative AI report, use the separate snapshot contract in `references/playbooks/maintenance/google-generative-ai-visibility.md`; do not force AI report data into the ordinary query/rank schema.

## Recurring-work collection boundary

Before a recurring decision, save a collection manifest with property, source/access state, date window and Pacific-time date boundary, timezone, filters, dimensions, aggregation, freshness, requested/returned rows, pagination state and limits. Keep property totals distinct from query/page rows. `MISSING_ACCESS`, `FAILED`, `PARTIAL`, and `UNAVAILABLE` differ from `MEASURED_ZERO`. Pagination may reach exposed rows without proving all underlying data is available. The documented helper remains a stub unless a separately evidenced live collection says otherwise.

Official Search Analytics boundary: https://developers.google.com/webmaster-tools/v1/searchanalytics/query (checked 7 October 2026). Save the manifest and raw observations as authoritative evidence; the legacy monitoring renderer displays only its supported fields.
## Sitemap cohort inspection boundary

Use `assets/sitemap-cohort-evidence.csv` for a read-only, human-reviewed cohort record. The Sitemaps top-level report is a report/API submission list (an index detail can show auto-discovered children), while Page Indexing sitemap membership can reflect report/API submission or `robots.txt`; do not merge those definitions. Record the exact property, exact sitemap/index filter, source timestamp, counts/states, and any unknown or partial data. A specific sitemap/index filter is not “All submitted pages.”

The UI can show up to 1,000 submitted requests and URL examples can be incomplete even below 1,000. Do not treat either as a census or sum overlapping index/child results. Valid index submission is supported. Prepare a child-submission proposal only for an evidenced report/filter gap, with exact URL, purpose, risk, rollback and follow-up. Proposal and inspection are read-only; any later execution needs valid approval of the exact GSC write and fresh scope/target checks, then an actual receipt. No submission, deletion, Validate fix, or Request indexing action is part of this guidance.

Copy the empty asset into the existing project `audits/` folder; keep report/metric/unit/collection states distinct, with links to raw observations. The helper remains a stub, and this CSV is not a new collector or monitoring-renderer contract. Official definitions: https://support.google.com/webmasters/answer/7451001?hl=en and https://support.google.com/webmasters/answer/7440203?hl=en.

## Commercial-query regex discovery

Use `references/gsc-commercial-query-triage.md` for a corrected English modifier seed, source-pattern false-negative checks and an unfiltered control. Google uses RE2; the optional offline `scripts/gsc_commercial_queries.py` validates normalized exports and produces review-only rows. It is not an API collector. Keep final Pacific-date windows, country/device/search-type scope and query versus query+page aggregation explicit. Query filters omit hidden data; row pagination is not exhaustive coverage. Never equate a keyword match with buying intent, a content gap or a conversion.

## Eight-plus-word query/page exports

For the exact RE2 filter, query+page extraction and pagination contract, load `references/gsc-long-query-review.md`. `scripts/gsc_long_query_review.py` analyzes private saved exports offline; it does not turn `gsc_pull.py` into a working API client. Keep anonymized/top-row omissions explicit and use the actual authorized data route. High impressions with low clicks do not alone establish a snippet or content problem.
