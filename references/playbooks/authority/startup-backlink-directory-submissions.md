---
title: Startup Backlink Directory/Profile Candidate Intake
area: authority
operational_addition: true
---

# Startup Backlink Directory/Profile Candidate Intake

Use this as the startup-specific discovery layer in front of `directory-submissions.md`. It turns crowd-sourced lists into a verification queue; it does not endorse every row or authorize submission.

## Source asset

Use the [13 December backlink checklist comparison](../../../assets/aayan-kanisshka-directory-review-20261213.csv) for Aayan and Kanisshka. Match the destination first and keep the stricter existing restriction. The comparison adds no approved listings.

Kanisshka’s [15 December follow-up](../../../assets/kanisshka-dofollow-shortlist-20261215.csv) covers 38 claimed followed hosts; 37 match existing records and one (WebProjectList) is a new unverified lead. See [the matching decisions](../../kanisshka-dofollow-shortlist.md).

`assets/directory-discovery-sources.csv` records the discovery sources and dated source-level observations. `assets/startup-backlink-candidates.csv` preserves candidate-level provenance and mutable source claims. The original X intake contained 127 source mentions normalized to 122 candidate names. A 2026-08-07 Directory Finder fit screen added 19 non-duplicate startup, SaaS, AI, developer-tool, software-review, company-profile, or startup-employer leads, producing 141 candidate names from 146 source mentions. All rows remain unverified research inputs; source-reported metrics are not current facts.

Directory Finder is registered as a structured discovery source because it exposes niche filters and third-party claims for DR, traffic, pricing, approval time, link type, and direct submission routes. As observed on 2026-08-07, its public sitemap exposed 68 listing pages. Only the 19 relevant, non-duplicate candidates passed intake; local, travel, health, awards, jobs, crypto, generic-web, and other poor-fit destinations were not imported. Do not bulk-promote the retained rows: apply the active project's eligibility scope first, then verify each selected destination on its own site.

## Source audit before candidate verification

1. Record `source_name`, `source_url`, source type, coverage, claimed fields, and observation date in the source registry.
2. For each selected source entry, preserve `source_entry_url` and only map mutable claims into `source_claimed_*_unverified` fields.
3. Normalize the destination name/domain and deduplicate across sources without discarding provenance.
4. Reject obvious category mismatches before live verification; broad directories-of-directories are not project shortlists.
5. Check that the source exposes enough provenance to revisit the entry. A screenshot, copied DR table, or anonymous list with no destination route is a weaker lead.
6. Do not crawl or import an entire changing source merely to inflate the queue. Start with the niche/region/product filters that match the project.

## Dated Void / Dotstore intake

The [2026-11-03 source audit](../../audit-log/2026-11-03-voidyaps-directory-intake.md) recovers all **186** rows behind the social screenshots, not just the first 76 shown in images. `assets/voidyaps-directory-intake-20261103.csv` retains every source row and its disposition. `assets/voidyaps-missing-candidates.csv` adds **77** source-audited, **unverified** directory/launch/profile leads; it uses the existing candidate schema without rewriting the 142-row legacy file.

The other rows are 31 already represented in main, 60 represented in open directory-intake PRs, and 18 held or routed outside the generic queue. Pending PR coverage is not merged coverage. Check the cited branch/file evidence and deduplicate again when combining or merging intakes. Domain identity takes precedence over similar names: `Launch`/`LaunchIt` are not one destination, while a reviewed brand alias can refer to the same destination.

This is **not an all-free list** and not a recommendation to submit 77 listings. Preserve source prices, DR, badge conditions and link claims as unverified. Clearity's named destination is a journal app, AI Directories sells a submission service, and the Linguix row points at a review-platform host; those rows are not copied into the generic candidate queue. Community, design-award, editorial, games-marketplace and generic-web entries retain their separate reasons. Source metadata alone is not destination-owned verification.

Join only relevant rows from the additional candidate CSV with the existing research queue. Complete the verification pipeline below before any promotion, approval or external write. No accounts, submissions, outreach, spend, installations or scheduled work are authorized by importing the files.

## LinkDR directory catalog — December 2026

The [LinkDR directory catalog](https://linkdr.com/resources/directories) showed 861 rows when signed in on 2026-12-02. It is a discovery source, not a list of verified backlinks. Keep its full signed-in inventory and agent prompt private. Use first-party destination evidence for any individual lead retained in the [LinkDR route supplement](../../../assets/linkdr-directory-route-supplement.csv).

The supplement contains six distinct routes documented by their owners. `ROUTE_DOCUMENTED_ONLY` confirms how to apply, not product eligibility, approval, a live backlink, or its link attributes.

- Filter for product fit first, then check the current price, eligibility, and submission requirements on the destination. LinkDR’s pricing, DR, traffic, and link attributes are not proof. A registry or integration marketplace needs a real compatible server, app, or integration.
- Match the canonical listing surface and the submit route. Strip tracking parameters, keep meaningful paths and query parameters, and review aliases and shared vendor forms before calling a row new. Check pending intakes as well as `main`. Keep overlaps on the existing record.
- LinkDR’s guide suggests preparing product facts, descriptions, screenshots, and a business contact, then using forms or repository contributions. Use the destination’s documented process and check its requirements. Do not copy or run the vendor’s automation prompt. No bulk submissions, badge or reciprocal-link obligations, access-control workarounds, or direct calls to undocumented form endpoints.
- Draft only until the exact submission is approved. Record the route, eligibility, and approval before any write. After a later approved submission, check the public listing, exact target link and its attributes; a submission receipt or aggregator label is not a backlink.

## Acadictive directory shortlist — December 2026

Read [the 11-route review](../../../assets/acadictive-directory-review-20261203.csv) before using this source. Only three new routes enter the candidate inventory. Existing research rows are not duplicated. Hold reciprocal offers, paid followed links and unresolved badge terms; route genuine news to press-release review. No claimed DR, turnaround or followed-link result is accepted as evidence. Verify the destination, exact tier and resulting public link separately.

## Launch Llama checklist — December 2026

The [source post](https://x.com/launch_llama/status/2129601740525715742) calls the 50 entries free backlinks for Google, Bing and AI search. The [50-row review](../../../assets/launch-llama-directory-review-20261207.csv) keeps source order and separates existing records, new research routes, holds, and non-directory surfaces. The publisher lists its own platform first; its submission page describes a sign-in and a badge or community-action requirement. A free listing is not necessarily a followed link, and neither guarantees rankings or AI citations.

Six documented routes merit separate research, not submission: MCP Shelf, TopSAAS, the AI Directories **own catalog** (not its paid submission service), Random SaaS, Stackboo, and ShipNLaunch. Random SaaS, Stackboo and ShipNLaunch redirect to sign-in; keep them out of an open-form queue. For MCP Shelf, review the real server and understand that submitting can publish it. Do not send dummy entries to test a route. Check `research` rows for current product fit, terms, exact route and duplicates before any project shortlisting.

Use `reuse` to find the prior catalog record, including pending PRs where noted. `hold` and `defer` are not new candidates. `separate` is for real developer, content, identity or marketplace work and not directory submission. No row enters a live submission tracker or grants permission for accounts, connector installs, votes, reviews, badges, payments or publication. Public listing, link attributes, indexing, referrals and AI citations are unverified.

## Hridoy Reh backlink checklist v6 — 31 December 2026

The [v6 checklist](https://x.com/hridoyreh/status/2138663357855236157) (Hridoy Reh, @hridoyreh, 40,412 followers, 31 December 2026 15:47 UTC) is titled "13 places to get backlinks for startup (v6)" but numbers its entries 1–4 and 6–13, so it names **12 places**: Random SaaS (claimed DR 17), DevTo (91), SaaS Club (63), 500px (90), That AI Collection (45), GIPHY (91), Altern (70), BotsFloor (48), My First Million (66), Gumroad (92), Bootstrappers (38) and EarlyHunt (66). The missing number 5 is not recoverable from the post.

Checked against `assets/startup-backlink-candidates.csv` on 1 January 2027: 11 of the 12 names are already research leads from the same author's 9 July 2026 checklist (source `2079831605863178416`). Random SaaS was absent and is added as a new unverified candidate row. Several DR numbers have moved since the older capture (for example Altern 42→70, EarlyHunt 58→66); they are source claims on the day, not verified metrics, and the existing rows keep the earlier values because each is tied to its source record. The author's bio lists randomsaas.com, the first entry, so treat placement of his own site as promotion.

The [audit record](../../../audit-log/2026-12-31-hridoy-reh-v6-backlink-places.md) lists the per-name overlap. Reuse the existing rows for the 11; do not create duplicates. No live check, submission or account action follows from this list.

## Where to Submit Your Startup — 12 December 2026

Use the [source review and instructions](../../where-to-submit.md) for directory gaps, launch sites and community restrictions. Filter the dated supplement, resolve overlaps, then apply the verification pipeline below. The source is not submission approval.

## Verification pipeline

1. Resolve the current domain and confirm it is the same entity named by the source.
2. Open the destination's own submit/claim page and record `submission_url_verified_at`; never treat an aggregator's direct link as current by default.
3. Classify the route: directory, product index, launch platform, review profile, public entity profile, community, marketplace, editorial/PR, or asset contribution.
4. Verify eligibility, topical fit, moderation/cost, truthful account requirements, a public listing example, indexability, and observed outbound-link behavior using destination-owned pages and live listings.
5. Compare direct evidence with each `source_claimed_*_unverified` value and log discrepancies.
6. Reject private-only profiles, fake-persona routes, irrelevant listings, thin repositories, review manipulation, pay-to-link packages, and surfaces whose only value is a claimed authority metric.
7. Score relevance, real audience usefulness, evidence quality, effort, risk, and likely durable visibility—not DR alone.
8. Draft platform-specific copy and hold it for explicit approval under `directory-submissions.md`.

Community/editorial surfaces such as Hacker News, Indie Hackers, YourStory, Medium, or Wikipedia are not ordinary directory submissions. They require genuine contribution, editorial merit, or the owning authority workflow.

## State model

`UNVERIFIED_SOURCE_LEAD -> VERIFIED -> APPROVED -> SUBMITTED -> LIVE | REJECTED | EXPIRED`

Every state change needs dated evidence. Creating accounts, posting, submitting, commenting, or editing an external site requires explicit user confirmation.

## Done condition

The selected candidate batch is source-audited, deduplicated, classified, and live-verified with first-party route evidence, discrepancy notes, and rejection reasons. No row is called a backlink win until a public listing URL and observed link/indexability evidence exist.

## LaunchRepo public-source supplement — September 2026

Read [LaunchRepo public intake](launchrepo-public-intake.md) for the source limits and confirmation lessons. The dated reconciliation is `assets/launchrepo-source-reconciliation.csv`: 121 domains, 66 newly appended unverified leads, existing entries/aliases retained, five community domains kept separate, and four deferred. Earlier counts in this document are historical source batches, not current totals. No submission permission or backlink proof is implied.

### Seonatia source reconciliation — 9 November 2026

Use `assets/seonatia-backlink-crosswalk-20261109.json` and the Seonatia source delta in
[directory-submissions.md](directory-submissions.md). Eight missing platforms extend the
existing candidate register to 150 rows; twelve entries reused, GT/Capterra ambiguity retained.
These are research leads, not 150 verified links. Portfolio, microsite, link-in-bio and
contribution routes are not generic SaaS directories. Stripe Climate contribution and Viral
Marketing Lab checkout signals contradict blanket free claims; Indie Page has paid-publication
signals. No payment/publication authority granted.
## Product Hunt launch claims: verify the exact page, not domain strength

The [2023 Figcomponents thread](https://x.com/dannypostma/status/1646368426246680579)
recommends a Product Hunt launch. Keep it inside this candidate pipeline:

1. Check current destination-owned eligibility, rules, costs and the project's fit.
   Historical DR 90, 10–50 copies, and a first-page result are **unverified source claims**.
2. Draft one useful, truthful launch only if it serves relevant users. Obtain exact
   publication approval; this reference does not submit, create an account or buy anything.
3. After an approved launch, save the public listing URL, actual destination `href`,
   redirects, rendered `rel` (`nofollow`, `ugc`, `sponsored` where present), and observed
   indexability evidence with a timestamp. Domain DR is not Google PageRank or proof of link value.
4. Treat syndicated copies as candidates until each actual public link is observed.
   **10–50 copies are not 10–50 independent endorsements**. Deduplicate mirrors and referring domains.
5. Keep publication receipts, observed links, referral visits, qualified actions and
   paid orders separate. A submitted listing is not a live backlink; a live backlink
   is not proof of ranking, traffic, indexation or revenue. Do not promise any of them.

No Product Hunt page or link attribute was live-verified as part of this source review.
The existing registry is not expanded with a duplicate Product Hunt candidate.
