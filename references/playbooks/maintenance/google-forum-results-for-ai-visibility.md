---
title: Google Forums Results for AI Visibility Research
area: maintenance
operational_addition: true
source_scope: Dated Google SERP observation (December 2026); forum presence is a research lead, not proof of an AI citation
field_input: https://www.reddit.com/r/whitespark/comments/1yidr7w/this_is_a_brilliant_tip_to_improve_your_ai/
---

# Google Forums Results for AI Visibility Research

Use this when an AI-search (GEO/AEO) audit or research task needs to find the forum and community threads that Google surfaces for a buyer prompt. It adds a discovery step to existing audits. It does not prove that a forum thread is cited by an answer engine, and it does not promise that participation will raise visibility.

## What it shows

Google's **Forums** tab restricts results to forum and discussion pages (Reddit, Facebook groups, Yelp, niche boards, Q&A sites, and similar). The same view can be opened with the URL parameter `&udm=18`:

`https://www.google.com/search?q=<query>&udm=18`

Example from the source: searching `denver plumbers` with `&udm=18` returned an r/Denver thread, a Facebook group post, Yelp listing pages, and a contractor page. Clicking the Forums tab gives the same list without editing the URL.

Availability can vary by country, device, and search surface. If neither the tab nor the parameter shows forum results, record `not_available` for that locale instead of assuming there are no forum discussions.

## Procedure

1. Start from the same bounded prompt set used for the audit (normally 10–20 buyer questions). Do not invent hundreds of prompts for this check.
2. Run each prompt in the target locale and open the **Forums** tab, or append `&udm=18` to the search URL in a browser. Record the date, locale, exact prompt, and the displayed results.
3. For each result, note the thread title, URL, platform (for example Reddit, Facebook, Yelp), the visible snippet, and any visible date or activity count.
4. Open the thread and check whether the brand, competitors, or neither are named. Record what the thread actually says, not only the SERP snippet.
5. Use the result as a research lead: what buyers ask, which brands are recommended, and where the brand is absent. Only recommend participating when the thread has a genuine unanswered question, the brand can add first-hand value, and the community rules allow it. Disclose affiliation.
6. Order opportunities by relevance, recency, and how active the thread is. Do not assign a citation weight or ranking score to a thread.

## Output

Save a dated table (CSV or `audits/<date>_forum-results.json`) with at least:

- prompt and locale, retrieval date;
- thread title, URL, platform, visible date or activity;
- brand mentioned (`yes`, `no`, `unclear`) and which brands the visible discussion names;
- gap or opportunity;
- recommended action: answer or participate, monitor only, ignore.

Keep this dataset separate from provider citation observations, Google Search Console impressions, and Cloudflare AEO evidence. It is a SERP snapshot for research, not an AI citation measurement.

## Limits and cautions

- The Forums tab shows what Google returned for that query at that moment in that locale and device context. It is not the corpus a model uses, and it does not show which sources an answer engine cited.
- One commenter on the source post shared client citation data in which forum links were a small share of cited links (Gemini 95 of 8,208; Google AI Overviews 49 of 2,654; Perplexity 20 of 6,178; ChatGPT 4 of 2,319; Claude 2 of 2,356). This is one unverified, undated comment dataset, not a benchmark. Do not present it as a general rule.
- Do not manufacture mentions, seed questions, use multiple accounts, buy votes, or post undisclosed promotional content. Those practices break community rules and Google's policies and are never recommended.
- A brand-name mention search such as `"brand_name" -site:brand.com` is a separate advanced-search query; record it as its own query, not as forum results.
- Google result layouts change without notice. Re-check at each audit.
- Posting or replying anywhere is an external action and needs the owner's exact approval.

## Source

- Reddit r/whitespark, [This is a brilliant tip to improve your AI visibility](https://www.reddit.com/r/whitespark/comments/1yidr7w/this_is_a_brilliant_tip_to_improve_your_ai/), u/darrenshaw_, 11 December 2026, citing Cyrus Shepard.
