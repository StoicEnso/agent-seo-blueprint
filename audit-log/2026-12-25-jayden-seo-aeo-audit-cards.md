# Jayden: SEO and AEO audit cards — 25 December 2026

## Request, source and placement

Ihusan Telegram 41989 (25 December 2026 12:15 GMT) sent [the post](https://x.com/thejayden/status/2136184962495946886). This continues the agent-seo-blueprint lane from 41454, 41307 and 41174: read the source, check what it claims, save it in the skill with limits, and raise PRs.

Source: Jayden ⛩️ (@thejayden; 13,437 followers at capture), X post 24 December 2026 19:39:18 UTC: "SEO and AEO people thank me later", with ten image cards. At capture 25 December 2026 12:17 GMT: 59,663 views, 734 likes, 56 reposts, 20 replies. No link, article or dataset. Each card is marked "Checked December 24, 2026"; sources are listed on the cards (OpenAI/Perplexity/Anthropic crawler docs, Vercel and MERJ, Google Search Console, Google Business Profile Help, Google Analytics Help, Bing AI Performance blog, IndexNow, SEO starter guide).

Placement: a new reference, `references/seo-aeo-audit-cards.md`, in the AEO lane. One route row in `SKILL.md`. It links the existing `workflows/site-audit.md`, `workflows/geo-audit.md`, `workflows/technical-seo-maintenance.md`, `workflows/monitoring.md` and, in the full repo, `references/playbooks/maintenance/ai-crawler-access-and-robots.md` with `scripts/robots_ai_crawler_check.py`. No new workflow, script or schedule.

## The ten cards

1. **Let AI crawlers in** (robots.txt and firewall rules): allow OAI-SearchBot, PerplexityBot, Claude-SearchBot; decide separately on GPTBot and ClaudeBot (training); check Cloudflare; test with curl, read 200 vs 403. Card quotes about 24 hours for ChatGPT search and up to 24 hours for Perplexity to apply a robots.txt change.
2. **Readable without JS** (server-side rendering): Vercel and MERJ study, December 2024, says OpenAI, Anthropic and Perplexity crawlers do not render JavaScript; Googlebot does, unlike most AI bots. Use view-source or curl; server-render key content.
3. **Find buyer questions**: Search Console Queries (3 months), Google autocomplete, full questions asked in ChatGPT and Perplexity; map questions to pages or mark missing.
4. **Answer the question fast**: H1 is the topic or question; answer in the first sentences; descriptive section headings; tables for facts; be specific; keep pages updated.
5. **Add schema markup**: JSON-LD Organization (name, url, logo, sameAs); visible facts only; test in Rich Results Test. Google recommends JSON-LD; optional, not needed for Google's generative AI features.
6. **Get mentioned off your site**: third-party lists, reviews, Reddit/Quora; list what AI cites, find competitors named but not you, earn a place honestly, use the same brand name everywhere.
7. **Fix your local listing**: Google Business Profile; relevance, distance, prominence; verify, real name, every detail, category, reviews and replies, photos.
8. **Technical SEO basics**: indexed pages matter for Google AI features; Search Console; sitemap (50,000 URLs, 50 MB); URL Inspection; noindex; real HTML links; descriptive link text.
9. **Track AI visits and citations**: GA4 AI Assistant channel (since May 2026); Bing Webmaster Tools AI Performance (citations, cited pages, grounding queries); "how did you hear about us?"; weekly prompt sheet; IndexNow (10,000 URLs per post); compare month to month.
10. **Sell it as a service**: audit (check access, raw HTML, indexing, citations), fixes (robots.txt, page structure, schema, listings), monthly report. Do not promise rankings.

## What the checks found

- **Confirmed on 25 December 2026:** a Vercel study with MERJ (December 2024) reports that no major AI crawlers rendered JavaScript at test; Vercel's blog post *The rise of the AI crawler* (6 February 2025) says none of the major AI crawlers currently render JavaScript. Google's sitemap documentation states the 50,000-URL and 50 MB limits. IndexNow's documentation says up to 10,000 URLs per post. GA4's AI Assistant channel exists and was added to the default channel group around 13 May 2026 (Search Engine Journal and others).
- **Not independently confirmed in this pass:** the exact robots.txt propagation times (about 24 hours for ChatGPT search, up to 24 hours for Perplexity); the Bing AI Performance blog (February 2026) detail; the "since May 2026" GA4 date beyond secondary coverage. Treat them as the card's readings, not as current facts.
- The cards are an audit checklist, not a study. No dataset, sample or test method is published. Several items are ordinary technical SEO and Google Business Profile hygiene; the deck's own "optional" labels (schema, IndexNow, llms.txt absent) keep that clear.

## Limits to carry into the reference

- A practitioner deck by one author; not Google documentation or peer-reviewed research.
- Google does not require schema for AI features; indexing and snippet eligibility are separate. Do not present the cards as an AI ranking-factor list.
- JS-rendering tests are from December 2024 and cover the crawlers tested then; verify the actual site's raw HTML and crawler access.
- robots.txt and firewall checks must be made from outside the network; CDN and firewall settings can differ from local tests.
- All fixes, listings changes, outreach, review asks and community posts remain approval-gated.

## Disposition

Add `references/seo-aeo-audit-cards.md` with the ten cards, evidence fields and guardrails; add one `SKILL.md` route row; add this audit log and the source note with all ten cards. Route to existing site-audit, geo-audit and technical maintenance workflows. Do not treat the deck as independent evidence.
