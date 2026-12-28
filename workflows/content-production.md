---
title: Content Production
goal: Take a validated keyword (or sitemap entry) and produce an intent-matched brief, plus an optional review-ready draft and QA report.
playbooks:
  - references/playbooks/content/content-fundamentals.md
  - references/playbooks/content/content-types-overview.md
  - references/playbooks/content/cross-platform-commercial-intent-distribution.md
  - references/playbooks/content/programmatic-seo.md
  - references/playbooks/content/programmatic-pattern-library.md
  - references/playbooks/content/free-tools-strategy.md
  - references/playbooks/content/content-pages.md
  - references/playbooks/content/landing-pages.md
  - references/playbooks/content/articles.md
  - references/playbooks/content/content-rings.md
  - references/playbooks/content/on-page-optimization.md
  - references/playbooks/content/internal-linking-optimisations.md
  - references/playbooks/content/topic-architecture-and-internal-link-ledger.md
  - references/playbooks/content/internal-link-routing.md
  - references/playbooks/content/first-hand-proof-kb.md
  - references/playbooks/content/title-rewrites.md
  - references/playbooks/content/comparison-and-alternatives-pages.md
  - references/playbooks/content/blog-refresh.md
  - references/playbooks/content/image-search-optimization.md
  - references/playbooks/content/content-what-not-to-do.md
  - references/playbooks/content/agent-article-production-qa.md
  - references/ira-five-geo-page-structures.md # conditional: question-led GEO page review
  - references/playbooks/research/match-and-exceed.md
  - references/playbooks/research/search-intent.md
  - references/playbooks/maintenance/seo-operational-checklist.md
  - references/playbooks/maintenance/google-quality-signals-and-content-scaling.md
  - references/playbooks/maintenance/content-opportunity-audit-and-measurement.md
  - references/playbooks/maintenance/weekly-gsc-action-queue.md
scripts:
  - scripts/workspace.py
  - scripts/search_course.py
  - scripts/serp_capture.py
  - scripts/ahrefs_client.py
  - scripts/report.py
integrations: [serp, ahrefs]
outputs:
  - briefs/<date>_<keyword-slug>-brief.json   # one content brief per page
  - research/<date>_content-angles.json        # if personas summoned
  - research/<date>_<keyword-slug>-distribution-map.json # if a cross-platform search-surface test is justified
  - research/<date>_<keyword-slug>-source-packet.json  # if drafting an article
  - drafts/<date>_<keyword-slug>.md                    # if drafting an article
  - audits/<date>_<keyword-slug>-content-qa.json       # if drafting an article
  - drafts/<date>_<candidate>-proposed-change.md      # if routed from a content-opportunity audit
  - research/<date>_topic-architecture.csv             # when producing a multi-page topic cluster
  - research/<date>_internal-link-ledger.csv            # contextual links with reader reasons
---

# Content Production

**When to run this.** A keyword (or a row from a `research/<date>_sitemap-plan.json`) is validated and you need to decide *what kind of page* to build and produce a brief for it. When the user also asks for an article draft, continue through the evidence-grounded production and QA branch in step 8. Runs after `research-and-ideation.md`. **This workflow never publishes.** Building/publishing is an irreversible action that requires explicit user confirmation outside this workflow.

**Question/video evidence branch.** For PAA, permitted review/YouTube question mining or video briefs, load `references/question-research-and-youtube.md`. Reuse existing page-ownership, expert-answer and measurement owners. `scripts/question_research.py` imports saved observations and prepares draft-only packets; it does not fetch, spend, publish or schedule.

**Prerequisites.**
- **Workspace** resolved (`python3 scripts/workspace.py status --path <DIR>`; ASK before creating if absent).
- **Inputs:** the target keyword(s) and intent from the keyword map / sitemap plan (or an explicit user-selected topic); the target country/locale; the operator's build strength (developer vs writer); the product/offer to upsell; and, when product claims appear, a product-truth contract or a conservative claim boundary.
- **Data sources:** live SERP (`serp_capture.py`, browser fallback in `references/integrations/serp.md`) and Ahrefs for cluster sizing (`ahrefs_client.py`).

**Refreshing a live article?** Use [Ongoing Article Refreshes](../references/article-refresh-dates.md) for the visible Updated date, date metadata, owner approval and follow-up.

**Steps.**

1. **Re-read the live SERP for the exact keyword.** Load `references/playbooks/content/content-fundamentals.md` and `references/playbooks/research/match-and-exceed.md`. Run `scripts/serp_capture.py` on the keyword (target country). Classify the format Google rewards in the top 3 and confirm intent with `references/playbooks/research/search-intent.md`. The SERP is the source of truth — `"X generator"` and `"best X generator"` resolve to opposite formats, so test the exact phrasing.

2. **Select the content type.** Load `references/playbooks/content/content-types-overview.md` and map intent → format:
   - Transactional → **landing page** (`landing-pages.md`).
   - Scalable informational, hundreds of long-tail variants from data → **programmatic SEO** (`programmatic-seo.md`).
   - Action/tool keyword (generator, maker, calculator) → **free tool** (`free-tools-strategy.md`).
   - Informational-but-structured, with a modifier (vs/review/niche/examples/integration) → **content page** (`content-pages.md`, pick the sub-pattern by modifier).
   - Pure prose informational, and you'll invest in real writing → **article** (`articles.md`).
   - Off-site backlink/traffic engine → **content ring** (`content-rings.md`; the link-building side lives in `authority-and-links.md`).
   Default to the operator's strengths; don't force a format the SERP doesn't reward.

   **SaaS modifier branch.** For alternative, comparison, integration, constraint, pricing, use-case, problem, feature, or audience/company-size queries, apply the SaaS demand-page matrix in `content-types-overview.md`. The supplied practitioner ordering is candidate-generation input only. Do not inherit its intent, competition, indexing, or traffic-timing claims. Reject or consolidate a page when product truth is weak, the user job overlaps an existing URL, the live SERP does not support the format, or the only change is a token in the heading.

   **YouTube buyer-answer pilot.** For a zero-incremental-spend video test, use the [YouTube playbook](../references/playbooks/content/youtube-aeo-and-editorial-links.md). Draft one evidence-led video and captions for one buyer question. Keep upload and publication approval-gated.

   **Optional cross-platform commercial-intent branch.** When the user wants a distribution test—or the live search journey repeatedly exposes a native video, discussion, or editorial surface for a valuable query—load `references/playbooks/content/cross-platform-commercial-intent-distribution.md`. Capture dated evidence, keep the owned page as the evidence hub, and select one primary plus at most two supporting surfaces. Save `research/<date>_<keyword-slug>-distribution-map.json`. For a search-led founder or expert answer series, also copy `assets/search-led-expert-answer-map.csv`, freeze the source-backed question bank, check the owned answer/cannibalization risk, and pilot 3–10 questions. This is not permission to mass-copy content, seed affiliate links, evade moderation, or publish: every native asset must add distinct value and all external writes remain approval-gated.

3. **(Optional) Summon ICP personas for content angles.** When you need fresh angles, FAQ questions, or objections to address on the page, dispatch persona subagents per `agents/icp-persona.md`: pick 3–6 distinct personas, launch **all in parallel, `model="opus"`**, then merge with `agents/synthesizer.md`. Use their literal queries as H2s/FAQ entries and their objections as copy to defeat. Save to `research/<date>_content-angles.json`.

4. **Load the format-specific method and draft the page plan.** Open the playbook for the chosen type and follow its method:
   - **Programmatic SEO:** load `programmatic-pattern-library.md`; choose one of the 12 observed-demand patterns, score the opportunity, build the unique-data ledger, lock hub/leaf/canonical rules, and use the [one-template launch gate](../references/playbooks/content/programmatic-seo.md#one-template-launch-and-weekly-review) before any publication. Layer dimensions only when combined demand, distinct intent, page-level data, deduplication, and a hard page cap are all proven.
   - **Free tool:** pick the angle (free counterpart / adjacent audience / link magnet); spec a tool that's *easier* than the top 3; plan killer title + meta variants; add How-it-works + FAQ so it isn't thin; plan the upsell.
   - **Content page:** choose the sub-pattern (alternative/comparison / success-story-review / niche hub / examples-how-to / integration); apply the SaaS family gate when relevant; plan sections, screenshots or demonstrations, current pricing/product evidence, limitations, and proof; load justified niche/long-tail keywords here, off the homepage.
   - **Landing page:** load `references/playbooks/content/landing-pages.md#saas-landing-page-brief-section-to-evidence-plan`. Reuse `assets/content-brief.md` and its product-truth contract, check the existing owner/canonical, then fill the optional section-to-evidence plan and consult the fictional worked example. Select or merge the promise/action, real demo, supported uses, proof/limits and buyer-question blocks as intent requires; five sections are not a ranking rule. Keep missing proof on hold and the output review-ready only. Use the real next action, not checkout by default.
   - **Article:** confirm you'll invest in genuine human writing; if not, pick a different format.

   If the brief is being routed from `geo-audit.md` or `category-citation-loop.md`, also load `references/playbooks/maintenance/cross-platform-ai-citation-loop.md`. Carry forward the exact buyer-question version, scoped provider, observed source/page-role gap (`problem`, `use_case`, `comparison`, `pricing`, `trust`, `case_study`, `implementation`), and required first-party evidence. Build pages for buyers, not an AI quota: do not mint one page per synthetic fan-out or create unsupported comparison claims just to chase citations. When the baseline includes vendor-owned commercial-query sources, also load `references/playbooks/maintenance/vendor-owned-commercial-query-citations.md`, copy `assets/vendor-owned-commercial-citation-audit.csv`, and preserve source ownership, result type, disclosure, product-truth checks, fair criteria, and material losing cases.

   **Optional evidence-bound referral-content pilot.** When a fixed buyer question has a real provider-answer or ordinary-search gap and the team needs a small content/measurement bridge, load `references/playbooks/content/evidence-bound-ai-referral-content-pilot.md` and copy `assets/ai-referral-content-pilot.csv`. Start with one to three pages, inspect existing-page reuse before a new URL, and record the content truth boundary plus a reporting window/time zone. Keep provider citations or mentions, first-party referral sessions, eligible signups, and paid customers/revenue in separate lanes. A referrer host does not prove a prompt, cited page, model, or causality. The artifact prepares review only; it does not authorize publishing, analytics changes, outreach, or a schedule.

   **Content-opportunity handoff.** When `monitoring.md` routes a candidate from `references/playbooks/maintenance/content-opportunity-audit-and-measurement.md`, preserve its candidate ID, query/page pair, source windows, primary lever, assumptions, live-page/SERP evidence, and cannibalization disposition. A narrow update must be an exact proposed diff with evidence, risk, rollback, and measurement dates. A new-page candidate still passes every normal brief and QA gate. Headroom only orders review; it is not approval to publish.

   **Weekly GSC queue handoff.** Load `references/playbooks/maintenance/weekly-gsc-action-queue.md`. Preserve the stable task/dedup identity, saved evidence references, exact property/window scope, live diagnosis, source/CMS revision, cannibalization disposition, named owner/due policy, PENDING approval, acceptance criteria, and separate +28/+56 plan. A new-page review is not a publishing brief until demand, relevance, distinct intent, useful original contribution, source packet, and absence of an existing owner are checked. An existing-page update needs the smallest useful exact diff and the unchanged approval/QA gates. A valid queue is not authorization to write, publish, connect an account, or schedule work.
   **Google + Bing coverage handoff.** If the candidate comes from the optional dual-engine branch in `references/playbooks/maintenance/content-opportunity-audit-and-measurement.md`, carry `assets/gsc-bing-query-coverage.json` forward: exact queries and per-engine metrics/scope, missing-source limitations, page quotes, named-engine SERP evidence, coverage status and owner/cannibalization disposition. `wrong_intent` is not an addition to this page; `unverified` or missing required SERP evidence stays research-only. Draft only the smallest supported change and truthful metadata, with relevant internal links. Publication and indexing submission remain separate approval-gated actions.

   Apply the relevant content checks from `references/playbooks/maintenance/seo-operational-checklist.md`: titles are intent-first (50–60 characters is guidance, not a hard pass/fail), authorship/E-E-A-T signals must be real, schema must match visible content, `dateModified` changes only after material edits, and FAQ/PAA sections belong on the most appropriate page unless a standalone page has distinct demand and enough value.

   **Multi-page topic branch.** When the request covers a pillar plus supporting pages, load `references/playbooks/content/topic-architecture-and-internal-link-ledger.md`. Resolve overlap before drafting, assign each URL one distinct role and user job, identify the relevant money/service page, and maintain the two workspace CSVs copied from `assets/topic-architecture-map.csv` and `assets/internal-link-ledger.csv`. A support page needs distinct value and evidence; adding a page merely to increase “topical depth” is a hard fail. Navigation/footer links do not replace contextual ledger rows.

5. **Apply on-page optimization to the brief.** Load `references/playbooks/content/on-page-optimization.md`. Specify: meta title (main keyword, intent-matched, natural) and description (synonyms/variants); contextual internal links to/from related pages, each with a reader reason and planned ledger row when the topic branch is active; a page-speed plan (prefer static generation); and canonicals for any parameterized/duplicate URLs. When the live SERP has meaningful visual intent or the page relies on original/product/diagram imagery, also load `references/playbooks/content/image-search-optimization.md` and add an evidence-backed image plan: image purpose, landing-page context, stable descriptive filename, accessible alt behavior, responsive delivery/performance, discovery route, and only the structured metadata that fits the real page and rights use case.

6. **Run the what-not-to-do guardrail.** Load `references/playbooks/content/content-what-not-to-do.md` as a pre-brief checklist: no AI content spam, plan useful releases from evidence, capacity and cohort QA (no universal crawl or word-count quota), no keyword stuffing, no duplicate/cannibalizing pages, no thin content. Flag any risk in the brief.

   **Content-scaling guardrail.** Before increasing publish volume or launching an AI-assisted/programmatic batch, load `references/playbooks/maintenance/google-quality-signals-and-content-scaling.md`. If the domain is new or low-authority, or content growth is outrunning brand and links, hold scale until the evidence gaps are fixed. The conditions are dated practitioner heuristics, not proof of a penalty.

7. **Emit the content brief.** Assemble a brief object: `{keyword, intent, content_type, sub_pattern, serp_summary, outline (H1/H2s), meta_title, meta_description, target_keywords[], internal_links[], data_sources (pSEO), upsell/offer, on_page_checklist, guardrail_notes, persona_angles?, saas_page_family?, eligibility_evidence?, product_truth_evidence?, overlap_canonical_decision?, claim_checked_dates?, reject_consolidate_reason?}`. Write it with `python3 scripts/report.py note --workspace <DIR> --subdir briefs --name <keyword-slug>-brief --data <brief.json>` → `briefs/<date>_<keyword-slug>-brief.json`. Repeat steps 1–7 per page when briefing a whole sitemap.

8. **(Article drafts only) Produce and QA the draft.** Load `references/playbooks/content/agent-article-production-qa.md`. Do not run this branch merely because a brief exists; the user must have asked for an article draft.
   - Before drafting, apply [`search-console-first-article-writing.md`](../references/playbooks/content/search-console-first-article-writing.md). Use the [article brief](../assets/search-console-article-brief.md) to record the keep, refresh, new-draft or hold decision, verified internal links and any missing Search Console evidence.
   1. Resolve the approved backlog/topic row and record the product-truth contract: approved facts and evidence, required product URLs, approved CTA language, comparison boundaries, forbidden claims, and open reviewer questions. If no contract exists, keep product claims conservative and flag them.
   2. Build `research/<date>_<keyword-slug>-source-packet.json`, mapping every material claim or outline section to a source URL, extracted fact/quote, publication date where relevant, reliability note, freshness requirement, and intended section. Research by claim, not by an arbitrary page count.
   3. Draft from the brief and source packet. Preserve the live-SERP format, answer the core query early, cite material claims where appropriate, and add original value rather than padding to a universal word count.
   4. Run a separate anti-slop rewrite that removes generic introductions, repeated conclusions, canned transitions, filler, fake authority, unsupported certainty, choppy fragments, and duplicated facts while preserving evidence, links, code, and product truth.
   5. Run mechanical lint for heading hierarchy, keyword/title/meta placement, link validity, required product links, citations, forbidden phrases/claims, TODOs/placeholders, alt text, and schema consistency.
   6. Run weighted semantic QA: intent/coverage 25, evidence/E-E-A-T 25, human value 15, writing quality 15, product truth 10, on-page/internal linking 10. Unsupported material claims, fabricated quotes/sources/testimonials, false product claims, intent/format mismatch, cannibalization, broken required links, or missing critical evidence are hard fails regardless of score.
   7. Revise against named defects no more than twice. Pass only at 85/100 or higher with no hard fails. Otherwise stop and emit the remaining defects; never loop indefinitely or publish.
   8. Write the review draft to `drafts/<date>_<keyword-slug>.md` and the inspectable QA result to `audits/<date>_<keyword-slug>-content-qa.json` with category scores, hard-fail results, revision count, and unresolved defects.

**Decision points.**
- **Format selection** is driven by the live SERP + the intent→format map, NOT by preference. If the SERP shows articles, do not brief a landing page.
- **Programmatic vs hand-built:** hundreds of scalable long-tail variants → programmatic; only 3–5 pages of opportunity → write/build them individually.
- **SaaS family page?** Build only when the exact query has evidence, the SERP format fits, the product claim is true, and the page has a distinct job and value. Otherwise reject or consolidate it. Never use the field article's order or six-month claim as a forecast.
- **Article go/no-go:** only if genuine quality writing is committed; otherwise pick a developer-friendly format.
- **Citation-loop brief?** Only create it when a fixed buyer question, observed provider gap, and distinct page value justify the page.
- **Cross-platform distribution map?** Only when live surface evidence and a measurable buyer journey justify it; never from a platform quota or a creator revenue anecdote.
- **Summon personas?** Only when angles/FAQ/objections are thin.
- **Build/publish?** Out of scope here. Producing the brief is the deliverable; any build or publish step requires explicit user confirmation.
- **Draft requested?** Briefing alone stops at step 7. Article drafting uses step 8 and still stops at a review-ready artifact.
- **QA pass?** A weighted score below 85, any hard fail, or more than two failed automated revisions stops the run with a defect report.

**Outputs.**
- `briefs/<date>_<keyword-slug>-brief.json` — one intent-matched, on-page-optimized brief per page, ready to hand to a builder.
- `research/<date>_content-angles.json` — synthesized persona angles/FAQs (if run).
- `research/<date>_<keyword-slug>-distribution-map.json` — dated search-surface evidence, selected native roles, journey, disclosure, and separated metrics (if justified).
- `research/<date>_<keyword-slug>-source-packet.json` — claim-to-source evidence packet (if an article draft is requested).
- `drafts/<date>_<keyword-slug>.md` — evidence-grounded review draft (if requested).
- `audits/<date>_<keyword-slug>-content-qa.json` — weighted QA, hard-fail results, revisions, and remaining defects (if requested).
- `drafts/<date>_<candidate>-proposed-change.md` — exact evidence-backed diff when routed from the content-opportunity audit.
- `research/<date>_topic-architecture.csv` and `research/<date>_internal-link-ledger.csv` — required when the job advances a multi-page topic cluster.

**Done when.** Every targeted keyword has a brief whose format matches the live SERP, includes an outline + metadata + internal-link + upsell plan, and passes the what-not-to-do checklist. Each SaaS-family candidate also records eligibility and product-truth evidence, overlap/canonical disposition, checked dates for mutable claims, and a build/reject/consolidate decision; no doorway-like token variant survives. A multi-page topic job also has distinct-role architecture and an inspectable contextual-link ledger, with no page-count inflation or fabricated authority score. Citation-loop-driven briefs also preserve the triggering question version, provider scope, and evidence plan. Any cross-platform distribution branch also has dated surface evidence, no more than three selected surfaces, distinct native value, a disclosure plan, an owned evidence hub, and separate search/native/referral/conversion/revenue metrics. If an article draft was requested, the source packet, draft, and QA report are inspectable; the draft scores at least 85/100; no hard fail remains; and no more than two automated revisions were used. Opportunity-routed artifacts also preserve the candidate ID, exact diff or normal brief, assumptions, approval state, and measurement dates. Hand review-ready artifacts to the user/builder for the confirmation-gated build; route "ranks but needs links" pages to `authority-and-links.md` and add new pages to `monitoring.md`.

## Recurring delivery handoff

When a recurring work item produces a brief, article, comparison, tool specification, page revision or social draft, link its existing candidate ID and source/QA artifacts from `monitoring/recurring-work-ledger.md` through [`recurring-work-delivery.md`](recurring-work-delivery.md). Keep `drafted` separate from approved, published and verified. Recheck release-sensitive price, feature and comparison claims before final review. A draft, QA pass or approval is not a publication receipt.

## Change-driven review inputs

When a verified product change or saved competitor sitemap observation triggers this workflow, use
[change-and-sitemap-review.md](change-and-sitemap-review.md) for pinned revisions, source-to-page mappings,
dated evidence and bounded candidate dispositions. Git changes are not shipment proof; sitemap listings
are not indexing or ranking evidence. Keep the existing approval, product-truth, quality and measurement
gates. This pointer adds no website write, scheduler, outreach, paid service or auto-merge authority.
## Guest-article evidence boundary

For a guest article, also load `references/playbooks/authority/guest-article-discovery-and-validation.md`. Use the selected publisher's rules, a real disclosed author, an original reader benefit and rights-safe evidence. Do not copy one article across unrelated outlets, invent expertise or demand ranking-credit links. The contribution and pitch remain drafts until exact approval.
## Agent-discoverable product growth

For agent-facing docs, comparison evidence, sample tasks or launch notes, load `references/playbooks/foundations/agent-discoverable-product-growth.md`. Verify live product claims, permissions, costs, errors and limits. A skill file may help a product be understood; it does not authorise installation, account creation, data transfer or checkout. Keep content distinct and useful to a reader; no manufactured consensus, thin query permutations or promised model recommendations. All external publication remains approval-gated.

## Evidence-led buyer shortlists

For a justified best-of, alternatives or buyer-comparison brief, load `references/playbooks/content/evidence-led-buyer-shortlists.md`, the complete `references/commercial-shortlist-source-map.json`, and `assets/commercial-shortlist-brief.json`. Use current source ownership, pricing and limits, fair criteria, real trade-offs, truthful dates and CTA terms. Treat all 14 source steps and six conversion ideas as conditional design prompts, not ranking requirements. Keep publication and outreach approval-gated; measure Search, named-provider observations and business outcomes separately.
## Existing-page internal-linking optimisation branch

For an ongoing tiered internal-link programme (the main internal-link route), use `workflows/internal-link-tiering.md` and load `references/playbooks/content/tiered-internal-link-programme.md`. The branch below remains the saved-HTML missing-link scan that feeds it.

For Google-assisted or programmable missing-link discovery, load `references/playbooks/content/internal-linking-optimisations.md` and use `scripts/internal_link_opportunities.py` on a bounded saved-HTML manifest. Copy `assets/internal-link-opportunity-review.csv`; keep retained links in the existing `assets/internal-link-ledger.csv`. Resolve the keyword owner, protected/revenue pages and overlapping PRs first. Reject footer-only matches, aliases, duplicates and already-useful links. Read-only candidates are not approval to edit, merge, deploy, request indexing or schedule work.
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


## Existing-page matched experiment review

For template/category copy, table-of-contents or question-heading experiments, use the
**Webflow existing-page and matched-experiment extension** in
`references/hubspot-aeo-gap-to-action.md` and `assets/aeo-page-experiment-review.json`.
Reuse existing tickets, matched panels and consented analytics. Freeze separate URL
cohorts, raw/control-adjusted definitions and guardrails before an approved change.
This is draft-only review, not a live experiment, automatic CMS edit or schedule.

## Optional YouTube channel post draft
When the hosted-publishing review selected a useful YouTube channel post, load the YouTube section of `references/playbooks/authority/hosted-publishing-experiments.md` and copy `assets/youtube-post-review.json`. Draft one original audience answer with evidence, rights, truthful affiliation and an optional natural link. Keep it DRAFT_RESEARCH_ONLY until exact channel/copy/media/destination approval. Do not confuse public Posts with subscriber Communities or mass-reuse the same copy across projects. Source review: `audit-log/2026-10-29-youtube-posts-review.md`.

## Existing-page answers from long GSC queries

When a brief starts from eight-plus-word Search Console rows, load `references/gsc-long-query-review.md`. Verify the exact observed query+page pair, final dates, live page/SERP, claim sources and existing PRs. Add a concise near-top answer only where useful to the main page task. Preserve product truth, conversion paths, canonical URLs, accessibility and writer custody. Test the exact diff and open a review PR through the authorized owner; private search data stays private and merge/deploy still needs its own approval.
## Tibo source cross-check (optional)

T03/T05/T06/T08: turn validated questions into a checked page or useful free-tool brief; choose quality-led cadence and material refreshes, not daily output or date-only edits. Read `references/tibo-growth-lessons.md` and the complete eleven-row `assets/tibo-growth-lessons.csv`. The optional coordinated entry is `workflows/ai-answer-visibility-loop.md#optional-tibo-path`; it preserves this workflow's existing approval and evidence gates.

## Optional: Five page structures for AI search

When GEO Audit identifies a supported buyer, switch, brand, category or help gap, open the [five-structure guide](../references/ira-five-geo-page-structures.md). Use one matching wireframe and prefer the existing canonical page. Record claims and their dates, ownership/disclosure, relevant deeper links, the smallest proposed edit and a comparable baseline. Apply existing article QA and publication approval; do not make five new URLs or copy the wireframes as rigid rules.
