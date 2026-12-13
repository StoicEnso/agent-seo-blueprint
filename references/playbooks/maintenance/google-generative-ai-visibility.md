# Google Generative AI Visibility: Measurement and Response

## Purpose

Use Google Search Console's **Generative AI performance report** to measure how pages receive impressions and clicks in Google AI Overviews and AI Mode, then route evidence-backed follow-up work. This is a Google-only visibility workflow; it does not measure ChatGPT, Claude, Perplexity, Grok, conversions, or revenue.

Official references (verify again at execution time because rollout and fields can change):

- 1 December 2026 rollout: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights

- Google AI optimization guide: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Generative AI performance report: https://support.google.com/webmasters/answer/16984139
- Search generative AI inclusion control: https://support.google.com/webmasters/answer/16908024
- Direct report: https://search.google.com/search-console/performance/search-analytics/ai

## Evidence contract

Record the property, retrieval date, report date range, dimension, filters, and whether the newest data is preliminary. Treat every export as a snapshot, not proof of causality.

### Performance reports: Search and Discover

Google announced clicks and average click-through rate (CTR) alongside impressions for the dedicated Search and Discover generative AI reports on 1 December 2026. Capture only fields visible on the exact property. For Search, the report covers AI Overviews and AI Mode together; the documented dimensions are final linked page URL, country, date (Pacific Time), and device. Keep Discover in its separate report and use only its exposed dimensions. Use the report's CTR, or compute clicks divided by impressions only for the same scope with a nonzero denominator. Do not mix ordinary Search clicks with AI impressions or average row CTRs to create a chart total. Search totals and dedicated Search AI totals overlap; do not add them. Do not infer individual queries, position, feature-level splits, conversions, or revenue. Keep legacy impression-only captures valid; missing clicks or CTR are not zero.

### Insights: query groups and impression-share bands

In Search Console Insights, read the **Generative AI features** card separately from **All search results**. Record its window, group label, trend bucket, impressions, and exact share range if shown. Groups are semantic clusters, not exact queries or provider fan-out traces. Impression share is the fraction of Google Search generative AI responses for the group that included at least one link to the property. Google shows five ranges (`0–20%`, `20–40%`, `40–60%`, `60–80%`, `80–100%`) for groups with **more than 100 impressions**. Do not turn a band into a point estimate, search volume, or competitor market share. Do not attach report-wide clicks or CTR to a group. The card is rolling out to a subset of properties; do not treat a missing card or band as zero.

### Platform properties and grouped overview

For already verified YouTube, Instagram, TikTok and X platform properties, check the Google AI performance reports and the rollout-dependent Insights card. This is Google discovery of platform content, not native platform analytics. Property groups are automatically created during the gradual rollout for at least two related verified properties, including at least one platform property. Record the actual group and member list. Keep the **Total performance on Google Search** panel (Search results, Discover and Google News) separate from the **Search generative AI features** panel (clicks, impressions and per-property contributions). Do not add a group total to member totals or assume missing properties contribute zero. Do not add properties or change ownership during a read-only check.

## Collection workflow

1. Confirm the exact property (Domain vs URL-prefix vs platform), date range, report and filters. Check Search performance, Discover performance, Insights and property-group overview independently where relevant. Use the UI or a user-supplied export. For performance data only, the [Search Analytics API](../../integrations/gsc.md) supports `"scope": "generativeAi"`. Keep Insights cards separate from API results.
2. Record `available`, `not_available`, `blocked` or `not_checked` per view. Capture only what is shown, note truncation/preliminary data and keep chart totals separate from dimension rows (property vs page aggregation can differ; up to 1,000 table rows). Keep a raw screenshot/export locator internally and note retrieval time.
3. Save the existing `monitoring/<date>_google-ai-visibility.json` snapshot. The legacy `site`, `retrieved_at`, `period`, `surface`, `metrics`, `dimensions` and `limitations` fields stay valid. For newer data, add separate optional view records; label `status` and include exact period, property or group, surface, filters, evidence locator and limitations per record. Put Search/Discover clicks, impressions and report CTR under each performance view's `metrics`; keep query-group rows and group-member contributions in their own views. Omit unexposed metrics rather than filling zero. Do not change the ordinary GSC query/rank contract.
4. Compare matching property, surface, filters and complete periods; annotate launches or eligibility changes. Prioritize a valuable page with a verified visibility or click opportunity. Compare referrals and qualified outcomes separately; no causal or revenue claims from Search Console alone.

## Inclusion-control check

Search Console has a separate **Search generative AI control**. Record whether the property is included, excluded, or inheriting from a parent. The default is inclusion, but verify the live property.

Keep these controls distinct:

- Search generative AI control: eligibility for links/content in Google's Search generative AI features.
- `Google-Extended`: model-training control; it is not the Search inclusion control.
- `noindex`: removes a page from Google Search entirely.

Changing inclusion is a consequential owner decision. Audit and recommend; do not toggle it without explicit approval.

## Buying-journey coverage matrix

Classify each AI-visible canonical page by its actual role:

| Journey role | Examples |
|---|---|
| Problem/education | definitions, diagnosis, guides |
| Use case/industry | audience- or workflow-specific pages |
| Product/service | capability and product-detail pages |
| Pricing | transparent pricing and plan explanations |
| Comparison/alternative | evidence-grounded comparison pages |
| Objection/trust | methodology, security, limitations, policies |
| Case study/proof | first-party evidence and documented outcomes |
| Implementation | setup, integration, process, support |

Report coverage as observed—not as a quota. A missing role becomes a content opportunity only when user demand, business value, non-duplication, and SERP evidence justify a useful page.

## Diagnostic matrix

- **Report unavailable** → record rollout/access ambiguity; continue with normal SEO and observed SERP/source checks.
- **Impressions rising** → identify which canonical pages/countries/devices gained; correlate separately with ordinary GSC, analytics referrals, leads, and revenue.
- **Impressions concentrated on a few informational pages** → inspect whether valuable product/pricing/proof pages are indexable, useful, internally linked, and supported by genuine evidence.
- **Impressions low across the site** → check index/snippet eligibility, crawlability, content quality, entity clarity, authority, and whether priority pages satisfy real questions.
- **Impressions high but site traffic weak** → inspect reported AI clicks and CTR only if available on the same view. Otherwise leave AI CTR unknown. Check buyer usefulness and preserve separate ordinary Search, referral and conversion evidence.
- **Country/device gap** → verify localization, canonical/hreflang, mobile experience, and actual market demand before creating content.

## Official Google doctrine to preserve

Google says generative AI features are rooted in core Search ranking and quality systems and use retrieval/grounding plus query fan-out. Prioritize:

- indexed, snippet-eligible, crawlable pages;
- non-commodity, first-hand or expert content with inspectable evidence;
- clear technical structure and good page experience;
- useful images/video when they improve the page;
- accurate Merchant Center feeds and Google Business Profile data when applicable;
- authentic third-party corroboration.

Do **not** turn query fan-out into one thin page per phrase. Scaled pages made mainly to manipulate rankings or generative responses can violate spam policies.

## Myth-busting guardrails

For Google Search visibility, do not present any of these as requirements:

- `llms.txt` or other special AI text files;
- artificial content "chunking";
- rewriting solely for AI systems;
- special AI schema markup;
- manufactured mentions or paid authority placements.

`llms.txt` may still be a voluntary cross-platform documentation surface, and normal structured data may still support rich results. Label those separate purposes accurately; Google says neither is required for its generative AI Search features.

## Done when

A dated raw snapshot and short interpretation exist; report availability and limitations are explicit; inclusion-control state is recorded without changing it; page visibility is mapped to journey roles; every recommendation is tied to evidence; and Google-only data is not misrepresented as cross-platform AI visibility or business impact.
