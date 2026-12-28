# Ryan Darani: "tier your internal links" — source audit, 28 December 2026

## Request and placement

Ihusan Telegram 42837 (28 December 2026, 09:37 GMT) sent https://x.com/searchforryan/status/2136773531077599253 and asked to save it for internal links and ongoing work, make it the main ongoing internal-link path in full, save the post in full under raw posts in the agent-seo repo, give the Markdown, and raise PRs.

Placement: raw post at `raw-posts/2026-12-26-ryan-darani-internal-link-tiering.md` with the video and poster under `raw-posts/media/2026-12-26-ryan-darani-internal-link-tiering/`; method playbook at `references/playbooks/content/tiered-internal-link-programme.md`; new workflow `workflows/internal-link-tiering.md` as the main ongoing internal-link route; template `assets/internal-link-tiers.csv`; this audit log and a source note. Both repos (`agent-seo-blueprint`, `agent-seo-blueprint-full`).

## Source record

- Author: Ryan Darani (@SearchForRyan), 22,981 followers at capture.
- Published: Sat 26 December 2026, 10:38:03 UTC. Captured 28 December 2026, 09:39 GMT.
- Engagement at capture: 236,021 views, 1,170 likes, 3,912 bookmarks, 61 reposts, 57 replies, 15 quotes.
- Text: 1,588 characters, SHA-256 `f0410f73e1e8d9676773fe5374588bad6d7b0fa36e7e31c808b1d3fac8475dbe`.
- Media: one 14-second video (1920x1200), poster. Both downloaded and hashed (see the raw post file). Four frames read: an "Astra" dashboard for a demo "Billfold" site showing the tiered model and a contextual-link opportunities table.

## Claim checks

| Claim in the post | Check result |
|---|---|
| Search Console holds 16 months of data | Matches Google's documented performance-data retention (16 months). A data-window fact, not a tactic claim. |
| "Tier your internal links" improves rankings | No data, control, or measurement in the post. Google publishes no tier mechanism and no direction rule for internal links. Treated as a structured hypothesis. |
| "I've used this for 10+ years… 100x faster" | Author-reported, no evidence. Marked self-reported. |
| "Build links contextually using vector embeddings to achieve maximum semantic groups" | Embeddings measure semantic similarity; a similarity score is a review aid, not a ranking factor. Marked. |
| "Build backlinks at your tier 2 pages to really pass equity" | Plausible hypothesis; no measurement given. Routed through the existing approval-gated authority workflow. |
| "Monitor every 2 weeks and loop… until your traffic is climbing like nothing you've ever seen" | Cadence is a choice; the traffic claim is marketing. Recorded as unverified. |
| Tool names (Opus 5.6, Astra 6.3, Google MCP, Ahrefs MCP, Screaming Frog) | Author's stack; the skill uses its own scripts and integrations. |
| Video numbers (1.84M impressions, 86,480 clicks, 4.70% CTR, 2,162 sign-ups, "7.8% CVR", similarity 0.98) | Demo values in the author's own product UI. Not evidence of results. |

## What changed

- `raw-posts/` new directory: full verbatim post, video, poster, and README.
- `references/playbooks/content/tiered-internal-link-programme.md`: method, evidence boundary, tier model, loop, guardrails, fail conditions.
- `workflows/internal-link-tiering.md`: the 8-step recurring route with outputs and done condition.
- `assets/internal-link-tiers.csv`: tier map template.
- `SKILL.md`: main ongoing internal-link row plus knowledge-layer list entry.
- `references/primary-workflow-routing.md`: row pointing to the tiering workflow.
- `README.md`: workflow table row and runbook counts.
- Supporting pointers added to `internal-link-routing.md`, `internal-linking-optimisations.md`, `topic-architecture-and-internal-link-ledger.md`, `workflows/content-production.md` and `workflows/monitoring.md`.

## Limits recorded

- No site was crawled or edited; no GSC, Ahrefs or DataForSEO calls were made for this change.
- No claim of ranking or traffic lift. Tiers with missing conversion data must be marked provisional.
- The 14-day cadence is a review rhythm, not a timer; this change adds no schedule and no automation.
- "No verticalisation" applies to new links only; existing reader-useful links are not removed to satisfy it.

## Disposition

Ship as the main ongoing internal-link route. Run audit-only by default; any live page change needs editorial review and exact owner approval.
