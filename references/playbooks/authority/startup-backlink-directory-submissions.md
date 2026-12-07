---
title: Startup Backlink Directory/Profile Candidate Intake
area: authority
operational_addition: true
---

# Startup Backlink Directory/Profile Candidate Intake

Use this as the startup-specific discovery layer in front of `directory-submissions.md`. It turns crowd-sourced lists into a verification queue; it does not endorse every row or authorize submission.

## Source asset

`assets/directory-discovery-sources.csv` records the discovery sources and dated source-level observations. `assets/startup-backlink-candidates.csv` preserves candidate-level provenance and mutable source claims. The original X intake contained 127 source mentions normalized to 122 candidate names. A 2026-08-07 Directory Finder fit screen added 19 non-duplicate startup, SaaS, AI, developer-tool, software-review, company-profile, or startup-employer leads, producing 141 candidate names from 146 source mentions. All rows remain unverified research inputs; source-reported metrics are not current facts.

Directory Finder is registered as a structured discovery source because it exposes niche filters and third-party claims for DR, traffic, pricing, approval time, link type, and direct submission routes. As observed on 2026-08-07, its public sitemap exposed 68 listing pages. Only the 19 relevant, non-duplicate candidates passed intake; local, travel, health, awards, jobs, crypto, generic-web, and other poor-fit destinations were not imported. Do not bulk-promote the retained rows: apply the active project's eligibility scope first, then verify each selected destination on its own site.

## Source audit before candidate verification

1. Record `source_name`, `source_url`, source type, coverage, claimed fields, and observation date in the source registry.
2. For each selected source entry, preserve `source_entry_url` and only map mutable claims into `source_claimed_*_unverified` fields.
3. Normalize the destination name/domain and deduplicate across sources without discarding provenance.
4. Reject obvious category mismatches before live verification; broad directories-of-directories are not project shortlists.
5. Check that the source exposes enough provenance to revisit the entry. A screenshot, copied DR table, or anonymous list with no destination route is a weaker lead.
6. Do not crawl or import an entire changing source merely to inflate the queue. Start with the niche/region/product filters that match the project.

## Launch Llama checklist — December 2026

The [source post](https://x.com/launch_llama/status/2129601740525715742) calls the 50 entries free backlinks for Google, Bing and AI search. The [50-row review](../../../assets/launch-llama-directory-review-20261207.csv) keeps source order and separates existing records, new research routes, holds, and non-directory surfaces. The publisher lists its own platform first; its submission page describes a sign-in and a badge or community-action requirement. A free listing is not necessarily a followed link, and neither guarantees rankings or AI citations.

Six documented routes merit separate research, not submission: MCP Shelf, TopSAAS, the AI Directories **own catalog** (not its paid submission service), Random SaaS, Stackboo, and ShipNLaunch. Random SaaS, Stackboo and ShipNLaunch redirect to sign-in; keep them out of an open-form queue. For MCP Shelf, review the real server and understand that submitting can publish it. Do not send dummy entries to test a route. Check `research` rows for current product fit, terms, exact route and duplicates before any project shortlisting.

Use `reuse` to find the prior catalog record, including pending PRs where noted. `hold` and `defer` are not new candidates. `separate` is for real developer, content, identity or marketplace work and not directory submission. No row enters a live submission tracker or grants permission for accounts, connector installs, votes, reviews, badges, payments or publication. Public listing, link attributes, indexing, referrals and AI citations are unverified.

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
