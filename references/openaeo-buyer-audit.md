# OpenAEO buyer-question audit

Sources: [Jam’s 14-step X post](https://x.com/spreadjam/status/2131520587038367938), [author’s reply linking the skill](https://x.com/spreadjam/status/2131520713278492689), and [OpenAEO 1.2.1, pinned MIT source](https://github.com/wespreadjam/openaeo/tree/c2ceed6613c58da37aea4b5e1e4df97f8fb3d659). The requested X URL is the reply, not the long post. The post’s model praise, autopilot language and two-week #1 claim are promotional, not independently verified or a forecast. The upstream method and case studies are useful source material, not platform rules. A later post, [the AEO strategist prompt](https://x.com/spreadjam/status/2133683661899960731), wraps the same skill in an 11-step brief; see the next section.

## When to use it

Use this optional reference within [GEO Audit](../workflows/geo-audit.md) for a request about buying questions, competitor recommendations, wrong product facts, or OpenAEO itself. Reuse the [buyer-question panel](../assets/ai-answer-panel.csv), saved answers and GEO findings. Start with supplied answers and read-only public evidence. If collection is not authorized or available, supply the paste pack and mark visibility `not collected`; readiness can still be checked in scope. This is not a second panel, a new paid dependency, or a recurring job.

## The AEO strategist prompt and the current flow

A second Jam post on 17 December 2026 gives an [AEO strategist wrapper prompt](https://x.com/spreadjam/status/2133683661899960731) and points to the OpenAEO skill. The prompt is a role and instruction block; it does not add a new method. Its headline claim ("rank #1 on ChatGPT") and its 50-question count are promotional. Follow the 14-step evidence table below, and call out its own rules where they conflict with the Blueprint sample sizes.

The prompt asks the agent to:

1. Understand the product, buyers, competitors, pricing and advantages.
2. Generate 50 realistic buying questions.
3. Research them with OpenAEO; never invent answers, rankings or citations.
4. Build a competitor leaderboard: recommendation frequency, positioning, sources and recurring reasons.
5. Find the sources that repeatedly influence recommendations across questions and engines.
6. Reverse-engineer competitors' content and distribution.
7. Audit the site for exact pages and facts to create, improve or correct.
8. Sort each opportunity as OWN (you control it), CLAIM (a directory or profile you can update), EARN (editorial or a review you can earn) or CORRECT (wrong facts you can fix).
9. Rank by commercial impact, number of questions affected, strength of evidence, difficulty and time.
10. Build a 60-day execution plan with URLs, briefs, targets, technical work and objectives.
11. Set up repeatable testing with the same questions in fresh sessions.

Its response rules: lead with the biggest weakness, cite real evidence, explain the mechanics, give instructions the user can execute, challenge the strategy when the evidence disagrees, separate confirmed findings from hypotheses, and end with three highest-impact actions.

The skill's own flow runs: 0 inputs → 1 prompt set → 2 collect answers → 3 score → 4 branded accuracy → 5 why competitors win → 6 site checks → 7 developer checks (only for developer products) → 8 report and ranked fix list → 9 draft fixes → 10 measurement → 11 rerun → 12 wrap up. Use the table below for what counts as evidence at each point.

### Prompt angles (question mix)

The OpenAEO prompt guide, for 24 discovery prompts, mixes seven question angles:

| Angle | Count | Example (invented brand) |
|---|---:|---|
| best / category, in category words | 3 | "best authentication API for B2B SaaS" |
| best / category, in buyer words | 3 | "what should i use for login and SSO in my saas app" |
| persona, size, budget, country or use case | 4 | "auth for a 10 person startup that needs enterprise SSO" |
| alternatives to a competitor | 4 | "alternatives to Keystone" |
| competitor vs competitor | 3 | "Keystone vs Gatehouse for a next.js app" |
| price or value | 3 | "cheapest auth provider with SAML" |
| problem or how-to | 4 | "how do i add SAML SSO to a next.js app" |

Keep at least one prompt per angle and at least two in category words; tag each with `type` and `words` (category or buyer) so scoring can split them. Branded prompts (`b01`–`b05`) are for the accuracy check, not the visibility score.

### One-shot pass

When the user asks for a single GEO audit pass, use the smallest useful panel: one brand file with real aliases and 3–6 competitors; about 20–25 discovery prompts across the angles plus 5 branded prompts; one day of fresh-chat answers from the scoped engines; `score_answers.py` then manual recommended lists; branded fact check; cited-source check; `site_check.py`; and `report.md` with the ranked fix list. One sample is directional. A one-shot run is a snapshot, not a rank or forecast, and a rerun must reuse the same prompts the same way after fixes have time to take effect.

## The 14 steps, adapted to Blueprint

| Step | What to do and what counts as evidence |
|---|---|
| 1. Build the questions | Record the brand, public domain, offering, aliases and look-alike names, market, buyer jobs, priority capabilities, and 3–5 genuine competitors or substitutes where available. Build real pre-purchase questions: best/category, alternatives, comparison, use case, price/value and a problem the product can solve. Separate discovery (the audited brand is absent, even in comparisons) from branded checks, including `our brand vs competitor`. Ground the wording in public buyer evidence or anonymized themes, not a keyword quota or generated search-volume guess. |
| 2. Compare buyer variants | Match plain buyer-job wording to formal category terms at similar intent. Tag size, industry, budget, locale, integration or other genuine constraints. Compare like slices and check that one audience does not dominate the panel. Freeze IDs, exact text, versions and the approved collection cap. |
| 3. Capture repeated answers | Use the buyer-facing surfaces that matter, such as ChatGPT, Claude, Gemini and Perplexity. Add Google AI Mode, AI Overviews or Copilot only if scoped; keep them separate. Prefer fresh chats where available; record provider, interface, model if shown, location/language, date and account/personalization state. Save complete answers and visible links, or a locator if full copies are not allowed. Label incomplete, unavailable and not collected separately. Consumer app, API and coding agent are different surfaces; compare a small matched subset or a second market separately when it would change a decision. See the sampling note below. |
| 4. Score three different things | Count mention, owned citation and actual recommendation separately, plus explicit first recommendation, no-vendor answers and share of reviewed recommendations when useful. Verify aliases, name collisions, position and recommendation order manually. A warning or passing mention is not a recommendation; an unranked list has no first place. Use `n/N` by provider/surface, market, wording and prompt type; report coverage, metric-specific exclusions and unreviewed rows. Branded questions are diagnostics, not discovery score. |
| 5. Capture visible fan-out | Apply [query fan-out checking](query-fanout-checking.md) to the same runs. Record exact provider-exposed searches and their evidence; keep inferred variants separate. Competitor names in a rewritten query are a clue, not proof of cause. Links alone do not prove a live search and lack of visible search does not prove memory-only. |
| 6. Inspect cited competitor sources | Open relevant public citations in scope and note owner, page type, fit criteria, recency, evidence, independence and whether the brand belongs there. Consider listicles, comparisons, editorial, review profiles, YouTube and Reddit based on observed citations; inspect normal search and profiles separately as corroboration. Log repeat untracked competitors, and qualify any editorial or correction opportunity before drafting. No outreach, submission or post. |
| 7. Check existing pages first | Map each repeated, meaningful gap to the best existing page. Check answer, buyer fit, proof, current facts, delivered text and discoverability. Prefer fixing or combining a page if it can serve the need. A no-vendor answer is only an opportunity if real buyer demand and product fit support it. Do not write a page for every prompt, variant or fan-out. |
| 8. Check wrong facts | Test branded answers plus errors found in discovery: price, plan, limits, currency, features, integrations, audience and identity. Save the exact claim, dated canonical proof, and any cited source separately. Check whether a cited URL actually repeats the error; a match does not prove causation. Propose the exact owned correction or draft a third-party correction with proof. |
| 9. Verify access by provider | Use GEO and Technical SEO Maintenance for the approved public targets. Check per-host robots, owner crawler policy, response/CDN evidence, plain-text facts, basic rendering, sitemaps and credible dates, status/noindex, canonicals, duplicates, structured data and dead cited URLs. Use verified logs or scoped diagnostics where available. Search, fetch and training controls differ; a simulated bot user agent cannot prove real crawler access. `llms.txt` is optional, not proof of eligibility or a ranking requirement. Prioritize a verified blocker that affects the target pages and provider. |
| 10. Rank and test a small fix batch | Group repeated gaps as no vendor, absent, cited/not picked, named/not picked, or wrong facts. Keep unknown separate, flag repetition across matched answers, and weight buyer intent, reach across distinct prompts, confidence, effort and business value. Write an action card with evidence IDs, affected jobs, exact page/source, change, owner, approval, validation and matched retest. Propose the highest-value fixes first; three is a possible batch, not a shipping instruction. |
| 11. Use facts only the business can verify | Draft a clear answer up front. Use current prices, plan limits, reproducible benchmarks, approved customer numbers or observed setup times only with dated proof, scope and permission. Make comparisons fair; distinguish a buyer-fit limitation from a competitor claim. A comparison, fact correction, use-case answer, profile draft or disclosed community reply needs a real purpose. Do not invent proof, publish automatically, or turn the guidance into a ranking recipe. |
| 12. Check developer quickstarts only when relevant | For a developer product, use a docs-only walkthrough of a realistic first task. Record where a buyer or agent would choose something else, find outdated SDK versions, or get stuck on an example. Check install/auth steps and copyable text against public docs. A real clean-room execution test needs separately approved tools/packages and an isolated project with no live credentials; keep those results separate from buyer recommendations. |
| 13. Measure outcomes separately | In Monitoring, distinguish verified AI referrals, self-reported AI discovery, qualified events (signup/demo/sale) and revenue from answer visibility and verified crawler activity. Read existing GA4/PostHog or supplied exports where authorized; propose any changes to channel groups, forms or tracking separately. Note referrer loss, attribution limits and other changes. |
| 14. Compare matched reruns | Keep an immutable baseline. After an approved change has had a chance to take effect, use the same prompts/versions, surfaces, locale, setup, run count and scoring rule. Record the change date, coverage, disagreements, noise and limits. Use the existing Monitoring workflow for an approved manual retest; a weekly cadence is an option, not authority to schedule. |

## Sampling and reporting

The post suggests 30–50 questions and three repeats across four named engines (360–600 answers). The pinned skill instead suggests 20–25 unbranded plus five branded prompts and three samples for the ten closest to purchase. Those are different designs, not requirements. Start with a small agreed pilot; spend more collection time only where it could change a decision. Report a one-engine or one-sample snapshot as directional. Keep the approved baseline and reruns comparable rather than pooling results to hide disagreement.

Deliver a brief verdict, assumptions and capture coverage, provider scorecards, confirmed incorrect facts, repeated competitor/source patterns, readiness findings, any developer-readiness notes, ranked action cards and the limits. Reuse Blueprint’s capture and scoring workflows; the vendor’s benchmarks or case studies can be attributed context, not expected outcomes. Reports and drafts are local by default. Vendor hand-off, analytics connections, account creation, installs, subprocess and crawler automation, outreach, publishing, live-site edits and scheduling are not part of this integration. No audit data goes to Jam.
