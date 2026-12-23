# Ilias Ism: The Social & SEO Study — 23 December 2026

## Request, source and placement

Ihusan Telegram 41182 (23 December 2026 19:49 GMT): save and raise the agent SEO PR for the X post; find where it fits.

Source: [Ilias Ism's post](https://x.com/illyism/status/2135582853371248691), 23 December 2026 03:46 UTC, linking the X Article [The Social & SEO Study: Do Social Profiles Help Google Rankings? (1.2M Pages & 267K Domains)](https://x.com/i/article/2135543630064693248). A cover image and four study charts are saved at `references/source-notes/2026-12-23-ilias-ism-social-seo-study-cover.jpg` and `-photo-1.jpg` to `-photo-4.jpg`.

Placement: `references/playbooks/content/eeat-framework.md`, under **Authoritativeness → signals to check**, where the existing checklist already asks whether the brand has consistent entity signals (social profiles, sameAs, schema). The study is about self-claimed social profiles as entity corroboration; it is not a new acquisition workflow or link-building tactic, so it gets one dated evidence note rather than a new playbook. The full repository also has `organization-entity-reconciliation.md` for exact-subject `sameAs` checks; its rules remain the gate.

## Claim

The post says: "You need to post on X, Instagram, Facebook, and YouTube every week for SEO." It says this was tested across "1.2M Google rankings, the 2026 Common Crawl link graph (267K domains), 2,786 live homepages, and 1,193 live YouTube channels".

The study's short answer: 2 to 3 real, corroborated social profiles correlate with about a 3-position lift; posting frequency and follower counts barely move the needle once authority is controlled; dead 404 social links and investing in the wrong platform hurt.

## What the study says it did

- 1,200,615 Google Top-100 ranking rows across 17,628 US search results, plus 651,062 rows on Google AI Overview SERPs.
- The 2026 Common Crawl domain link graph matched to 267,097 domains (1,122,633 Top-100 rows).
- 2,786 live-crawled business homepages across 347 US SERPs (43.9% indie sites with under 200 referring subnets); visible `<a href>` links separated from JSON-LD `sameAs`.
- Live profile checks: 1,193 YouTube channels (RSS upload timestamps and two-way backlink checks) and a 120-profile check on Instagram (58/60 verified) and X (60/60 verified).
- 4,084 multi-engine AI search queries (Google AI Overviews, Google AI Mode, Bing AI Mode, ChatGPT, Gemini) and 59 winners/losers from the December 2026 core update.
- Method: within-SERP fixed-effects regression controlling for query, backlink authority, Chrome user traffic, link-graph centrality, page type, URL depth, word count, freshness and HTML hygiene.

## Reported findings

- 0 to 2 or 3 social profiles: +3.31 and +3.27 positions after authority and HTML controls (1.12M Top-100 rows); 5 to 6 platforms: +1.47 and +1.17. The report says about 92% of the raw +8 gap is brand size.
- Indie domains (under 200 referring subnets) average +3.06 positions per platform; mega brands (2,000+ subnets) +0.08.
- Platform presence, Google Top-100: YouTube 92.9%, Reddit 66.3%, Facebook 55.8%, Instagram 26.5%, X 2.1% (0.29% in AI Overviews); ChatGPT citations: G2 6.9%, LinkedIn 5.6%, X 5.4%.
- Each additional corroborated platform adds +1.25 percentage points of Google AI Overview citations, the report says; LinkedIn +2.38 pp, YouTube +2.21 pp, Facebook +1.21 pp.
- YouTube channels updated in the last 90 days: +2.07 positions (n=801); dormant 90+ days: +2.24 (n=355); a dead 404 social link: -10.21 (n=25, p=0.03). Posting volume and subscriber count were not significant.
- Verified two-way links vs one-way: LinkedIn +6.0 vs +1.6; Pinterest +5.0 vs -1.2; TikTok +3.6 vs +0.2; Yelp +3.2 vs -1.6; G2 +2.6 vs -1.3; GitHub +2.5 vs +0.3.
- Visible `<a href>` social links: +0.72 positions per link; pages with visible links only and no `sameAs`: +3.65; each extra JSON-LD `sameAs` entry: -0.65. Sites linking to x.com: +1.04; legacy twitter.com: -1.39.
- December 2026 core update (n=59): social link count flat (+3.3 pp, not significant); "domain focus beat social stacks"; five of the authors' winners had zero homepage social links.

## What the evidence does not show

- No public dataset, regression table, query list, code or methodology file; the numbers are author-reported summaries in an X Article, not an independently replicated study.
- The design is observational. The author states that fixed effects and controls cannot separate social corroboration fully from unmeasured offline PR and brand strength.
- The author sells SEO services (SEORoast, MagicSpace SEO, AI SEO Tracker), and the article closes with a pitch and a five-step checklist. It is a marketing asset as well as a study.
- The five images are charts and a cover; none shows the underlying rows, confidence intervals or a raw query list.

## Live check (23 December 2026)

- The X post and X Article resolved through the public tweet endpoint: post created 23 December 2026 03:46:44 UTC; 12,898 views, 90 likes, 32 replies, 4 reposts, 220 bookmarks and 4 quotes at capture. The article title and body (120 blocks, four embedded charts and a cover) were retrieved.
- All five images downloaded (HTTP 200) and are kept beside the source note.
- No account, paid call, signup or publication.

## Disposition

Keep as a dated observational lead for the E-E-A-T entity-signal checklist, not as a ranking factor. Add a bounded paragraph to `references/playbooks/content/eeat-framework.md` under Authoritativeness. Do not change audit gates, checklists or guarantees; do not turn its checklist into a workflow. Existing `sameAs` production rules stay unchanged.
