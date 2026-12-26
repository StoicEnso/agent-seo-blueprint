---
title: Domain and URL Migration
area: maintenance
operational_addition: true
source_scope: Search-engine migration tools and timing change; verify Search Console behaviour at execution time
official_source: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
field_lead: https://github.com/Illyism/seo-skills (domain-migration, commit 805c9c8)
---

# Domain and URL Migration

Use this for a domain rebrand, a subdomain-to-subfolder merge, an HTTP-to-HTTPS move, or a blog URL restructure. The goal is one hop per old URL to one live new URL, with no chain, no loop and no soft 404.

## Phase 0: freeze and inventory

1. Freeze content changes for the migration window. A migration plus a redesign is two variables and one unfixable incident.
2. Export every URL that received traffic or links in the last 16 months: Search Console pages, analytics landing pages, sitemap entries, and the crawl export.
3. Record the count per template: home, category, product, post, tag, pagination, search, attachment, feed.
4. Confirm the destination exists and renders before any redirect ships. A redirect to a 404 is worse than the old page.

## Phase 1: build the map

Create `seo/redirect-map.csv` with columns `old_path,new_path,status,reason,owner,verified_at`.

Rules:

- One hop. A to B to C fails; map A directly to C.
- Path-level, not domain-level, unless the whole site moves with identical paths.
- Preserve query strings only where they change content. Strip tracking parameters.
- Retire genuinely dead pages with `410`, not a redirect to the homepage. Homepage redirects are soft 404s and waste crawl budget.
- Never redirect a page to a different topic to keep its links. That is a bait switch and it loses the link value anyway.

## Phase 2: ship and verify

1. Ship redirects at the edge or server level, before any DNS change where possible.
2. Verify with `python3 scripts/verify_redirect_map.py seo/redirect-map.csv --base https://<old-host>`: it requests every old URL without following redirects, checks the `Location` matches the map, follows exactly one hop, and fails on dead ends, chains, loops and unexpected 200s.
3. Fail the batch on: any 3xx chain longer than one hop, any final 404 or 5xx, any redirect to an unrelated topic, any loop.
4. Update canonical tags, internal links, sitemap entries, `robots.txt` sitemap line, hreflang, Open Graph URLs, and structured data `url` fields in the same release.
5. Keep the redirects in place for at least 12 months. Removing them early loses accumulated signals.

## Phase 3: search-engine actions

- Add the new property in Search Console and verify ownership before launch.
- Use the Change of Address tool only for a genuine site move, and only after the redirects are live.
- Submit the new sitemap; keep the old one reachable until the move settles.
- Do not submit a removal request for the old URLs. That removes the redirects from the index and wastes the move.

## Phase 4: watch

Track for 8 weeks, weekly, in `seo/migration-report.md`:

- indexed page count on the new host,
- impressions and clicks on both properties,
- 404 volume from the old host,
- top landing pages before versus after,
- crawl errors and redirect chains found in the crawl export.

A dip in the first two weeks is normal. A dip that deepens after week four is not, and the fix is diagnosis, not more redirects.

## Evidence rules

- Report measured status codes and counts. Never estimate "link equity retained".
- Never promise ranking recovery timing. Search engines do not publish one.
- Do not run a migration without a rollback: keep the old host serving the redirect map, and keep DNS TTL low for the window.
- Do not combine a migration with a CMS change, a redesign or a URL slug rewrite. One change per window.
