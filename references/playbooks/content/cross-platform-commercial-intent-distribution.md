---
title: Cross-Platform Commercial-Intent Distribution
area: content
operational_addition: true
source_scope: Field hypothesis adapted from a vendor-authored affiliate-marketing video; validate every surface and metric independently
field_input: https://x.com/floriandarroman/status/2083886530737881548
additional_field_input: https://x.com/robhoffman_/status/2089832083233423615
---

# Cross-Platform Commercial-Intent Distribution

Use this when a validated commercial query may support more than an owned web page—for example a YouTube demonstration, a native social explanation, or an editorial contribution on a third-party surface that already appears in the live search journey. The goal is to earn useful visibility on the surfaces buyers actually use, not to mass-copy one asset, manufacture reviews, or exploit another domain’s authority.

This is an optional distribution branch after intent validation. It does not replace the canonical owned page, the live-SERP format decision, or the authority workflow.

## 1. Start with one validated buyer query

Record:

- exact query and locale;
- buyer stage and job-to-be-done;
- product/offer and claim boundary;
- current owned page, if any;
- measurable conversion action;
- whether monetization is first-party, affiliate, sponsorship, or none.

Do not start with a platform quota such as “publish everywhere.” If the query has no evidence of demand or commercial relevance, return it to research.

## 2. Map the actual search surfaces

Capture the live Google/Bing SERP and, only where relevant, the native search results on YouTube, Reddit, LinkedIn, X, TikTok, Medium, Quora, or another surface. Record dated evidence rather than assuming a platform ranks because it did in someone else’s example.

For each surface save:

- whether it appears in the ordinary SERP, video carousel, discussions/forums result, or answer-engine citations;
- native result format and apparent search intent;
- top useful results and their evidence/experience level;
- whether the brand can contribute legitimately under the platform’s rules;
- a distinct user value the new asset would add;
- the source URL or screenshot locator and capture date.

Keep answer-engine observations in the provider-specific citation ledger. A YouTube URL appearing in one answer or one SERP is not proof of stable ranking, traffic, or conversion.

## 3. Choose one primary and at most two supporting surfaces

Score each candidate from 0–2 on:

1. observed visibility for the exact query;
2. audience/intent fit;
3. ability to make a genuinely better native asset;
4. durable ownership or attribution;
5. measurable referral/conversion path;
6. production cost and repeatability.

Select the strongest surface, then at most two supporting surfaces. An owned page usually remains the evidence hub. A supporting video, post, or contribution must answer a platform-native need rather than repeat the page verbatim.

## 4. Build a proof-led native asset

### YouTube / searchable video

Use for demonstrations, comparisons, walkthroughs, tests, and questions where visual proof matters.

Require:

- an exact buyer-question title, not vague clickbait;
- the direct answer and fit boundary early;
- an on-screen product demonstration or first-hand evidence where possible;
- disclosed comparison criteria and material limitations;
- chapters and a reviewed transcript/captions;
- source links for material factual claims;
- a clear next step to the owned evidence or product page;
- disclosure of affiliate/sponsor relationships when applicable.

A video can complement the owned page and may become discoverable in YouTube, ordinary search, or answer engines. None of those outcomes is guaranteed.

### Native social post or short video

Adapt the same buyer problem into a genuinely native proof unit: one insight, demonstration, before/after, framework, or answer. Do not clone another creator’s script or duplicate the same file across every platform without adaptation. Social reach is a distribution hypothesis, not SEO proof.

### Search-led founder or expert answer series

For evidence-bank import, page ownership and an offline YouTube briefing packet, also load `references/question-research-and-youtube.md` and use `scripts/question_research.py`. This extends the same question bank and outcome ledger; it is not a competing distribution workflow.

Use this branch when verified customer questions can support a bounded series of useful native answers.

1. Build the question bank from dated evidence such as Search Console, site search, support, sales, customer interviews, or read-only public research. Record the exact question, locale, source, and capture date. Search volume alone does not prove social resonance.
2. Check the owned site first. Map every question to an existing or planned canonical answer and record any cannibalization risk. The native asset should complement the owned evidence hub, not replace it by default.
3. Pilot **3–10 questions**. A creator suggestion to make 10–30 videos is an example, not a quota or success condition. Expand only after the first cohort produces useful, platform-specific evidence.
4. Create a claim packet for each answer: direct answer, first-party proof or source, limitations, product-truth boundary, and the real founder/expert who can speak to it. Do not invent expertise or turn a company spokesperson into an independent reviewer.
5. Choose one primary surface and at most two supporting adaptations. Rewrite the hook, format, length, captions, proof display, and call to action for each surface. Do not post one unchanged asset everywhere.
6. Live-check the exact query before using LinkedIn Pulse, YouTube, Reddit, X, or another host as a search surface. A third-party domain ranking once is dated evidence, not permission to exploit host authority or a promise that the new asset will rank.
7. Keep ordinary-search visibility, native reach, referrals, named-provider answer mentions/citations, leads, and conversions separate. Use `UNVERIFIED` when a provider, prompt version, citation, or outcome was not observed.
8. Copy `assets/search-led-expert-answer-map.csv` into the project workspace. Publication on every external surface remains separately approval-gated.

### Independent editorial/community surface

Contribute only when the participation is authentic, useful, and permitted. Answer the user’s question first; link only when the destination materially helps. Disclose commercial relationships. Route legitimate editorial pitches to `workflows/authority-and-links.md`.

Do not create disposable accounts, evade moderation, seed fake reviews, impersonate customers, or post affiliate links into communities as if they were neutral recommendations.

## 5. Connect the journey without laundering claims

Create one map:

`query → surface/result → native asset → disclosed CTA/link → owned page or offer → measured outcome`

For each hop record the evidence source and metric contract. Keep these separate:

- search impressions, clicks, and positions;
- native-platform views, watch time, engagement, and profile/link clicks;
- answer-engine mentions/citations;
- referral sessions;
- leads, trials, transactions, and revenue;
- affiliate commission or sponsorship revenue.

Use real tracking parameters or platform attribution where available. `not_available` and `blocked` are valid values. Never estimate impressions, CTR, conversions, commission, or revenue from views or anecdotes.

## 6. Run a bounded test

For one query cluster:

1. capture the dated surface map;
2. produce the canonical owned brief or record the existing page;
3. brief one primary native asset and no more than two supporting adaptations;
4. define a 30/60/90-day measurement window appropriate to discovery and indexing;
5. record publishing as separately approval-gated;
6. compare actual visibility, engagement, referrals, and conversions by surface;
7. keep, revise, or stop the surface based on evidence.

Do not call the model “passive.” Content requires production, maintenance, disclosure, moderation, and attribution work.

## Output contract

Suggested artifact: `research/<date>_<query-slug>-distribution-map.json`.

```json
{
  "captured_at": "YYYY-MM-DD",
  "query": "...",
  "locale": "en-GB",
  "buyer_stage": "commercial_investigation",
  "owned_hub": {"url": "...", "status": "existing|briefed|not_available"},
  "surfaces": [
    {
      "name": "youtube",
      "observed_for_query": true,
      "evidence": "...",
      "native_intent": "comparison",
      "distinct_value": "first-hand product walkthrough",
      "score": 10,
      "role": "primary"
    }
  ],
  "journey": {
    "cta": "...",
    "destination": "...",
    "tracking": "..."
  },
  "metrics": {
    "search": "not_available",
    "native": "not_available",
    "referrals": "not_available",
    "conversions": "not_available",
    "revenue": "not_available"
  },
  "disclosures_required": [],
  "publication_status": "DRAFT",
  "limitations": ["surface observations are dated", "no ranking or revenue guarantee"]
}
```

## Source-quality and compliance note

A 2026 creator video claimed $328,000 from an affiliate website and recommended shifting commercial-intent distribution from blogging toward social/video/community platforms. The revenue, exit, passive-income, sponsorship, and third-party earnings claims were self-presented and were not independently verified for this playbook. The useful hypothesis is narrower: search demand can be served by multiple surfaces, and a searchable native asset can create an additional discovery path when live evidence supports it.

A separate 2026 creator video claimed that SEO, answer-engine optimization, and social had “totally converged,” that LinkedIn Pulse is among the easiest ways to rank for difficult terms, and that one search-led content unit can perform across social and answer engines. The source supplied no query set, comparison cohort, account history, publication sample, attribution window, or provider-specific citation evidence. The useful, narrower method is to derive a bounded expert-answer pilot from verified customer questions, live-check each candidate surface, adapt natively, and measure every surface separately. Do not attribute the claim to a Google update without direct update evidence.

For UK-facing work, commercial intent and affiliate relationships must be made clear; ASA/CAP guidance is the current primary reference. Platform and search-engine rules must be checked at execution time.

## Rejected tactics

- copying another creator’s scripts, videos, or account wholesale;
- “parasite SEO” pages whose main purpose is to exploit host authority without independent reader value;
- fake first-person recommendations or undisclosed affiliate links;
- warmed disposable accounts, ban evasion, comment spam, or mass posting;
- automated comment-to-DM capture without consent and platform compliance;
- publishing the same shallow asset everywhere;
- treating social views, answer-engine mentions, or rankings as revenue;
- quoting the source’s revenue/ROI claims as expected performance;
- claiming that a Google update caused SEO, AEO, and social to converge without direct evidence;
- treating a 10–30-video suggestion as a quota or one creator’s LinkedIn example as a universal ranking shortcut.

## Done when

The query and locale are fixed; live surface evidence is dated; one primary and at most two supporting surfaces are selected; every asset has distinct native value, a claim boundary, and a disclosure plan; the owned evidence hub remains clear; the journey and metrics stay separated; publication remains approval-gated; and no copied, deceptive, spammy, or ban-evasion tactic survives the plan. A search-led answer series also has a source-backed question bank, a 3–10-question pilot, an owned-page and cannibalization check, a real expert/proof packet, and one row per question and surface in `assets/search-led-expert-answer-map.csv`.


## Buyer-intent and entity-positioning review (Margatix source, 8 November 2026)

Use this optional review when a creator attributes rapid Google and AI visibility to exact-match domains, closely related wording and entity mapping. The [source assessment](../../audit-log/2026-11-08-aeo-positioning-and-lobehub.md) separates the anecdote from reusable work. This is answer-engine optimization (AEO), not a new ranking system.

### Check the missing mechanism, not the domain trick

1. Build a small buyer-query cluster from dated customer, Search Console or permitted public evidence. Record the buyer job, locale, decision stage and business fit. Reject a high-value keyword when the product cannot truthfully serve it.
2. Map each question to its current canonical owned page. Inspect actual page content and related pages before proposing a new comparison, alternatives or use-case page. Record overlap and cannibalization risk. Prefer improving an existing useful page over creating another near-duplicate domain or page.
3. State the entity clearly: real product/company name, official URL, audience, capabilities, limits, and verifiable relationships. Reconcile contradictory descriptions across owned pages and authorized profiles. Entity mapping means consistent facts and useful contextual links; it does not mean keyword stuffing, invented endorsements or schema links to unrelated entities.
4. Make the direct answer useful to a buyer: fit and non-fit cases, explicit comparison criteria, primary evidence, dated facts and a clear next step. Disclose vendor ownership, affiliate interests and sponsorship. A vendor-owned shortlist must not pose as independent consensus.
5. Capture ordinary Google/Bing results separately from each named answer engine. Save query or exact prompt, provider/surface, model if exposed, locale, date/time, session conditions, returned answer and actual cited URL. A brand mention is not a citation; one Google AI Overview is not evidence for all LLMs.
6. Review counter-explanations: query novelty/competition, prior domain history, existing authority, content quality, indexing lag, localization, personalization and other simultaneous changes. Exact-match wording alone is not causal proof.

### Prepare one controlled, approval-gated test

Use `assets/aeo-positioning-review.json` as an empty research template. Select one existing page cluster and, where feasible, a comparable unchanged cluster. Pre-register the hypothesis, proposed change, checks, baseline window, review window, success criterion and stop condition. Dates are project decisions, not a promised ten-day result. Preserve page/crawl snapshots and change logs; record changes in the control cluster too. Do not call a simple before/after comparison causal when its controls or attribution are missing.

Measure ordinary-search impressions/clicks/positions, provider-specific mentions/citations, referral sessions, qualified leads and realized revenue as separate outcomes. An acquisition offer is not revenue, a signed deal or proceeds. Missing data stays `NOT_MEASURED`, not zero. Keep costs and failed observations visible. Read-only evidence collection is distinct from publication: page changes, domain purchases, account creation and external publishing require their own approval. This template starts `RESEARCH_ONLY_NOT_APPROVED`; it starts no job or live test.

### Source boundary

Margatix reported number-one Google/LLM positioning in ten days and a seven-figure acquisition offer. The supplied image shows the query “best ai data labs”, a highlighted Google AI Overview mention of Zeton and an ordinary bestaidatalabs.com result. It is a source-supplied screenshot, not an independently reproduced rank check; it supplies no full query panel, controlled comparison, complete citation set or verified transaction evidence. The visible Overview source cards include other sites, so a mention cannot be equated with that exact-match domain being cited. No current-site defect is established by this example.

Google's [AI features guidance](https://developers.google.com/search/docs/appearance/ai-features) says normal SEO fundamentals apply; no special AI schema or machine-readable file is required for eligibility. Its [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) remain the boundary for doorway pages, scaled-content abuse and manipulative links. Do not create exact-match-domain networks, fake independent recommendation sites or thin MCP repositories as a visibility shortcut. Existing `maintenance/cross-platform-ai-citation-loop.md` and `foundations/google-generative-ai-search-official.md` remain the measurement and official-guidance owners.
## Viral reach versus paid demand — source comparison

Before using social-view/app-revenue screenshots to choose a niche or forecast a native
asset, run the “Viral-content / app-market comparability gate” in
[finding-and-validating-niches.md](../research/finding-and-validating-niches.md) and fill
`assets/content-to-demand-comparison.json`. Match app identity, geography, period, currency
and revenue basis; count social posts/overlap; separate views, visits, installs, activation,
paid users and retention. The four-post David/Julia/Jah source review preserves claims and
visual samples without turning an unavailable audio transcript into psychology advice.
Existing proof-led assets and bounded pilots already cover the general tactic; do not clone
that workflow or invent backlink opportunities from these posts.
