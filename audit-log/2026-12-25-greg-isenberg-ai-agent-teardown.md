# Greg Isenberg: How to Reverse Engineer Anything with AI Agents — 25 December 2026

## Request, source and placement

Ihusan Telegram 42040 (25 December 2026 13:48 GMT) sent [the post](https://x.com/gregisenberg/status/2136204093592920465). This continues the agent-seo-blueprint lane from 41307, 41454, 41989 and 42039: read the source, check its claims, save it in the skill with limits, and raise PRs.

Source: Greg Isenberg (@gregisenberg; 809,837 followers at capture), X post 24 December 2026 20:55 UTC, "how to reverse engineer anything with AI agents", with 10 image pages from "A free textbook, 2027 edition". At capture 25 December 2026 01:56 GMT: 1,796 likes, 210 reposts, 250 replies, 99,289 views, 2,906 bookmarks. No quoted post or linked article. The author describes the book's chapters on its contents card: why this works now; two depths; setting up a teardown agent; the toolkit; taking apart one feature; taking apart content; taking apart a funnel; five prompts; what can be seen and what can't.

Placement: a new reference, `references/ai-agent-teardown.md`, for competitor research in the content-production and research lanes. One `SKILL.md` route row. It links `workflows/research-and-ideation.md`, `workflows/content-production.md`, `references/playbooks/research/competitor-research.md` and `references/primary-workflow-routing.md`. No new workflow, script or schedule.

## What the book says

- The argument: anything visible can be taken apart; "everything that CAN be reverse engineered WILL be reverse engineered"; the cost of understanding is falling to ~zero. Value shifts to what cannot be seen from outside (distribution, trust, security/licences, proprietary data, community, rights, know-how).
- REA (Reverse Engineer Anything) is the example: a free tool, first published April 2026, that connects a coding agent to expert inspection programs. Its README says it explains one feature at a time and does not recover source code or copy an app by itself.
- Two depths: (1) look at public screens, pricing, ads, emails, posts, reviews — what they sell, to whom and in what order; (2) use the product as a paying customer — how one feature behaves step by step. The book skips opening an app's own files.
- A teardown folder (`target.md`, `evidence/`, `findings.md`, `spec.md`, `ours.md`) with three rules: every finding names its source; label guesses seen/inferred/unknown; never carry code, text, icons or design.
- Toolkit as of December 2026: Playwright MCP, Chrome DevTools MCP, Firecrawl MCP, Meta Ad Library / Google Ads Transparency Center / TikTok Creative Center, Wayback Machine, Whisper, and a user-written skill file.
- One-feature teardown: label findings SEEN / INFERRED / UNKNOWN; write a plain spec; build from the spec in a clean-room session that never sees the original.
- Content teardown: 20 outlier posts at 5× the account's usual views; record first 3 seconds, promise, shape, turn and repeated comment questions; borrow the shape, never the script, clip, thumbnail or face.
- Funnel teardown: seven public places (ad libraries; pricing page today and a year ago; signup and emails; 1- and 5-star reviews; job posts; help docs and changelog; what AI says about them), checked weekly for changes.
- Five copy-ready prompts; the visible/not-visible line; a "perfect copy at half price tomorrow" test.

## What the checks found

- **Confirmed:** the REA repo exists (github.com/morluto/rea) and a 24 December 2026 search listing shows 510.1k stars. Multiple October 2026 articles report its rapid star growth (about 140k in five days; over 370k in October). The card's "+" star chart is consistent with that growth.
- **Not verified:** exact star numbers on the card's dates; the cited Nick Saraev single-run comparison (Claude rebuilding a Mac app with and without REA); the tool table; the author's statement that he has not tested every tool. Pawbook and GroomDesk are made-up companies used as worked examples.
- The book itself says a star is a "bookmark" that shows interest, not capability, and that REA explains one feature rather than copying an app.
- No dataset or controlled study is published. The book is a free practitioner textbook, and its author is a creator/investor who sells courses and invests in startups.

## Limits to carry into the reference

- A 10-image free textbook excerpt, not independent research. Examples are illustrative; the Saraev result is one run.
- Public information or a paying-customer view only. No fake accounts, no hiding identity, no scraping social platforms, no paywall or licence bypass, no copying code, text, icons or design.
- Research only: do not contact customers, publish or reuse; copyright and contract rights remain. External actions need the owner's approval.
- The tool list is as of December 2026 and changes; verify each tool before use.
- Competitive teardown is not an SEO ranking method; it informs research and content decisions.

## Disposition

Add `references/ai-agent-teardown.md` with the two depths, folder, toolkit, prompt shapes, evidence fields and guardrails; add one `SKILL.md` route row; add this audit log and the source note with all ten page images. Route to existing research, content and competitor-research material. Keep the book's exclusions explicit.
