# AI-agent competitor teardown: Greg Isenberg's reverse-engineering textbook (2027 edition)

Source: [Greg Isenberg (@gregisenberg), 24 December 2026 X post](https://x.com/gregisenberg/status/2136204093592920465), "how to reverse engineer anything with AI agents" — 10 image pages from "A free textbook, 2027 edition". Captured 25 December 2026: 99,289 views, 1,796 likes, 2,906 bookmarks, 210 reposts, 250 replies. See the [audit log](../audit-log/2026-12-25-greg-isenberg-ai-agent-teardown.md) and [source note](source-notes/2026-12-25-greg-isenberg-ai-agent-teardown.md).

**What it is.** A short field textbook for using AI agents to study a competitor's product, content and funnel from the outside. It covers a teardown folder, two depths (public look; paying-customer use), taking apart one feature, labelling findings seen / inferred / unknown, a clean-room spec, content outlier analysis, a funnel timeline, prompts and what stays defensible when visible features get copied. One made-up company (Pawbook, dog-groomer booking, $49 a month, 400 salons) runs through the chapters.

**When to use.**
- You need an evidence-based way to study competitor products, pricing pages, onboarding and email funnels, ads and content formats.
- You are mapping what they sell, to whom and in what order before a content or SEO plan.
- You want a repeatable folder and prompts for competitor research.

**Do not use it to** open private files or systems, bypass a paywall or licence check, make fake accounts, hide who you are, scrape social platforms, copy code/text/icons/design, or state a guess as a fact. The book itself excludes these. No outreach, account actions or publication without the owner's approval.

## The core argument

- Anything visible can be taken apart; "everything that CAN be reverse engineered WILL be reverse engineered." The cost of understanding how something works is falling toward zero.
- So the value shifts to what cannot be seen from outside: distribution, trust, security, licences, proprietary data, community, rights and know-how.
- REA (Reverse Engineer Anything) is the example: a free tool first published April 2026 that connects a coding agent to programs experts use to inspect software. Its README says it explains one feature at a time and does not recover source code or copy a whole app. Cards show its GitHub star count rising in October 2026 (a star is a bookmark — interest, not capability). A 24 December 2026 search showed the repo at 510.1k stars.
- The author's example: an October 2026 developer released free apps modelled on well-known design tools; they were early, built with agents, and drew attention because they showed how far a small team could get from the outside.

## Two depths

- **Depth 1 — Look.** Public screens, pricing, ads, emails, posts and reviews. Tells you what they sell, to whom and in what order.
- **Depth 2 — Use.** How a product behaves while used as a paying customer: how one feature works, step by step. Move here when the question starts with "how".
- The book does not teach opening an app's own files with a tool like REA (a third depth) and says you rarely need it.
- Cited test: Nick Saraev had Claude rebuild a simple Mac app with and without REA. Without REA it finished first and worked, though it felt slow; with REA it took three or four more minutes, looked almost the same and drew faster. One run; it suggests looking gets you most of the way.

## Setup: the teardown folder

```
teardown/
  target.md      who we are studying, and why
  evidence/      screenshots, emails, pages, transcripts
  findings.md    every finding, labelled seen / inferred / unknown
  spec.md        what it does, in our own words
  ours.md        what we will build differently
```

- **Rules to give the agent:** every finding names its source; label every guess; do not carry code, text, icons or design across.
- Put the rules in `target.md` so every session reads them first.
- The real cost is the products you sign up for: pick two or three competitors and pay for a month. Private files stay out of the folder — the model reads what the agent reads.
- Depth 1 needs only a browser-capable chat agent; depth 2 works best with a coding agent that can hold a folder (e.g. Claude Code, Codex, Cursor).

## The toolkit (as of December 2026)

| Tool | Kind | Use | Depth |
|---|---|---|---:|
| Playwright MCP | MCP, free | Open pages, click through a signup, take screenshots | 1, 2 |
| Chrome DevTools MCP | MCP, free | Read requests and responses while you use a product | 2 |
| Firecrawl MCP | MCP | Turn web pages into clean text | 1 |
| Meta Ad Library, Google Ads Transparency Center, TikTok Creative Center | Public libraries | Ads a company runs | 1 |
| Wayback Machine | Public archive | Old versions of a page | 1 |
| Whisper | Open-source model | Transcribe a video's audio | 1 |
| Your own skill file | Skill | Make the agent follow your rules every time | 1, 2 |

- Check each tool before installing; the list ages quickly. The author says he has not tested every tool.
- **Leave alone:** anything that hides who you are, makes fake accounts, scrapes a social platform, or gets around a paywall or licence check.

## Taking apart one feature

- Pick one feature you admire; ask for evidence, not a copy of the app. A whole-app request gets a confident guess; a one-feature request gets something you can check.
- Sort each finding: **SEEN** (build on it), **INFERRED** (test it, e.g. with two accounts), **UNKNOWN** (decide it yourself).
- Work in two rooms: one session studies the product and writes a plain spec in its own words; a second session builds from the spec and never sees the original (clean room).
- Starter prompt: "Study how [feature] works in [a product I pay for]. Use only what a customer can see. Don't open its files. List each finding as SEEN, INFERRED or UNKNOWN, and say where you saw it. Don't copy code, text, icons or design. Then write a plain spec of the behavior in your own words."
- If the spec is unclear, stop and ask; do not guess.

## Taking apart content

- Collect 20 posts in the niche that did at least **5× that account's usual views**. Use a multiple so big accounts do not drown out good ideas.
- Have an agent transcribe each and fill one table: first 3 seconds (exact first line and what is on screen); promise; shape (order of parts and how long each runs); turn (what changes or surprises); comments (questions asked more than once).
- Look for what **more than half** share. The Pawbook example: 14 of 20 grooming videos share a shape (matted dog and no words; "give me 40 minutes"; sped-up groom; reveal and owner; each step five seconds).
- Make the answer, leave the original: use the shape with your own story and proof; make the post the comments keep asking for. Borrow the shape only — never the script, clip, thumbnail or face. A borrowed format has a short life.
- Collect by hand; do not point a scraper at X, LinkedIn or Instagram.

## Taking apart a funnel

Seven public places: ad libraries (which ads run, when each started); the pricing page today and a year ago (Wayback); signing up (every screen and email for 30 days); 1-star and 5-star reviews (what customers hate and love); job posts (what they plan to build); help docs and changelog (what shipped and how it works); what AI says about them (how a chatbot describes them to a buyer).

- Sign up under your real name and pay if you use the product. Never make fake accounts or pretend to be someone else.
- Put the seven checks on a weekly schedule; send only what changed (a new price, an ad running 90 days, a new job post).
- Example: Pawbook signed up to GroomDesk, saved every email. Day 3 offered a setup call; day 7 a discount; nothing after day 14. Pawbook added a day-21 email with each salon's no-show report — data only Pawbook has.

## Five prompts

Each asks for sources and labels and says what not to copy. Change the bracketed words.

1. **Depth-one sweep:** Read [competitor]'s site, pricing page and 200 recent reviews. List what repeats, with a link per finding. Label each SEEN or INFERRED. Save to findings.md. Don't copy their wording.
2. **Funnel timeline:** Read every email and screenshot in evidence/. Build a day-by-day timeline of what they sent and asked for. Mark the day they first ask for money. List three gaps we could fill.
3. **Content table:** For these 20 outlier transcripts, write first line, promise, shape, turn and repeat questions. Tell me what more than half share. Give me the shape only, not a script.
4. **Second room:** Read spec.md and nothing else. Build [feature] in our codebase and design. Where the spec is unclear, stop and ask; don't guess. Never open the original product.
5. **Your own company:** Act as a competitor studying [my company] from outside. Use only public pages. List what you could copy in a month, what you could not and why, and rate us none / some / strong on the six rows [above/below the line].

## What can be seen, and what cannot

- **Above the line (a stranger can copy):** features (one at a time in the app), pricing (pricing page), signup and emails (by signing up), positioning and words (homepage), ads (public ad libraries), content formats (your feed).
- **Below the line (a teardown cannot carry away):** the record of doing what you said (reviews, referrals, years of no-show history, a customer community); things only you have (customer history, measured); rights (licences, contracts, approvals); know-how (the 50 ideas that failed); community (customers who know each other).
- Anything shipped to a customer's device can be read; work that runs on your own servers is harder to inspect. If one calculation is what makes you better, keep it on your side.
- The test: imagine a competitor ships a perfect copy of everything above the line tomorrow at half your price. Write down why a customer would stay. If nothing comes, the visible part was the whole business.

## Evidence to record

- `target.md` (who and why), and a source for every finding, with its SEEN / INFERRED / UNKNOWN label.
- Path to each screenshot, saved email, page or transcript; the date and, for AI answers, the engine and surface.
- For each content outlier: view count vs usual, link, transcript, and the five table fields.
- For each funnel item: date, channel and screenshot path.
- For the own-company teardown: the six rows and the rating with its source.

## Limits and guardrails

- A 10-image book excerpt by Greg Isenberg, creator and investor; the deck calls itself "a free textbook, 2027 edition". It is not a controlled study. The Saraev test is one run, and the Pawbook story is made up.
- Star counts show interest (a star is a bookmark), not that a tool works as claimed. Figures in the cards are from October 2026; a 24 December 2026 search showed the repo at 510.1k stars.
- The tool list is as of December 2026 and changes fast; verify each before use.
- Public information or a paying-customer view only. No fake accounts, no hiding identity, no scraping social platforms, no paywall or licence bypass, no copying code, text, icons or design. This is research, not legal permission to reuse another company's work; copyright and contract still apply.
- Keep everything as internal research; do not contact customers, publish or copy. Any external action needs the owner's approval.

**Done when:** the teardown folder holds a target, sourced and labelled findings, a one-feature spec checked by a clean-room build, 20 content outliers with their shared shape, a funnel timeline, and a "can see / cannot see" list for the business.
