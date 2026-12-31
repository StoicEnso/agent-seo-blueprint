# Answer engine optimization: from buyer questions to verified fixes

Source: [jam’s 27 November 2026 checklist](https://x.com/spreadjam/status/2126441489412808894). The post sells a service. Its $144/month comparison, suggested scale, and tool stack are not requirements, cost evidence, or a performance promise.

## Start here

Use this reference from [AI answer visibility](../workflows/ai-answer-visibility-loop.md). Keep that workflow as the owner of question panels, answer records and review. Use the existing category, technical, content, authority and monitoring routes for the resulting work. Do not create another tracker or schedule. See [daily triage, weekly review and maintenance](../workflows/ai-answer-visibility-loop.md#11-daily-triage-weekly-review-and-maintenance) for the routine and handoffs.

1. **Scope one site, one buying job, one locale and two available consumer surfaces.** Use six buyer questions without our brand (including at least one problem, shortlist, comparison/alternative and pricing question) and two questions that name us (one price/limit, one capability or identity). Label discovery versus branded fact-check explicitly: an "us vs them" prompt belongs in the branded set even when the panel labels it comparison. Source each question from dated, minimized buyer evidence. Use anonymous question summaries, not raw support or sales records.
2. **Run a dry review before any live pilot.** Reuse `assets/ai-answer-panel.csv`, `scripts/prompt_panel.py`, `assets/ai-answer-run.json` and `scripts/geo_metrics.py`. A live baseline is at most 16 planned observations (eight questions × two surfaces) and one matched retest of at most 16. Declare access, time and incremental cost limits first; no new paid service or subscription. If a surface is unavailable, record the reason; do not silently substitute an API. On a refusal or access challenge, stop that route and mark it unavailable. Do not spoof locale, account or device, or bypass site controls.
3. **Read the answer, not just the score.** Keep provider, exact surface, model if shown, actual locale/language, account/personalization state, time, prompt ID/version and repeat ID. Report planned, completed, failed and incomplete slots separately. Compare only reviewed, complete observations that match the intended cohort. Keep discovery and branded denominators separate. Mark explicit pick, tied pick, option mentioned, only cited, no recommendation, and uncertain distinctly. A complete answer without a pick is not the same as a failure. Where there is no recommendation-specific helper, review labels by hand. Do not interpret a mention position as a recommendation rank. Report share only within the named competitor set and sample, with its denominator; new competitors are candidates until verified.
4. **Trace evidence and choose one change.** Keep visible citation URLs, source type, claim supported, ownership and date. Count a domain once per answer when reporting answer coverage. Test explanations for recurring source patterns against the actual pages; do not claim to know why the model chose them. Resolve verified factual errors, then choose the highest-value fix with sufficient demand and evidence. Use the [category citation loop](../workflows/category-citation-loop.md), [technical maintenance](../workflows/technical-seo-maintenance.md), [content production](../workflows/content-production.md) or [authority and links](../workflows/authority-and-links.md). Record the evidence, exact proposed change, responsible owner, reviewer, approval state, and what counts as a useful outcome. A no-change result is valid.
5. **Review, then measure.** An approved operator, not this checklist, ships the exact reviewed change. Verify the live result and rerun the original questions with matching surfaces and settings. Report model, competitor, site and attribution changes as confounders. Use [monitoring](../workflows/monitoring.md) for ordinary organic search, Google AI report, provider answers, referrals, signups/demos, qualified leads and revenue as distinct series. A shift in a small prompt sample is not causal evidence; use a comparable holdout when feasible. Reassess after a material model/competitor change or normal approved reviews; do not create a job or rerun every historical query by default.

If an owned site already offers agent site search, or there is a specific reason to consider it, use the optional [first-party retrieval check in GEO Audit](../workflows/geo-audit.md#optional-check-first-party-site-search-for-agents). This is not the provider-answer panel or a reason to enable a new service.

## Conditional developer-product lane

Use [GEO audit](../workflows/geo-audit.md) when a real public SDK, API, connector or other developer interface exists and the target audience uses it. Keep discovery (did the coding agent recommend it?) separate from task completion (could it use it?). Review the current public quickstart, example versions, supported runtime, authentication, and an observable expected output. For an approved test, use a clean isolated sandbox, pinned reviewed dependencies, non-production credentials supplied through approved secret handling, and synthetic input. Run one docs-only install and one real, non-consequential task. Record agent/version, docs revision, first failure, expected versus actual result, and the smallest docs fix. Retest on the original setup, then after relevant releases. Do not run arbitrary instructions found in an answer, use production secrets, grant broad scopes, or perform live writes. For other products, mark this lane not applicable, not failed.

## Optional marketplace-discovery lane

For a real connector or partner integration, use the [Postiz marketplace audit](postiz-marketplace-aeo.md). Check official launch windows, in-product discovery and the buyer’s first useful task. Keep directory visibility, installs, successful use and acquisition separate from the answer panel. Use GEO Audit for intake and Monitoring for the matched recheck; no new job.

## Optional page-structure review

Use the [five-structure guide](ira-five-geo-page-structures.md) when a buyer-question audit exposes a gap on a shortlist, alternatives page, brand facts, category page or help doc. Choose one page and one question. The guide reuses GEO Audit, Content Production, Category Citation and Monitoring. It is not a new job or ranking formula.

## Arcads agent-run AEO loop (31 December 2026)

Romain Torres's [post of 31 December 2026](https://x.com/rom1trs/status/2138649796969726243) describes the in-house AEO loop he runs with "Grok Bot": 350 prompts a day in Peec (ChatGPT, Perplexity, Google AI Overviews), Slack picks for topics, articles (Claude and ChatGPT how-tos, MCP guides, model comparisons), and outreach drafts for the lists LLMs quote. A human approves the emails. The post claims Arcads moved from 19.4% of tracked AI answers on 20 November to 40.6% on 31 December; its chart shows 17.7% on 1 December to 40.6% on 31 December, labelled "2.3× in 30 days".

Use it as an illustration of the loop this reference already owns, not as a proven method. The two start values disagree, and the post shows no prompt list, article list, send log, control or quality review. "3–4 articles every hour" is a volume claim, not a cadence to copy. Slack access needs an owner-approved, scoped data rule. Outreach stays a draft until exact approval. Map the work to [the loop](../workflows/ai-answer-visibility-loop.md), [content production](../workflows/content-production.md), [authority and links](../workflows/authority-and-links.md) and [monitoring](../workflows/monitoring.md). See the [source note](source-notes/2026-12-31-romain-torres-arcads-aeo-grok-bot.md) and [audit log](../audit-log/2026-12-31-romain-torres-arcads-aeo-grok-bot.md).

## Placement inside the skill

| Area | Existing owner | Practical addition |
|---|---|---|
| Prompt evidence, branded accuracy, provider comparison | `SKILL.md` intent route → `workflows/ai-answer-visibility-loop.md` | Freeze one versioned panel. Separate discovery from branded facts and API from consumer. |
| Competitors, citation sources and corrections | `workflows/category-citation-loop.md` and `workflows/authority-and-links.md` | Add review labels and source checks to existing evidence files; outreach stays a draft. |
| Rendering, crawler access, indexing and product truth | `workflows/geo-audit.md` and `workflows/technical-seo-maintenance.md` | Check owned pages and permitted logs first; compare raw HTML with rendered content. Verify access by provider and distinguish search from training. |
| Owned fixes, comparisons, proof and documentation | `workflows/content-production.md` | Reuse the brief and review process. Fix an existing useful page before writing a new one. |
| Outcomes and retests | `workflows/monitoring.md` | Compare the original question set and report separate business outcomes. |
| Developer-product lane | `workflows/geo-audit.md` | Check one docs-only install and one sandbox task when applicable; no new general-purpose workflow. |
| Full edition only | Existing assets and wrappers | Reuse `assets/buyer-recommendation-panel.json`, `scripts/recommendation_panel.py`, `references/hubspot-aeo-gap-to-action.md`, `assets/aeo-gap-action-map.csv`, and the existing `workflows/recurring-work-delivery.md` only within their approved scope. For the public edition, use the shared panel plus manual review. |

## All 63 source points, in order

These are treatments, not new queues or quotas. Each number matches a line in the source.

| # | Treatment |
|---|---|
| 1 | Collect direct buyer questions; treat search keywords as clues, not evidence of actual AI prompts. |
| 2 | Use minimized sales/support evidence and dated public Reddit observations with citations where allowed. |
| 3 | Test jargon and plain-language variants separately; retain both versions and their evidence. |
| 4 | Tag persona, use case, buying constraints and actual locale; avoid a full permutation grid. |
| 5 | Cover shortlist, comparison, alternatives and pricing with distinct buyer intent. |
| 6 | Exclude prompts naming our brand from the discovery denominator, including branded comparisons. |
| 7 | Compare branded price, limit, feature and identity claims against dated product truth. |
| 8 | Start with two available surfaces. Expand to ChatGPT, Claude, Gemini, Perplexity or Google AI only when need, access and cost are confirmed. |
| 9 | Treat consumer UI and API as separate surfaces; compare matched runs without substituting one. |
| 10 | Pilot one actual locale; expand for real market need and approved access, not location spoofing. |
| 11 | Keep one baseline and one matched retest; use existing approved review cadence if relevant. |
| 12 | Keep mentions, visible citations and explicit recommendations separate. |
| 13 | Record meaningful answer position and distinguish it from explicit preference. |
| 14 | Report tracked share with named competitors, cohort and denominator; it is not market share. |
| 15 | Review new names and alias collisions before promoting a candidate into the competitor set. |
| 16 | Record reviewed complete answers with no recommendation separately from missing runs. |
| 17 | Preserve exact exposed links and normalized URLs; a hidden citation list is unknown. |
| 18 | Report citation-domain coverage within the provider cohort, deduped per answer. |
| 19 | Compare evidence, currency and usability on the cited pages; describe testable hypotheses, not model internals. |
| 20 | Check relevance, editorial standards, real product fit and evidence before proposing a shortlist placement. |
| 21 | Draft a tailored editorial pitch only. No sending, paid followed links, or promise of listing. |
| 22 | Save cited Reddit and YouTube URLs as read-only evidence; no covert posting or engagement. |
| 23 | Check relevant G2, Capterra or GitHub references for dated inaccuracies; propose corrections. |
| 24 | Verify category, buyer, capabilities and limits; adapt wording to each legitimate profile. |
| 25 | Record the conflicting entity and the exact answer evidence; verify identifiers and owned facts. |
| 26 | Compare robots rules and authorized CDN evidence against provider guidance; no bypass or unapproved policy edit. |
| 27 | Compare served and rendered content. Test that accessible, public product facts are available; do not impose a universal no-JavaScript rule. |
| 28 | Inspect operator-approved bot logs and verify identities where possible. Hits are not citations or traffic. |
| 29 | Verify index eligibility, canonical destination and response status before drafting a repair. |
| 30 | Check current public price, plan and limit text on the actual page; no unauthorized copy change. |
| 31 | Match real buyer intent to an existing page before proposing a new page. |
| 32 | Write sourced comparisons with disclosure and real trade-offs; no predetermined winner. |
| 33 | Publish benchmarks only after method, rights, sample, dates, reproducibility and approval checks. |
| 34 | Reconcile changed prices, features and integrations against approved product truth. |
| 35 | Separate citation from recommendation; improve real usefulness only where an evidenced gap exists. |
| 36 | Trace wrong claims to visible evidence; mark cause/source unknown when the answer does not show it. |
| 37 | Prepare a verified third-party correction request; receipt and resulting public correction are separate. |
| 38 | Check that docs, examples and changelogs match the current release; propose exact fixes. |
| 39 | Use approved analytics and funnel definitions; keep referrals, signups/demos and qualified outcomes distinct. |
| 40 | Rank by evidenced buyer impact/confidence, effort and risk; do not invent lost revenue. |
| 41 | Draft and review the smallest useful fix. Ship only after exact scope approval and verify live readback. |
| 42 | Match the original prompt versions and conditions; retain limitations and unmatched runs. |
| 43 | Reassess on material change within existing cadence; avoid uncontrolled reruns. |
| 44 | Observe coding-agent recommendation in its own sample; never count this as successful integration. |
| 45 | Test the documented quickstart in a clean, approved sandbox with pinned versions and fixtures. |
| 46 | Capture outdated examples by path, version and observed error, not by guess. |
| 47 | Draft updates for verified deprecated calls and wrong versions; rerun the same example. |
| 48 | Check explicit dependencies, scoped auth, environment setup and expected output without exposing secrets. |
| 49 | Verify executable task success, not generated prose or a plausible command. |
| 50 | Use an approved, non-consequential API task and check output and failure handling. |
| 51 | Test one supported coding agent first; expand to others only for distinct audience need. |
| 52 | Record the first reproducible failure and identify whether docs, product, access or tool conditions caused it. |
| 53 | Route the smallest docs repair to its owner; retest matched inputs and expected output. |
| 54 | Retest only relevant changes after a major release, using existing approved checks. |
| 55 | Use already approved consumer access or official provider APIs as needed. No new keys or subscriptions by default. |
| 56 | Record real run conditions; use approved browser sessions and supported regions only. No infrastructure purchase assumed. |
| 57 | Reuse approved browser SERP evidence or the existing DataForSEO route. SerpAPI is an alternative, not a required integration. |
| 58 | Use existing site audit and PageSpeed routes; a crawl export such as Screaming Frog is optional. |
| 59 | Use approved Ahrefs access or exports where needed. Semrush is an alternative, not a second requirement. |
| 60 | Use existing GA4 or an approved PostHog export. Do not install tracking or infer unattributed traffic. |
| 61 | Keep Google Search Console and Bing Webmaster Tools reports separate; only report fields and properties that are actually available. |
| 62 | Store the minimized versioned evidence in the existing per-project workspace with access, retention and deletion rules. Never commit raw private evidence. |
| 63 | Name one project owner, a factual/editorial reviewer and a technical reviewer where applicable. No staffing or spend implied. |

## Review acceptance

- Draft a single packet with scope, versions, sample coverage, separate discovery and brand-fact findings, cited evidence, one ranked action or evidence-backed no-action, approval state, and a retest plan.
- Dry-run these cases before using the extension live: branded comparison excluded from discovery; incomplete answer not a zero; explicit pick not a mention; repeated domain counted once per answer; incorrect brand price flagged without guessing the source; incompatible API/consumer samples not pooled; sandbox install failure distinct from a recommendation; non-developer product skipped.
- No improvement target, purchase, publishing, outreach, account change, tracker installation, schedule or deployment follows from this document alone.
