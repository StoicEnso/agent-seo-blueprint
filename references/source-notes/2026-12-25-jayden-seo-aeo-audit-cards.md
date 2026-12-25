# Jayden: SEO and AEO audit cards (source note)

- X post: https://x.com/thejayden/status/2136184962495946886 — 24 December 2026 19:39:18 UTC, Jayden ⛩️ (@thejayden; 13,437 followers at capture). Text: "SEO and AEO people thank me later". Ten image cards, each marked "Checked December 24, 2026".
- Captured: 25 December 2026 12:17 GMT. Stats at capture: 59,663 views, 734 likes, 56 reposts, 20 replies.
- Claim review: [audit-log/2026-12-25-jayden-seo-aeo-audit-cards.md](../../audit-log/2026-12-25-jayden-seo-aeo-audit-cards.md).

## Summary

Ten audit cards for a local service business, each with an example, a "Why it matters" note, six "What to do" steps, three "Start today" checks and a "Use this card if…" line.

1. **Let AI crawlers in** — robots.txt and firewall rules. Sample allows OAI-SearchBot, PerplexityBot and Claude-SearchBot; decide separately on GPTBot and ClaudeBot (training); check Cloudflare; test with curl (200 vs 403). Card quotes about 24 hours for ChatGPT search and up to 24 hours for Perplexity to apply a robots.txt change.
2. **Readable without JS** — server-side rendering for AI crawlers. Vercel and MERJ, December 2024: crawlers from OpenAI, Anthropic and Perplexity do not render JavaScript; Googlebot does, unlike most AI bots. Open view-source or curl; server-render key content.
3. **Find buyer questions** — Search Console Queries (3 months), Google autocomplete, then ask ChatGPT and Perplexity; write full questions; map each to a page or mark it missing.
4. **Answer the question fast** — H1 is the topic or question; answer in the first sentences; descriptive section headings; tables for facts; be specific; keep pages updated.
5. **Add schema markup** — JSON-LD labels. Pick Organization, LocalBusiness or Article; mark up visible facts only; list profiles in `sameAs`; test in the Rich Results Test. JSON-LD is Google's recommended format; schema is optional and not needed for Google's generative AI features.
6. **Get mentioned off your site** — third-party lists, reviews and communities. Ask ChatGPT and Perplexity the buyer questions; list the cited sources; find where competitors are named but you are not; earn a place honestly; use the same brand name everywhere.
7. **Fix your local listing** — Google Business Profile. Ranking factors are relevance, distance and prominence; verify the profile, use the real business name, fill every detail, pick the right category, get and reply to reviews, add photos.
8. **Technical SEO basics** — indexing, sitemaps and internal links. A page must be indexed to appear in Google AI features; Search Console; sitemap limits of 50,000 URLs and 50 MB; URL Inspection; find noindex; real HTML links; descriptive link text.
9. **Track AI visits and citations** — GA4's AI Assistant channel (since May 2026), Bing Webmaster Tools AI Performance, a weekly prompt sheet, IndexNow (10,000 URLs per post), month-to-month comparison.
10. **Sell it as a service** — audit (access, raw HTML, indexing, citations), fixes (robots.txt, page structure, schema, listings), monthly report; do not promise rankings.

## Checks on 25 December 2026

- Confirmed: Vercel and MERJ, December 2024 — no major AI crawlers rendered JavaScript at test. Vercel's *The rise of the AI crawler* (6 February 2025) repeats the finding.
- Confirmed: Google's sitemap documentation states 50,000 URLs and 50 MB per sitemap; IndexNow's documentation states up to 10,000 URLs per post; GA4's AI Assistant channel was added around 13 May 2026 (secondary coverage).
- Not confirmed in this pass: the robots.txt propagation times; the Bing AI Performance blog detail; the GA4 launch date from Google's own page. Treat those as the card's readings.

## Limits

- A practitioner deck by one author; no dataset, sample or method. Sources are listed on each card.
- Google says schema is not required for AI features. Do not treat the cards as an AI ranking-factor list.
- The JavaScript rendering test is from December 2024 and covers the crawlers tested then; verify the actual site's raw HTML and crawler access.
- Check robots.txt and firewall from outside the network; CDN settings can differ from local tests.
- All fixes, listing changes, outreach, review requests and community posts need the owner's approval.

## Images

All ten cards are saved beside this note:

- [01 — Let AI crawlers in](2026-12-25-jayden-seo-aeo-audit-cards-01.jpg)
- [02 — Readable without JS](2026-12-25-jayden-seo-aeo-audit-cards-02.jpg)
- [03 — Find buyer questions](2026-12-25-jayden-seo-aeo-audit-cards-03.jpg)
- [04 — Answer the question fast](2026-12-25-jayden-seo-aeo-audit-cards-04.jpg)
- [05 — Add schema markup](2026-12-25-jayden-seo-aeo-audit-cards-05.jpg)
- [06 — Get mentioned off your site](2026-12-25-jayden-seo-aeo-audit-cards-06.jpg)
- [07 — Fix your local listing](2026-12-25-jayden-seo-aeo-audit-cards-07.jpg)
- [08 — Technical SEO basics](2026-12-25-jayden-seo-aeo-audit-cards-08.jpg)
- [09 — Track AI visits and citations](2026-12-25-jayden-seo-aeo-audit-cards-09.jpg)
- [10 — Sell it as a service](2026-12-25-jayden-seo-aeo-audit-cards-10.jpg)
