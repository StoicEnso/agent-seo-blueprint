# Keyword cannibalization via Search Console (source note)

- X post 1: https://x.com/hridoyreh/status/2136396532882805024 — Hridoy Reh (@hridoyreh), 25 December 2026 09:40 UTC. Six steps and one image (GSC table screenshot, 1859×2378).
- X post 2: https://x.com/yaohongan2025/status/2136775026179461151 — 虹安 (@yaohongan2025), 26 December 2026 10:44 UTC, quotes Hridoy's post; Chinese text; no image.
- Captured: 27 December 2026 00:05 GMT. Stats: Hridoy 3,008 views, 30 likes, 3 reposts, 10 replies, 22 bookmarks; 虹安 600 views, 7 likes, 2 replies, 6 bookmarks.
- Claim review: [audit-log/2026-12-27-gsc-keyword-cannibalization.md](../../audit-log/2026-12-27-gsc-keyword-cannibalization.md).

## Summary

Hridoy's routine: use Search Console to find queries where your own pages compete, keep the page that gets more clicks, redirect the weaker page if it is redundant, strengthen internal links. 虹安 quotes it and adds how to get query + page data: the GSC query view's Pages tab for a few queries, or the Search API with dimensions query + page for many. A prompt lists queries with two or more pages and asks for clicks, position and an intent check before any change.

## Checks on 27 December 2026

- Google's Search Analytics API docs: dimensions[] accepts query and page; rowLimit 1–25,000 (default 1,000); startRow for paging.
- UI Pages-tab step from 虹安's post and Hridoy's screenshot; not tested live here.
- Hridoy's screenshot is a GSC table (74 rows), no site named.

## Limits

- Practitioner posts, no dataset or test.
- Only merge or redirect where pages answer the same question.
- No GSC or site change without the owner's approval.

## Image

- [01 — Hridoy Reh's GSC table screenshot](2026-12-27-gsc-keyword-cannibalization-01.jpg)
