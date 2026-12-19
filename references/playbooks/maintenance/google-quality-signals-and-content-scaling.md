---
title: Google Quality Signals and Content-Scaling Guardrails
area: maintenance
operational_addition: true
source_scope: Dated practitioner observation (December 2026); reported conditions are heuristics, not Google-published ranking factors
field_input: https://x.com/foley_seo/status/2134275654195544421
---

# Google Quality Signals and Content-Scaling Guardrails

Use this when someone plans to scale AI-assisted, programmatic or auto-published content, or when a site has lost visibility and part of the question is whether content volume and thin trust signals are contributing. It turns a practitioner checklist into a read-only review and a scale / hold / prune decision. It cannot confirm a Google penalty and does not predict rankings.

## What the source reports

Daniel Foley Carter (@foley_seo) posted "They fucked up, so here's a lesson you can learn (without losing all your traffic)" on 19 December 2026 (46 likes, 128 bookmarks at save). His 12 rules:

1. Google is going after sites with low authority and high content output.
2. Google either does not index or deindexes content where more than one of these is true: no or low authority domain; no or low link volumes; majority of links are spam; domains are young or have low history; fast content growth; content appears low effort; content has full AI watermarking; separate content for LLMs; E-E-A-T appears faked; content has poor user engagement; no identifiable brand; low site quality score.
3. Sites that gain visibility quickly through unsustainable methods are more likely to be flagged for manual review.
4. Do not auto-publish content at scale.
5. Do not deploy AI-only content.
6. Build domain trust and authority before increasing content output.
7. Delete content that is dead or never ranked.
8. Non-indexed page reasons in Google can be telling about the quality of the domain/content.
9. Good content is not always helpful content; helpfulness is determined by user behaviour.
10. Do not fake authorship or try to fake being an authority.
11. Do not let AI produce and deploy the content; keep a human in the loop for humanisation, which reduces AI watermarking or can eliminate it.
12. Brand and links come first; content output should be gradual until trust is established.

The post adds that the biggest mistake he sees is people buying domains and plugging in automations to publish at scale, then getting hit after a core update; he reports more manual actions this year than any previous year.

The attached screenshot is a mobile Search Console-style dashboard from app.seo-stack.io for a UK/English property: 340.92K total clicks, 26.14M impressions, daily clicks spiking near 2,500 then collapsing to near zero after the point labelled 6/12/26. It shows one property's curve; it does not show the property name, manual action, or cause.

## Procedure

1. **Fix the scope and the question first.** Write the site/property, URL sample or cohort, locale, audit date, and the change being discussed. If impressions dropped, run `workflows/search-impression-drop.md` first to verify the data and rule out tracking, crawl, migration and enforcement causes. A core-update date alone is not proof of a quality problem.
2. **Score each reported condition from live evidence.** Complete the table in `audits/<date>_quality-signals-review.csv` with `condition,status,evidence,source,date,action,owner`. Use `yes`, `no` or `unclear`; keep `unclear` unresolved in the summary rather than turning it into a numeric score.
   - Authority/links: use Ahrefs (or another named source with the date) for domain/URL authority, referring-domain volume, spam share. Sample domains and record what you saw.
   - Domain history: age and prior use; note recently bought or expired domains.
   - Content growth: pages published per week against prior months and against referring-domain/brand growth. Use the CMS publish log or sitemap lastmod carefully (lastmod is not proof of publication date).
   - Content quality: sample 10–20 priority URLs. Is there original data, first-hand experience, evidence, a named author, real credentials? Are pages near-duplicates or thin templates?
   - AI use: what did the operator disclose? Is there a human review or editing record? Are there visible AI markers?
   - LLM-specific pages: `/llms.txt`, `/for-llms/`, or separate bot-only content that differs from what users see. Treat these as a separate check; record URLs.
   - E-E-A-T: author pages with verifiable identity, credentials and real bylines; do not fake them.
   - Engagement: GA4 engagement rate, bounce/return behaviour if available, GSC data. Record the window; a single number is not a verdict.
   - Brand: brand name visible, site navigation, about/contact, branded search demand. "No identifiable brand" is a judgment — write the evidence.
   - Site quality: if a third-party "quality score" or Page Indexing report message is cited, capture the tool, date and message. Do not call a third-party score Google's own.
3. **Hold any growth action while the review is open.** Pause new mass publishing, programmatic rollouts, domain purchases, AI-only drafts and purchased links. This is a review, not a permanent ban; an owner-approved pilot with a small cohort is still possible.
4. **Look at Google's own reports.** Manual Actions and Security Issues in GSC; Page Indexing report reasons (for example, Crawled — currently not indexed, Discovered — currently not indexed, Excluded by noindex, soft 404s); URL Inspection for a small sample. A single reason never proves a penalty: `noindex` is deliberate, a robots.txt block is access, and "crawled, not indexed" can be a quality signal or a capacity decision.
5. **Make the call: scale, hold or prune.**

| Findings | Decision |
|---|---|
| New or low-authority site planning to publish hundreds of AI/programmatic pages | Hold. Build brand, links and a small set of genuinely useful pages first. |
| More than one condition `yes`, or several important `unclear` | Hold scaling. Fix the specific evidence gap before adding pages. |
| AI-only or auto-published content with no human review | Pause publishing; add human review and first-hand value where the pages claim it. Do not just run text through a "humaniser" to hide the model. |
| Rapid traffic growth from bought domains + automated publishing | Treat as fragile; plan pruning and relaunch on a real brand and audience, or stop. Expect update risk. |
| Non-indexed pages | Read the exact GSC reason; route access problems to `workflows/technical-seo-maintenance.md`; use this playbook for quality/content questions. Do not bulk-resubmit. |
| Dead pages or pages that never ranked | Candidate for pruning/consolidation; list URLs and redirects and get explicit approval before deleting. |
| Confirmed update coincides with a drop | Treat as a helpfulness/quality review trigger, not proof of a penalty. Audit the sample and improve real value. |

6. **Remediate only what the evidence supports.** Prune or consolidate pages with no use; rewrite thin pages with original evidence and first-hand detail; show a real author and how the content was reviewed; add useful internal links; stop automatic publishing. Do not fabricate authors, credentials, reviews, or make edits only to hide AI use. Follow any applicable disclosure rules.
7. **Measure after 28/56 days.** Compare indexed and clicked cohorts, not only sitewide totals. Keep the pre-change review alongside `workflows/monitoring.md` and `references/playbooks/maintenance/content-opportunity-audit-and-measurement.md`.

## Review CSV fields

`site_or_cohort,url_sample,condition,status,evidence,source,date,action,owner`

One row per condition; for a URL-level sample, add the URL. Save under `audits/<date>_quality-signals-review.csv`.

## Limits and cautions

- This is one practitioner's list of reported patterns (19 Dec 2026), not Google documentation. "More than one condition" is his heuristic; no weights or thresholds are published.
- The screenshot is one cropped dashboard, property unnamed. It does not prove the update or manual action caused the cliff; the workflow's technical and enforcement checks come first.
- Conditions overlap: authority, links, brand and quality score can share causes. Counts are not a scoring model.
- Official sources for what Google actually documents: Google Search Central's spam policies, including scaled content abuse, site reputation abuse and link spam; the Search Console Page Indexing report; and the Manual Actions report. Link those when recommending policy-level changes.
- "Human in the loop" is an accuracy/accountability control, not just a way to strip model signals. Use real review, and never use it to mislead readers about authorship.
- No action in this playbook is an excuse to buy domains or links, cloak pages for LLMs, or fabricate E-E-A-T.

**Related.** [[navigating-google-updates]], [[keyword-intent-evolution]], [[staying-ahead-with-backlinks]], [[measuring-seo-results]], [[content-opportunity-audit-and-measurement]], [[programmatic-seo]], [[content-what-not-to-do]], [[eeat-framework]], [[agent-article-production-qa]]
