# jam: competitor ad-spend question mining for AEO (source note)

- X post: https://x.com/spreadjam/status/2138852968531210257 — 1 January 2027 04:21 UTC, jam (@spreadjam; 11,221 followers at capture).
- Captured: 1 January 2027 09:40 GMT: 6,737 views, 85 likes, 158 bookmarks, 3 reposts, 4 replies, 0 quotes. No attached image or video.
- Claim review and reconciliation: [audit-log/2027-01-01-spreadjam-competitor-ad-spend-questions.md](../../audit-log/2027-01-01-spreadjam-competitor-ad-spend-questions.md).

## Summary

The post describes a way to pick the buyer questions for an AEO programme from competitors' paid search spend:

1. Take the five biggest competitors and enter their domains into Semrush.
2. Find the searches they pay to appear for on Google and keep the ones they have consistently paid for over the last six months.
3. Study the products, offers and landing pages behind those ads.
4. Give the data to Claude with a prompt that asks for the most commercially valuable use cases, recurring customer problems and purchase reasons, turned into 100 natural buyer questions, grouped by customer type and purchasing intent and prioritised by how consistently competitors advertise against the underlying searches.
5. Run those questions through ChatGPT, Gemini, Claude and Perplexity.
6. Read which competitors are recommended, which segments you are invisible to, which sites influence the answers and which searches to invest in first.

## What the post shows and does not show

- It is a method only: no brands, data, screenshots, spend figures, prompt outputs or before/after result.
- "which questions are actually worth ranking for" and "ChatGPT to send you free customers" are claims, not measurements.
- The author's bio sells spreadjam.com, an AEO tool, and links an open-source repo. The post does not disclose the commercial interest.
- It assumes access to paid search data and says nothing about licence terms for feeding that data to a model, or about consent and personal data.
- It does not say how to validate the generated questions before running them.

## Placement

New playbook [references/playbooks/research/competitor-ad-spend-questions.md](../playbooks/research/competitor-ad-spend-questions.md), one SKILL.md route row, a pointer from [aeo-competitor-reverse-engineering.md](../aeo-competitor-reverse-engineering.md), this source note and the audit log. It sits in front of the existing five-step competitor reverse-engineering workflow and uses the existing AI answer visibility loop; it is not a new tracker or workflow.
