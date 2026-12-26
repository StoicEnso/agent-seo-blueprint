---
title: AI Crawler Access and robots.txt
area: maintenance
operational_addition: true
source_scope: Crawler names and policies change; verify each named crawler against its provider's current documentation before editing a live robots.txt
official_source: https://developers.google.com/search/docs/crawling-indexing/robots/intro
field_lead: https://github.com/Illyism/seo-skills (block-ai-scrapers, commit 805c9c8)
---

# AI Crawler Access and robots.txt

Use this before any AI-visibility, GEO or AEO work. A crawler that is blocked cannot cite the site, and no amount of content or citation tracking repairs a block.

The most expensive failure is a default-deny file. A `Disallow: /` with a single `Allow: /` for Googlebot blocks Bingbot, every OpenAI crawler, Anthropic, Perplexity and the rest. Bing's index feeds ChatGPT search, Copilot and DuckDuckGo, so one file can remove the site from most AI answers while Google rankings look normal.

## Step 1: read the live file, do not assume it

1. Fetch `https://<host>/robots.txt` with a plain user agent and record the status code, body and `Last-Modified`.
2. Run `python3 scripts/robots_ai_crawler_check.py <host>` for a structured report. The script is read-only: one HTTP GET, no writes, no login.
3. Record the result in the workspace as `seo/robots-audit.json` with the capture timestamp.

A missing file (404) means everything is allowed. That is usually fine for public marketing sites, and it is not the same as a default-deny file.

## Step 2: classify the intent of each rule

Ask what the owner wants, not what a checklist says. Three postures are legitimate:

- **Open.** Public marketing site, allow all crawlers, keep admin and search paths disallowed.
- **Selective.** Allow answer-engine crawlers, block training-only crawlers. This is a business decision and must be written down with a date and an owner.
- **Closed.** Block everything. Only valid for private, staging or paid-content hosts, and it must be paired with authentication because robots.txt is advisory, not enforcement.

Never flip a posture silently. Record the previous posture, the new one, who approved it, and the date.

## Step 3: name the crawlers explicitly

Keep one group per purpose, with a comment. The exact tokens change over time, so treat this list as a starting point and verify each against its provider's documentation before shipping:

- Search and answer crawlers whose index feeds AI answers: `Googlebot`, `Bingbot`, `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `Claude-SearchBot`.
- Training crawlers, if the owner wants them blocked: `GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot`.
- Never block a crawler by user-agent string alone if the host also serves paid or private pages through the same domain.

## Step 4: check the enforcement layer

`robots.txt` does not block anything. Check the layer that does:

- CDN or WAF bot rules (Cloudflare, Fastly, Akamai). A WAF rule that challenges unknown bots will block answer crawlers even when robots.txt allows them.
- Server rules keyed on the absence of a cookie or a specific header.
- JavaScript-only rendering, which leaves an answer crawler with an empty page.

Report each layer separately. "Allowed in robots.txt" and "reachable in practice" are different claims.

## Step 5: verify from outside

1. Re-fetch `robots.txt` and confirm the body changed as intended.
2. Fetch the homepage with each crawler's user agent string and record status, `X-Robots-Tag`, and whether the main content appears in the raw HTML.
3. Check the XML sitemap is listed and returns 200.
4. Confirm no `noindex` meta tag or header contradicts the robots rules.

## Evidence rules

- Do not claim a traffic, ranking or citation effect from a robots change. Report the access state before and after, and nothing more.
- Do not describe a crawler's purpose from memory. Cite the provider documentation with a date.
- Do not remove a security rule to "let AI in" without the owner's explicit approval. Blocking bad bots and allowing answer crawlers are separate controls.
- Treat a WAF block as a finding, not a failure to fix without approval.

## Output

Write `seo/robots-audit.md` with: host, capture time, posture before and after, per-crawler access table, WAF and rendering findings, sitemap status, contradictions found, and the exact file content proposed. Link the JSON capture.
