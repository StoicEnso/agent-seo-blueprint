# AEO without software: the Boring Marketer 2027 playbook

Source: [The Boring Marketer's 24 December 2026 post](https://x.com/boringmarketer/status/2136149155160408386), a 12-slide deck, and its [1 December 2026 study note](https://thevibemarketer.beehiiv.com/p/how-ai-picks-which-brand-to-recommend). See the [source review](../audit-log/2026-12-25-boring-marketer-aeo-without-software.md) for limits: the data is the author's own one-afternoon study, and the author sells marketing services.

**What it is.** A low-cost, agent-run AEO routine: one folder the agent reads and writes, 15 buyer questions asked twice on five answer surfaces, a job list, one topic to own, page prompts, a list-building screen and a weekly loop. Its argument: most of AEO is ordinary SEO plus presence on the third-party "best X" lists that AI answers cite.

**When to use.**
- You have no paid SEO or AI-visibility suite and want a baseline and a weekly routine.
- You can connect Search Console and run an agent in a local folder.

**Do not use it to** claim a list placement caused an AI answer, promise a rank, send outreach or publish pages without review, or treat one observed answer as stable.

## Quoted costs

| What | Cost a month |
|---|---:|
| SEO suite (Semrush, Ahrefs entry plans) | $129–$139 |
| AI visibility tracker (Peec AI, Otterly) | $29–$99 |
| Asking the AI engines yourself, 15 questions on five surfaces twice a week | $2.94 |

These are the author's readings on 24 December 2026; one plan was billed yearly. The $2.94 is what the author paid for model calls in November; the agent is extra. Free data: Search Console, Bing Webmaster Tools, PageSpeed Insights, Firecrawl (1,000 pages a month) and the 32 MIT-licensed skills at `github.com/boringmarketer/boring-marketing-skills`. Paid by call: DataForSEO (smallest top-up $50) or treg, about 1¢–20¢ per call on the slide's list.

## The folder

`seo/` with `business.md`, `questions.md`, `answers.csv`, `search.csv`, `topics.md`, `jobs.md` and `log.md`.

- `business.md` — what you sell, who buys, prices, proof. Correct it by hand; every later step reads it.
- `questions.md` — the 15 questions buyers ask.
- `answers.csv` — every AI answer, dated; one row per answer: date, engine, question, brands in the order named, links cited, and state (cited / named / absent / not seen).
- `search.csv` — the Search Console export.
- `topics.md` — the one topic and its pages.
- `jobs.md` — next actions, sorted.
- `log.md` — what you tried and what happened.

## The eleven steps

1. **Good AEO looks like good SEO.** AI rewrites the question (often adds the year), searches an ordinary engine, reads lists, guides and brand sites, then names a brand. The same six jobs apply to SEO and AEO: research, access, answers, markup, trust, score. The author's buying-question sample on 21 November 2026 found 56% of pages AI Overviews cited were in Google's top 10; by position 1–9 the rate was 72%, 68%, 61%, 48%, 52%, 50%, 44%, 40%, 40%. Slide 2 also says Google's top 10 held only 4 to 6% of the pages ChatGPT and Claude cited. Search still sends about 60× the traffic (Ahrefs, vendor data).
2. **Set up the agent once.** Build the folder; connect the free sources; run it on a schedule. Nothing publishes before you say so.
3. **Plug in per-call data.** Rent the SEO database by the call through DataForSEO or treg: rivals' keywords and gaps, keyword ideas, the SERP, what ChatGPT and AI Mode answer, LLM mentions, referring domains, a crawl, Reddit. Set a spending limit. The sample research prompt stops at $2.
4. **Ask AI what buyers ask.** 15 questions: 5 category ("best X for [buyer]"), 4 problem, 3 comparison, 3 brand. Ask each twice on ChatGPT, Gemini, Perplexity, Google AI Mode and AI Overviews. In the author's test the same engine named a different brand first 28% of the time 12 minutes later. Mark a failed call "not seen", never "absent".
5. **Turn the data into jobs.** Each problem becomes one job: what you saw, the link or number that proves it, the fix, a draft, and how you will know it worked. Sort by closeness to a sale. One page, one job.
6. **Pick one topic and own it.** One main page plus 3–7 pages around it, each answering one question. Score topics on demand, closeness to a sale, can you win, and what you know that others do not. Fix pages at positions 8–30 before writing anything new.
7. **The modern site map.** About 15% of citations went to the named brands' own sites (2,742 citations). When they did, the question type decided the page: "Best X" → homepage 30%, own list 22%, product 12%; "How do I" → help docs 19%, guides 18%, product 15%; "You or them" → comparisons 43%, pricing 11%, help docs 9%; "Is it worth it" → guides 25%, help docs 25%, pricing 13%. Help docs must be readable without a login.
8. **Use a prompt for every page.** Paste the rules first: use only your site, docs and folder; write `[NEEDS FACT]` when a fact is missing, never invent one; give the full answer in the first 40–80 words; draft only. Then the page prompt: homepage, pricing, help docs, own list, product, comparison, guide, crawl check.
9. **Get on the lists that matter.** Lists were 57% of the pages AI cited on "best X" questions. Share of answers that named a brand first, by its average spot on the lists: #1 74%, #2 40%, #3 22%, #4–5 9%, #6–10 2% (1,804 answers; brands on at least three-quarters of an answer's lists). Who writes lists: company blogs 37%, comparison sites 36%, publishers 23%. Send them a customer story or integration; real prices and screenshots; an affiliate program or test account.
10. **Skip the low-yield items.** The author's grades: climb the lists, rank on Google and add product/review markup — do; FAQ blocks, bios and date stamps — for readers only; an `llms.txt` — do it last (18% named first with one, 20% without); labelled paid spots — skip (7% named first vs 19% expected); a one-run visibility score — skip (the first pick changed 28% in 12 minutes).
11. **Run the weekly loop.** Monday measure; Tuesday decide; Wednesday fix; Thursday build; Friday pitch; monthly learn. Compare the 28 days before and after a change; wait three weeks before believing an AI gain; then watch sales. A mention that never brings a customer is trivia.

## Evidence to record

Per question: exact text, source, engine, surface, account state, date/time, answer text, brands in named order, visible citations, state (cited / named / absent / not seen), repeat. Per page: current position, impressions/clicks, job, proof, success test. Per list: site, URL, writer, how it earns, brand order, your spot, score. Per job: what you saw, proof, fix, draft, result. Per week: what moved, what probably caused it, and "cannot tell".

## Guardrails

- The data is one US study from one afternoon, logged out (21 November 2026): seven engines, 130 buying questions asked twice, 1,804 answers, 2,818 lists. It shows what goes together, not what causes what; the author says so.
- The author runs Boring Marketing, an agency; the study is theirs and the deck is a lead magnet. The 32 skills are free and MIT-licensed.
- Figures quoted from the deck were not independently replicated. "Search sends 60× the traffic" and the 76%→38% change in AI Overviews top-10 citations are Ahrefs vendor data.
- Prices are as quoted on 24 December 2026. Check before buying. Give any agent a hard spend limit.
- An AI answer is one observation, not a rank. Note engine, account, locale and time; repeat it.
- No outreach, page publication or tracking change without owner review. No guessed emails. The author says the same.

**Done when:** the folder holds questions, answers, search data and a sorted job list; one page is fixed; one list pitch is drafted.
