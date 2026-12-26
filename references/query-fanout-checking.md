# Query fan-out checking

## Purpose and limits

Query fan-out means the related searches an AI service issues while answering a question. Use this extension with the existing cross-platform citation loop. Do not use it for worker concurrency, ordinary keyword expansion, or a claim that every provider exposes its complete search history.

A social screenshot described collecting fan-outs from Gemini, ChatGPT, Perplexity, and Claude and writing articles for them. It also claimed citations for 5,000+ phrases. That is an anecdotal lead, not independently checked evidence, a benchmark, or a promise. The useful hypothesis is to map observable retrieval needs to useful content. Do not infer private reasoning or undisclosed searches from an answer.

This package supplies a manual capture procedure and an offline ledger validator. It does not include or claim a tested browser/API extractor for any provider. A structurally valid ledger is not proof that its evidence is true; a human or agent must inspect the referenced artifacts.

## 1. Freeze the pilot

Use 3–10 real buyer questions from the existing versioned prompt panel. Keep prompt_id, prompt_version, exact wording, intent, buyer stage and business value. Start with one approved project and its existing workspace. Research does not authorize new paid usage, account connections, scripts from external sources, publication, or schedulers.

List Gemini, ChatGPT, Perplexity and Claude as separate candidate providers. Record unavailable or out-of-scope providers rather than silently omitting them. Add Copilot or Google AI Search only when relevant and approved. Google Search AI features and the Gemini app are different surfaces. Consumer apps and developer APIs are different surfaces too. No result from one proves behavior on another.

For each question/provider run record model/version when exposed, mode, web-search setting, UTC timestamp, locale, language, account/personalization state, and exact surface. Do not collect personal identifiers or secrets. A changed prompt gets a new version. A changed provider mode gets a distinct observation.

## 2. Inspect what the exact surface exposes

Use an existing permitted read-only interface or official response/export. Inspect current behavior and provider documentation rather than assuming a permanent capability. No undocumented bypass, hidden reasoning extraction, intercepted private traffic, CAPTCHA bypass, or invented API fields.

Accepted evidence methods for actual query text:
- `visible_query_ui`: the interface explicitly displays search-query strings for this run;
- `official_api_query_metadata`: a documented API response explicitly contains issued search queries for this run;
- `approved_export`: a permitted export preserves actual issued query strings with a run locator.

For an observed query save the verbatim text, its evidence method, and an evidence locator to the relevant screenshot/export/response field. A source title, result URL, answer heading, URL parameter of unclear meaning, progress message, or model's retrospective explanation is not query evidence. Asking a model what it would search produces hypotheses, not observations.

### Browser network-response lead (not an accepted method)

A 20 December 2026 Empresa 1P lesson showed a manual check in the ChatGPT web app: copy the session ID from the URL, open the browser developer tools Network panel, reload, open the conversation response and search it for `queries`. The response displayed query strings and result URLs for that session.

That is a provider-internal response, not the visible UI, a documented API or an approved export. Do not record it as `visible_query_ui`, `official_api_query_metadata` or `approved_export`. If an owner authorises a bounded manual trial, record the date, provider, surface, locale, account state, exact prompt, response locator, the literal field text and the URLs. Do not automate collection, do not treat the fields as stable, and do not present the list as a complete query log.

If only citations are visible, record `citation_only`. If a completed run exposes neither query text nor usable citation evidence, record `not_exposed`. Use `no_search_observed` only with explicit evidence that this run did not call search, not merely an empty source list. Use `blocked` with the actual failure and `untested` for unrun cases. Unknown is not zero; never fabricate rows to fill a provider panel.

## 3. Capture a bounded ledger

Copy `assets/query-fanout-ledger.json` to the private project's `research/<date>_query-fanout.json`. Replace synthetic placeholders before recording real results. Each observation links to one exact versioned question and one provider/surface run. Preserve original query strings and citation URLs separately. Keep query-to-citation links unknown unless the source explicitly provides them; adjacent display is not proof of a causal link.

Each completed run needs a dated evidence locator. An `observed` run needs at least one actual query with its own locator and method. Non-observed states must have an empty queries array; this encodes missing observations, not a count of hidden searches. Generated ideas belong only in the separate hypotheses list with `kind: inferred`, their rationale, and validation status. Never merge them into observed query counts.

Run `python3 scripts/query_fanout_check.py <ledger.json>`. Fix rejected records before planning from them. Keep source artifacts in the private project; publish only the empty template and synthetic tests. The validator makes no network calls, spends no credits, writes no site files, and cannot certify source authenticity.

### OpenAI Responses API: use only exposed search queries

[Jam’s query fan-out example](https://x.com/spreadjam/status/2135202414160388280) suggests a 20-question panel. Keep the smaller pilot above unless a larger sample is justified. Use an existing *permitted* response export first. A new Responses API run with `web_search` may incur tool charges; get scope and cost approval before running it. Log this as the Responses API surface, not the ChatGPT app.

1. In the saved response, inspect `output[]` items whose `type` is `web_search_call`. Only a completed call with `action.type` set to `search` and explicit query text supplies query evidence. In the [official web search guide](https://developers.openai.com/api/docs/guides/tools-web-search), query text is not always returned. The [official Python SDK schema](https://github.com/openai/openai-python/blob/main/src/openai/types/responses/response_function_web_search.py) lists `action.queries` (list) and `action.query` (single string). Keep non-empty strings verbatim. If both fields repeat the same text, count it only once for that call.
2. Record each exposed string with `official_api_query_metadata`, the call ID in the private source record, and a field locator such as `research/example-response.json#/output/0/action/queries/0`. Treat `open_page` and `find_in_page` as separate actions, not web search queries. A tool call without query text is evidence of a call, not evidence that zero queries ran. Apply `citation_only` or `not_exposed` as appropriate when no query strings are exposed.
3. Keep answer `url_citation` annotations, tool-reported source URLs (`web_search_call.action.sources`, where included), and separately researched search results distinct. Tool sources are not necessarily cited or an ordered search results page. Do not assign a URL to a specific query without an explicit mapping. Save only redacted, approved evidence in the private project; do not commit real response exports to the skill repo.

## 4. Map evidence to buyer needs and pages

Group observed queries by genuine intent while retaining observation/query IDs and verbatim strings. Deduplicate planning ideas, not source evidence. Build a coverage table with: intent cluster; observation IDs; observed queries or explicitly inferred candidate; existing URL/section; cited URLs; source/page role; gap; business relevance; first-party proof required; independent demand evidence; decision (`keep`, `update`, `new_brief`, `retest`, `reject`); draft brief locator.

For each theme, count **distinct versioned buyer questions**, not raw search strings, tool calls, or retries. Report both the number of comparable completed questions and how many exposed query text. For example (synthetic): of 10 completed questions, 7 exposed query text and 4 exposed a pricing query. Report 4 of 7 with visible queries, with visibility coverage of 7 of 10. The other 3 are unknown for the pricing theme. Keep repeat-run counts separately and use the same sampling rule when comparing panels.

Inspect the existing page and site architecture first. A useful section update is preferable to another page for the same intent. If query data is unavailable, continue normal buyer-question/citation research but label that basis. Never pretend a citation-derived content gap is an observed fan-out gap.

Use a clear priority order: real buyer value, repeatable observed need, existing-page coverage gap, available truthful evidence, and effort. Query recurrence is not search volume or market demand. Validate demand with customer/support research, ordinary search evidence, or relevant business data. Reject a new page whose only justification is a synthetic query or a target page count.

Route justified briefs to `workflows/content-production.md`. Include direct answers, factual sources, original evidence, useful comparisons and honest limitations where applicable. Preserve existing article QA, product-truth and publication gates. No thin page per fan-out phrase, keyword stuffing, fabricated evidence, scaled doorway pages, citation guarantees or automatic publishing.

### Draft an answer for the existing page first

For a real buyer question, start the relevant section with a direct, self-contained answer when the evidence supports one. Use the first one or two sentences **as an editorial default, not a ranking rule**. Keep the condition, jurisdiction, date or exception in the opening when it changes the answer. Follow with the source, explanation and practical next step. Use a descriptive heading where it helps the reader; do not make every H2 a question or force every answer into two sentences. Update the existing page if it serves the same intent. Only brief a new page if the uncovered intent and buyer value justify a separate resource.

**Example (illustrative, not observed):** A buyer asks, “Can I use a temporary address for a return?” An existing returns page is a better home than a new page for each wording variant. If the policy supports it, open with: “Yes, if you can receive the package at that address for the full return period. If you move before then, use a stable address instead.” Link the actual policy and state any regional exceptions before routing the draft for review.

[Google Search Central documents query fan-out in Google Search AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). It does not prescribe a two-sentence format or require breaking content into tiny chunks. Do not assume a model extracts only one block, that ranking guarantees citation, or that three search indexes exhaust provider retrieval. Treat Google Search AI features, the Gemini app, ChatGPT, Copilot, and Claude as separate surfaces. Verify current provider evidence instead of using a fixed engine map. IndexNow is a notification, not proof of indexing or citation; this guidance does not authorize submission or third-party skill installation.

For a review, keep the exact versioned buyer question, evidence, chosen URL and section, answer and caveat, and proposed QA check. Retest comparable runs under the existing protocol. Report citation observations separately from traffic and conversions. A before-and-after change alone does not establish that the wording caused a citation.

## 5. Retest comparable runs

Use the same question/version, provider, surface, mode, locale and account state after a suitable discovery window, usually the existing 4–8 week review. Record changes and limitations if exact matching is impossible. A review date is not authorization to add a timer.

Report exposed query overlap/change and observation coverage per provider, citing the sample size and missing/blocked cases. Keep citation/mention changes separate from search impressions, referrals, conversions and revenue. No universal fan-out/GEO score, hidden-query completeness claim, or causal ranking claim. Temporal change after editing content is not proof the edit caused citation.

## Done condition

The provider coverage matrix includes unknown and blocked cases; exact questions are versioned; actual query evidence is separated from citations and hypotheses; the offline validator passes; proposed content decisions map to checked pages and independent buyer need; and publication, spend and scheduling remain approval-gated. Distinguish `procedure_ready`, `fixture_tested`, and `live_provider_verified` in reports. A fixture test never earns the last status.
