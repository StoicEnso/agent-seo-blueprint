# AI-answer competitor reverse-engineering: the five-step workflow

Source: [jam's post](https://x.com/spreadjam/status/2135510535177396297), 22 December 2026. See the [source review](../audit-log/2026-12-24-spreadjam-aeo-competitor-reverse-engineering.md) for limits: it is a practitioner method with no published data and ends with a promotion for the author's open-source plugin.

**What it is.** A workflow for using an AI coding agent to explain why AI answer engines recommend competitors, then route the fixes through the existing GEO, content, technical and authority routes. It is an analysis and implementation loop around the [GEO audit](../workflows/geo-audit.md) and the [category citation loop](../workflows/category-citation-loop.md), not a new tracker.

**When to use.**
- Competitors appear in AI answers for real buying questions and your brand is absent, outranked or misdescribed.
- You can capture, or already have, a dated set of buyer questions and answer observations.

**Do not use it to** claim the cause of a recommendation, promise a ranking, install a plugin without approval, or contact publishers without exact owner approval. Use the existing [AI answer visibility loop](../workflows/ai-answer-visibility-loop.md) for the panel and records, [GEO audit](../workflows/geo-audit.md) for readiness and citations, and [category citation loop](../workflows/category-citation-loop.md) for source coverage.

## Where the questions come from

Step 2 below assumes you have 50–100 buyer questions. [Competitor ad-spend question mining](playbooks/research/competitor-ad-spend-questions.md) (SpreadJam, 1 January 2027) fills that gap: mine five competitors' six-month paid-search spend and turn it into 100 natural buyer questions with a Claude prompt. Use it as the question-sourcing step, then return here for the visibility loop and the fixes. Paid-search spend is a proxy for commercial intent, not proof of AI demand.

## The five steps

1. **Give the agent the business context.** Work inside the website repository. Give it product documentation, customer research, sales-call notes, website analytics and past campaign material. Ask how customers discover, evaluate and buy. Use summarised or anonymised customer evidence; do not put secrets or unnecessary personal data into the repository.
2. **Build a question-and-answer dataset.** Write 50–100 questions across the buying stages. Run each on every approved engine and surface; use browser automation where allowed, otherwise record answers by hand. For each answer, record: companies recommended, the answer text that supports it, every visible website cited, inaccurate claims about your product, and questions where you are absent. Keep engine, surface, locale, account state, date and prompt version with every record. Reuse the [AI answer visibility loop](../workflows/ai-answer-visibility-loop.md) for the panel and scoring; do not create a second tracker.
3. **Trace why competitors are recommended.** Give the dataset to the agent and ask it to inspect the sources behind each recurring recommendation: visible citations, owned docs, integration listings, comparison articles and forums. Example: a competitor is recommended for an integration you also support — is your documentation missing, a comparison article stale, or the integration only mentioned on your own site? Each cause has a different owner and fix. Label each explanation a hypothesis until you check the page.
4. **Route the fixes to the existing owners.** Ask for the smallest set of fixes under one priority rule: which change could improve recommendations across the greatest number of high-value buying questions? Candidates: pages with incomplete product facts, missing use-case pages, crawler or indexing blockers, outdated docs and code examples, publishers to contact with personalised drafts. Let the agent open pull requests for review, not publish. Use [content production](../workflows/content-production.md), [technical SEO maintenance](../workflows/technical-seo-maintenance.md), [site audit](../workflows/site-audit.md) and [authority and links](../workflows/authority-and-links.md). Outreach stays a draft until the owner approves the recipient and text.
5. **Repeat on a fixed cadence.** Store prompts, answers, citations and proposed changes in the repository or project workspace. Re-run the same questions on the approved cadence and compare runs: new sources, competitor gains, product changes and model changes. Keep the dataset as a record of observations; a small prompt sample is not causal proof. Use [monitoring](../workflows/monitoring.md) for outcomes and the [AI answer visibility loop](../workflows/ai-answer-visibility-loop.md) for the routine.

## Evidence to record

Per question: prompt ID and version; engine, surface, locale, account state, date; companies recommended; quoted reasoning; visible citations; product inaccuracies; presence or absence.
Per hypothesis: page checked, owner, evidence, proposed fix, owner to action, approval state.
Per change: exact diff, date live, recheck.

## Guardrails

- The post is a method, not evidence. "AGI-like results" and "insane for AEO" are promotional claims, not measured outcomes.
- AI answers often show only some reasoning and citations. Record what is visible; do not claim to know hidden sources or the model's true reason.
- "Every website cited" means visible citations only.
- Crawler fixes differ by engine and between search and training; check the provider's current documentation.
- Do not install plugins or run commands copied from a post. The post ends with the author's OpenAEO plugin install; installation is a separate decision and not part of this workflow.
- Keep to the existing bounded panel and approved review cadence; a weekly audit must not create an open-ended job.
- Do not send publisher outreach, open external pull requests or publish fixes without review and exact approval.

**Done when:** a dated question set, answer dataset, competitor-source hypotheses tested against real pages, a priority-ranked fix list routed to existing owners, and a scheduled recheck exist.
