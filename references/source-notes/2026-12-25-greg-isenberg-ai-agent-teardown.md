# Greg Isenberg: How to Reverse Engineer Anything with AI Agents (source note)

- X post: https://x.com/gregisenberg/status/2136204093592920465 — 24 December 2026 20:55:19 UTC, Greg Isenberg (@gregisenberg; 809,837 followers at capture). Text starts "how to reverse engineer anything with AI agents".
- Ten image pages, labelled "A free textbook, 2027 edition".
- Captured: 25 December 2026 01:56 GMT. Stats at capture: 1,796 likes, 210 reposts, 250 replies, 99,289 views, 2,906 bookmarks.
- Claim review: [audit-log/2026-12-25-greg-isenberg-ai-agent-teardown.md](../../audit-log/2026-12-25-greg-isenberg-ai-agent-teardown.md).

## Summary

A ten-chapter field textbook on using AI agents to study a competitor's product, content and funnel from outside. A made-up dog-groomer booking app, Pawbook, runs through the examples.

- **Argument:** anything visible can be taken apart; the cost of understanding is falling to ~zero, so value moves to what cannot be seen from outside (distribution, trust, security, licences, data, community, rights, know-how). REA (Reverse Engineer Anything), a free tool first published April 2026, is the example: it explains one feature at a time; its README says it does not recover source code or copy an app by itself.
- **Two depths:** Look (public screens, pricing, ads, emails, posts, reviews: what they sell, to whom, in what order) and Use (as a paying customer: how one feature works step by step). The book skips opening an app's files. A single-run comparison by Nick Saraev (Claude rebuilding a simple Mac app with and without REA) suggests looking gets most of the way.
- **Setup:** a `teardown/` folder with `target.md`, `evidence/`, `findings.md`, `spec.md`, `ours.md`; three rules — every finding names its source, label guesses, never carry code, text, icons or design; private files stay out of the folder.
- **Toolkit (as of December 2026):** Playwright MCP, Chrome DevTools MCP, Firecrawl MCP, Meta Ad Library / Google Ads Transparency Center / TikTok Creative Center, Wayback Machine, Whisper, and a self-written skill file. The author says he has not tested every tool.
- **One feature:** pick one, collect what a customer can see, label every finding SEEN / INFERRED / UNKNOWN, write a plain spec in your own words, build from the spec in a second clean-room session that never sees the original.
- **Content:** 20 outlier posts at 5× the account's usual views; record first 3 seconds, promise, shape, turn, repeated comment questions; borrow the shape, never the script, clip, thumbnail or face.
- **Funnel:** seven public places (ad libraries; pricing page today and a year ago; signup and 30 days of emails; 1- and 5-star reviews; job posts; help docs and changelog; what AI says about them), checked weekly for changes only.
- **Five prompts:** depth-one sweep; funnel timeline; content table; second room; teardown of your own company.
- **The line:** above it (copyable) features, pricing, signup/emails, positioning and words, ads, content formats. Below it (can't be carried away) a record of doing what you said, proprietary data, rights, know-how, community. Server-side work is harder to inspect. Test: imagine a perfect copy at half price tomorrow — why would a customer stay?

## Checks on 25 December 2026

- Confirmed the REA repo exists (`morluto/rea`) and a 24 December 2026 search shows 510.1k stars; October 2026 coverage reports rapid star growth (about 140k in five days, 370k+ in October), consistent with the cards' growth chart.
- Not verified: the card's exact star numbers on its dates; the Nick Saraev comparison; the tool table; the author's testing statement. Pawbook and GroomDesk are made up.
- A star is a bookmark; the book itself says stars show interest, not capability.
- No dataset or controlled study; a free practitioner textbook by a creator/investor.

## Limits

- Ten-image book excerpt, not independent research; the book says it uses public or paying-customer views only.
- No fake accounts, hiding identity, scraping social platforms, paywall or licence bypass, or copying code, text, icons or design. Research only; legal rights remain.
- The toolkit list ages quickly; verify each tool.
- This is competitor research, not an SEO ranking method and not permission to reuse another company's work.

## Images

All ten pages:

- [01 — Title and contents](2026-12-25-greg-isenberg-ai-agent-teardown-01.jpg)
- [02 — Why this works now](2026-12-25-greg-isenberg-ai-agent-teardown-02.jpg)
- [03 — Two depths: look, then use](2026-12-25-greg-isenberg-ai-agent-teardown-03.jpg)
- [04 — Set up your teardown agent](2026-12-25-greg-isenberg-ai-agent-teardown-04.jpg)
- [05 — The toolkit](2026-12-25-greg-isenberg-ai-agent-teardown-05.jpg)
- [06 — Taking apart one feature](2026-12-25-greg-isenberg-ai-agent-teardown-06.jpg)
- [07 — Taking apart content](2026-12-25-greg-isenberg-ai-agent-teardown-07.jpg)
- [08 — Taking apart a funnel](2026-12-25-greg-isenberg-ai-agent-teardown-08.jpg)
- [09 — Five prompts to copy](2026-12-25-greg-isenberg-ai-agent-teardown-09.jpg)
- [10 — What can be seen, and what can't](2026-12-25-greg-isenberg-ai-agent-teardown-10.jpg)
