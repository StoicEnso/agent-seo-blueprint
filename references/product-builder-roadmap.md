# Product Builder roadmap: AI product roles that ask PMs to build

Source: [Aakash Gupta's LinkedIn post, 24 December 2026](https://www.linkedin.com/posts/aagupta_even-anthropic-is-hiring-product-builders-activity-7541729388615155712-BQRY) (shared as `https://lnkd.in/p/eKz56mBs`) and his newsletter article [The Roadmap to Becoming a Product Builder (PB)](https://www.news.aakashg.com/p/product-builder-roadmap-2027), 15 December 2026. See the [audit log](../audit-log/2026-12-26-aakash-gupta-product-builder-roadmap.md) and [source note](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap.md).

**What it is.** A career and hiring guide for the "product builder" role: a product manager who decides what to build, then prototypes, ships and evaluates the work with AI coding tools. It uses the author's own reading of 1,081 open PM postings at 247 tech companies (14 December 2026), 81 interview loops and 337 public Product Builder profiles. It is one person's analysis, not an audited dataset.

**When to use.**
- You are scoping an AI product feature and want a clear split between the PM's judgement and the agent's build work.
- You are writing about AI product roles, hiring or career paths.
- You want a checklist for a prototype → ship → eval → review loop.
- You are checking whether a job posting really asks the PM to build.

**Do not use it to** state a job-market figure as verified fact, promise a career outcome, or copy the paid course and job-search products. Check live job boards for current facts. No purchase, sign-up, outreach or publication without the owner's approval.

## The claim, checked on 26 December 2026

- **True:** Anthropic's "Product Manager, Compute" posting (Greenhouse job 5504455008, updated 11 December 2026) lists an annual salary range of **$305,000–$460,000 USD**. Its responsibilities include "**Build, don't only specify:** Write specs and build working prototypes with Claude, and work with engineers across the company to ship them." It also asks for "Build working prototypes yourself and enjoy working with Claude and agents."
- **Close, not exact:** the post says "5 of Anthropic's 9 open PM roles" ask the PM to build. On 26 December the Anthropic board listed 8 roles with Product Manager in the title: seven "Product Manager" roles (Claude Science; Compute; GTM Agents; Platform Intelligence; Public Sector; Safeguards — Account Integrity & Abuse; Safeguards — Generalist) plus "Research Product Manager, Labs". Five of the eight explicitly ask the PM to prototype, build or write evals: Claude Science ("Prototype ideas yourself with Claude"), Compute, both Safeguards roles ("Ability to write safety evals") and Research PM, Labs ("Build prototypes yourself"). Platform Intelligence also says "Own the evals", which makes a sixth if evals count. Open roles change; re-check the board.
- **Not verified:** "Across 247 top tech companies, more than one in five PM jobs now requires you to build." The article says it read 1,081 open PM postings at 247 companies on 14 December 2026; 22% of PM roles and 39% of AI PM roles are builder roles (rubric: asks the PM to prototype, ship code, build agents or run evals). This is the author's dataset; no raw file was in the article text.
- The other figures below are the author's analysis too.

## What the author reports (his dataset)

- 1,081 open PM postings at 247 tech companies; more than one in five asks the PM to build; 22% of PM roles and 39% of AI PM roles.
- Companies with none: Coinbase and Roblox. Stripe: 41 open roles, 5 builder roles.
- Pay: 508 of 1,081 postings publish a US range. AI PM roles: median $209K, 8% more (+$17K) than non-AI across 336 postings. Builder roles: median $215K vs $217K for non-builder (within $1K); the AI label pays, building does not.
- Roles titled "Product Builder": EarnIn Senior Product Builder $230K–$281K base + equity; Alt Product Builder, Growth $200K–$250K + equity; ShopMy Senior Product Builder $175K–$225K base; Postman Product Builder $160K–$185K + equity. Alt calls it "a builder seat, not a product management seat".
- 81 interview loops (53 first-hand reports online + 28 student notes); the chart covers 49 AI PM loops: behavioural 84%, AI product sense 57%, evals/execution 47%, AI technical depth 31%, take-home 31%; smaller rounds include AI system design, live build, safety and ethics. Only 2% of AI PM loops had a real coding round; 12% had a live build or vibe-coding test.
- 337 people titled Product Builder: 6 of 145 with education listed hold a PhD (4.1%); 14% of 161 profiles show ML or data-science work.

## The seven steps of the day

1. **Research the user with AI.** Automate the meetings and follow-ups; keep one AI customer-intelligence dataset.
2. **Decide what not to build.** Scope stays narrow; avoid an "AI slop" product.
3. **Prototype.** The Claude Code team builds 80 prototypes of a single feature (author's claim); a big change may also get a short PRD.
4. **Ship the change yourself.** At Mews, Lead Product Builder Ettore Zotarelli merged 315 pull requests in six months and says "I cannot write code by hand."
5. **Run the experiment, write the eval.** Write evals, hill-climb quality and cost, then roll out and measure.
6. **Review what the agent built.** At Mews, every agent-written change needs two named sign-offs: "an agent is never the accountable party."
7. **Review results and make the judgement call.** The final taste call cannot go to an agent.

## The roadmap: 5 levels, 12 courses

- **Level 1 — Understand it:** 101 AI Foundations (how AI works, prompt engineering, context engineering); 102 AI Prototyping (prototyping with AI, design sense, taste at speed).
- **Level 2 — Build it:** 201 AI Coding (first pull request, shipping code with agents, GitHub for PMs); 202 AI Discovery (AI discovery, user research live, agentified feedback loop, customer intelligence, in-app surveys); 203 AI Experimentation (vibe experimentation, AI experimentation, Karpathy's autoresearch).
- **Level 3 — Make it run without you:** 301 Harness Engineering (Claude Code, Codex, Grok bot, open models); 302 AI Agents (loops for PMs, product loops in Claude Code, n8n workflows, shipping agents); 303 PM, Team + Company OS; 304 AI Evals (first principles, a practical example, Braintrust, Arize).
- **Level 4 — Lead with it:** 401 AI Strategy + Growth (AI product strategy, pricing, cutting AI cost, how Cursor grows).
- **Level 5 — Get hired for it:** 501 AI Interviews (product sense, presentations, system design, technical); 502 AI Search + Offer (job search system, resume, Job Search OS, market report, negotiation).

## The Claude Code pack

The "Product Builder pack" is a course that runs inside Claude Code. Hit `/start`; it assesses you, then teaches through Patchwork, a fictional 14-person invoicing app for plumbers and electricians where you are the only PM. Each course ends with a build and a five-question quiz (`/quiz 101`); `/certificate` checks the folder for what is done and missing. The author says he returns the certificate to people who reply with its output.

## Case studies named in the article

- Sapnil Bhatnagar, a technical delivery manager in London, built VC Intelligence Desk with Claude Code and posted it on LinkedIn. He reports 11 inbounds, 4 referrals, 36 applications and 2 offers.
- Iris Guo, a PM at Scale AI, opened Claude and built a live prototype in the final interview at Planned; she reports an offer 4 business days after the first HR call.
- Guillaume Bouzigues went from principal PM to Product Builder at DotWorld after the company acquired his startup (20 months).
- Ben Borgers went from software engineer (Notion, Locket, Buttondown; Owner.com, July 2025) to Product Builder at Owner.com by May 2026.
- Lucy Han went from college to LinkedIn's Associate Product Builder programme.

These are the author's accounts from students or public profiles; not independently checked.

## Limits and guardrails

- The LinkedIn post was captured on 26 December 2026 with 245 reactions and 30 comments; the author has 331,541 followers.
- The article is free and sponsored by Google Antigravity; the author says the sponsor had no say. The author sells a paid subscription (rising to $20 a month on 12 January 2027), a PM job book, courses and a job-search product.
- The Anthropic salary and phrase are live checks. The 5-of-9 count is approximate. The 247-company dataset, pay medians, interview shares and background shares are the author's own analysis and were not independently replicated.
- The one-in-five chart defines builder roles as postings that ask the PM to prototype, ship code, build agents or run evals — the rubric decides the result.
- Short `lnkd.in` links in the post are the author's; the full-roadmap link resolves to the article.
- No purchase, sign-up, outreach, account creation or publication without the owner's approval. Do not present this as an audited hiring study.

## Images

- [00 — LinkedIn post screenshot](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-00-linkedin-post.jpg)
- [01 — Four PM titles in three years](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-01-four-names.png)
- [02 — More than one in five PM jobs requires building](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-02-one-in-five.jpg)
- [03 — In their own words: the PM job now says build](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-03-in-their-own-words.jpg)
- [04 — What PM roles pay: AI vs non-AI, builder vs not](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-04-pay.jpg)
- [05 — What product builder interviews test](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-05-interviews.jpg)
- [06 — Backgrounds of people titled Product Builder](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-06-backgrounds.jpg)
- [07 — The Product Builder Roadmap](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-07-roadmap.jpg)
- [08 — The Product Builder pack in Claude Code](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-08-claude-code-pack.gif)
- [09 — How to Become a Product Builder](source-notes/2026-12-26-aakash-gupta-product-builder-roadmap-09-curriculum.jpg)
