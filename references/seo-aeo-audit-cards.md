# SEO and AEO audit cards: Jayden's 10-card field checklist

Source: [Jayden (@thejayden), 24 December 2026 X post](https://x.com/thejayden/status/2136184962495946886), "SEO and AEO people thank me later" — 10 image cards, each marked "Checked December 24, 2026". Capture: 25 December 2026, 59,663 views, 734 likes. See the [source note](source-notes/2026-12-25-jayden-seo-aeo-audit-cards.md) and the [claim review](../audit-log/2026-12-25-jayden-seo-aeo-audit-cards.md).

**What it is.** A 10-card audit checklist for a local service business. Each card has a sample, a "Why it matters" note, six "What to do" steps, a "Start today" list and a "Use this card if…" line. The cards cover crawler access, JavaScript rendering, buyer questions, page structure, schema, off-site mentions, the local listing, indexing, AI-visit tracking and selling the work as a service.

**When to use.**
- You need a first-pass SEO and AEO audit of a local service site using public checks and free tools.
- You want a plain-language way to show a business owner why AI answers do not cite them.
- You are scoping an audit, fix list and monthly report as a service.

**Do not use it to** promise citations, rich results or rankings; treat one AI answer as stable evidence; claim any card is a Google ranking requirement; publish, send outreach, request reviews or change a listing without the owner's approval. For Google's actual requirements, see the existing GEO and technical SEO guardrails in `SKILL.md`. For an in-repo crawler check, use `references/playbooks/maintenance/ai-crawler-access-and-robots.md` and `scripts/robots_ai_crawler_check.py` (full repo).

## The ten cards

### 01 — Let AI crawlers in

robots.txt and firewall rules.

- Sample `robots.txt`: allow `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`; `Disallow: /admin/`; also `User-agent: *` `Disallow: /admin/`.
- Test with `curl -sI -A "OAI-SearchBot" https://yourdomain.com/` → `HTTP/2 200` page loaded, `HTTP/2 403` blocked.
- Card quote: about 24 hours for ChatGPT search and up to 24 hours for Perplexity to apply a robots.txt change.
- **What to do:** open `yourdomain.com/robots.txt`; find Disallow lines under OAI-SearchBot, GPTBot, PerplexityBot, Claude-SearchBot or ClaudeBot; allow the search crawlers (OAI-SearchBot, PerplexityBot, Claude-SearchBot collect pages for AI search answers); decide separately on training crawlers (GPTBot and ClaudeBot collect pages for model training — blocking them does not opt out of search); check the firewall too (Cloudflare can block bots even when robots.txt allows); test the response and read the status code.
- **Start today:** search robots.txt for GPTBot and OAI-SearchBot; run the curl check on the homepage; ask the site admin whether the firewall blocks AI crawlers.

### 02 — Readable without JS

Server-side rendering for AI crawlers.

- Raw HTML loaded by JavaScript (`<div id="root"></div><script src="app.js"></script>`) shows an empty page to a crawler; server-rendered HTML contains `<h1>Austin plumber</h1><p>Open 24/7, from $89.</p>`.
- Vercel and MERJ study, December 2024: crawlers from OpenAI, Anthropic and Perplexity do not render JavaScript; Googlebot renders JavaScript, unlike most AI bots.
- **What to do:** open `view-source:` before the page URL (or curl the URL); search the source for the main price, service or answer; compare with the rendered screen; server-render key content (server-side rendering and static generation); keep JavaScript for extras (chat widgets, counters, animations); check again after the fix.
- **Start today:** open view-source on the most important page; search the source for the main offer or price; list every page where that text is missing.

### 03 — Find buyer questions

Search Console, autocomplete and AI answers.

- Question types: best ("best emergency plumber in Austin"); cost ("how much does a water heater cost"); nearme ("plumber near me open now"); compare ("tankless vs tank water heater").
- Search Console: Queries for 3 months; searches that showed your site. Autocomplete: suggestions Google shows as you type.
- **What to do:** open Performance → Search results → Queries tab; pick queries that start with how, what, best, cost or near me; type the service plus a space in Google for autocomplete; write full questions; ask each in ChatGPT and Perplexity and note cited sites; give each important question a page or mark it missing.
- **Start today:** list 10 Search Console queries; write 10 buyer questions in a spreadsheet; mark which questions have no page.

### 04 — Answer the question fast

Page structure that is easy to quote.

- Before/after: "Welcome to our website" with the answer at the bottom vs "Emergency plumber in Austin" with the direct answer directly underneath.
- One H1 (the main title), headings (they show what each section covers), updated (check old content and dates).
- **What to do:** make the H1 the topic or question; answer in the first sentences; split the page into sections with descriptive headings; use tables for prices, options and comparisons; be specific (name the product, place, price or time); check older pages and update changed facts, prices and dates.
- **Start today:** read the first two sentences of your main page; move the direct answer to the top if buried; turn one price or option list into a table.

### 05 — Add schema markup

JSON-LD labels for your pages.

- Example Organization JSON-LD: `@context`, `@type`, `name`, `url`, `logo`, `sameAs`.
- JSON-LD is one of three formats (Google recommends it); optional, not needed for Google's generative AI features.
- **What to do:** pick the type that fits the page (Organization, LocalBusiness, Article); write JSON-LD as a script block in the page head; mark up only facts visible on the page (Google flags hidden markup); list official profiles in `sameAs`; test the URL in Google's Rich Results Test and fix errors; keep expectations realistic — schema helps machines read facts, it does not guarantee rich results or AI citations.
- **Start today:** run the homepage through the Rich Results Test; check whether Organization markup already exists; list official profiles for `sameAs`.

### 06 — Get mentioned off your site

Third-party lists, reviews and communities.

- Example for "best emergency plumber in Austin": a local "best plumbers" list on a city blog (does not name you), a review-site listing (names you), a Reddit thread (does not), your own services page (does).
- **What to do:** ask buyer questions in ChatGPT and Perplexity; write down every cited source and mark the ones that name competitors; find gaps — lists, review sites and threads that name competitors but not you; earn a place honestly (send the site owner accurate facts; no fake reviews or planted mentions); help in communities (answer real questions on Reddit, Quora or niche forums where you know the topic); use the same brand name everywhere (site, profiles, listings).
- **Start today:** ask ChatGPT and Perplexity 5 buyer questions; list every cited site in a sheet; mark the cited pages that do not mention you.

### 07 — Fix your local listing

Google Business Profile and local SEO.

- Ranking factors: relevance (how well the profile matches the search), distance (how far the business is from the searcher), prominence (how well known the business is, including links and reviews).
- Card quote: no way to pay for a better rating; more reviews and positive ratings can help.
- **What to do:** verify the Business Profile; use the real business name as it appears on the storefront and website; fill every detail (address, hours including special hours, category, phone, website); pick the right category; get reviews from real customers and reply to them; add photos of work, team and location.
- **Start today:** find the business on Google Maps and open the profile; check name, hours, category, phone and website; reply to any unanswered reviews.

### 08 — Technical SEO basics

Indexing, sitemaps and internal links.

- Sitemap limits: 50,000 URLs per file; 50 MB largest file. A page must be indexed to appear in Google AI features.
- **What to do:** verify the site in Search Console; submit the sitemap (usually `/sitemap.xml`) in the Sitemaps report; inspect key pages in URL Inspection and use Test live URL after a fix; find pages blocked by `noindex` tags or robots.txt; link important pages with real HTML links (`href`); use descriptive link text.
- **Start today:** open the Page indexing report; submit the sitemap; run URL Inspection on the most important page.

### 09 — Track AI visits and citations

GA4, Bing Webmaster Tools and prompt checks.

- GA4 has an AI Assistant channel (since May 2026) for visits from AI assistants. Bing's AI Performance report shows citations and cited pages. IndexNow accepts 10,000 URLs per post.
- **What to do:** open Traffic acquisition in GA4 and find the AI Assistant channel; check Bing AI Performance for total citations, cited pages and grounding queries; add "How did you hear about us?" to a form or checkout; keep a weekly prompt sheet (same buyer questions in ChatGPT, Perplexity and Gemini, note who is cited); submit changed pages with IndexNow; compare month to month, not one day.
- **Start today:** find the AI Assistant channel in GA4; add the site to Bing Webmaster Tools; write 10 buyer questions in a sheet as the weekly check.

### 10 — Sell it as a service

Audit, fixes and a monthly report.

- Three parts: Audit (find the gaps with proof); Fix (access, pages, schema, listings); Report (monthly, same checks again).
- Example audit table: robots.txt allows OAI-SearchBot → blocked → remove the Disallow rule; main text in raw HTML → missing → server-render the page; cited for 10 buyer questions → 2 of 10 → rewrite pages, earn mentions.
- **What to do:** pick local businesses whose sites and listings are public; run the audit (robots.txt, firewall access, raw HTML, indexing, schema, Business Profile, citations); save proof for each finding (status code, raw HTML, screenshots of which sites the AI answers cited); show the owner the gaps and the competitors cited instead; agree the fixes; report monthly and do not promise rankings.
- **Start today:** audit one business site (crawler access and raw HTML); write down the three biggest gaps with proof; draft a short note to the owner.

## Evidence to record

- Per finding: URL, date/time, HTTP status, raw HTML sample, robots.txt line, screenshot, and the check that produced it.
- Per AI answer: question text, engine, surface, account state, locale, date/time, answer text, cited URLs in order, and state (cited / named / absent / not seen).
- Per Search Console query: query, date range, impressions, clicks, position.
- Per list or community: URL, writer, whether it names you, the brand order, and whether the page is a real editorial list versus an ad.
- Per fix: what changed, who approved it, date, and the before/after check.

## Limits and guardrails

- The deck is a practitioner checklist by Jayden (@thejayden), not Google documentation or a peer-reviewed study. Sources are named per card (OpenAI/Perplexity/Anthropic crawler docs, Vercel and MERJ, Google Search Console/Analytics/Business Profile docs, Bing AI Performance blog, IndexNow). Re-check live docs before acting; crawler names, limits and interfaces change.
- The "about 24 hours" and "up to 24 hours" robots.txt timings, sitemap limits, IndexNow 10,000-URL limit and "AI Assistant" channel dates were the card's readings on 24 December 2026. The Vercel/MERJ December 2024 finding and GA4's May 2026 channel were separately confirmed on 25 December 2026; other card figures were not independently tested.
- The 2024 crawler study covers the crawlers tested then; verify JS rendering with curl and view-source on the actual site. A raw-HTML check does not prove how any given AI engine will use the page.
- Google says schema is not required for its AI features, and says a page must be indexed and eligible for a snippet to appear in AI features. Do not turn these cards into an "AI ranking factor" list.
- Check from outside the network and past the CDN/firewall; local tests can differ.
- Any edit to robots.txt, firewall rules, markup, listings or page content needs the owner's approval. No review requests, community posts, outreach or paid placements without exact approval.

**Done when:** you have one dated check per card on the target site, the evidence for each gap, and a prioritized fix list with the recommended owner.
