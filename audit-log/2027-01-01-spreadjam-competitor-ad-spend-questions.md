# SpreadJam: competitor ad-spend question mining for AEO — 1 January 2027

## Request, source and placement

Ihusan Telegram 44788 (1 January 2027 09:40 GMT) sent the link with "Sav raw and add to ppaybooks in the agent seo repo and see if we can reconsile too".

Source: jam (@spreadjam), 1 January 2027 04:21 UTC. At capture 1 January 2027 09:40 GMT: 6,737 views, 85 likes, 158 bookmarks, 3 reposts, 4 replies, 0 quotes. Author: 11,221 followers; bio "the best aeo tool" and an open-source repo link (github.com/wespreadjam). No media.

Placed in the full skill: raw post `raw-posts/2027-01-01-spreadjam-competitor-ad-spend-questions.md` (plus a raw-posts README line), new playbook `references/playbooks/research/competitor-ad-spend-questions.md`, a pointer from `references/aeo-competitor-reverse-engineering.md`, one `SKILL.md` route row, this audit log and a source note. No workflow, script or schedule.

In the small skill: the same playbook, pointer, SKILL.md row, audit log and source note. `raw-posts/` stays in the full repo only.

## What was checked

- Post text and metadata via fxtwitter, 1 January 2027 09:40 GMT.
- The prompt is quoted verbatim in the raw post and the playbook.
- The method uses Semrush's paid-search view; no account was opened and no query was run.
- No page behind the claim was cited in the post, so there was nothing external to fetch.

## Reconciliation with existing material

- `references/aeo-competitor-reverse-engineering.md` (22 December 2026, also SpreadJam) covers what to do after you have a question set: build the dataset, trace why competitors are recommended, route fixes and repeat. Its step 2 says "ask Opus for 50–100 buyer questions" without saying where the questions come from.
- This post fills that front end: pick the questions from competitors' paid-search spend and use a specific prompt. The new playbook links back to the five-step workflow and uses `workflows/ai-answer-visibility-loop.md` for the panel and records. No duplicate tracker and no conflict.
- `references/playbooks/research/competitor-research.md` covers organic competitor research (domain/page authority, organic keywords) — not paid search or AI answers. The new playbook links to it as related.
- The full repo has `raw-posts/`; the public repo does not carry that folder. The public repo's main is still the 26 December sync commit and does not include later reference additions; the new files are mirrored there in a separate PR. The playbook text is additive in both.

## Not verified

- That competitors' six-month paid search spend predicts AI question value or customer acquisition.
- Any claim that ChatGPT will "send free customers".
- That 100 generated questions are complete, unbiased or well grouped.
- The seven listed benefits (which competitors AI recommends, invisible segments, influencing websites, worthwhile searches) — they are what to look for, not results.
- Semrush data accuracy, cost, licence terms for model input, and personal data in ad data.

## Limits recorded

- Practitioner method with no published data or example output.
- Author sells an AEO tool and runs an open-source project; the post is also promotion.
- Paid search is a proxy for commercial intent; it does not prove buyers ask AI the same question or that an AI answer converts.
- The question set is a shortlist. Validate it against real pages, use cases and customers before investing.

## Disposition

Add the raw post, playbook, pointer, SKILL.md row, source note and this audit log; mirror the shareable files to the public repo in its own PR. No outreach, accounts, installs, spend or publication.
