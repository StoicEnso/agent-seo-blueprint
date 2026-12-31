# Romain Torres: Arcads AEO with Grok Bot — 31 December 2026

## Request, source and placement

Ihusan Telegram 44616 (31 December 2026, 21:53 GMT) sent https://x.com/rom1trs/status/2138649796969726243 and said: "add this post as is in the raw stuff and to aeo section and ongoing work in the agent seo blueprint repos".

Source: Romain Torres (@rom1trs), post 31 December 2026 14:53:40 UTC. At capture 31 December 2026 21:57 GMT: 8,002 views, 69 likes, 145 bookmarks, 1 repost, 16 replies. Author: 42,016 followers; bio says "Building arcads.ai — Make top performing ads with AI". One image (1200×1200 PNG): a line chart of Arcads' share of tracked AI answers, 17.7% on 1 Dec to 40.6% on 31 Dec, labelled "2.3× in 30 days".

Placement: verbatim raw post and image in the full repo at `raw-posts/2026-12-31-romain-torres-arcads-aeo-grok-bot.md`; a dated example section in `references/aeo-operations.md`; a pointer paragraph in `workflows/ai-answer-visibility-loop.md`; one `SKILL.md` route row; this audit log and a source note. In the small repo: the same reference section, workflow pointer, SKILL.md row, audit log and source note. No new workflow, script or schedule.

## What was checked

- Post text, author metadata and the single image via fxtwitter and direct download, then the image read.
- The post text is 658 characters; SHA-256 `53a290d3950f9e6f0d871e99f9d408d6c8391aa84d1461ad3dd7711fea062184`. Image SHA-256 `0d2b78718ae977568c1c927469fb3456239ba4efe628f62972afb4fb9dad4171`.
- The post has no link in its text. Its claims are first-party (the author works on Arcads) and sourced to Peec, a paid AI-visibility tracker (named in the image footer).

## Not verified

| Claim in the post | Check result |
|---|---|
| "Arcads went from 19.4% of tracked AI answers on Nov 20 to 40.6% today" | Author's own Peec view; no panel, prompt list, locale or account state shown. The image gives a different start: 17.7% on 1 Dec. |
| "it's 2x in 6 weeks" | 19.4→40.6 is 2.09×; 17.7→40.6 is 2.29×. Both are arithmetic on self-reported endpoints. |
| "tracks 350 prompts everyday in Peec (ChatGPT, Perplexity, AI Overviews)" | Peec is a third-party tracker. No prompt list or quota evidence. |
| "reads our Slack to find what to write about" | Internal-data access; no scope shown. |
| "writes articles to rank in LLMs … Claude + ChatGPT how-tos, MCP guides, model comparisons" | No article URLs, word counts, quality review or indexation data. |
| "On Dec 15 … started writing every hour, 3-4 articles each time" | 16 days at 24 rounds × 3–4 articles is about 1,150–1,540 articles; none shown. |
| "does my outreach to get Arcads in the best lists LLMs quote … I just approve the emails" | A human approval step is stated. No send log, reply rate or placement list. |
| "We went from 4th to #1 out of 44 brands, even above … Higgsfield" | No table, date window or definition of the 44 brands. |
| "Grok Bot" | Not defined; no product page, repo, screenshot or setup. |

## Limits recorded

- Self-reported practitioner account by someone who works on the product being promoted. The post has one promotional aim.
- Correlation, not cause: the visibility rise overlapped with a surge of articles from 15 Dec. No control, baseline detail or model-change note is given.
- "3–4 articles every hour" is a volume claim and a content-scaling risk under Google quality signals. It is not a cadence to copy.
- A bot reading Slack needs a scoped, owner-approved data rule. A bot sending email still needs exact approval, honest identity and a stop rule.
- The post has no link; there is no claimed tool, price or method document to verify.

## Disposition

Add the verbatim raw post and image (full repo), a dated example section in `references/aeo-operations.md`, a pointer in `workflows/ai-answer-visibility-loop.md`, one SKILL.md row, this audit log and a source note. The example maps to the existing prompt panel, content production, authority and monitoring routes. No workspace, panel, account, message, post, schedule or spend was created.
