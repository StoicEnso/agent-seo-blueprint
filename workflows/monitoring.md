---
title: Monitoring
goal: Track ordinary search, bounded Google AI visibility, current GSC opportunities, and business outcomes — on-demand or scheduled.
playbooks:
  - references/playbooks/maintenance/measuring-seo-results.md
  - references/playbooks/maintenance/staying-ahead-with-backlinks.md
  - references/playbooks/maintenance/navigating-google-updates.md
  - references/playbooks/maintenance/keyword-intent-evolution.md
  - references/playbooks/maintenance/gsc-position-4-20-opportunity-mining.md
  - references/playbooks/maintenance/gsc-zero-click-untargeted-query-triage.md
  - references/playbooks/maintenance/gsc-query-gap-content-loop.md
  - references/playbooks/maintenance/content-opportunity-audit-and-measurement.md
  - references/playbooks/maintenance/weekly-gsc-action-queue.md
  - references/playbooks/maintenance/seo-operational-checklist.md
  - references/playbooks/maintenance/google-generative-ai-visibility.md
  - references/playbooks/maintenance/cloudflare-agent-readiness-and-aeo.md
  - references/playbooks/maintenance/cross-platform-ai-citation-loop.md
  - references/playbooks/foundations/seo-process-overview.md
scripts:
  - scripts/workspace.py
  - scripts/gsc_pull.py
  - scripts/gsc_zero_click_triage.py
  - scripts/weekly_gsc_actions.py
  - scripts/ga4_pull.py
  - scripts/ahrefs_client.py
  - scripts/dataforseo_client.py
  - scripts/serp_capture.py
  - scripts/report.py
integrations: [gsc, bing, ga4, ahrefs, dataforseo, serp]
outputs:
  - audits/<date>_sitemap-cohort-evidence.csv  # optional material sitemap question; same linked workspace evidence
  - monitoring/<date>_snapshot.md          # rank/traffic snapshot (via report.py monitoring)
  - monitoring/<date>_leading-indicators.json  # the 6 action-task checklist
  - monitoring/<date>_snapshot.json         # raw ordinary-search snapshot payload
  - monitoring/<date>_gsc-4-20-opportunities.json # current, verified quick-win/recovery rows
  - monitoring/<date>_gsc-zero-click-ledger.json # optional draft query-to-page triage; no live writes
  - monitoring/<date>_gsc-query-gap.json # missing-content/intent-mismatch gaps plus rejected/recovery rows
  - monitoring/<date>_weekly-gsc-action-queue.json # optional offline, non-executing weekly work list
  - monitoring/<date>_gsc-bing-query-coverage.json # optional dual-engine coverage review; separate metrics
  - monitoring/<date>_content-opportunity-audit.json # optional recurring ranked candidate ledger
  - monitoring/<date>_content-opportunity-summary.md # optional review summary and exact proposed diffs
  - monitoring/content-change-ledger.jsonl # approved-write receipts plus 28/56-day enrollment
  - monitoring/<date>_google-ai-visibility.json # optional Google AI impression snapshot
  - monitoring/<date>_cloudflare-agent-aeo.json # optional Cloudflare readiness, synthetic panel, and operator snapshot
  - monitoring/<date>_ai-citation-observations.json # optional non-Google provider citation snapshot
  - monitoring/<date>_ai-discovery-self-report.json # optional signup/lead discovery survey snapshot
  - monitoring/<date>_agent-request-evidence.json # optional privacy-safe origin/CDN agent-request snapshot
  - audits/<date>_internal-link-architecture.json # optional contextual-link/orphan baseline
---

# Monitoring

Compare matching before and after windows with the [eight AI reporting checks](../references/playbooks/maintenance/aeo-baseline.md) and [private worksheet](../assets/aeo-baseline.csv). Keep citations, visits and sales separate.

For a sharp impression drop or apparent zero, start with [Search impression drop diagnosis](search-impression-drop.md) before attributing it to a Google update, intent shift, or content quality. Use its one snapshot per check for the incident cadence without creating a schedule.

**When to run this.** A site has live, ranking (or settling) content and the user wants ongoing maintenance: periodic rank/traffic snapshots, a quick read after a Google update, or a "did our work pay off" review. Stage 4 of the loop — it never ends. Runs **on-demand** by default. A schedule is available only when the host has a suitable scheduling capability and the user separately approves cadence, cost (if any), owner, and stop rule.

**Prerequisites.**
- **Workspace** resolved (`python3 scripts/workspace.py status --path <DIR>`; ASK before creating if absent). Tracked keywords + cadence live under `monitoring` in `project.json`.
- **From the user (asked at setup):** the cadence (see step 1), the most important keywords/pages to track, and the top 3–5 competitors to benchmark against.
- **Data sources:** Google Search Console (`gsc_pull.py`) for impressions/clicks/avg-position/per-keyword movement; GA4 (`ga4_pull.py`) for organic sessions/engagement/conversions; Ahrefs (`ahrefs_client.py`) for competitor backlink pace; live SERP (`serp_capture.py`) for intent/format checks. Browser fallbacks in `references/integrations/<src>.md`. GSC/GA4 OAuth is done by the user; the skill guides, never auto-auths.

## Daily, weekly and release checks

**Material impression spike or vendor case study:** Use the [impression-spike evidence check](../references/field-notes/gsc-impression-spike-attribution.md) in the existing review. Verify scope and data finality, compare matched dates and slices, and keep impressions, clicks and outcomes separate. Timing alone does not establish a backlink effect. No new schedule or live write.

For a scoped first, daily, weekly or monthly review, use [Search Review Cadence](../references/search-review-cadence.md) with the existing board: first pick one action, then compare fixed cohorts and recheck priority internal paths. Do not start a parallel job.

Use this as a manual review loop. Reuse existing approved collection; this section does not add or change a schedule. Use one project board or existing ledger, with stable issue IDs and links to evidence.

- **Daily:** Record the latest complete Search Console day and status of expected inputs. Flag material traffic or conversion-path regressions only with comparable evidence. Inspect affected priority URLs when a real alert appears. Mark stale, partial and missing inputs separately; never count them as zero. Record pass, input gap or incident with an owner and next check. No daily AI panel run.
- **Every 14 days, when a tiered internal-link programme is active:** run step 8 of [Internal Link Tiering](internal-link-tiering.md); compare equal-length periods and record the tier-page observations. This is a review cadence, not a new timer.
- **Weekly:** Reconcile open items and release readbacks. Compare complete periods with the same scope, then inspect the best evidenced opportunity, including the page, buyer intent and relevant internal links. Use [AI Answer Visibility](ai-answer-visibility-loop.md) only when an existing panel is due or a material change justifies a matched retest. Keep branded accuracy separate from discovery. Put zero or one proposed page change into review during a pilot; no change is valid.
- **Monthly and after a release:** Review due follow-ups and qualified outcomes. Send page checks and approved-release readbacks to [Technical SEO Maintenance](technical-seo-maintenance.md#recurring-maintenance-tasks). Keep release receipt, verification and outcome separate. Use comparable 28- and 56-day reads when enough data exists; keep organic search, AI answers, referrals and qualified outcomes separate.

**Backlink review (when in scope):** Use the [backlink cadence and scorecard](../references/backlink-operations.md#7-cadence-what-the-agent-checks-and-when). Reuse the approved review to reconcile new or lost links, mentions, owned 404s, competitor changes and due placement checks. Keep drafts, sent receipts, verified editorial links, and first-party results separate. No separate timer, sends or other external writes from this review.

A review row records date and data window, target, evidence and its limits, action or no-change reason, owner and next check. For a proposal, include the exact draft revision, reviewer and approval state. For a release, add the receipt and live readback. For the actual walk-through, filters and review row, use the [weekly operator checklist](../docs/seo-maintenance-prd.md#weekly-operator-checklist). Use it instead of a separate maintenance report.

**Optional query slices for the existing weekly review.** Use the existing [eight-plus-word review](../references/gsc-long-query-review.md) only when useful. Treat how/what/why and positions 8–15 as optional slices, not new gates or quotas. Check actual query+page ownership, intent and SERP features before treating low clicks as a page gap. For a launch, compare a dated branded-query filter across complete like-for-like windows; timing alone does not establish lift. Use longer available history for seasonality, not to hide a stale signal. Do not request indexing or add a new cadence from these slices.

**Steps.**

1. **At setup, ASK the cadence and configure.** Load `references/playbooks/maintenance/measuring-seo-results.md` — it recommends: **inputs weekly, outputs reviewed monthly, full leading-vs-trailing analysis quarterly.** Recommend that rhythm, then ask the user to confirm a cadence. Record it in `project.json` (`monitoring.enabled`, `monitoring.cadence`, `monitoring.tracked_keywords`) via the workspace config.
   - **On-demand:** run the applicable checks and step 8 output now.
   - **Scheduled (only if explicitly approved and available):** first verify a host scheduling capability exists. Record cadence, owner, cost/provider boundary, stop rule, and duplicate-timer check. Confirm these with the user before creating or altering a routine.

2. **(Scheduled only, after capability and approval checks) Register the routine.** Its job includes applicable collection and diagnosis, **step 8 report emission**, and any in-scope later checks (later applicable steps). It must surface the snapshot and limits, not claim completion before outputs exist. Do not create a duplicate timer. Creating or altering a schedule is a user-confirmed action.

3. **Capture the rank/traffic snapshot (trailing indicators).** Pull from GSC (`gsc_pull.py`): clicks, impressions, average position, and per-keyword movement for the tracked keywords/pages. Pull from GA4 (`ga4_pull.py`): organic sessions, engagement, conversions. This is the trailing data — informative but lagging.

   **Search Console MCP is not a default data source.** Use the documented API, UI or an authorized export for collection. See the [MCP field note](../references/field-notes/gsc-mcp-field-note.md) only for a separately approved read-only evaluation.

   **Optional Google AI visibility layer.** When the property exposes Search Console's Generative AI performance report, load `references/playbooks/maintenance/google-generative-ai-visibility.md`. Capture available AI clicks, impressions and CTR for exposed dimensions; keep Search and Discover, Insights query groups and share bands, and property-group views separate. Save evidence into `monitoring/<date>_google-ai-visibility.json`; record the inclusion-control state without changing it. Keep this dataset separate from ordinary Search clicks/CTR/position. Report absence as rollout/access ambiguity, not zero visibility.

   **Optional Cloudflare agent/AEO layer.** When the site uses Cloudflare and the dashboard evidence is in scope, load `references/playbooks/maintenance/cloudflare-agent-readiness-and-aeo.md`. Save Agent Readiness checks, the precomputed synthetic AEO category/model panel, and first-party AI Operator Activity as separate sections in `monitoring/<date>_cloudflare-agent-aeo.json`. Preserve access state, snapshot/model/category metadata, and limitations. Do not blend its scores with GSC/GA4 or infer user-query impressions, clicks, revenue, or causality.

   **Optional ChatGPT Business Hub layer.** For a claimed profile with accessible Insights, use the [Business Hub guide](../references/playbooks/maintenance/chatgpt-business-hub-insights.md). Keep displayed aggregate mentions and website clicks separate from sampled answers, site sessions, Google metrics, and conversions. If access or metrics are missing, record the exact state rather than a zero.

   **Optional cross-platform citation layer.** When the workspace tracks a fixed buyer-question set for ChatGPT, Microsoft Copilot, Perplexity, Claude, or another named provider, load `references/playbooks/maintenance/cross-platform-ai-citation-loop.md`. Re-run the same question versions modestly, save dated provider/surface/locale/account-state observations to `monitoring/<date>_ai-citation-observations.json`, and keep mentions/citations separate from ordinary Search metrics, Google AI impressions, and Cloudflare evidence.

   Preserve `first_seen_at`, `last_seen_at`, `consecutive_runs_seen`, `dropped_on`, the full observation history, and missed checks when citation persistence is in scope. Report observed duration only. Do not assume a fixed citation half-life, exact disappearance date between sparse checks, or provider-wide refresh cadence.

   **Optional self-reported discovery layer.** When the business already asks or approves testing “How did you hear about us?”, save the exact question/options, form location, dates, response denominator, non-response, normalized source, and raw answer to `monitoring/<date>_ai-discovery-self-report.json`. Compare it with referrals and conversions as a separate directional signal. Do not multiply the response share into hidden traffic, view-through conversions, or causal revenue.

   **Optional agent-request layer.** When origin/CDN logs and a lawful measurement purpose are available, load `references/playbooks/maintenance/agent-readable-web-delivery.md`. Save only privacy-safe aggregate evidence to `monitoring/<date>_agent-request-evidence.json`: source, date range, normalized route, status/latency/cache class, claimed agent, published-IP verification state, documented search/training/user-triggered role, and representation. Strip secrets and personal or sensitive query data. A request does not prove parsing, indexing, training, citation, recommendation, or a business outcome.

   **Optional internal-link architecture layer.** For large sites or a material orphan/architecture concern, load `references/playbooks/maintenance/contextual-internal-link-architecture.md` and preserve `audits/<date>_internal-link-architecture.json`. Compare crawl discovery, verified orphan state, click depth, edge classes, and approved release dates with GSC/business outcomes separately. Do not treat a field-study threshold as a ranking formula or a post-release movement as causal proof.

**Optional commercial-term discovery.** For a commercial-query regex or modifier-led review, load `references/gsc-commercial-query-triage.md`. Compare the corrected seed with the supplied expression at identical final scope; retain an unfiltered query control, separate query+page rows, and run `scripts/gsc_commercial_queries.py` on normalized private exports. Hits are review candidates, not proven intent or permission to write. Keep existing content-opportunity approval and measurement gates.

4. **Mine current GSC positions 4–20.** Load `references/playbooks/maintenance/gsc-position-4-20-opportunity-mining.md`. Use the latest final 28-day query+page rows, reject stale/irrelevant/intent-mismatched candidates, and inspect the live page/SERP before recommending a narrow change. Keep 90-day-only rows as recovery context unless current data confirms them. Save valid, rejected, and recovery-only rows to `monitoring/<date>_gsc-4-20-opportunities.json` and route implementation briefs to `content-production.md`.

   **Optional missing-content query-gap loop.** When the user wants NEW content opportunities — queries the site ranks for but no dedicated page answers — load `references/playbooks/maintenance/gsc-query-gap-content-loop.md`. Join long-window query rows to their ranking pages, confirm candidates in the current final window, and classify missing-content vs intent-mismatch vs cannibalization/CTR before drafting. Do not create a duplicate page for an intent a comprehensive page already covers. Save records to `monitoring/<date>_gsc-query-gap.json` and route new-content briefs to `content-production.md`; publication stays approval-gated.

   **Optional recurring content-opportunity audit.** When the user wants a joined weekly audit rather than a one-off 4–20 list, load `references/playbooks/maintenance/content-opportunity-audit-and-measurement.md` and copy `assets/content-opportunity-ledger.json`. Join the current and previous final windows with the live CMS inventory and prior run. Store real click loss, CTR headroom, and rank headroom separately; use soft estimates only to order a capped review queue. Verify the live page, SERP, canonical, product truth, and cannibalization before drafting. The agent remains read/draft-only. Any approved write must use a deterministic executor that rejects stale revisions, records the live receipt, and enrolls like-for-like +28-day and +56-day reads with same-period site evidence. Save the audit and review summary to the declared outputs.

5. **Track the six leading indicators (the work).** From `measuring-seo-results.md`, log the action-task checklist for the period: (1) content shipped, (2) new keywords/content targeted, (3) existing pages optimized, (4) link opportunities identified + contacted, (5) backlinks acquired, (6) competitor backlinks tracked. Save to `monitoring/<date>_leading-indicators.json`. These are checked weekly; the user fills them or the agent reads them from the workspace (publication receipts, actual approved send receipts and verified live links, not drafts or approval alone).
   **Optional offline weekly action queue.** Load `references/playbooks/maintenance/weekly-gsc-action-queue.md` and copy `assets/weekly-gsc-action-queue.json` to `monitoring/<date>_weekly-gsc-action-queue.json`. Resolve the existing project and authorized property; record current/previous scopes, finalized windows, data limits, unknowns, and prior pending tasks. Turn selected evidence into UPDATE_EXISTING, NEW_PAGE_REVIEW, HOLD/NEEDS_MORE_DATA, or NO_ACTION records. Require owner, project due policy/timezone, acceptance criteria, evidence-bearing live checks, baseline revision, pending approval, and separate +28/+56 measurement. Run `python3 scripts/weekly_gsc_actions.py <queue.json>` before review; use an explicit `--as-of YYYY-MM-DD` only for a historical check. Passing schema validation is not independent verification or approval. No Monday task, account connection, website write, or schedule is created.
   **Optional Google + Bing page-query review.** Use the dual-engine branch in `references/playbooks/maintenance/content-opportunity-audit-and-measurement.md`, `references/integrations/bing.md` and `assets/gsc-bing-query-coverage.json`. Save raw exports and `monitoring/<date>_gsc-bing-query-coverage.json`; union query discovery only, keep engine metrics and missing-source statuses separate, verify the exact page and engine-specific SERPs, then route narrow review-only diffs to content production. A missing source is unknown, not zero. The synthetic example is `examples/gsc-bing-query-coverage.md`. No write or indexing submission follows automatically.

5. **Track the six leading indicators (the work).** From `measuring-seo-results.md`, log the action-task checklist for the period: (1) content shipped, (2) new keywords/content targeted, (3) existing pages optimized, (4) link opportunities identified + contacted, (5) backlinks acquired, (6) competitor backlinks tracked. Save to `monitoring/<date>_leading-indicators.json`. These are checked weekly; the user fills them or the agent reads them from the workspace (briefs shipped, drafts sent in `outreach/`, etc.).

6. **Benchmark competitor backlink pace.** Compare like-for-like evidence. A lower pace is a review hypothesis, not evidence of future ranking loss. Record comparability limits, test alternative explanations, and only propose a qualified authority review; do not start outreach automatically.

7. **Respond to movement (diagnose before acting).** Load `references/playbooks/maintenance/navigating-google-updates.md` and `references/playbooks/maintenance/keyword-intent-evolution.md`:
   - **New content bouncing wildly** -> record volatility and data freshness; compare like-for-like queries, URLs and windows before a change. Do not impose a universal settling or ranking timeline.
   - **Drop coinciding with a confirmed Google update** -> a timing observation, not a content-quality verdict. Annotate the date; check query/page patterns, demand/seasonality, technical changes, and SERP intent before proposing a helpfulness/value review.
   - **Drop with no update** -> inspect live SERP intent/format alongside seasonality, technical/release changes, indexing and data comparability. Stable property impressions with lower clicks/position do not by themselves exclude demand changes or prove a format cause. Propose a narrow verified test, not an automatic reformat.
   - **Lower competitor-link pace** -> preserve as a hypothesis with comparability limits; route a qualified, approved review to authority-and-links.md, not automatic outreach.

8. **Emit the snapshot + run the review.** Assemble `{site, period, metrics:{clicks,impressions,avg_position,sessions,...}, keywords:[{keyword,position,change}], notes}` and run `python3 scripts/report.py monitoring --workspace <DIR> --data <snapshot.json>` → `monitoring/<date>_snapshot.md`. Save the raw payload too. On the configured cadence: **monthly** review the trend; **quarterly** tie the leading indicators (step 5) to the trailing results (step 3) — did the inputs translate into rankings/traffic? If inputs were done consistently and rankings still flat after a quarter, dig into the trailing data for a diagnosis.

9. **Re-test operational regressions and opportunities.** Load `references/playbooks/maintenance/seo-operational-checklist.md` and re-check the prior audit's failed/partial rows that can change over time: traffic/ranking declines, page-two opportunities, high-impression/low-CTR pages, sitemap processing, robots/noindex, truthful freshness signals, broken links, CWV, schema validation, and branded/site SERP anomalies. Use GSC for indexation; treat `site:` checks as directional only. Append status changes and evidence to the current snapshot rather than rerunning all 37 checks blindly.

10. **Interpret Google AI visibility without overclaiming.** When step 3 produced an AI snapshot, map visible canonical pages to journey roles (problem, use case, product, pricing, comparison, trust, case study, implementation). Flag gaps only when demand, business value, non-duplication, and live evidence justify a useful page. Correlate impressions separately with ordinary GSC, analytics, leads, and revenue; never infer AI clicks, CTR, or causality from impression-only data.

11. **Interpret cross-platform citation observations without overclaiming.** When step 3 produced a provider citation snapshot, compare brand mention presence, owned versus third-party cited domains, newly cited or dropped URLs, and page-role coverage by provider. Correlate those observations separately with referrals, sessions, leads, assisted conversions, transactions, and revenue; never convert citation observations into impressions, clicks, CTR, conversions, or causal proof.

### Optional: Repeat a five-structure pilot

If GEO Audit saved a [five-structure baseline](../references/ira-five-geo-page-structures.md#ongoing-review-compare-the-same-question-and-page), repeat the same question and page on the approved cadence or after a material release. Compare provider citations, search data and business results separately. Do not start a schedule or treat unavailable observations as zero.

**Decision points.**
- **Cadence** (asked at setup): weekly inputs / monthly outputs / quarterly analysis is the recommended default — but the user chooses.
- **On-demand vs scheduled** -> run applicable work now, including step 8 output; register only after a host capability check, duplicate-timer check, and explicit user-approved cadence/cost/owner/stop rule.
- **Movement diagnosis:** settling vs update vs intent shift vs competitor links → routes to different responses (above). Diagnose before acting; don't gut a page over a one-week wobble.
- **Cloudflare evidence available?** Keep readiness checks, synthetic AEO panel metrics, and first-party operator traffic separate; unavailable early access is not zero visibility.
- **Cross-platform citation monitoring?** Only when the question set is fixed and the provider/surface is explicit; never blend it into Google or Cloudflare reporting.
- **Judge inputs weekly, outcomes quarterly** — don't treat the weekly dashboard as the success verdict.

**Outputs.**
- `monitoring/<date>_snapshot.md` — rank/traffic snapshot table (from `report.py`).
- `monitoring/<date>_leading-indicators.json` — the six action-task checklist for the period.
- `monitoring/<date>_snapshot.json` — raw ordinary-search payload for trend diffing.
- `monitoring/<date>_gsc-4-20-opportunities.json` — current valid opportunities plus rejected/recovery-only rows.
- `monitoring/<date>_weekly-gsc-action-queue.json` — optional evidence-backed work list; all action lanes remain PENDING, non-executing, and capped.
- `monitoring/<date>_gsc-query-gap.json` — missing-content and intent-mismatch gaps plus rejected/recovery/cannibalization rows.
- `monitoring/<date>_content-opportunity-audit.json` — optional ranked candidate ledger with separate real-loss and estimated-headroom signals.
- `monitoring/<date>_content-opportunity-summary.md` — optional review queue with exact diffs, evidence, assumptions, and dispositions.
- `monitoring/content-change-ledger.jsonl` — approved-write receipts, stale checks, and 28/56-day measurement enrollment.
- `monitoring/<date>_google-ai-visibility.json` — optional Google AI snapshot with explicit limitations.
- `monitoring/<date>_cloudflare-agent-aeo.json` — optional Cloudflare snapshot with readiness, synthetic panel, and operator-activity lanes kept separate.
- `monitoring/<date>_ai-citation-observations.json` — optional provider-specific citation observation snapshot with explicit metric limitations.
- `monitoring/<date>_ai-discovery-self-report.json` — optional first-party discovery-survey snapshot with wording, denominator, non-response, and attribution limitations.
- `monitoring/<date>_agent-request-evidence.json` — optional privacy-safe origin/CDN request snapshot with bot-identity and outcome limitations.
- `audits/<date>_internal-link-architecture.json` — optional contextual/template edge, orphan, concentration, and opportunity evidence.

**Done when.** A snapshot + leading-indicator log are written for the period, operational regressions/opportunities have evidence-backed status changes, any ranking movement has been diagnosed (settling / update / intent / links) with the right follow-up routed, and — if scheduled — the recurring routine is registered at the user-confirmed cadence. If the Google AI report was available, its separate AI report snapshot, inclusion-control state, limitations, and journey-role interpretation are also recorded. If Cloudflare evidence was in scope, its readiness, synthetic panel, and first-party operator lanes are preserved separately with access state and limitations. If cross-platform citation monitoring was in scope, its provider-specific observation snapshot, persistence history, and limitations are recorded separately. If self-reported discovery was in scope, wording, denominator, non-response, and limitations are preserved outside click attribution. If the recurring content-opportunity audit was used, every applied change also has an approval receipt and scheduled +28-day/+56-day reads. The quarterly review explicitly answers "did the work pay off?" by connecting inputs to outcomes without treating AI impressions, vendor panel scores, citation observations, or survey answers as hidden clicks or causal revenue.


## Optional agent-marketplace recheck

If GEO Audit recorded a marketplace baseline, repeat the same task and surfaces in the [Postiz marketplace audit](../references/postiz-marketplace-aeo.md#ongoing-audit-compare-like-with-like) at an existing approved review or after a material release. Recheck official windows, visibility and first-use evidence. Record one next action or hold. No new schedule, submission or live test is authorized.

## Directory survival and evidence freshness

When directory/entity records are in scope, run the **Evidence reconciliation and survival review**
section in `references/playbooks/authority/directory-submissions.md` against saved observations.
Run `scripts/directory_evidence.py <ledger.json> --as-of <timezone-aware-time> --limit 20` and attach
its report to the existing snapshot; do not equate today's report date with a fresh public read.
Keep matching human reviews, stale observations, changed-page review history, public anchor/rel,
indexing `unknown`, referrals and business outcomes distinct. Blank next-check dates and overdue
checks require one bounded proposed next step, not resubmission or a new schedule. A hold always
blocks execution until its named owner releases it. Previously uncollected rows are not lost listings.
Pending **Public #34 / Full #27** owns the wider recurring-delivery ledger/capability enhancements;
this extension neither duplicates that ledger nor claims to activate it. Full local-profile parity
remains pending in Public #33 / Full #26. Route factual conflicts and qualified prospects back to
`authority-and-links.md` with exact evidence/approval gaps. No collection, installation or external
write occurs from this offline review command.
## Local AI first-party evidence

For an eligible local-business task, load `references/playbooks/maintenance/local-ai-first-party-evidence.md`. Copy
`assets/local-ai-evidence-ledger.json` and run `python3 scripts/local_ai_evidence_check.py <ledger.json>` against saved
records only. Keep unique-domain share separate from citation volume and Maps separate from AI Overviews, AI Mode,
and ChatGPT. Capture exact prompt/location/locale/account/panel/time; keep no-answer checks separate from unavailable
retrieval. Map verified facts to existing pages before proposing a new local page. All changes remain draft-only until
explicit approval; saved observations do not prove traffic, revenue, or causality.
**Done when.** A snapshot + leading-indicator log are written for the period, operational regressions/opportunities have evidence-backed status changes, any ranking movement has been diagnosed (settling / update / intent / links) with the right follow-up routed, and — if scheduled — the recurring routine is registered only after its capability, cadence, cost/provider boundary, owner, stop rule, and duplicate-timer checks are recorded. If the Google AI report was available, its separate AI report snapshot, inclusion-control state, limitations, and journey-role interpretation are also recorded. If Cloudflare evidence was in scope, its readiness, synthetic panel, and first-party operator lanes are preserved separately with access state and limitations. If cross-platform citation monitoring was in scope, its provider-specific observation snapshot, persistence history, and limitations are recorded separately. If self-reported discovery was in scope, wording, denominator, non-response, and limitations are preserved outside click attribution. If the recurring content-opportunity audit was used, every applied change also has an approval receipt and scheduled +28-day/+56-day reads. The quarterly review explicitly answers "did the work pay off?" by connecting inputs to outcomes without treating AI impressions, vendor panel scores, citation observations, or survey answers as hidden clicks or causal revenue.

## Recurring delivery handoff

For manual daily/weekly/monthly/release-triggered preparation, use recurring-work-delivery.md and retain the row in assets/recurring-work-ledger.md. Confirm source/window/completeness before interpreting a regression. GSC property appearances are not market demand; AI-answer observations are not traffic or revenue. Missing, failed or partial collection is not zero.
### Sitemap cohort monitoring route

When a previous audit identifies a material sitemap cohort, update its existing evidence row with a comparable property, filter, membership, window, source timestamp, counts/states, and representative inspection evidence. Do not compare mismatched windows/memberships, total overlapping index/child rows, or incomplete examples as if they were complete. Keep submitted/parsed/crawled/indexed states separate and retain alternative explanations. Escalate a child submission only as a separately approved, exact GSC write after a real reporting/filter gap; do not create recurring validation or submission loops.

Use the existing workspace CSV, not the source asset. Keep report metric/unit and collection state explicit; preserve an observation of zero separately from absent or failed collection. Membership changes or a newly available filter require a new baseline, not an invented improvement. Follow up actual approved change receipts separately from proposals, processing success and later indexation evidence.
## Optional zero-click/untargeted-query triage
Load references/playbooks/maintenance/gsc-zero-click-untargeted-query-triage.md for saved GSC query-only plus query/page data. Use templates/gsc-zero-click-input.json. Nonfinal/incomplete data stays unknown; anonymity and row caps stay explicit limitations. Zero clicks do not prove a missing page because GSC associates the query with an observed URL. Require inventory, owned-page, and intent evidence; keep overlapping domain and URL-prefix properties separate; preserve anonymous/pagination/row-limit limits and earlier-click history. The stdlib offline ledger builder produces drafts only and cannot change GSC, CMS, URLs, publication, scheduling, outreach, or spend.
## Change-driven review inputs

When a verified product change or saved competitor sitemap observation triggers this workflow, use
[change-and-sitemap-review.md](change-and-sitemap-review.md) for pinned revisions, source-to-page mappings,
dated evidence and bounded candidate dispositions. Git changes are not shipment proof; sitemap listings
are not indexing or ranking evidence. Keep the existing approval, product-truth, quality and measurement
gates. This pointer adds no website write, scheduler, outreach, paid service or auto-merge authority.
## Guest-article evidence boundary

For the guest-article branch in `references/playbooks/authority/guest-article-discovery-and-validation.md`, distinguish discovered, current route checked, sent, replied, accepted, published and rejected. A public URL is not indexing or a followed link. Verify exact `href`/`rel`, canonical and robots evidence after approved publication, then report referrals, leads and conversions separately; never infer causality from sequence alone.
## Agent-discoverable product growth

Use `references/playbooks/foundations/agent-discoverable-product-growth.md` and `assets/agent-product-growth-experiment.csv` to keep named-provider observations, ordinary Search, first-value task completion, attributable business outcomes and trust incidents separate. Pre-register the baseline, comparison, sample/time window, success/failure thresholds and stop rule. Unknown citations remain unknown. Preserve negative and inconclusive results; a before/after screenshot is not causal attribution. No schedule or recurring charge is created. New connections or schedules require explicit approval.
## Product-led AEO gap-to-action extension

For a HubSpot-style strategy or a site-specific full evaluation pack, load
`references/hubspot-aeo-gap-to-action.md`. It maps all 12 source points into these
existing workflows and supplies `assets/aeo-gap-action-map.csv` and
`assets/aeo-site-evaluation-brief.md`. Reuse current evidence, panels, tickets, and
source custody; source results are self-reports, not promised uplifts. Research and
drafts do not authorize external writes, spend, publication, schedules, or deployment.

For Runpod-style claims, use the **Runpod acquisition evidence extension** in the
same guide and the draft-only `assets/aeo-acquisition-review.json`. Check complete
body delivery, our own referral denominator, matched prompt cohorts, mature paid
account definitions and total cost scope. Reuse current evidence; no new monitor,
provider purchase, production write or schedule is authorized by this review.
## Search-led launches are not set-and-forget

The 2023 Figcomponents account's three-/six-month timing and passive-traffic claims are
historical anecdotes, not deadlines. Name an owner and review dates. Start on demand unless
a schedule is separately approved; this source review creates no recurring job. Check crawl
and index eligibility, important query/page changes, actual organic clicks/sessions, completed
free tasks, upgrade exposure, mature paid orders and full operating costs separately.
If visibility rises without qualified visits or paid outcomes, diagnose intent, SERP click
availability and conversion measurement before making more pages or assuming a link deficit.
A pre-registered pilot may be revised, stopped or marked inconclusive; no sunk-cost page quota.


## Existing-page matched experiment review

For template/category copy, table-of-contents or question-heading experiments, use the
**Webflow existing-page and matched-experiment extension** in
`references/hubspot-aeo-gap-to-action.md` and `assets/aeo-page-experiment-review.json`.
Reuse existing tickets, matched panels and consented analytics. Freeze separate URL
cohorts, raw/control-adjusted definitions and guardrails before an approved change.
This is draft-only review, not a live experiment, automatic CMS edit or schedule.
## Optional approved YouTube Posts observation
For a separately approved post, use the YouTube section of `references/playbooks/authority/hosted-publishing-experiments.md` and `assets/youtube-post-review.json`. Preserve query/timestamp/locale/device/account evidence; distinguish exact-headline discovery from buyer demand. Keep ordinary Google rank, Google AI Overview source cards, other providers, YouTube engagement, qualified referrals and business outcomes separate. Days 0/7/14/30 are suggested manual checkpoints, not installed schedules. Unknown metrics stay null; do not claim access to YouTube URL Inspection in the project Search Console. Source review: `audit-log/2026-10-29-youtube-posts-review.md`.
## Optional eight-plus-word query slice

Load `references/gsc-long-query-review.md` for the exact eight-token regex, current final query+page exports, and offline `scripts/gsc_long_query_review.py` triage. Preserve nonmatches, export limits and existing page/PR ownership. This length-based slice is independent of the 4–20 cutoff; high impressions/low clicks require live intent/page review, not an automatic rewrite. Route justified narrow diffs to content production; record no-match, no-change and access results explicitly.
## Tibo source cross-check (optional)

T06/T09/T11: separate material-refresh results, provider-specific answer observations, referrals and net affiliate contribution. The source cadence creates no new scheduled job. Read `references/tibo-growth-lessons.md` and the complete eleven-row `assets/tibo-growth-lessons.csv`. The optional coordinated entry is `workflows/ai-answer-visibility-loop.md#optional-tibo-path`; it preserves this workflow's existing approval and evidence gates.
