# PRD: Ongoing SEO maintenance and AI search review

**Status:** Proposed. This document does not implement or schedule work.
**Users:** A site owner, SEO operator and reviewing agent.
**Goal:** Turn search and site evidence into a small queue of worthwhile fixes. Measure what changed after shipping, and stop work that lacks evidence. Existing runbooks remain the implementation owners.

## Scope and cadence

| Trigger | Work | Output |
|---|---|---|
| Existing daily check or release | Verify collection freshness, investigate a material drop or indexing/availability regression, and inspect affected URLs before proposing changes. No content quota. | Incident or release note with evidence, affected URLs and next owner. No new job. |
| Weekly review | Start with Search Console, check affected pages and highest-value refresh opportunities, inspect relevant internal links and run the agreed buyer-question sample. | One prioritized queue for one site. Pilot with zero or one approved page change per cycle; no suitable action is a valid result. |
| Monthly review | Review shipped work, comparable outcome windows, unresolved incidents and evidence limits. Reconcile inaccurate pricing, limits and proof on important pages. | Outcome report per source, carry-forward rationale and owner. |
| 30–90 day review window | Review each priority page on a risk-based interval. Recheck on a price, product or release change sooner. | Verified claim, approved change proposal, or reason to leave unchanged. No automatic edits or date changes. |

## Manual operating loop

Reuse the project's existing SEO board. In the Full edition, use `workflows/recurring-work-delivery.md` as the review wrapper; where that wrapper is not shipped, start in [Monitoring](../workflows/monitoring.md) and record the same fields on the existing board. Keep one record per issue or change, not separate SEO and AI-search backlogs.

| When | Operator checks | Record or handoff |
|---|---|---|
| Daily, using existing checks only | Confirm data freshness. Check for material search or conversion-path drops, availability errors, unintended noindex, broken canonicals and sitemap errors on affected priority pages. Use the latest **complete** Search Console day. Do not rerun the AI panel every day. | Record a dated pass, incomplete/stale input, or incident. Attach affected URLs and evidence. Route confirmed technical failures to [Technical maintenance](../workflows/technical-seo-maintenance.md); assign the owner and next check. |
| Weekly | Review incident carry-over and compare complete, comparable Search Console windows. Check the highest-value landing page or query gap, relevant internal links, and due release readbacks. If the existing AI-answer panel is due or a material change warrants a retest, review its matched sample in [AI Answer Visibility](../workflows/ai-answer-visibility-loop.md). Check price and feature accuracy separately from unbranded discovery; a missing sample is not zero. | One ranked queue. Propose zero or one page change in a pilot. Record evidence, page, owner, reviewer, exact draft revision, approval state, and next check. Route an approved brief through [Content production](../workflows/content-production.md). |
| Monthly or risk-based | Review due follow-ups, qualified leads or paid outcomes where available, and unresolved issues. Rotate priority-page checks through pricing and limits, stale proof, broken links, redirects, rendering and structured data. Review each priority page on a 30–90 day interval unless a release or an incident calls for an earlier check. | Mark keep, fix, or defer with a reason and next date. Keep search, AI answers, referrals and business outcomes separate. |
| After an approved release | Verify the exact live URL, expected response and content, index eligibility, and conversion path if affected. Record the revision and rollback owner. Retest affected prompts under the original conditions, not the full panel by default. | Keep approval, release receipt, live verification, and later outcomes separate. Add 28- and 56-day reads only when the comparison and data volume support them. |

For an AI-search pilot, use the existing versioned panel if it can answer the question. If no suitable panel exists, the five-question starter below and the eight-question AEO pilot are alternative scopes, not additive runs. Agree on one size, owner and cost limit before collecting. No new timer, provider, tracker, deployment or spend is authorized by this PRD.

## Weekly operator checklist

Run this from [Monitoring](../workflows/monitoring.md#daily-weekly-and-release-checks), by hand or in an already approved review. Start with one site, **£0 in new spend**, and at most one page proposal. Do not start a parallel collection job or ledger.

1. **Check the inputs and carry-over.** Record the target site, last complete GSC day, current and prior non-overlapping 28-day windows, and matching search type, country and device. Log late or missing inputs. Reuse an existing item ID for the same target and change; check open incidents, approvals, and due release verifications first. A real indexability or conversion-path regression takes precedence over a content opportunity.
2. **Find a buyer question and verify the actual page.** In GSC **Performance → Search results → + New → Query → Custom (regex)**, try the optional filters below separately. Open **Pages** after selecting the exact query or use a saved query–page export. Inspect the live result and candidate page. Separate falling clicks, low click-through at comparable position, and lack of an appropriate page. For average positions 4–20, use the [opportunity triage](../references/playbooks/maintenance/gsc-position-4-20-opportunity-mining.md); this band is a starting point, not a threshold for action. If two pages show up, check intent and canonical before declaring overlap. Keep the existing page if it fits. Create a brief for a new page only if the buyer need is distinct and the site has proof to support it.
3. **Choose the smallest useful change.** For a refresh, propose one verifiable buyer-facing improvement: a direct answer, current pricing or limits, an honest trade-off, first-hand proof, or a contextual internal link. For links, show source URL, natural anchor, target URL, and why the link helps the reader. Include the supporting query, position and window if observed; never add a link just to meet a count. Record the old and proposed claims and the product source valid on that date. Route the exact draft through [Content production](../workflows/content-production.md).
4. **Read any AI-search evidence that is due.** Keep Bing AI Performance report pages/grounding phrases separate from the [matched buyer-question panel](../workflows/ai-answer-visibility-loop.md) and from analytics. Keep unbranded discovery and branded price, limits or feature checks separate. Capture provider/surface, locale, date, exact prompt version, response state, cited URL and the claim it supports. Trace wrong facts before assigning an owner. A repeated third-party citation can go to [Authority and links](../workflows/authority-and-links.md) for qualification, not automatic contact. If no approved sample is due, log `not due`, not `missing` or zero.
5. **Leave a review decision.** Use the existing row or weekly report. Record a proposal, deferred item, or explicit no-change reason. Include the exact revision and rollback path with any proposal. If evidence or the revision changes, return it for review. After separately approved implementation, attach the receipt and live readback. Keep the 28-day and, if useful, 56-day outcome reviews separate from that readback. Use complete same-scope windows, note releases/seasonality, and record qualified outcomes only when measured. Leave the effect inconclusive if volume or attribution is weak.

Optional GSC filters. Use one at a time; confirm intent manually. A search phrase is not a log of an AI prompt.

- Eight or more whitespace-delimited tokens: `^(?:\S+\s+){7,}\S+$`
- Comparison and switching vocabulary: `(?i)\b(vs|versus|compare|compared|comparing|comparisons?|alternatives?|competitors?|instead of|replacements?|better than|difference between|switch from|switching from)\b`

### Route exceptions and maintenance

| Trigger | Action in the existing workflow |
|---|---|
| Material drop, broken conversion path, or priority URL loses eligibility | Use [Search impression drop diagnosis](../workflows/search-impression-drop.md) and [Technical SEO Maintenance](../workflows/technical-seo-maintenance.md#recurring-maintenance-tasks). Compare served HTML, rendered content and the relevant provider's crawler controls only as applicable. Separate training choices from search access. No crawler policy change, Markdown mirror or `llms.txt` rollout by default. |
| Monthly rotation, or a change to pricing, limits, proof or setup | Recheck affected claims on the site and eligible public profiles. Verify samples for repeated templates. Check a public setup guide only in an already authorized clean test environment with test credentials; otherwise draft the reproduction checklist. A consolidation, programmatic expansion, original-data publication, or comparison video requires a supported brief and its own review. Update a visible modification date only after a material edit. |
| Buyer quotes a wrong fact or repeatedly cites an outside discussion or roundup | Capture the exact claim and source. Propose a named factual correction on an owned page or prepare an editorial draft if the cited page is relevant. Use forum threads as research by default; no disguised promotion, bulk send, claim or listing change. |
| Approved release | Verify the precise live URL, changed claim or feature, response, canonical, indexing eligibility and affected conversion path. Compare the live result against the approved change and record rollback ownership. URL Inspection is evidence; sending an indexing request is a separate action. Retest only affected AI questions when in scope. |

### Review row and dry-run examples

Paste these fields into the existing row or weekly report; do not make a new tracker:

- **ID / target / owner / next check**; **evidence** (source, scope, complete windows, access/coverage limits); **decision** (observed fact, hypothesis, alternatives, priority, no-change reason if applicable).
- **Proposed change** (exact draft revision, expected user or business benefit, reviewer, approval state, rollback path); **execution** (receipt and live readback, if any); **outcome** (baseline and follow-up window, measured results or unknowns by channel).

Use these synthetic cases to rehearse the handoff without touching a site:

| Input | Expected decision and output |
|---|---|
| Priority page has a new unintended `noindex`; latest GSC day is partial | Route the verified directive to Technical SEO Maintenance with the last complete day, evidence, owner and next check. Defer traffic-loss attribution and do not fill the content slot. |
| One real query–page pair in both final windows, average position 11; existing comparison omits a current plan limit confirmed in product docs | Draft one factual update to the existing page. Record revision, reviewer and rollback. Wait for approval; schedule nothing. Admit the draft into the queue only once. |
| Query contains “better than” but is not a product comparison; an answer provider was unavailable | Reject the false match; record the provider as unavailable. No change and no AI visibility conclusion. |
| Approved page diff changed after review | Return for review. No apply, receipt, readback or success claim. |

## Requirements

1. **Baseline.** Record exact property, host, dates, latest complete day, search type, country/device filters and data limitations. Export up to 16 months of Google Search Console (GSC) pages and queries if useful and available. Use a query–page export or filtered Pages view for real associations; separate totals cannot be joined to invent them. Distinguish measured zero, missing, partial, stale and failed data. Keep exports private; send minimized data only to an approved model/workspace.
2. **Triage before writing.** Separate technical incidents, real traffic loss, CTR headroom, ranking opportunity, query-to-page gaps and unverified ideas. Compare similar dates and impression volumes. Use long-question and comparison filters for discovery, not intent labels. Check live search intent and whether a useful existing page answers the query before proposing a refresh or new page. Fix a verified crawl/index/serving incident before choosing speculative content work.
3. **Propose one change.** Capture URL, buyer problem, evidence, exact draft diff, expected outcome, owner, approval state and readback date. Internal link proposals show source, anchor, target, supporting query/position window where available, and the reader's reason. An existing suitable link or no eligible target means no edit. Product claims, comparisons, benchmarks and testimonials need verifiable proof and suitable permissions.
4. **Check AI search separately.** Version a fixed buyer-question panel. Start with a manageable sample (five prompts for the pilot); expand toward 30 only with a reason and an approved time/cost limit. Record provider, surface, prompt/version, date, locale, account state, named/cited/recommended flags and exact cited URLs independently. Unavailable answers are not missing mentions. Record branded factual errors and trace cited sources where visible; a prompt sample is not visibility share or causal evidence. Track Bing AI Performance independently and use only metrics/filters actually available in the inspected report. Keep ordinary search, AI citations, referrals, qualified leads and revenue separate. Record self-reported attribution separately.
5. **Release and measurement.** Review draft, proof and changes against the approved revision. A named operator owns approval, apply/rollback, and live verification. Use URL Inspection to check eligibility; an indexing request is optional, approval-gated and not guaranteed to speed indexing. Record the release, readback and agreed follow-up windows (such as 28 and 56 days when volume supports them). Check confounders and comparable windows; do not claim success because a metric moved once.
6. **No independent execution.** Use existing schedules only in their approved scope. A new schedule, paid provider, publication, redirect/deletion, crawler policy edit, external profile change, outreach or public submission needs separate approval. No production credentials, customer evidence or analytics exports in this repository. No automated engagement, bot-wall bypass, or quota evasion.

## Source-to-work map (all 30 ideas)

The [source post](https://x.com/ethanplusai/status/2127089459363520723) supplies leads, not platform rules. Numbers below refer to its numbered ideas.

| # | How to use it |
|---|---|
| 1 | Start with GSC; verify linked query–page evidence before choosing gaps. Export only accessible history and compare like windows. |
| 2 | Optional GSC filter `^(?:\S+\s+){7,}\S+$` finds eight-plus whitespace-delimited words. It does not reveal prompts or measure AI demand. |
| 3 | Test a real buyer question and a short sourced answer on an appropriate page; no exact-match H2, sentence quota or citation guarantee. |
| 4 | Flag commercial comparison phrases with a case-insensitive filter, then verify intent, impressions and the right page. Positions 4–20 are a review band, not revenue proof. |
| 5 | Compare refresh versus new page and preserve useful intent and history. Propose title/H1 changes only when the evidence supports them. |
| 6 | Review contextual internal links; no anchor or 3–5 link quota. Show source, proposed anchor, target and evidence before approval. |
| 7 | Use available Bing AI Performance metrics and page/grounding data with limits. Do not assume exact prompts, filters or citation share exist for an account. |
| 8 | Use a fixed, versioned panel with comparable settings and distinct named, cited and recommended outcomes. |
| 9 | Record repeated citations and qualify editorial opportunities. A cited URL is not evidence of traffic, impact or outreach permission. |
| 10 | Optional `llms.txt`/Markdown only for a defined consumer and tested need. Google requires no such file for AI features. No mirror rollout or lift claim. |
| 11 | Audit robots, CDN/WAF and rendering. Map search/retrieval bots separately from training controls using provider docs; blocked training does not prove search invisibility. Do not bypass controls. |
| 12 | Compare served and rendered content; make public proof accessible with semantic HTML. Mouse selection or raw HTML alone is not a crawler test. |
| 13 | Maintain a sourced, consistent product description; adapt to each legitimate profile instead of enforcing literal repetition. |
| 14 | State category, buyer, job and limits using verified product facts. |
| 15 | Give honest, sourced comparisons and say when another option wins; no mandatory heading or word count. |
| 16 | Create a narrow use-case page only for a distinct audience/intent with real evidence, not thin variants or fabricated customer results. |
| 17 | Publish original data only with method, date, privacy/rights review and reproducible facts. |
| 18 | Inspect traffic, links, conversions and canonical coverage before a consolidation or removal proposal. No automatic deletions. |
| 19 | Programmatic pages need distinct value and template QA on samples; no mass publishing of near-duplicates. |
| 20 | Treat public threads as research. Any approved contribution must follow community rules and disclose relevant affiliation; no stealth profile-link tactic. |
| 21 | Compare products honestly in video when useful. Do not infer a ranking advantage or that video is inherently reliable. |
| 22 | Review eligible entity profiles for factual consistency; claim or edit only the exact approved listing. |
| 23 | Use URL Inspection on a meaningful release; consider an authorized request for an eligible URL, not every page by default. |
| 24 | Keep AI referral rules, ordinary organic search and self-reported prompts separate; assisted or untagged traffic stays uncertain. |
| 25 | For an installable product, test docs in a clean non-production environment with fixtures and least-privilege test access. No unreviewed install command, live secrets or production writes. |
| 26 | Run the one-site weekly pilot with an exact review, changelog and matching follow-up observations; no schedule created. |
| 27 | Use AI for evidence triage and drafts, and require factual and editorial review before publishing. |
| 28 | Prepare tailored editorial outreach only after relevance, affiliation and evidence checks; no auto-send or paid followed-link exchange. |
| 29 | Log inaccurate branded answers and source URLs; correct verified owned facts after approval, and treat third-party changes as requests. |
| 30 | Review important pages for stale proof or pricing; change displayed modification dates only after a material edit. |

## Pilot acceptance

- A saved-data dry run produces one review packet (or an evidence-backed no-action result). Simulate both an SEO incident and a normal weekly cycle. Reuse the [monitoring](../workflows/monitoring.md), [technical maintenance](../workflows/technical-seo-maintenance.md), [content production](../workflows/content-production.md), [AI answer visibility](../workflows/ai-answer-visibility-loop.md) and [authority](../workflows/authority-and-links.md) routes; no parallel reporting system.
- Fixtures cover partial/late GSC data, ambiguous page attribution, a false commercial match, unavailable provider, duplicate proposal, stale approval, and one valid comparison-page refresh. No fixture performs a write. An approved live pilot reports a release receipt, follow-up dates and measured outcomes separately; no uplift promise.
- Review time, evidence coverage, duplicates rejected, approved changes verified, and qualified organic outcomes are reported separately. After four weekly reviews, keep, narrow or pause based on review cost, confirmed value and remaining evidence gaps. Pause a lane if required data is stale, access is unavailable, or approval changes.

## Platform references

- [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)
- [Google: Request a recrawl](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)
- [Google: robots.txt and Google crawlers](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [OpenAI: bots and user agents](https://developers.openai.com/api/docs/bots)
