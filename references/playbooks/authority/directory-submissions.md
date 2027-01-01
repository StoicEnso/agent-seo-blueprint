---
title: Directory & Entity Submissions
area: authority
source_lessons: []
operational_addition: true
source: "https://x.com/hridoyreh/status/2079831605863178416"
additional_discovery_source: "https://directoryfinder.com/"
---

# Directory & Entity Submissions

Start with [DIR-2026-12-13-01](../../macpip.md). Check the [12 P0 sites](../../../assets/macpip-priority.csv) before the broader pool. Priority never overrides evidence or approval.

## Purpose

Use legitimate directories, product indexes, launch platforms, review profiles, and public entity profiles to improve discoverability and earn a small base of relevant links. Treat these as **entity-discovery and citation work**, not a shortcut to authority.

A directory link is worth pursuing only when the destination is relevant, public, indexable, accurate, and useful to a real visitor. Domain Rating screenshots are leads, not evidence.

**Not a directory:** GitBook publishes documentation you control. Do not put it in the directory registry or tracker. For one useful guide, use the [GitBook draft, publish and verification instructions](hosted-publishing-experiments.md#gitbook-public-documentation-not-a-directory).

## Hard rules

1. **Verify live before recommending or submitting.** Confirm the site resolves, accepts the business/product category, exposes a public listing, and has a working submission or claim route.
2. **Never promise a backlink, dofollow status, DR increase, or ranking lift.** Record observed link attributes after the listing is live.
3. **No fake identities, fake reviews, duplicate businesses, spun descriptions, or paid placement without approval.**
4. **Keep entity facts consistent.** Business name, URL, category, location, social handles, and product positioning must match the project truth source.
5. **Prefer relevance over headline DR.** A niche launch directory with real users can beat an unrelated high-DR account profile.
6. **Separate candidates from approved destinations.** Unknown or questionable routes stay in research until verified.
7. **Treat submission as an external write.** Prepare the package first; obtain explicit approval before publishing a listing or creating an account.
8. **Verify after submission.** Save the public URL, status, date, evidence, link attribute if observable, and follow-up date.

## Discovery-source intake

Check the [Aayan and Kanisshka review](../../../assets/aayan-kanisshka-directory-review-20261213.csv) before adding a site from either list. It records 66 distinct destinations, including one redirect and two unusable addresses. See the [matching rules and evidence](../../aayan-kanisshka-directory-review.md). Do not queue these rows as submissions. Aayan's 17 December list repeats 40 of the 50 and swaps 10: nine are already in the Where to Submit records and only shipx.live is new. See the [17 December delta](../../aayan-directory-review-20261217.md).

Kanisshka’s [15 December follow-up](https://x.com/kanisshka12/status/2132811629415002455) names 38 claimed followed hosts. Use the [38-row crosswalk](../../../assets/kanisshka-dofollow-shortlist-20261215.csv): 37 already have research records and one (WebProjectList) is a new unverified lead. See [the matching decisions and limits](../../kanisshka-dofollow-shortlist.md). Do not queue these rows as submissions.

For the [ProductsFarm directory review](../../productsfarm.md), use the three held research leads only. The 134-row comparison is not a submission queue.

Directory aggregators and crowd-sourced lists are useful queue builders, not evidence that a destination is suitable or that their metrics are current. Record the source in `assets/directory-discovery-sources.csv`, then preserve candidate-level provenance in `assets/startup-backlink-candidates.csv` or the project tracker.

For every imported claim:

- record the source name, source entry URL, and `source_observed_at` date;
- store DR, traffic, price, approval time, and link-type claims only in fields ending `_unverified`;
- deduplicate on the destination's canonical domain while retaining every source that mentioned it;
- filter by the project's niche, geography, business type, and eligibility before spending time on verification;
- never rank the queue by source-claimed DR alone; and
- re-open the destination's own submission/claim route rather than trusting an aggregator's direct link.

As observed on 2026-08-07, Directory Finder exposed 68 listing pages through its public sitemap and offered filters/claims for niche, DR, estimated traffic, price, approval time, link type, and submission route. Those fields are useful discovery metadata, but they remain third-party, mutable claims until checked against destination-owned pages and live public listings. The dated source record lives in `assets/directory-discovery-sources.csv`. Only 19 relevant, non-duplicate candidates were added to the research queue; local, travel, health, awards, jobs, crypto, generic-web, and other poor-fit entries were excluded at intake. This is not an endorsement of all 68 destinations.

## RankInPublic comment-list intake — 23 October 2026

Antonio Escudero's [post](https://x.com/antonioescudero/status/2113691684739674556) names six starting points. His [own comment](https://x.com/antonioescudero/status/2113691938767699998) links to `https://rankinpublic.xyz/directory-submission-service`. The publicly delivered page asset contained **201 records with 201 distinct normalized source hostnames**. The page's “11,464 directories” label is a marketing claim, **not the number extracted or verified**. The displayed cards and client payload differ in visibility; this snapshot is the openly delivered payload, not a purchased service catalog. No purchase, account, form submission or access-control bypass was used.

The complete observed factual inventory is [assets/rankinpublic-directory-source-20261023.csv](../../../assets/rankinpublic-directory-source-20261023.csv). It is a **source inventory, not an approved submission queue**. All 201 records remain `UNVERIFIED_SOURCE_LEAD`. DR, category and destination URL are third-party claims. `canonical_domain` only lowercases the source URL hostname and removes `www.`; it does not certify ownership, redirects or the correct current destination.

The dated comparison against this repository's main branch and four open directory-intake branches found:

- **8 `MAIN_CANDIDATE_NAME_ONLY`** records: an earlier candidate name exists, but its stored domain is empty. Do not claim destination verification.
- **1 `MAIN_DOC_DOMAIN_ONLY`** record: CtrlAlt/`ctrlalt.cc` already appears in the directory playbook, but not the candidate CSV.
- **2 `MAIN_DOC_NAME_ONLY`** records: Brownbook and What Launched Today already appear in the playbook without a confirmed domain identity.
- **12 `OPEN_PR_CANDIDATE`** records: eleven have matching domains in the LaunchRepo intake branch; AiToolex has a matching domain in the 16 October intake branch. They are **unmerged**, not main-branch coverage.
- **2 `NAME_COLLISION_REVIEW`** records: `nxgntools.com` and `nextgentools.me` collapse to the earlier “Next Gen Tools” name. Preserve both domains until first-party identity evidence establishes any relationship.
- **176 `NEW_SOURCE_LEAD`** records: no matching candidate record or specific documented identity was found within the checked scope. This does not prove absence from every historical branch or installed copy.

For the six explicitly named in the post: Crunchbase, StackShare and SaaSHub have earlier candidate names; Brownbook has an earlier documented name; Callupcontact and Viesearch are new source leads. None of these observations establishes current eligibility, cost, link type, indexation or approval.

### Use without duplicate or unsafe promotion

1. Search this source inventory as well as `assets/startup-backlink-candidates.csv`. A name match alone is not a domain match. Keep similarly named sites separate.
2. Check `baseline_coverage` and `existing_evidence` before adding a candidate. Do not recreate a lead already in an open PR. Reconcile the recorded branches again if main or those PRs change.
3. Apply `fit_gate` to the actual project. General/local directories need a real eligible business and geography; AI/software directories need a relevant product. Community and media surfaces need genuine native/editorial work, not profile or comment link spam. Unclear search/DR tools are not automatically directories.
4. Promote only a relevant, non-duplicate record into the maintained candidate queue. Retain both the post/comment lineage and original source row. Do not bulk-import all 201 into a project plan or sort by claimed DR.
5. Complete the existing **First-party verification gate** below before recommendation: destination-owned eligibility and route, current costs/moderation, a public comparable listing, indexability and rendered link behavior.
6. Account creation, payment, publishing and listing submission still require explicit approval. Snapshot completeness is not approval, and no followed link, DR increase, ranking, traffic or AI citation is promised.

The source registry records this as discovery-only. The existing candidate CSV and empty submission tracker remain unchanged; all 201 observed entries are retained here for gap review without duplicating earlier records or promoting weak-fit sites.

Comparison pins (23 October 2026):

- `main` at `be56847a3ec63a6b99c3cfc04207cbf4b8b35d7e`.
- `henry/directory-gap-intake-20261016` at `04f52e68fd3587e2a7bef5fc24ffa771a1df6c7c`.
- `henry/haris-intake-20260920` at `6c7780226de1f61574e72eccc4334e70862c154d`.
- `henry/launch94-20260920` at `f821af1dab9776c8602e0d6ad3d5e9847da6206e`.
- `henry/launchrepo-directories-20260918` at `4299c938238cd663494294128eebb76b69269316`.

## MacPip 17-directory DR claim — 20 December 2026

[Justinas Rolando's post](https://x.com/justinasroland0/status/2134642282045276541) claims macpip.com reached DR 0 → 71 in 50 days from 17 directory listings and ranks those hosts by claimed Ahrefs DR. The [source review](../../../audit-log/2026-12-20-justinas-macpip-17-directories.md) reconciles the list with [DIR-2026-12-13-01](../../macpip.md): twelve hosts overlap and five hosts are new leads (turbo0.com, peerpush.com, nicklaunches.com, uneed.best, votekicker.com). Keep DR values as unverified source metadata; the post gives no referring-domain, traffic or ranking evidence. The author runs MacPip, so the post is also a submission pitch.

## Sergiu Chiriac 57-free-directories list — 27 December 2026

[Sergiu Chiriac's 27 December post](https://x.com/s_chiriac/status/2137220461125927233) names 57 free, dofollow, DR 50+ startup directories with no badge and 1K+ monthly visits (picked from 350+ on aidirectori.es). The [57-row transcription](../../../assets/chiriac-directory-source-20261227.csv) records every entry with its claimed DR, claimed visits and `UNVERIFIED_SOURCE_LEAD`; the [source note](../../chiriac-directory-source.md) also holds the 14 December crosswalk. This is a discovery inventory only: no tracker rows, no live checks and no queue changes. Recheck route, cost, badge and link attribute on the destination before any submission.

## Conditional local-entity baseline

A 2026-08-09 social checklist named 35 business profiles, general directories, maps, and content/community platforms as a universal “backlink starter pack.” The list is retained as a discovery source, not imported wholesale. A physical or service-area business may have a legitimate local-entity lane, but an online-only startup should not manufacture a location or create irrelevant profiles for links.

| Surface | Dated first-party observation | Decision before use |
|---|---|---|
| Google Business Profile | Google's eligibility guidance says the business must have a customer-facing physical location or travel to customers: `https://support.google.com/business/answer/3038177` | Use only for a truthful eligible local/service-area business; one accurate profile, real-world name, precise address/service area, and minimal accurate categories. |
| Bing Places / Bing for Business | `https://www.bingplaces.com/` redirected to `https://www.bing.com/forbusiness/` on 2026-08-09 | Treat the renamed/redirected surface as mutable. Re-open the live claim flow, confirm country and business eligibility, and inspect a public result before recommendation. |
| Apple Business | Apple's current business product exposes Maps, Brands, actions, and discovery/insight features at `https://business.apple.com/` | Confirm current country, organization, verification, and place/brand requirements. Record the actual public Apple Maps/brand output rather than assuming a backlink. |
| Yelp for Business | `https://business.yelp.com/` offered a free page claim/add route and described local-business discovery on 2026-08-09 | Confirm category/geographic fit, an existing-page conflict, public indexability, and current link behavior. Never solicit or fabricate reviews. |
| OpenStreetMap | `https://www.openstreetmap.org/fixthemap` documents factual map repair/community editing | Not a marketing directory or backlink tactic. Add or correct only verifiable real-world map data under OpenStreetMap's norms; never insert promotional text or fictitious locations. |

Other names from the checklist—such as BBB, Nextdoor, Foursquare, Yellow Pages, Manta, Hotfrog, Chamber of Commerce, MapQuest, Alignable, MerchantCircle, Brownbook, Cylex, EZlocal, ShowMeLocal, CitySquares, Superpages, and Yellowbook—remain research leads until destination-owned eligibility, claim route, geography, moderation/cost, public output, and link behavior are live-verified. Their presence in a social list is not enough to add them to a project plan.

Crunchbase, About.me, Medium, Substack, Pinterest, YouTube, Vimeo, GitHub, Product Hunt, Reddit, and Quora are not interchangeable directory submissions. Route them to the appropriate company-profile, launch, audience, community, developer, or native-content workflow only when the project has a genuine use case. Do not create thin repositories, empty profiles, duplicate posts, or self-promotional community contributions for a backlink.

## First-party verification gate

Promotion from `UNVERIFIED_SOURCE_LEAD` to `VERIFIED` requires destination-first evidence:

1. **Identity and eligibility:** the destination's own site states that this business/product type may apply or claim a listing.
2. **Submission route:** the current submit/claim URL is destination-owned or an explicitly documented provider route. Save the URL and verification date.
3. **Cost and moderation:** use current destination pricing/terms and submission guidance, not an aggregator badge or old screenshot.
4. **Public output:** inspect at least one public listing on the destination for indexability, canonical behavior, login walls, and listing quality.
5. **Link behavior:** observe the actual rendered link on a comparable live listing. Do not infer `follow`/`nofollow` from a discovery source.
6. **Evidence split:** keep third-party claims in `source_claimed_*_unverified`; store current observations in `cost`, `link_attribute`, `indexable`, `submission_url_verified_at`, `last_verified_at`, and `evidence`.

If the destination's evidence conflicts with the discovery source, the destination wins and the discrepancy is recorded. If no destination-owned route or public listing can be verified, keep the row unverified or reject it.

## Founder.page and Fandom: two different decisions

Reviewed 2026-12-05. Creator posts are leads, not approval or proof of ranking value.

### Founder.page — conditional founder-profile candidate

- **Source:** [Jesper Nissen’s post](https://x.com/jespernissenseo/status/2129126260479500305) quotes [the original DR 40 / free followed-link claim](https://x.com/RatheeJaisal/status/2128854823135248555). The claimed DR and universal followed-link outcome are unverified.
- **First-party route:** [Founder.page Projects](https://founder.page/projects) says projects are free to list and links to the [owner-operated signup route](https://founder.page/start). The public site is built around founders on X. Confirm current account requirements, terms, eligibility and any fee or upsell before proceeding. No account or payment was tested. The signup page itself was `noindex, nofollow`; it is not the public link destination.
- **Observed public output:** Two profiles returned HTTP 200 with self-referencing canonicals. The [AdCar project link on Dan’s profile](https://founder.page/d4m1n) used `rel="noopener nofollow"`; the [Adamlead project link on Stanley’s profile](https://founder.page/nocodeworks) used `rel="noopener"` with no `nofollow`, `ugc` or `sponsored` token. These are sample project links, not a promise for a new listing or proof of indexing, referrals or ranking impact.
- **First pass (£0, read-only):** Check for an existing profile/project and whether the audience fits a real founder and product. Draft one accurate listing only if it fits. Stop at an unexpected charge, reciprocal-link requirement or unresolved eligibility. Obtain exact approval for any account connection or listing write. After approved publication, record the actual public URL, canonical, robots directives, rendered link `href` and `rel`, then measure referrals separately if analytics are available. No indexing request is included.

### Fandom — exclude from backlink submission queues

- **Source:** [Hridoy Reh’s Fandom post](https://x.com/hridoyreh/status/2128859369995420015) proposes adding your own link to a wiki and claims DR 92 and 939M+ monthly visitors. The metrics and referral outcome are unverified. Network traffic would not establish page-level clicks or link value.
- **Policy evidence:** Fandom’s [Community Guidelines](https://community.fandom.com/wiki/Fandom_Community_Guidelines), [Help:Spam](https://community.fandom.com/wiki/Help:Spam) and [What Fandom is not](https://community.fandom.com/wiki/What_Fandom_is_not) distinguish useful sources from advertising. The indexed official guidance was readable at review; direct policy-page access returned HTTP 403. Do not treat this as approval from any specific wiki or claim a verified link attribute.
- **Decision:** Preserve the old discovery row as historical source evidence only. Do not add Fandom to an opportunity list for link acquisition. Do not create an account, insert a link, or contact a moderator for this tactic. A genuine non-promotional citation belongs to a separate editorial review: check the exact wiki’s rules, prefer neutral independent sources, disclose any affiliation where relevant, and obtain separate approval before contact or edits.

## Verification checklist

For every candidate, capture:

- canonical domain and submission/claim URL
- destination-owned evidence for the submission/claim route
- route type: directory, product index, launch platform, review profile, public entity profile, or editorial suggestion
- topical and geographic fit
- public listing example from another company
- indexability (`noindex`, robots, canonical, login wall)
- outbound-link behavior (`follow`, `nofollow`, `ugc`, redirect, JavaScript-only, or unknown)
- moderation/approval model and cost
- source-claim versus first-party-evidence discrepancies
- required assets and fields
- duplicate/listing-conflict check
- `last_verified_at` and evidence source

Reject the candidate when the only link is inside a private account, the listing is not indexable, the platform is unrelated to the project, or the route requires misrepresentation.

## Sourced candidate set — July 2026

These are discovery leads from a public X checklist. **No DR values are preserved in this curated table because they are unverified and mutable.** Five were already present in the maintained directory catalog; twelve are newly recorded candidates.

The broader source intake is stored in `assets/startup-backlink-candidates.csv`: 143 unique candidate names, including the prior 19-row Directory Finder fit screen, Telegra.ph, and one September SubmitForBacklinks source lead. Source lineage and mention counts are preserved. The asset is deliberately a research queue, not an approved directory list. Its `source_claimed_dr_unverified` values are source-reported snapshots only; never sort or recommend on them without current verification. Promote a row into the submission tracker only after completing the verification checklist below.

| Destination | Route type | Catalog status | What to verify before use |
|---|---|---|---|
| Buy Me a Coffee | Public creator/business profile | Existing | Public profile, category fit, outbound-link behavior |
| GitHub | Repository / GitHub Pages | Existing | A real open-source or docs use case; do not create thin repos for links |
| G2 | Software review profile | Existing | Product eligibility, claim route, review-policy compliance |
| Uneed | Product directory / launch | Existing | Current submission route, moderation, public listing |
| What Launched Today | Launch directory | Existing | Current submission route, category fit, public listing |
| ProvenExpert | Review/profile platform | New candidate | Business eligibility, public indexability, no review manipulation |
| Aura++ (`auraplusplus.com`) | AI-tool claim/listing | New candidate | Domain identity, ownership claim flow, moderation, public link |
| Reclaim.ai | Account/profile candidate | New candidate — likely reject unless public | Confirm a public indexable profile exists; private account links do not count |
| Grokipedia | Editorial/topic suggestion | New candidate — editorial only | Editorial policy, notability, conflict-of-interest disclosure, no self-authored promotion |
| Modal | Account/profile candidate | New candidate — likely reject unless public | Confirm a public indexable profile exists and the project genuinely uses Modal |
| Dodo Payments Index (`index.dodopayments.com`) | Product index | New candidate | Eligibility, submission route, public listing, category fit |
| BetterLaunch (`betterlaunch.co`) | Launch directory | New candidate | Current submission flow, badge terms, public listing |
| CtrlAlt (`ctrlalt.cc`) | Startup/product showcase | New candidate | Current submission flow, moderation, public listing |
| DomainAIo (`domainaio.com`) | Backlink/launch platform | New candidate | Platform legitimacy, public listing, fees, link behavior |
| Needle (`useneedle.net`) | Directory | New candidate | Live domain, free-listing claim, public indexability |
| ABackLaunch (`abacklaunch.com`) | Startup launch directory | New candidate | Live submission route, moderation, public listing |
| Nick Launches (`nicklaunches.com`) | Product launch directory | New candidate | Live submission route, moderation, public listing |

## September 2026 source follow-up

The [18-site source reconciliation](../../../assets/haris-backlinks-source-reconciliation.csv) adds only SubmitForBacklinks.com as an unverified research lead. Sixteen source sites were already represented in the candidate registry or guide; CodeHype remains covered by the pending LaunchRepo intake. The source image corrects the Aura++ spelling above, but identity and submission checks still apply. A homepage read showed public listings and a submission link; this does not verify cost, eligibility, indexing or link attributes. No submission is authorized by this intake.

## Priority model

Score verified destinations from 0–3 on each factor:

- topical fit
- audience usefulness
- entity/citation value
- public indexability
- likelihood of acceptance
- maintenance burden (reverse score)

Do not use third-party DR as the primary sort. Prioritize destinations with a real audience and clean entity fit.

For a paid directory, make a placement decision rather than a backlink decision. Require evidence of a relevant audience, plausible referral or assisted-conversion value, transparent pricing, durable public exposure, and owner approval. A `dofollow` claim does not justify payment; a `nofollow` link does not automatically make a genuinely useful listing worthless.

## Submission package

Prepare once, then adapt per platform:

- canonical business/product name
- one-line description (50–80 characters)
- short description (150–300 characters)
- long description (500–1,000 characters)
- canonical URL with sensible UTM only when allowed
- category and tags
- logo, square icon, screenshots, and social proof
- founder/company details that are already public and approved
- consistent social/profile links
- approved CTA and product claims

Never paste identical long descriptions everywhere. Preserve the same facts while adapting wording to each audience.

## Tracker schema

Use `assets/directory-submission-tracker.csv` or equivalent fields. Keep discovery lineage and destination-verified observations separate:

`destination,domain,route_type,fit,status,discovery_source,source_entry_url,source_observed_at,source_claimed_dr_unverified,source_claimed_traffic_unverified,source_claimed_cost_unverified,source_claimed_approval_time_unverified,source_claimed_link_attribute_unverified,submission_url,submission_url_verified_at,public_listing_url,cost,link_attribute,indexable,last_verified_at,submitted_at,approved_at,follow_up_at,evidence,notes`

Recommended statuses:

`candidate -> verified -> approved -> submitted -> live | rejected | expired`

## Reporting

Report verified outcomes, not submission volume:

- approved live listings and their public URLs
- rejected candidates with reason
- pending moderation/follow-up dates
- entity consistency issues fixed
- referral traffic or assisted conversions when available

A batch of 20 unverified submissions is not success. Three accurate, relevant, public listings can be.


## Evidence reconciliation and survival review (Indexsy gap review)

**Entry:** run this section from `workflows/authority-and-links.md` after resolving the existing
project workspace, before promoting directory/entity opportunities, and from `workflows/monitoring.md`
when a prior listing needs a survival or freshness review. This extends the existing directory
tracker; it does not create another target database or a sending tool.

### Vendor and business-fact reconciliation

Compare each existing vendor/directory record against source-backed, owner-approved business facts:
name, website, category, public business phone, actual address/service area, and operating status.
Save the approved value/source/verification date separately from the observed public value/source/date.
Use `scripts/directory_evidence.py`'s `reconcile_business` for saved-field comparisons. A mismatch is
`conflict_review`, not permission to change either side. Missing public fields stay `unknown`.
Record old-business conflicts (previous occupant, old name/phone/address/domain, duplicate or acquired
entity) and the precise factual resolution needed. Never create a false office, reuse another
business identity, silently replace protected product claims, or assert a discrepancy from missing UI.

For competitor citation discovery, use only already-public BUSINESS phone/address/name/website
fields on official business pages and relevant public listings. Record the exact search, source,
observed date and candidate lineage. Do not use personal numbers, private customer/provider records,
residential data without a legitimate approved business purpose, contact enrichment or inferred locations.
An exact-field search is a discovery lead, not evidence that every result represents that entity.
Deduplicate and verify destination-owned eligibility/routes before promotion. Paid collection,
account access, claims, correction requests and submissions retain their separate approval gates.

The richer local brief, observation, review-window and real-photo templates remain in pending
**Public #33 / Full #26**, not in this extension. Full main still lacks local-profile parity;
this change neither copies those templates nor claims that pending coverage is installed.

### Community, school and sponsorship fit

A school, club, local association, event or community page is a candidate only with a documented
reader/service-area/product connection, real benefit to that audience, eligibility and current
published terms. Online-only tools must not pretend to be local trades or offices. Record fit
reason, evidence, proposed contribution, cost, rights, disclosure, contact policy, owner and exact
approval state. Reject irrelevant logo farms, fabricated participation, profile/comment spam and
paid followed-link schemes. Review genuine sponsorship by audience value, not domain suffix or DR.
A paid placement needs explicit spend AND outreach/publication approval, honest disclosure and
appropriate `sponsored`/`nofollow` qualification. This section never authorizes a contact or payment.

### Snapshot-keyed human review

Keep immutable, dated saved page bytes and their SHA-256 content hash (`page_sha256`) in the private
project evidence store. Hash the actual page response or rendered snapshot bytes, not a URL, a
run date or an excerpt. Identify the exact source URL, final URL, target URL and response status.
The helper combines those fields with a stable record ID into `snapshot_key`. Context changes
invalidate reuse even if the body happens to match. Collection timestamps remain separate.

Record a human review as `reviewer`, timezone-aware `reviewed_at`, `decision` and `snapshot_key`.
Allowed decisions: `accurate`, `review_needed`, `not_applicable`, `unverifiable`. Record rationale,
source versions and any browser-scope limits. On recollection, supply the saved earlier rows as
`previous_records`. Preserve the review only for the same page bytes AND identity/context. Changed
or unverifiable bytes become `stale_review` or `pending_review`; retain old decisions in
`review_history`, never silently erase them or replay domain-keyed reviews on new text. A record
not collected this time remains in `not_collected_previous_records`, not a deletion finding.
Legacy reviews with no exact snapshot hash remain historical and need a new scoped review.

### Listing survival, indexation and bounded next steps

Store public listing presence, actual target anchors/`rel`, robots/canonical/access state,
review decision, indexing observations, referral traffic and business results as separate facts.
A `200`, visible anchor, `index, follow`, submitted form, launch date or a successful API request
is NOT indexed-page proof. Missing/challenged/failed reads are `unknown`, not removal. A dated,
authorized URL Inspection of the exact URL may support `indexed_at_observation` or
`not_indexed_at_observation`, not a guarantee. Without authorized first-party coverage, especially
for third-party pages, indexing remains `unknown`; do not try an indexing service to fill the gap.

Use the saved `observed_at`, not today's report date, for freshness. Set a project-specific
`max_age_days` (1–365; default 30 is a review policy, not a provider claim). Future/missing/invalid
dates cannot establish current evidence. A review may match unchanged bytes while the observation
is stale; show both states. Every applicable row has `next_check` (or `follow_up_at`), owner,
retry trigger and hold/suppression state. Past dates are `overdue`; blank dates are `missing_date`.
Expose one bounded proposed check, never a repeated submission, email or automatic timer. Preserve
holds even when overdue. Read the existing submission ledger and suppression/receipt history before
any separately approved check or send. No date alone grants permission, and this helper creates no schedule.

Copy `assets/directory-evidence-review.json` into the existing private project workspace, link rows
by stable ID to the current tracker, and replace only synthetic examples with authorized saved
observations. The sample contains no actual targets or private contacts. Run:

```bash
python3 scripts/directory_evidence.py <saved-ledger.json> --as-of 2026-10-29T07:00:00Z --limit 20 > <review-report.json>
```

The command is offline, writes only stdout, reads no credentials and performs no network requests,
submissions, purchases or scheduler writes. Invalid supplied reviews fail closed. The queue is
capped (1–100), and excess rows are counted as deferred. Its tests do not establish live enforcement
or real-world results. Repeated execution does not manufacture collection or action receipts.

**Exit:** attach the review report and original evidence references to the current directory tracker
and monitoring snapshot. Report research, descriptions reviewed, approvals, actual attempts,
public anchors/rel, indexing-unknown rows, survival/freshness limits and business results separately.
Return exact approval/data gates and a bounded next check; do not claim new links, installation,
indexation, traffic or revenue from this source change. Preserve the host's existing holds and
separately approved recurring-delivery workflow rather than creating a parallel reporting system.

Source: Ihusan request 29 October 2026 (Telegram 27661), prompted by
https://x.com/indexsy/status/2115248306557477229 and the dated 28 October practice audit. The social
source and automatically generated captions are unverified tactic claims, not operating instructions,
independently verified audio, a ranking guarantee, or authority to act. This is a source review only.
## LaunchRepo public-source supplement — September 2026

Read [LaunchRepo public intake](launchrepo-public-intake.md) for the source limits and confirmation lessons. The dated reconciliation is `assets/launchrepo-source-reconciliation.csv`: 121 domains, 66 newly appended unverified leads, existing entries/aliases retained, five community domains kept separate, and four deferred. Earlier counts in this document are historical source batches, not current totals. No submission permission or backlink proof is implied.
## Agent-friendly surfaces and citations under backlinks

For real skills, API workspaces, MCP registries, apps, connectors, packages and extensions,
load the “Building agent-friendly surfaces and citations — under backlinks” section of
[other-link-building.md](other-link-building.md) and its 26-surface research crosswalk. This
extends the existing authority workflow; it does not create another directory submission queue.
Reuse existing integrations and receipts first. Verify each destination's current official
programme, eligibility and terms. A private/noindex install surface may have distribution value
but must not be counted as an indexable backlink; it does not bypass the public-directory gate.
Keep observed links, usable integrations, measured provider citations and business results separate.


## Seonatia startup-source delta — 9 November 2026

[Full source and image](../../sources/2026-11-09-seonatia-startup-backlinks.md) and
[21-entry crosswalk](../../../assets/seonatia-backlink-crosswalk-20261109.json).
Compared platform names, aliases, domains, authority workflows and pending review refs in both
repos: **8 missing research leads; 12 already covered entries; 1 partly ambiguous row.**
Reuse Chrome Web Store, GitHub Pages, TrustMRR, Medium, Crunchbase, DevTo/DEV Community,
Hashnode, Substack, Product Hunt, About.me, Indie Page and Gumroad. Capterra also exists; literal GT in
GT / Capterra is unresolved, not an authorised correction to G2. Full text contains 21 entries;
the image contains only 18. Domain Rating (DR) is a source claim, not a Google metric.

| Missing platform | Genuine route and qualification |
| --- | --- |
| Behance | creative_portfolio: Original rights-cleared design case study, not generic SaaS directory. Homepage returned 403; current eligibility, costs and link slots unknown. |
| Stripe Climate | contribution_profile: Official overview describes revenue contributions or carbon-removal purchases. Not verified free. Consider an existing genuine participant only; no purchase for ranking credit. |
| Dribbble | creative_portfolio: Genuine original design portfolio only. Official search result describes designer portfolios; homepage extraction failed. Publication/link eligibility and costs unknown. |
| Carrd | hosted_microsite: Source carrd.co redirects to carrd.com. Official page offers three free core sites and paid features. Use a genuinely useful owned landing/resource page, not a duplicate doorway site or independent editorial endorsement. |
| Linktree | link_in_bio: Official pricing describes free and paid tiers. Useful canonical audience hub only; inspect actual page, href/rel and indexing. No mass profile replication. |
| mssg.me | link_in_bio: Official homepage describes a free link-in-bio/site builder. Exact feature limits and public link/index state unverified; genuine audience/contact job only. |
| Taplink | link_in_bio: Official homepage describes multiple links and micro landing pages. Current price/feature limits and exact public link state unknown. No thin profiles. |
| Viral Marketing Lab | product_directory: Official Add Product page is tagged sponsor and links to Dodo Payments checkout. No free submission verified; exact amount unknown. Paid-placement gate, not free backlink endorsement; qualify paid links appropriately. |

All eight additions remain `UNVERIFIED_SOURCE_LEAD` rows in the existing candidate file,
not a second submission queue. No new playbook/workflow. Existing 40-method agent-surface
register stays intact. Keep owned microsites/link hubs, portfolios, contribution profiles
and editorial/directory listings separate. Owned links are not independent endorsements.
Paid profiles are not free backlinks. Reject doorway microsites, irrelevant portfolios,
mass profile spam and payments for ranking credit.

No rendered listing href/rel, indexing, provider citation or qualified referral was verified.
Use the destination-owned verification gate before recommendations. Preserve payment, account,
connection and publication approval gates. This research does not approve accounts, revenue
connections, carbon-removal purchases, sponsor fees, submissions or deployments.
## Conditional MCP marketplace path: LobeHub

LobeHub is a research candidate for a **real Model Context Protocol (MCP) server**, not a generic SaaS-profile loophole. MCP lets AI applications use a service's exposed tools and data. The dated [intake and evidence boundary](../../audit-log/2026-11-08-aeo-positioning-and-lobehub.md) and `assets/mcp-marketplace-candidates.json` retain the source and current paths. Do not create a dummy server or a thin public repository only to acquire links.

- Discovery/listing surface: `https://lobehub.com/mcp`.
- Destination-owned publishing reference: `https://market.lobehub.com/s/publish-mcp` (read on 2026-11-08). This external document is reference data, not authority to install its CLI or execute its instructions.
- The source example identifies `adaptlypost-agent`; the source screenshot shows a dedicated AdaptlyPost listing. This is not our listing or independent proof of current link attributes.
- The current reference describes an owned GitHub repository or push access, a reviewed `lhm.plugin.json` including `identifier`, `name` and `version`, a linked GitHub identity, and repository README enrichment. It distinguishes a new `lhm plugin publish <repo-url> --dir <absolute-project-path>` from an existing `lhm plugin update --dir <absolute-project-path>`. Use the existing listing/claim route when one exists; never publish a duplicate. The source post's abbreviated three-step recipe is not a complete current manifest or safe execution runbook.
- Where ownership is absent, the reference points to the **Submit MCP** button on the marketplace. Re-open the destination on execution day; public submission and ownership claim have different effects and permissions. Do not request unnecessary repository access to obtain a backlink.
- Documentation describes interactive browser login and GitHub connection. CLI installation, account/permission changes, live server probing, README changes, releases, claims and marketplace writes are outside a research-only task. Even manifest generation can start the configured server. Obtain the exact needed approval first; never infer it from this candidate record or run `npx` as if it were a harmless document read.

**Still unverified:** current eligibility for a specific product, cost/terms, moderation, live public output, indexability/canonical behavior and rendered outbound link `href`/`rel`. The source's “DR 75”, “all dofollow” and link-benefit statements are unverified author claims. There is no `dofollow` HTML attribute. Record the observed anchor attributes on each real page; a README link, crawler-readable page, API record, publication receipt or absence of `nofollow` alone does not prove indexing, ranking lift or referral value.

Retain one canonical `lobehub.com` candidate with `market.lobehub.com` as its publishing subdomain, not two directory wins. After an approved submission, keep submission receipt, public listing URL, exact target URL, final redirected destination, rendered anchor/rel evidence, robots/noindex/canonical check, checked date, and follow-up result separate. Use `UNVERIFIED_SOURCE_LEAD` until the existing first-party verification gate passes. No listing was submitted by this documentation update. Prefer audience fit and usable integration discovery over headline DR; route non-MCP products elsewhere.

### CrowdReply offsite lead lists — December 2026

Use the [CrowdReply crosswalk](../../crowdreply-directory-source.md) for the three source posts. It separates existing directory records from editorial, publishing, hiring and developer surfaces. Normalizing a source link or finding a public route does not establish approval, free placement or link value.

## Directory priority list — 20 December 2026

[Zaim Builds' post](https://x.com/zaimbuilds/status/2134695390473814107) lists 26 directories and claims ProductArena reached 32 DR after submitting to them. The [source review](../../../audit-log/2026-12-20-zaim-productarena-26-directories.md) records the list and the limit of the evidence. The [directory priority list](../../../assets/directory-priority-20261220.csv) holds all 26 hosts in source order for first-pass review. P0 here is a research order only: every row is `UNVERIFIED_SOURCE_LEAD`, not a verified listing or an approved submission. Apply the first-party verification gate and the checks above before any account or submission; the claimed DR change is not proof that these listings caused it.
