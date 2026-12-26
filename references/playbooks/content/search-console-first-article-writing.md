---
title: Search Console-first SEO article writing guide
area: content
---

# Search Console-first SEO article writing guide

Use for a requested new or refreshed article. Extend the [existing article QA playbook](agent-article-production-qa.md); do not replace its source packet, score, hard fails, revision cap or human review. Check what already answers the reader before drafting.

## 1. Map the reader’s question to an existing page

Record the topic, reader and task, target locale/language, live search-result intent and format, approved product facts and conversion URLs, prohibited claims, and style rules. For Google Search Console (GSC), record the property, finalized date range, search type, country/device filters, and export grain. Prefer query + page rows with clicks, impressions, CTR and average position. Label branded variants, other locales, and staging/test URLs separately when outside scope. Confirm the live canonical before consolidating URLs; don't strip parameters that change the content, market or language.

| Evidence | Decision |
|---|---|
| Live owned page answers the same task and is adequate | Keep it; do not draft a duplicate. |
| Live owned page serves the same intent but leaves a useful question unanswered | Refresh it. Record the matching URL, missing section, and any observed query–page evidence. |
| Existing result is adjacent but the proposed page solves a distinct task, fits the live results, and adds original value | Consider a new draft; document the distinct reader task and why the existing URL cannot serve it. |
| Property totals only, hidden/omitted rows, no authorized data, or ambiguous owned-page overlap | Record the limitation. Check the sitemap, content inventory and current search results manually. If material overlap is still unresolved, hold the new-URL recommendation. Missing rows are not proof of no overlap. |

An impression or a position band is a lead, not proof of overlapping intent. Match the live question and page role. Do not turn a late or missing export into zeroes, or attribute property-level data to a page.

## 2. Pick links for reader value, then check the evidence

Verify each destination is a live, intended owned URL. Use the rendered page, canonical and current destination content to check the reader need; a relevant product or conversion page can qualify through a verified inventory even if GSC has no row for it. Use naturally descriptive anchors, not repeated exact-match text. Drop links that do not help with the current task, and do not point to two interchangeable pages for one intent.

Use relevant near-ranking or high-impression/low-CTR query–page rows to order a review, not as a reason to add a link. CTR varies with query, position and result layout. There is no required link count, CTR threshold or ranking uplift. Log the section and anchor, verified target/canonical, reader reason, evidence type and reference, and when checked. On a GSC-backed row include the observed query and available metrics; on an inventory-only row write `GSC not available` instead of inventing metrics.

## 3. Write one useful answer and corroborate material claims

- Answer the main question early. For a how-to, show the steps before optional background. For a list, name the choices and real drawbacks. For a comparison, give a qualified verdict by buyer need. Use one useful opening, not a mandatory TL;DR plus a repeated answer. Only include FAQs that resolve real remaining questions.
- Use real query rows, customer questions or visible search results to find meaningful subquestions. Label inferred ideas as hypotheses. Keep same-intent questions on the best existing page. Do not treat a GSC query as observed Google AI fan-out or create a page for each supposed related query.
- State material facts in readable page text, with the primary source near the claim. Record a source passage or reproducible calculation, its date/scope, and an owner or trigger for freshness checks. Keep essential facts out of image-only or video-only content. Flag missing facts; do not invent anecdotes, test results, pricing or reviews. Distinguish truly free use from a free trial.
- Google’s AI Overviews start with relevant ranked results; its generative Search systems may run related searches and link to supporting pages. A page can support a subquestion even if it does not rank for the original wording. Indexed, snippet-eligible pages and clear evidence help eligibility and accurate representation, not guaranteed citation. Follow the [Google-only reference](../foundations/google-generative-ai-search-official.md); do not generalize to other assistants. Fix material errors when facts change, and do not change the page date for a cosmetic edit.

## 4. Return a review packet, not a live change

Return the page decision and evidence, Markdown draft or scoped refresh, title and description per project limits, internal link ledger, real asset requirements, claim packet and QA result. Use [the brief template](../../../assets/search-console-article-brief.md). Apply the existing QA hard fails and maximum two automated revisions. Use a human reviewer to verify expert input, claims and final fit; a second agent may find defects but cannot generate first-hand experience or approve publication. Do not publish, request indexing, change Search Console settings, or contact anyone from this guide.

## Sources and limits

- [Andrei Saioc’s article prompt](https://x.com/asaio87/status/2125847840463233341) and [QA follow-up](https://x.com/asaio87/status/2125876239818953062): practitioner suggestions. His screenshot is not evidence that the prompt doubles traffic or that its numerical cutoffs are ranking rules.
- [Ayush’s summary](https://x.com/_ayu5h/status/2125648777977753916): discovery lead. Use [Google Search Central’s attribution and factuality page](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) as authority for Google’s process.
- [Search Console Performance overview](https://support.google.com/webmasters/answer/7576553) and [dimensions and grouping](https://support.google.com/webmasters/answer/17011259): metric and data limits, not evidence of an article’s performance.
