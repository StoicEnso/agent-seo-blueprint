# ChatGPT search ranking and personalization: OpenAI's own guide

Source: [OpenAI Help Center — "ChatGPT search recommendation, ranking, and personalization"](https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization), captured 28 December 2026 (the page said "Updated: 3 days ago"). Summarised for AEO by [jam (@spreadjam), 27 December 2026](https://x.com/spreadjam/status/2137259156029767964). See the [audit log](../audit-log/2026-12-28-spreadjam-chatgpt-search-ranking.md) and the [source note](source-notes/2026-12-28-spreadjam-chatgpt-search-ranking.md).

**What it is.** OpenAI's short public description of how ChatGPT search decides what to look up, how it ranks results, and how Memory and other context change what a user sees. It is a help article, not a ranking specification: it names three broad factors and gives no weights, order or formula.

**When to use.**
- You need an AEO explanation of what ChatGPT search actually says about ranking.
- Two people see different recommendations for the same question and you need to explain personalization.
- You are designing a buyer-question test that compares a clean session with a customer-context session.

**Do not use it to** promise rankings, present the three factors as a scoring formula, treat one user's observation as the market result, or automate account-based tests without the owner's approval.

## What OpenAI says

### From prompt to queries

- ChatGPT search uses the prompt and the context of the conversation.
- It "may turn your request into one or more search queries".
- Location and, when enabled, preferences from Memory can also influence those queries.
- Consequence: the searches behind an answer can differ from the words typed. A brand can appear for a question its site never targets.
- The post's example: "best CRM" could become "best CRM for small businesses", "affordable HubSpot alternatives" and "CRM software with native Slack integrations".

### Ranking factors

"Several factors can influence which results appear and how prominently they are displayed."

| Factor | OpenAI's wording | Example given |
|---|---|---|
| Relevance | How closely a web page matches the subject of your search. | A seasonal-allergy page may rank above a general respiratory page for a seasonal-allergy question. |
| Recency | How up to date the information is. | Recent information may carry more weight for train delays or election results. |
| Intent | How well a result addresses what you are trying to accomplish. | "How to renew a passport" may rank a step-by-step guide; "where to apply online" may rank the form itself. |

No weights, no order and no full list of factors are given.

### Other search providers

- "ChatGPT search may work with other search providers. Their ranking systems can influence the order of related links in the Sources panel."
- So classic SEO still matters.
- A link in Sources (a citation) is not the same as a product being recommended.

### Personalization and Memory

- With Memory on, ChatGPT search can use past chats, saved memories, custom instructions, files in Library or Space, and connected apps — to choose what to look up and how to present the answer.
- Settings vary by plan, region and workspace; Memory is off by default in the EEA.
- With Memory off, these can still influence a search: earlier messages in the same chat, custom instructions, connected apps, and location (ChatGPT may estimate the general area from the IP address).
- To test without Memory, start a Temporary Chat and, if shown, select "Unpersonalized". It also turns off custom instructions and plugins for that conversation.
- Turning Memory off does not delete past chats and does not stop ChatGPT ranking results.
- The post's line that "two people asking similar questions might receive completely different responses" fits this personalization, but the page does not say it in those words.

## What the post adds (vendor field plan)

jam's six AEO points:

1. ChatGPT can split one question into several searches, so a brand can appear for questions it never targets.
2. OpenAI names three factors: relevance, recency, intent. Intent changes the page type: a guide for learning, a product or pricing page for buying.
3. ChatGPT can use what it knows about the customer: prior chats, memories, instructions, documents, connected apps, location.
4. Even with Memory off, results are not neutral (same-chat context, instructions, connected apps, location). For a clean read, use Temporary Chat and the unpersonalized option.
5. ChatGPT also uses other search providers; their ranking can affect the Sources order. Keep SEO; a citation is not a recommendation.
6. His action list: split customers by industry, budget, location and use case; list the pre-purchase questions for each; test how customer context changes recommendations; find the competitors that dominate each segment; find the articles behind those recommendations; write content for the highest-value segments; fix outdated product details on third-party sites; measure recommendations separately from citations; retest on a regular cycle.

## Use in this skill

- Explain, brief or plan an AEO response → `workflows/geo-audit.md` and the AEO planning notes in `references/aeo-operations.md`.
- Measure answers and recommendations → `workflows/ai-answer-visibility-loop.md`; reuse `assets/buyer-recommendation-panel.json` and `scripts/recommendation_panel.py`.
- Source and citation coverage → `workflows/category-citation-loop.md` and `workflows/monitoring.md`.
- Record for each observation: the typed prompt, date, locale, engine and surface, account state (Memory on or off, custom instructions, earlier messages in the chat), and whether the brand was recommended, cited, both or absent.
- Run two passes and keep them apart: (a) Temporary Chat with the unpersonalized option; (b) the customer-like context for the segment.
- Segment customers by industry, budget, location and use case. Write content for the highest-value segments.
- Separate "citation" (a link in Sources) from "recommendation" (the answer names or chooses the brand).

## Limits

- OpenAI uses "may" for query splitting, other providers and Memory use. It is not deterministic.
- No weights, no frequency data, no ranking system.
- The post is by an AEO vendor (spreadjam.com) and ends with a free-trial link. Its "autopilot" line is marketing. Its promised OpenAI doc link is missing from the post; the page above was found by search.
- Personalization makes a single observation weak evidence. Use repeated clean sessions and separate context passes.
- No tests, account changes or publications were made here.
