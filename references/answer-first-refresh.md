# Answer-first refresh of pages in positions 5–20

Source: [Cody Schneider's post of 30 December 2026](https://x.com/codyschneider/status/2138334369647341893). See the [source review](../audit-log/2026-12-31-codyschneider-answer-first-refresh.md) for the limits: a practitioner post, no data, and a link to the author's own product.

**What it is.** A five-step screen for fixing existing pages before writing new ones. The author's claim: broad definitional queries ("what is a crm") are answered by AI and lose the click, while specific buyer questions ("best crm for plumbers with 5 trucks") still send a buyer. His answer is to rewrite the pages already close to ranking, not to publish more.

**When to use.**
- You have Search Console data and a shortlist of pages averaging position 5–20.
- Each shortlisted page already targets a real buyer question and has a visible answer buried under setup text.
- You can add at least one verifiable first-party fact (a price, a photo, your own numbers).

**Do not use it to** rewrite the whole site at once, invent "data only you have", strip disclosures or required context from an intro, or promise a ranking or an AI citation. Treat positions 5–20 as a review heuristic, not a guarantee.

## What the post claims

1. **SEO in 2022:** one page per keyword, 2,000 words before the answer. **SEO in 2027:** one page per question a buyer asks, the answer in the first two sentences.
2. **Definitional queries lost the click.** "What is a crm" gets answered by AI now, nobody clicks. "Best crm for plumbers with 5 trucks" still sends a buyer.
3. **Fix old pages first.** Open Search Console, find 10 old pages stuck between position 5 and 20, put the answer at the top of each, add one thing only you know, delete the intro. "Fix those 10 before you write anything new."
4. **His comparison table:** keyword → buyer question; 2,000 words → first two sentences; "what is a crm" → "best crm for plumbers"; buy links → data only you have; 100 posts a month → fix 10 old pages first; rank and wait → get quoted by ChatGPT too.

He links `graphed.com` (his product) and `https://github.com/graphed-inc/marketing-skills/tree/main/skills/seo` (his company's skill file; the directory was live on 31 December 2026, contents not reviewed).

## Run the screen

1. **Pull the candidates.** Use Search Console page and query data for a stated window (for example 90 days, one property, one locale). Shortlist pages with average position 5–20 and enough impressions to matter. Average position is a mean, not a rank for every query; record the query mix behind each page.
2. **Pick the buyer question.** Name the one question each page should answer. If the page answers a different intent, fix intent first or leave it alone; an answer-first edit cannot repair a wrong page type.
3. **Move the answer to the top.** Put a direct, self-contained answer in the first one or two sentences, under the heading a buyer would search. Keep the condition, date, jurisdiction or exception when it changes the answer. This is the same editorial default as [query fan-out checking](query-fanout-checking.md); it is not a ranking rule.
4. **Add one thing only you know.** A real price, a photo, a measured result, an internal number, a dated test. Read it from the [first-hand proof knowledge base](playbooks/content/first-hand-proof-kb.md); if the evidence does not exist, record a gap instead of writing a claim.
5. **Delete the intro, not the substance.** Remove throat-clearing and the restatement of the title. Do not delete disclosures, affiliate or sponsored labels, author credentials, required legal text, or sections that carry internal links or backlinks. Rehome a link before removing its sentence.
6. **Keep the URL.** An answer-first edit preserves the canonical URL. A URL change is a migration and needs a redirect map.
7. **Ship one page at a time.** Ten edits across one template at once remove your ability to attribute a change. Record the page, query set, change list, date and owner in the existing content work item. Publishing stays with the owner and content workflow.

## Measure

- Take a pre-change baseline: impressions, clicks, CTR, average position, the top queries and any AI-answer observations you already record (with provider, prompt, locale and date).
- Review at 14 and 28 days, using the same window length and filters.
- Report the before and after per query. Do not state that the edit caused a ranking or citation change; note confounders (seasonality, other edits, a core update, SERP changes) and record `keep`, `revise` or `stop`.
- "Get quoted by ChatGPT too" is not directly measurable from Search Console. Use the existing [AI answer visibility loop](../workflows/ai-answer-visibility-loop.md) if you need a citation record.

## What is not verified

- That definitional queries "nobody clicks" and specific questions "still send a buyer". No query-level data is shown.
- The position 5–20 band as a source of quick wins; it is a common heuristic, not a Google threshold.
- That an answer-first edit raises rankings, traffic or AI citations. No example, baseline or control is given.
- The author's "data only you have" line: first-party data can help, but it must be true and safe to publish.

## Guardrails

- **Evidence.** No "data only you have" without a source. No photos you do not own. No customer numbers without permission.
- **Disclosure.** Removing an intro must not remove a disclosure, byline, update date, or editorial note readers need.
- **Approval.** This reference authorises no page edit, CMS change, publication, indexing request or outreach. Content production and publishing stay approval-gated.
- **Heuristic, not promise.** Positions are averages and CTR depends on features, device and intent. Do not promise a ranking, click or citation.
- **Related.** [Blog refresh](playbooks/content/blog-refresh.md) (the full refresh procedure), [query fan-out checking](query-fanout-checking.md) (answer-first section wording), [commercial-term query triage](gsc-commercial-query-triage.md), [content production](../workflows/content-production.md) and [monitoring](../workflows/monitoring.md).

**Done when:** ten candidates have a dated evidence row, each edited page has a before/after baseline and a 14- and 28-day result, and each page lists the first-party fact it added (or records that none exists).
