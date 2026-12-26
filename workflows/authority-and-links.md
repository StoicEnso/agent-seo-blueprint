---
title: Authority & Links
goal: Pick link-building tactics, build a ranked backlink opportunity list, and DRAFT outreach — never auto-sent.
playbooks:
  - references/playbooks/authority/understanding-authority.md
  - references/playbooks/authority/link-stealing.md
  - references/playbooks/authority/outdated-resource-replacement.md
  - references/playbooks/authority/editorial-link-intent-and-assets.md
  - references/playbooks/authority/statistics-page-link-earning.md
  - references/playbooks/authority/affiliate-programs.md
  - references/playbooks/authority/haro.md
  - references/playbooks/authority/manual-outreach.md
  - references/playbooks/authority/guest-article-discovery-and-validation.md
  - references/playbooks/authority/content-rings-for-links.md
  - references/playbooks/authority/building-an-audience.md
  - references/playbooks/authority/acquiring-domain-authority.md
  - references/playbooks/authority/journalist-ready-data-packets.md
  - references/playbooks/authority/other-link-building.md
  - references/playbooks/authority/backlink-automation-offers.md
  - references/playbooks/authority/directory-submissions.md
  - references/playbooks/content/comparison-and-alternatives-pages.md
  - references/playbooks/research/reddit-serp-mining.md
  - references/playbooks/authority/startup-backlink-directory-submissions.md
  - references/playbooks/authority/government-supplier-registry-profiles.md
  - references/playbooks/authority/hosted-publishing-experiments.md
  - references/playbooks/authority/press-release-distribution.md
  - references/playbooks/authority/wikipedia-dead-link-building.md
  - references/playbooks/authority/linkbuilding-what-not-to-do.md
  - references/playbooks/research/match-and-exceed.md
  - references/playbooks/maintenance/cross-platform-ai-citation-loop.md
scripts:
  - scripts/workspace.py
  - scripts/ahrefs_client.py
  - scripts/dataforseo_client.py
  - scripts/serp_capture.py
  - scripts/report.py
  - scripts/guest_article_review.py
integrations: [ahrefs, dataforseo, serp]
outputs:
  - outreach/<date>_guest-article-ledger.json # saved first-party evidence; DRAFT only
  - outreach/<date>_opportunities.json   # ranked backlink targets
  - outreach/<date>_drafts.json          # drafted (NOT sent) outreach messages
  - outreach/<date>_directory-submissions.csv  # verified directory/entity pipeline
  - outreach/<date>_government-supplier-registries.csv # eligibility + procurement purpose + public-link proof
  - outreach/<date>_hosted-publishing-plan.csv # one row per site; DRAFT/pilot evidence, no automatic publication
  - outreach/<date>_wikipedia_dead_links.json  # verified research candidates; no live edit
  - outreach/<date>_press-release-plan.json    # candidate evidence + DRAFT release; never auto-submitted
  - outreach/<date>_disavow.txt          # optional disavow file (user submits)
---

# Authority & Links

For directory submissions, use the [MacPip P0 procedure](../references/macpip.md) and [12-site queue](../assets/macpip-priority.csv) first. Preserve existing holds.

**When to run this.** Content is live but won't climb (great content with no links rarely ranks), `match-and-exceed`/`site-audit` flagged "needs authority first," or the user wants an ongoing link-acquisition motion. This is stage 3 of the loop.

> **IRREVERSIBLE-ACTION GATE.** This workflow **drafts** outreach and assembles target lists. It NEVER sends email, posts, submits forms, or runs an affiliate/disavow action. Every message is written for the user to review and send; every disavow file is handed to the user to submit. Do not send anything without explicit, per-batch user confirmation.

**Prerequisites.**
- **Workspace** resolved (`python3 scripts/workspace.py status --path <DIR>`; ASK before creating if absent).
- **From the user:** the target money keyword(s) + the page being promoted; whether there's a paid product (enables affiliate); how much manual effort they'll sustain; who can speak as an expert (enables HARO).
- **Product-quality precheck:** load `references/playbooks/authority/understanding-authority.md` and audit the page as a writer about to link to it — fix embarrassing flows / pop-ups / slow loads FIRST. Displacement tactics depend on `match-and-exceed` (you must be objectively better).
- **Data sources:** Ahrefs (Site Explorer → Backlinks) via `ahrefs_client.py`; live SERP via `serp_capture.py`; contact-finding (e.g. Hunter.io) is a manual/user step the drafts reference. Browser fallbacks in `references/integrations/ahrefs.md` / `serp.md`.

**Profile, platform, and cited-source intake.** A public profile or cited page is a lead, not a backlink or a ranking result. Require a real buyer or editorial reason, current destination-owned eligibility and terms, and a checked cost or `unknown`. A developer profile requires a genuine product use, not a registration just for a link. Use the same evidence row to distinguish `observed source`, `qualified candidate`, and `verified live link`. After exact approval and an authorized write, verify the live public page, correct destination, rendered link and `rel` attribute. Keep contextual internal links in Content Production. Reject link-only accounts, mass placements and promised lift from a domain rating.

**Default for backlink requests:** Follow [Backlink Operations](../references/backlink-operations.md) for setup, the first audit, the 30-day pilot, and recurring review. A narrow tactic request can go straight to its owning method after the runbook’s scope and qualification checks. Use Monitoring for verification and outcomes; default to no new spend and no new timer.

**Guest posts and inbound collaborations:** use the [editorial collaboration checklist](../references/backlink-operations.md#guest-articles-and-editorial-collaborations). Keep a true editorial contribution separate from an article or link swap.

**Steps.**

1. **Set strategy & map the landscape.** Load `understanding-authority.md`. Identify the top-ranking competitor for the money keyword (`serp_capture.py`), then Site-Explorer it in Ahrefs (`ahrefs_client.py`) → Backlinks. Note high-DR, dofollow, low-dilution, topically-relevant referring domains — this is the raw target pool. Weight by independently observed relevance, editorial usefulness and audience fit, not count or an authority-score multiplier. Record provider-specific DR and outbound-link observations without treating them as measured link value.

   **Asset/host scope check:** load the backlink-scope section of `references/playbooks/research/research-for-existing-sites.md`. Separate CDN asset/download/embed/customer links from verified editorial page recommendations before creating an outreach lead. Inspect the exact referring page, target host/path, `href` and `rel`; keep backlink totals, unique referring domains and grouped report rows separate. Unknown is not zero. An asset link is not automatically worthless, but it is not automatically an attainable product recommendation either. Classification grants no disavow, customer contact or link-change authority.

2. **Pick tactics for this project.** Choose from the menu based on fit (you can run several):
   - **Editorial intent and research assets** (`editorial-link-intent-and-assets.md`, `statistics-page-link-earning.md`) — verify the actual recipient-side gap, ownership and evidence before an asset or DRAFT pitch. For the 69-entry Borja source list, use [the reviewed crosswalk](../audit-log/2026-10-31-borja-backlink-tactics.md) and `assets/borja-backlink-tactic-review.csv`: reuse these existing methods, reject exchange conditions, and do not count source steps as new tactics.
   - **Link stealing / listicle-gap outreach** (`link-stealing.md`) — find live category roundups with a real editorial omission; prefer an add-alongside ask when the product adds distinct reader value, and reserve replacement for broken, discontinued, obsolete, or criterion-mismatched listings. Record criteria, disclosure/affiliate state, current link attributes, contact evidence, and checked date. Never auto-send or repeat a source's backlink count as an expected result.
   - **Outdated-resource replacement** (`outdated-resource-replacement.md`) — on a specific request, verify the exact old editorial link and reader job, then classify true replacement, distinct addition, recheck, or no-fit. Use a five-link pilot with truthful status evidence; never turn a live redirect, temporary fault, or redacted backlink screenshot into a claimed win.
   - **Affiliate program / competitor-affiliate mining** (`affiliate-programs.md`) — for a paid product with sustainable unit economics: fingerprint verified public referral routes, qualify the competitor's editorial affiliates, model a defensible offer, and draft `test/add`, `comparison`, or `switch` asks. Never invent terms or blindly outbid.
   - **Journalist-ready data** (`journalist-ready-data-packets.md`) — verify a recent bylined article and a genuinely additive question; use approved aggregate data, a deterministic chart, source CSV, method and DRAFT quote. Copy `assets/journalist-data-brief.csv`; `scripts/journalist_data_packet.py` builds an offline draft only. Public-source reanalysis must not be called proprietary database research. Hold publication and the exact outreach batch separately.
   - **HARO / Help a B2B Writer Out** (`haro.md`) — if someone can speak as an expert: draft credible, specific quotes (add a Loom touch) for high-DR editorial links.
   - **Manual outreach** (`manual-outreach.md`) — revisit-the-topic pitches, missing-link asks, free-access offers, and the case-study trade (target smaller tools with few case studies).
   - **Guest articles / contributed columns** (`guest-article-discovery-and-validation.md`) — turn a small niche query batch into an evidence-screened queue. Use `guest_article_review.py` to generate query ideas and validate `assets/guest-article-opportunity-ledger.json` offline. Require current publisher-owned guidelines, a usable route, relevant real articles, truthful author/product basis and an original reader benefit. Unknown fees are not free; contact-only and blocked routes stay conditional. No followed-link promise, paid-link package or automatic outreach.
   - **Content rings** (`content-rings-for-links.md`) — link the new page from your own aged, genuinely-useful properties for a launch head start. (Build new ring properties via `content-production.md`'s content-ring path.)
   - **Directories / entity profiles** (`directory-submissions.md`) — relevant public directories, product indexes, launch platforms, review profiles, and entity profiles. Start with niche-filtered discovery sources, preserve source claims as unverified lineage, then verify the destination-owned submit route and a live public listing. Never sort solely by screenshot DR. Use `startup-backlink-directory-submissions.md` to turn sourced startup lists into a classified verification queue.
   - **Zapier App Directory** ([integration publishing playbook](../references/zapier-integration-directory.md)) — qualify one real customer automation, then build, test, and review a supported integration. An MCP connection or private app is not a public listing. Verify the live page and link separately; do not queue this as a bulk directory form.
   - **Government supplier registries** (`government-supplier-registry-profiles.md`) — screen SAM.gov, SBA Small Business Search, state vendor portals, the UK Central Digital Platform, and similar routes only when the legal entity has a real procurement purpose. Copy `assets/government-supplier-registry-opportunities.csv`. Verify official jurisdiction and eligibility rules, required declarations, privacy/publication rules, and one route-matched public profile before owner review. Registration, supplier IDs, private bid records, and share codes are not backlinks; require a live public page with the rendered destination link.
   - **Hosted-publishing/API experiments** (`hosted-publishing-experiments.md`) — screen Telegra.ph or similar services one site at a time. API availability proves that submission can be automated, not that a link is followed or a page is indexed. Copy `assets/hosted-publishing-experiment.csv`, require a unique reader job and original evidence, and draft one best-fit pilot. For Telegra.ph, preserve the source's `DA93 dofollow` language only as an unverified claim: external links on the inspected official API page rendered `nofollow`, while `index, follow` showed crawl eligibility rather than guaranteed indexation. Never create an unlimited, spun, duplicated, or exact-match-anchor batch. For Claude Explore, use the playbook’s public-profile evidence: a website field is not curated Explore placement. Reject link-equity claims; a useful, separately approved referral pilot is the only reason to proceed.
   - **Press-release distribution** (`press-release-distribution.md`) — only for a real, timely company event with an owned evidence hub. First classify the actual job with `assets/press-release-distribution-registry.csv`: `openPR` for a no-cost process rehearsal; `PR Underground Basic` for a measured broad-syndication test; `EIN Presswire Basic` when the Google Business Profile map is essential; `eReleases Buzz Builder` for journalist reach. `IssueWire` stays `VERIFY_AT_CHECKOUT`; do not buy from its inconsistent public pricing cards. Recheck the exact checkout before approval. Verify destination-owned terms, a fresh public sample, link qualification, moderation, rights, disclosure, correction cost, and publication timing. Draft and hold the exact release; never repeat creator claims about followed links, outlet/backlink counts, minute-level indexing, Google News, ranking, traffic, or citations as guarantees.
   - **Wikipedia dead citations** (`wikipedia-dead-link-building.md`) — verify the dead URL and archive, map the exact supported claim, and brief a materially better neutral resource. Research only by default; publishing, talk-page requests, editor contact, and edits are separately approval-gated.
   - **Source-led product/resource methods** (`other-link-building.md`, "Source-led product and resource methods") — use `assets/backlink-method-research.csv` and its source-review JSON for Fern docs reports, public API workspaces, real packages/extensions, MCP/connector registries, useful original assets and customer stories. These 40 rows are research only, not an approved submission queue. Check current eligibility, sanitise secrets, reuse existing records, separate benchmark scoring from leaderboard listing, and verify exact public `href`/`rel` plus index state before counting results. No installs, account creation, DNS change, publication, outreach or spend from this branch.
   - **Audience / acquisition / other** (`building-an-audience.md`, `acquiring-domain-authority.md`, `other-link-building.md`) — longer-horizon plays.

   When authority work is routed from `geo-audit.md`, `category-citation-loop.md`, or `cross-platform-ai-citation-loop.md`, map which independent domains are actually cited for the fixed buyer-question set and prioritize editorially appropriate omissions over raw DR volume. Keep provider observations separated by platform/surface; a Copilot or ChatGPT citation gap does not prove a Google deficiency.

   For startup directory gaps, use the [Where to Submit review](../references/where-to-submit.md) and its offline filter. Check the existing and pending records first. The dated supplement is discovery only.

   For directory/entity discovery, register aggregators/checklists in `assets/directory-discovery-sources.csv`, then preserve candidate-level lineage in `assets/startup-backlink-candidates.csv`. Its original intake supplies 122 deduplicated research leads reconstructed from 127 source mentions. Every row starts `UNVERIFIED_SOURCE_LEAD`; source-reported DR, traffic, price, approval time, link type, and submission routes must never be presented as current fact. Live-verify identity, eligibility, relevance, a destination-owned submission route, public indexability, current cost/moderation, and actual link behavior before a candidate reaches the opportunity list.

   **Building agent-friendly surfaces and citations belongs under backlinks.** Load the matching section in `other-link-building.md` and `assets/agent-friendly-surface-research-20261109.json`. Inventory existing app/connector/skill/API assets and receipts first; map all 26 source routes, verify current platform requirements and propose a bounded reuse pilot. Separate public backlink evidence, in-product utility, provider-specific citations and measured business outcomes. A private/noindex connector is not an indexable backlink. Do not execute source commands or publish anything from this research.
   **Additional dated directory intake:** load `assets/voidyaps-missing-candidates.csv` through `startup-backlink-directory-submissions.md` when its project fit applies. Its 77 extra rows remain unverified; the 186-row source reconciliation preserves existing-main and open-PR coverage separately. Re-deduplicate before combining pending intakes. Do not copy held services, unrelated apps or other non-directory surfaces into the submission tracker.

3. **Run the guardrail before building any list.** Load `references/playbooks/authority/linkbuilding-what-not-to-do.md`. Refuse: bought cheap link packages, uniform exact-match anchor spam, forum/Reddit/comment URL spam, PBNs/link farms, off-topic or niche-mismatched links. For hosted publishing, also refuse spun/duplicated cross-site articles, doorway pages, volume-first API loops, fake authorship, and pages whose only reader value is the backlink. For press releases, also refuse low-value releases made mainly to create links, optimized-anchor distributed links, duplicate mass syndication, fake news/quotes, or unqualified paid advertorial links. If a chosen tactic drifts into these, drop it — penalties here can be permanent.

4. **Build the ranked opportunity list.** For each tactic, gather concrete targets via `ahrefs_client.py` + `serp_capture.py`: the linking page URL, referring-domain DR, dofollow?, outbound-link count (dilution), topical relevance, the tactic that fits, the contact handle/source, and a priority score. Affiliate prospects also require `competitor`, `competitor_referral_pattern`, `evidence_url`, `competitor_program_terms_verified_at`, `page_type`, `current_placement`, `ask_type`, `suggested_offer`, `offer_basis`, `vip_candidate`, and `quality_flags`. Directory/entity candidates also require source lineage, `route_type`, a destination-owned `submission_url` with `submission_url_verified_at`, `public_indexable`, `link_attribute` observed from a live listing, and `last_verified_at`; reject private-account-only or unrelated profiles. Government supplier registry rows additionally require an exact legal entity, genuine procurement-purpose evidence, jurisdiction and eligibility evidence, required attestations, an authorised reviewer, route classification, and a route-matched public profile example with the rendered website `href`/`rel`; reject SEO-only, private, buyer-only, identifier-only, ineligible, or unsupported routes. Hosted-publishing rows require the site, destination, reader job, unique thesis/evidence, disclosure, duplicate-content review, approval state, and expected referral/business metric; do not prefill a followed-link or indexed-page result. Save with `python3 scripts/report.py note --workspace <DIR> --subdir outreach --name opportunities --data <json>` → `outreach/<date>_opportunities.json`.

5. **DRAFT outreach (do not send).** For each high-priority target, draft a short, personal, value-first message per the relevant playbook (e.g. link-stealing: "saw you link [competitor], here's a stronger tool"; affiliate: reference the exact competing placement, verified commission structure, defensible product advantage, and only real conversion evidence; HARO: credibility hook + concrete answer; case-study trade: offer to write it). When the goal is citation coverage, offer checked facts, screenshots, criteria, methodology, and honest limitations — never fake discussion, hide sponsorship, or promise ranking/citation outcomes. Keep each message specific to the recipient. Save all drafts to `outreach/<date>_drafts.json` with `{target_url, contact, tactic, subject, body, status:"DRAFT"}`.

   **Press-release branch.** Write `outreach/<date>_press-release-plan.json` with the news contract, current destination evidence, sampled public-page evidence, rights/source ledger, exact DRAFT copy, links/anchors, required link qualification, disclosures, correction/deletion terms, costs, approval state, and post-publication verification fields. Registration, payment, submission, publication, correction, and deletion remain external actions and require explicit approval of the exact batch.

   **Hosted-publishing branch.** Copy `assets/hosted-publishing-experiment.csv` to `outreach/<date>_hosted-publishing-plan.csv`. Complete one row per candidate site, but draft only the strongest-fit pilot first. Hold account/page creation. After explicit approval of the exact article, author/disclosure, link, and destination, publish at most that pilot; then record its public URL, HTTP status, canonical, robots directive, rendered destination `href`, rendered `rel`, link visibility, dated index observations, UTM referrals, engagement, assisted conversions, article survival, and one of the registered verdicts. Do not expand merely because the API request succeeded.

6. **Optional — disavow cleanup.** If `site-audit` or an affiliate-spam review surfaced toxic referring domains, build a disavow file per `linkbuilding-what-not-to-do.md` / `affiliate-programs.md` and write `outreach/<date>_disavow.txt`. Hand it to the user to upload in Search Console — do NOT submit it.

7. **Hand off for confirmation.** Present the opportunity list + drafts to the user. Sending, posting, creating a directory/profile or hosted-publishing account, creating/editing a hosted page, submitting a listing, submitting affiliate recruitment, or uploading the disavow file happens ONLY after the user explicitly confirms — and the user (or a user-approved channel) does the actual send. For approved directory work, track `candidate -> verified -> approved -> submitted -> live | rejected | expired` in `assets/directory-submission-tracker.csv` and save the public URL/evidence. For a government supplier route, separate research approval from legal/entity attestation and exact submission approval; an authorised human reviews authentication, sensitive data, certifications, exclusions, connected persons, financial information, and declarations. Save only the non-sensitive receipt and later public-link evidence. For an approved hosted pilot, save the rendered-link and dated outcome evidence in the copied experiment ledger. Log replies/sends back into the workspace for `monitoring.md`'s leading-indicator tracking.

**Decision points.**
- **Paid product?** Yes → affiliate program is high-leverage. No → lean on link-stealing, HARO, manual outreach, content rings.
- **Expert available?** Yes → HARO. No → skip it.
- **Add-alongside vs swap** (link stealing): neutral roundup → add; clearly inferior/dead listed tool → swap.
- **Listicle follow-up:** one unanswered reminder is the default maximum unless the owner approves a different recipient-appropriate cadence. Any paid/affiliate inclusion must be disclosed and appropriately qualified; do not buy undisclosed followed placement.
- **VIP affiliate rate:** reserve for the few high-DR, exact-niche sites that actually move rankings.
- **Citation-gap outreach?** Only pitch genuine omissions with verifiable evidence; never use fabricated mentions, spam, or undisclosed influence.
- **Any tactic touching the what-not-to-do list** → drop it (asymmetric, possibly permanent downside).
- **Directory/profile route?** Treat aggregators as discovery only. Verify relevance, a destination-owned submission route, a public indexable listing, current moderation/cost, and actual link behavior; reject private profile links and directory spam.
- **Government supplier route?** Require a genuine procurement purpose, official eligibility and publication evidence, a route-matched public profile example, human attestation, and exact submission approval. If supplier information is private, buyer-only, share-code-only, identifier-only, or public only after a notice/award, do not count registration as a backlink.
- **Hosted-publishing/API route?** API availability is not SEO proof. Require a unique useful article, separate site-fit row, natural link, disclosure, exact-write approval, and live rendered-page verification. Current Telegra.ph evidence does not support a blanket dofollow claim, and one pilot never authorizes an all-site batch.
- **Paid directory?** Require audience/economic fit and explicit owner approval. Do not buy a placement merely because a source claims high DR or a followed link.
- **Press release?** Require genuine timely news, an owned evidence page, current first-party route/terms evidence, a rights-safe DRAFT, and separate PR/referral/business measurement. A public page or followed sampled link is not permission to use press releases for ranking manipulation.
- **Send/submit anything?** Only on explicit user confirmation. Default is draft-and-hold.

**Outputs.**
- `outreach/<date>_opportunities.json` — ranked backlink targets with DR/dilution/relevance/tactic; affiliate rows also carry referral-pattern evidence, verified program terms, placement/ask type, offer basis, and quality flags.
- `outreach/<date>_drafts.json` — personalized outreach drafts, `status:"DRAFT"`, never sent by the agent.
- `outreach/<date>_directory-submissions.csv` — verified candidate/listing states and live evidence.
- `outreach/<date>_government-supplier-registries.csv` — one row per entity/registry pair with procurement-purpose, eligibility, attestation, approval, public-profile, rendered-link, and terminal-verdict evidence.
- `outreach/<date>_hosted-publishing-plan.csv` — per-site fit, exact-write approval, rendered-link, index-observation, referral, outcome, and verdict evidence; defaults to DRAFT/inconclusive.
- `outreach/<date>_disavow.txt` — optional disavow file for the user to submit.
- `outreach/<date>_press-release-plan.json` — optional evidence packet and exact DRAFT release; no submission authority.

**Done when.** A ranked opportunity list and matching personalized drafts exist in the workspace, every chosen tactic passed the guardrail, and nothing has been sent/submitted without explicit user confirmation. Directory work also has verified route evidence and a tracked public listing URL or rejection reason. Hosted-publishing work also has one row per screened site, one separately approved pilot at most, and live canonical/robots/`href`/`rel` plus outcome evidence before expansion; it never reports API success, crawl eligibility, or domain authority as a dofollow/indexing result. A press-release plan also has real-news, destination, rights, disclosure, link, correction-cost, and post-publication evidence fields, with creator claims kept separate from current observations. Wikipedia research either has ten verified candidates with dead/archive/COI evidence or an exhausted-search report; it never implies that an edit occurred. Feed approved sends + acquired-link counts into `monitoring.md` and re-check competitor backlink pace there monthly.


## Directory evidence review handoff

For existing vendor facts, public-business-field citation discovery, fit-qualified community or
sponsorship candidates, and saved listing survival/review evidence, run the **Evidence reconciliation
and survival review** section of `references/playbooks/authority/directory-submissions.md`.
Use `assets/directory-evidence-review.json` and offline `scripts/directory_evidence.py`; retain the
current tracker IDs, provenance, holds and exact external-action approvals. Changed page bytes
invalidate previous reviews without erasing history. Send the resulting review report, dated
presence/anchor observations, unresolved indexing and bounded proposed checks to `monitoring.md`.
This adds no outreach, purchase, collector or schedule and does not adopt pending local-profile work.
**Done when.** A ranked opportunity list and matching personalized drafts exist in the workspace, every chosen tactic passed the guardrail, and nothing has been sent/submitted without explicit user confirmation. Directory work also has verified route evidence and a tracked public listing URL or rejection reason. Hosted-publishing work also has one row per screened site, one separately approved pilot at most, and live canonical/robots/`href`/`rel` plus outcome evidence before expansion; it never reports API success, crawl eligibility, or domain authority as a dofollow/indexing result. A press-release plan also has real-news, destination, rights, disclosure, link, correction-cost, and post-publication evidence fields, with creator claims kept separate from current observations. Wikipedia research either has ten verified candidates with dead/archive/COI evidence or an exhausted-search report; it never implies that an edit occurred. Feed actual approved-send receipts and verified acquired links, separately from leads and drafts, into `monitoring.md` and re-check competitor backlink pace there monthly.

## Recurring delivery handoff

Link the existing opportunity, draft, submission or link-verification artifact by stable ID from the reviewed-work ledger in [`recurring-work-delivery.md`](recurring-work-delivery.md). Keep identified, drafted, approved, actually sent/submitted, live and verified outcomes distinct. A cadence or pitch quota never authorizes outreach, a listing write or a purchase. Carry reply/suppression state and fresh destination evidence into any separately approved send.
## Guest-article branch

Load `references/playbooks/authority/guest-article-discovery-and-validation.md`. Record the actual search provider/query and saved publisher evidence before drafting. Structural validation is not acceptance, editorial quality or send permission. Keep unknown cost, member eligibility, author restrictions and non-promotional link rules explicit. Recheck current terms before an exact approved send; put real send/publication/index/referral/conversion receipts in a separate outcome log. No network collector, email sender or scheduler is introduced by this branch.
## Agent-discoverable product growth

When a creator links a paid vendor sales skill, load `references/integrations/linkdr-review.md` alongside `references/playbooks/foundations/agent-discoverable-product-growth.md`. Review relevance, named-site evidence, disclosure, actual link qualification, fees, recurrence and cancellation terms. Do not adopt the vendor's upsell or auto-approve defaults. Domain Rating is not Google authority or a provider-citation guarantee. Reject paid followed-link manipulation; no automatic outreach, order or payment.
## Product-led AEO gap-to-action extension

For a HubSpot-style strategy or a site-specific full evaluation pack, load
`references/hubspot-aeo-gap-to-action.md`. It maps all 12 source points into these
existing workflows and supplies `assets/aeo-gap-action-map.csv` and
`assets/aeo-site-evaluation-brief.md`. Reuse current evidence, panels, tickets, and
source custody; source results are self-reports, not promised uplifts. Research and
drafts do not authorize external writes, spend, publication, schedules, or deployment.
### Parasite SEO / backlinks source intake

Ira’s 11-idea list is a research input, not 11 verified links. Use the existing `references/playbooks/authority/hosted-publishing-experiments.md` branch with `assets/parasite-seo-idea-pilots.csv`; source review: `audit-log/2026-10-26-parasite-seo-11-idea-intake.md`. Record all eleven decisions, even when a variant is rejected or needs spend, research eligibility, hiring truth, product fit or exact public-copy approval. Do not call a draft, a provider URL or a domain metric a completed backlink pilot. The existing per-batch external-write gate is unchanged.
## Historical Product Hunt launch claims

For Figcomponents-style launch advice, use the Product Hunt launch claims section in
`references/playbooks/authority/startup-backlink-directory-submissions.md`. Keep current
eligibility checks, exact publication approval, public-link evidence and referral outcomes
separate. No new directory row or parallel submission workflow is needed.


## YouTube Posts source review
For YouTube channel Posts (formerly Community posts), use the YouTube section in `references/playbooks/authority/hosted-publishing-experiments.md`, copy `assets/youtube-post-review.json`, and read `audit-log/2026-10-29-youtube-posts-review.md`. Channel eligibility, exact-copy approval, public-page/link verification and separated outcomes are mandatory; no indexing service, public post or automated expansion is authorized.
## Tibo source cross-check (optional)

T01/T02/T07/T10/T11: research relevant community/editorial opportunities, verify actual placements, request only voluntary truthful reviews and model disclosed affiliate economics. Never buy ranking position or manufacture consensus. Read `references/tibo-growth-lessons.md` and the complete eleven-row `assets/tibo-growth-lessons.csv`. The optional coordinated entry is `workflows/ai-answer-visibility-loop.md#optional-tibo-path`; it preserves this workflow's existing approval and evidence gates.

## YouTube videos: owned referrals versus earned links

Use the [YouTube playbook](../references/playbooks/content/youtube-aeo-and-editorial-links.md) for a useful video tied to an owned resource. A description link is self-placed and may drive referrals; never count it as an earned editorial backlink or assume it passes ranking value. Verify actual links on public pages and count only independently placed, contextual links to the owned target as earned. This is separate from YouTube channel Posts.
