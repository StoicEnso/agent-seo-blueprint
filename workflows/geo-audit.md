---
title: AI Search Readiness Audit (GEO filename for compatibility)
goal: Assess platform-specific AI-search eligibility, usefulness, accessibility, corroboration, and measurement without presenting GEO heuristics as ranking formulas.
playbooks:
  - references/playbooks/foundations/seo-and-ai-future.md
  - references/playbooks/foundations/google-generative-ai-search-official.md
  - references/playbooks/content/eeat-framework.md
  - references/playbooks/content/about-page-for-ai.md
  - references/playbooks/content/on-page-optimization.md
  - references/playbooks/content/content-fundamentals.md
  - references/playbooks/authority/understanding-authority.md
  - references/playbooks/maintenance/ai-search-commerce-readiness.md
  - references/playbooks/maintenance/agent-readable-web-delivery.md
  - references/playbooks/maintenance/cloudflare-agent-readiness-and-aeo.md
  - references/playbooks/maintenance/cross-platform-ai-citation-loop.md
  - references/playbooks/maintenance/google-forum-results-for-ai-visibility.md
references:
  - references/playbooks/content/schema-types-reference.md
  - references/playbooks/maintenance/google-generative-ai-visibility.md
scripts:
  - scripts/workspace.py
  - scripts/serp_capture.py
  - scripts/report.py
integrations: [serp, gsc]
outputs:
  - audits/<date>_geo-audit.md
  - audits/<date>_geo-findings.json
  - audits/<date>_cloudflare-agent-aeo.json # optional Cloudflare evidence, when available and in scope
  - audits/<date>_provider-citation-observations.json # optional non-Google citation baseline
  - monitoring/<date>_agent-request-evidence.json # optional privacy-safe origin/CDN request evidence
---

# AI Search Readiness Audit

Record current visibility before recommending changes with the [eight AI reporting checks](../references/playbooks/maintenance/aeo-baseline.md) and [private worksheet](../assets/aeo-baseline.csv). Keep citations, visits and sales separate.

**When to run this.** Use when the user asks whether a site appears in ChatGPT, Perplexity, Claude, Google AI Overviews/AI Mode, or another named AI-search experience; asks why a brand is not cited; or wants current product/entity data and conversion paths assessed for agent use.

This is a read-only, evidence-led audit. It does not change robots controls, publish `llms.txt`, alter Search Console inclusion, submit feeds, or edit the site. Direct platform checks may require an account/browser. Report observations with retrieval dates; never turn them into universal ranking laws.

## Prerequisites

- Resolve the project workspace with `python3 scripts/workspace.py status --path <DIR>`. Ask before creating one if absent.
- Record the domain, priority pages, business goal, target topics/prompts, and market/country.
- Record **platform scope** before auditing. Allowed labels:
  - `google_ai_overviews`
  - `google_ai_mode`
  - `chatgpt`
  - `perplexity`
  - `claude`
  - `other:<name>`
- Load `google-generative-ai-search-official.md` whenever either Google label is in scope. Do not generalize that source to other providers.
- Rank the scoped providers for this project from audience, referral, self-report, observed question coverage, product fit, measurable conversion value, cost, and policy risk. Do not import another company's provider ranking.

## Evidence contract

For every finding capture the URL/surface, retrieval date, observed evidence, affected platform, severity, business impact, and concrete fix. Distinguish:

- official provider documentation;
- Search Console or analytics data;
- live page/SERP/source observations;
- third-party studies;
- local audit heuristics.

There is no public universal GEO score. Use a qualitative verdict (`strong | moderate | weak | blocked`). A numeric benchmark is allowed only when the user explicitly asks for a local heuristic and it is labelled as such.

## Readiness dimensions

| Dimension | Question |
|---|---|
| Search eligibility | For Google, are priority pages indexed, snippet-eligible, crawlable, and included by the Search generative-AI control? |
| Human usefulness | Does the page offer non-commodity, satisfying, first-hand/expert value? |
| Clarity/citability | Can a human or retrieval system understand and quote well-supported passages without artificial chunking? |
| Authority/entity | Is the entity represented consistently and corroborated by authentic evidence? |
| Technical access | Can the scoped provider's search crawler/fetcher reach key content under the owner's policy? |
| Evidence formats | Do images, video, tables, demos, or original data materially improve proof and usefulness? |
| Measurement | What does the scoped platform actually expose, with what limitations? |
| Commerce/agent usability | Where relevant, are current facts and high-value flows accurate and operable? |

---

## Procedure

### 1. Scope and baseline

Identify the homepage, product/service pages, pricing/proof pages, and high-value informational pages. Record whether each is static/SSR, hybrid, or client-rendered. Capture the exact platform scope; do not run one blended “AI visibility” formula.

For an explicit OpenAEO or Jam 14-step audit request, load the [OpenAEO buyer-question audit](../references/openaeo-buyer-audit.md). Reuse the same panel and any saved answers; this does not add a collection job.

### 2. Run the Google lane when Google AI Overviews or AI Mode is in scope

Load `google-generative-ai-search-official.md` and verify:

1. **Indexed and snippet-eligible.** Priority URLs satisfy ordinary Google Search technical requirements and may show a snippet. If they fail, set the Google AI lane to `blocked` before prescribing GEO work.
2. **Search generative-AI inclusion.** Record the Search Console control state as `included | excluded | inherited | blocked | not_checked`. Do not confuse this with `Google-Extended`, which is a model-training control.
3. **Crawlability and rendering.** Googlebot can access the content; JavaScript follows normal JavaScript SEO; key content is not blocked.
4. **Page experience and duplication.** Check mobile usability, latency, main-content clarity, canonicalization, and duplicate URLs as ordinary SEO foundations.
5. **Local/ecommerce surfaces.** When relevant, inspect Merchant Center/feed accuracy and Google Business Profile completeness.
6. **Content quality.** Look for unique point of view, first-hand experience, expert insight, original evidence, useful media, clear organization, and people-first satisfaction. AI-assisted content must still meet Search Essentials and spam policies.
7. **RAG and fan-out response.** Cover genuinely useful subtopics in one strong page or coherent cluster, supported by user/SERP/business evidence. Do not create one thin page for every synthetic fan-out or exact long-tail variation.

### 3. Enforce Google myth-busting guardrails

The Google audit must explicitly confirm:

- absence of `llms.txt` is **not** a Google defect, eligibility issue, or ranking recommendation;
- tiny artificial “AI chunks” are not required;
- AI-only rewriting and exhaustive exact-query variants are not required;
- manufactured or inauthentic mentions are never recommended;
- there is no special AI schema for Google Search; valid structured data remains tied to supported Search/rich-result purposes;
- useful headings, concise passages, FAQs, tables, and media are recommended only when they help people and accurately express the content—not as extraction hacks.

### 4. Measure Google with the official report

Load `references/playbooks/maintenance/google-generative-ai-visibility.md`. Check the Search Console **Generative AI performance report** and record:

- property and retrieval date;
- report date range;
- availability/access state;
- impressions, clicks and CTR by the dimensions the live report exposes;
- newest-data/aggregation/row-limit caveats.

From 1 December 2026, Google reports AI impressions, clicks and CTR where exposed. Check the Search and Discover reports separately. Insights query-group impressions and share bands, verified platform-property reporting and grouped views each need their own availability check. Do not infer individual queries, separate AI Overviews/AI Mode attribution or conversions. If absent, record `not_available` or `blocked`, not zero visibility.

### 5. Add optional Cloudflare and provider citation lanes when they are in scope

**Cloudflare evidence.** When the site uses Cloudflare and its dashboard evidence is in scope, load `references/playbooks/maintenance/cloudflare-agent-readiness-and-aeo.md`. Record the dashboard access state before interpreting absence: the 2026-08-06 announcement made Agent Readiness available while AEO Visibility required early-access registration.

Capture Agent Readiness diagnostics, AEO Visibility panel metrics, and AI Operator Activity as three separate evidence lanes. Label AEO metrics as a precomputed synthetic category/model snapshot—not user-query impressions, clicks, market share, or causal attribution. Label operator crawls/referrals/errors as first-party network evidence and reconcile referrals with analytics before making business claims. Save the raw capture to `audits/<date>_cloudflare-agent-aeo.json`.

Do not call the product free without a current first-party pricing or entitlement check. Do not treat Cloudflare's readiness checks, Markdown support, crawler controls, or agent-protocol suggestions as Google ranking requirements. Any crawler-policy, authentication, security, or production change remains approval-gated.

**Provider-specific citations.** When the user wants mention/citation evidence for ChatGPT, Perplexity, Claude, Microsoft Copilot, or another named provider, load `references/playbooks/maintenance/cross-platform-ai-citation-loop.md`. Route repeatable panel validation, deterministic metrics, public social discovery, or a human approval queue to `workflows/ai-answer-visibility-loop.md`, then:

- freeze a small, versioned buyer-question set instead of ad hoc prompts;
- save the exact provider, surface, locale, language, account state, and retrieval date for each run;
- record mention presence, cited URLs/domains, source types, page-role gaps, and the minimum answer excerpt needed to interpret the citation;
- record retrieval observability and citation persistence fields without guessing model memory, training data, indexing delays, or a universal citation half-life;
- write the raw observation set to `audits/<date>_provider-citation-observations.json`, or state why no provider citation baseline was collected.

For citation-source/author work, use the bounded Treg adaptation in the same playbook and `assets/citation-source-opportunities.csv`. Verify product fit, the cited page, its byline/editorial team and destination-owned contact route. Unrun provider checks are not zero visibility; label a readiness-only audit. Paid calls, new accounts, installs, outreach and schedules need their own applicable approval. The offline `scripts/audit_evidence_review.py` validates saved evidence states, but does not collect answers or authorise actions.

Keep each provider in its own dataset. These observations are not interchangeable with ordinary Search data, the Google Search Console Generative AI performance report, or Cloudflare's synthetic AEO panel. Do not invent clicks, queries, CTR, conversions, attribution, or a universal GEO score/formula from citation observations.

**Forum and community discovery.** When the audit needs the forum threads Google shows for a buyer prompt, load `references/playbooks/maintenance/google-forum-results-for-ai-visibility.md`. Run the bounded prompt set through Google's Forums tab (or append `&udm=18` to the search URL), record the dated results, and open the threads to check brand or competitor mentions. Treat threads as research leads for genuine participation: a forum result or a mention in a thread is not proof of an AI citation.

**Optional self-reported discovery.** If signup or lead-form evidence is in scope, audit the current “How did you hear about us?” field or recommend a bounded test. Preserve exact wording, answer options, raw responses, response denominator, non-response, form location, locale, and dates. Keep it separate from click attribution and revenue. Never convert self-reported answer share into hidden traffic, view-through conversions, incremental lift, or a causal channel multiplier.

For an explicit **buyer recommendation** question, use the optional mini-panel in the optional buyer-recommendation check and source-claim assessment in `references/playbooks/maintenance/cross-platform-ai-citation-loop.md`, copy `assets/buyer-recommendation-panel.json`, and summarize saved manual labels with `scripts/recommendation_panel.py`. A mention, citation or first list position is not a sole pick. Keep unknown/unrun outcomes, provider contexts and business conversions separate; source revenue/8x/57% claims are not benchmarks. This is optional read-only evidence, not a live-site or tracking change.

### 6. Audit human usefulness, clarity, and evidence

For each priority page:

- Does the opening orient the reader and answer the real question?
- Are claims specific, supported, and attributable?
- Does the page provide original examples, methodology, screenshots, data, or first-hand evidence?
- Are headings, paragraphs, lists, and tables arranged for human comprehension?
- Are author/entity details and update dates accurate where relevant?
- Would a visitor leave satisfied rather than needing a generic summary rewritten elsewhere?

Treat “citability” as a local clarity/evidence heuristic, not a Google requirement. Do not prescribe a fixed word count, fixed answer-block size, or artificial chunking pattern.

For a source-led page-anatomy review, load the **Optional AI-search page-structure review** in `references/playbooks/content/agent-article-production-qa.md` and copy `assets/ai-search-page-review.json`. Apply its ten source-claim checks and optional image-component menu to the actual page type. Keep unrun checks `not_checked`, evidence-backed findings separate from vendor claims, and signup friction separate from ranking. This produces proposed fixes, not live changes or a complete provider citation panel.

### 7. Audit entity consistency and authentic corroboration

Compare the canonical entity name, product/service description, authorship, organization/person schema, social profiles, directories, reviews, and earned coverage. Search the priority topics and inspect which sources are actually cited or ranked.

Flag contradictory names, claims, pricing, or identity details. Recommend only legitimate third-party coverage, reviews, partnerships, references, and links. Never recommend fabricated mentions, paid spam placements, fake discussion, or undisclosed influence. For a brand or organisation site, also review the [About page for AI answers](../references/playbooks/content/about-page-for-ai.md): it should state the company, its history, people, principles, offer and proof in plain language. Treat that guide as a checklist, not a ranking rule.

### 8. Run provider-specific access checks for non-Google platforms

Load `agent-readable-web-delivery.md`. Fetch `robots.txt` and check only providers in scope, using current official documentation:

| Agent | Purpose to verify |
|---|---|
| `OAI-SearchBot` | OpenAI search discovery |
| `GPTBot` | OpenAI model-training control, distinct from search |
| `ChatGPT-User` | User-triggered fetches |
| `Claude-SearchBot` | Anthropic search discovery |
| `ClaudeBot` | Anthropic model-training control |
| `Claude-User` | Anthropic user-triggered fetches |
| `PerplexityBot` | Perplexity search discovery |
| `Perplexity-User` | Perplexity user-triggered fetches |

Provider behavior and names may change; verify before asserting. Respect the owner's licensing/privacy choice. If a desired platform crawler is blocked, report the tradeoff rather than changing policy.

When origin/CDN logs are available, preserve a separate privacy-safe request lane. Verify provider-published IP ranges when possible because user-agent text can be spoofed. Separate documented search, training, and user-triggered roles. Strip secrets, cookies, authorization data, request bodies, and sensitive query strings; use normalized paths and aggregate counts. A request proves neither parsing, indexing, training, citation, nor a business outcome. Save `monitoring/<date>_agent-request-evidence.json` when this lane is used.

`llms.txt` is an informal voluntary map, not a ranking or eligibility requirement. Its absence is not a generic defect and must never be scored against Google. If present, verify that it is current, concise, permission-safe, and useful to a real client. Do not claim that a provider uses it for search, answers, indexing, or training without current first-party evidence.

Compare raw HTML with the rendered page where relevant. HTML remains a first-class representation. Where a real retrieval job justifies Markdown, test an explicit alternate URL and parity with HTML. If `Accept: text/markdown` negotiation is implemented, require correct content types, `Vary: Accept`, HTML fallback, cache tests, and no user-agent sniffing. Flag JS-only key content only when evidence shows a user or scoped fetcher cannot access it.

### 9. Audit evidence formats and agent usability

For a scoped [YouTube pilot](../references/playbooks/content/youtube-aeo-and-editorial-links.md), capture whether the exact video or owned page URL is cited in a Google AI Overview. Record dated query and locale evidence, separately from mentions, referrals and earned links.

Inspect whether useful images, screenshots, video, demos, tables, charts, or original data strengthen understanding and proof.

When browser-agent task completion matters, separately assess:

- visual rendering/screenshots;
- DOM structure and stable controls;
- accessibility tree, names, labels, and errors;
- completion of high-value flows without submitting a consequential action;
- relevant emerging protocols such as UCP.

When an API, connector, MCP server, feed, or other agent-facing product interface is relevant, load `ai-search-commerce-readiness.md`. Test a real user job, authentication/consent, error handling, and confirmation before consequential actions. Separate existing-user usage or retention from new-user acquisition. Reject hidden model incentives, prompt injection, schema bribes, or metadata intended to manipulate recommendations or purchases.

Label this **agent usability**, not a proven Google AI ranking factor.

#### Optional: Agent-marketplace first audit

For a working integration, open the [Postiz marketplace audit](../references/postiz-marketplace-aeo.md#first-audit-one-task-two-surfaces). Start with one buyer task, one direct catalogue, and one justified niche or partner surface. Verify the official route and record observed visibility and first-use friction. This is separate from search and answer citations. Stop before connection or submission.

#### Optional: Check first-party site search for agents

[Cloudflare Search for Agents](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/) is an optional public site-search beta. An enabled zone advertises a same-domain `/.well-known/search` endpoint. It returns retrieved Markdown passages with sources and relevance scores, not a generated answer. This is separate from Markdown for Agents (one page at a time), Cloudflare's synthetic visibility panel, and third-party AI citations. It is not a Google ranking requirement. A client discovering or using the endpoint does not show that major AI apps adopt it.

1. **Before enabling:** On an owned or explicitly authorized domain, check whether a real buyer or documentation task justifies it. Inventory intended public URLs and review what the default crawler can discover through sitemaps and links. Verify the proposed scope excludes private, staging, customer and unpublished content. Keep existing access controls; leave the feature off if the public scope cannot be verified. Record the owner, approved scope, budget and rollback before any change. Check [current AI Search limits and pricing](https://developers.cloudflare.com/ai-search/platform/limits-pricing/) for account-wide ingestion, storage and query usage. Cloudflare lists billing from 1 December 2026; included usage does not guarantee zero cost. This audit does not enable the feature or change access rules.
2. **If already enabled and in scope:** Check that an ordinary public page advertises the expected same-domain endpoint. Use a small fixed set of non-sensitive questions on pricing, limits, features or help; compare the retrieved passages with current canonical public pages. Record date, client, discovery and retrieval separately, plus source, correctness and freshness. Do not send secrets or customer data in test queries. Stop on an access challenge rather than changing policy. Mark absent or untested separately from failed.
3. **After a relevant release:** Recheck the same questions after the index has synced and account for cached results. Route stale or missing public facts to the content owner, and confirmed index or access issues to [Technical SEO Maintenance](technical-seo-maintenance.md). Treat unexpected exposure as a security issue, not an SEO win; notify the owner and stop testing. Record retrieval results separately from citations, traffic and conversions in [Monitoring](monitoring.md). No routine job is implied.

#### Optional: Five page structures for buyer questions

Use the [five-structure guide](../references/ira-five-geo-page-structures.md) and its worksheet to locate one existing canonical page for the buyer task. Check public facts, raw versus rendered content, intent and actual provider citations. Keep Bing grounding data separate from per-run search evidence. Route a justified change to Content Production.

### 10. Audit commerce/current-data consistency when applicable

Load `ai-search-commerce-readiness.md` for retailers, marketplaces, paid products, bookings, or services whose facts change. Compare crawled pages, feeds/APIs actually used by the business, and live state for identifiers, variants, price, currency, availability, language, freshness, shipping/promotions, and policies. Keep visibility, sessions, assisted conversions, transactions, revenue, and causal evidence separate.

### 11. Emit the report

Use this optional-rich input shape. `report.py audit` remains backward compatible with ordinary site-audit findings:

```json
{
  "summary": "...",
  "readiness_verdict": "strong|moderate|weak|blocked",
  "platform_scope": ["google_ai_overviews", "google_ai_mode"],
  "source_versions": {"google_ai_optimization_guide": "2026-07-10"},
  "google_eligibility": {
    "indexed_and_snippet_eligible": "pass|fail|blocked|not_checked",
    "search_console_ai_inclusion": "included|excluded|inherited|blocked|not_checked",
    "crawlable": "pass|fail|blocked|not_checked",
    "javascript_seo": "pass|fail|not_applicable|not_checked",
    "merchant_or_local_surfaces": "pass|fail|not_applicable|not_checked"
  },
  "google_myth_checks": {
    "llms_txt_not_treated_as_signal": "pass|fail",
    "no_chunking_requirement_claim": "pass|fail",
    "no_special_ai_schema_claim": "pass|fail",
    "no_inauthentic_mentions": "pass|fail"
  },
  "google_ai_performance": {
    "status": "available|not_available|blocked|not_checked",
    "date_range": null,
    "evidence": null,
    "limitations": ["no_individual_ai_queries", "no_feature_level_attribution"]
  },
  "agentic_readiness": "assessed|not_applicable|not_checked",
  "dimension_notes": {},
  "findings": []
}
```

Run:

```bash
python3 scripts/report.py audit \
  --workspace <DIR> \
  --title "GEO audit: <domain> <date>" \
  --data <geo-findings.json>
```

Save the exact JSON separately as `audits/<date>_geo-findings.json` for comparison.

---

## Decision points

- **Google page not indexed/snippet-eligible** → Google AI lane is `blocked`; fix ordinary Search eligibility first.
- **Google report unavailable** → record rollout/access ambiguity; do not call it zero visibility.
- **Cloudflare AEO unavailable** → record early-access/account state; do not call it zero visibility or assume a price.
- **Cloudflare panel moves** → compare category, models, and snapshot metadata before interpreting; never claim causality from the score alone.
- **Desired non-Google search crawler blocked** → report the platform-specific tradeoff and ask before any policy change.
- **JS-only key content** → raise severity only when accessibility or scoped fetch evidence supports it.
- **Good rankings but weak observed citation** → inspect content usefulness/evidence and authentic source coverage; do not prescribe hacks.
- **Weak readiness** → prioritize foundations, non-commodity content, authentic corroboration, and measurable gaps.
- **Moderate readiness** → improve entity consistency, valid structured data for normal Search purposes, richer evidence, and platform measurement. Do not prescribe `llms.txt` for Google.
- **Strong readiness** → maintain freshness and monitor dated platform/source changes.
- **Agent-native interface proposed** → require a real user job, safe task-completion test, and separate acquisition/retention evidence; do not build it only to influence a provider answer.

## Routing

- Authority/entity findings → `authority-and-links.md`.
- Provider-specific citation/framing gaps → `category-citation-loop.md` when the issue is coverage/positioning rather than access alone.
- Repeatable answer panels, separated metrics, public social evidence, and approval queues → `ai-answer-visibility-loop.md`.
- Content fixes → `content-production.md`.
- Indexing/rendering/technical issues → `site-audit.md` or `technical-seo-maintenance.md`.
- Valid schema gaps → `schema-types-reference.md`.
- Google AI reporting → `google-generative-ai-visibility.md`.
- Cloudflare readiness/AEO/operator evidence → `cloudflare-agent-readiness-and-aeo.md`.
- Feed/live-state contradictions → `ai-search-commerce-readiness.md` and the owning backlog.

## Done when

Platform scope and project-specific provider priority are explicit; Google and non-Google claims are separated; Google eligibility, myth checks, and report availability are recorded when applicable; any Cloudflare readiness, synthetic AEO-panel, and first-party operator evidence is captured in separate lanes with access state and limitations; provider-specific citation baselines are captured when citation diagnosis is in scope; any self-reported discovery evidence remains separate from attribution; priority pages have evidence-backed findings; agent usability and agent-native product readiness are separately labelled; every recommendation has a concrete fix and owner; the qualitative verdict is assigned; and both Markdown and raw JSON artifacts exist.

## Local AI first-party evidence

For an eligible local-business task, load `references/playbooks/maintenance/local-ai-first-party-evidence.md`. Copy
`assets/local-ai-evidence-ledger.json` and run `python3 scripts/local_ai_evidence_check.py <ledger.json>` against saved
records only. Keep unique-domain share separate from citation volume and Maps separate from AI Overviews, AI Mode,
and ChatGPT. Capture exact prompt/location/locale/account/panel/time; keep no-answer checks separate from unavailable
retrieval. Map verified facts to existing pages before proposing a new local page. All changes remain draft-only until
explicit approval; saved observations do not prove traffic, revenue, or causality.
## Product-led AEO gap-to-action extension

For a HubSpot-style strategy or a site-specific full evaluation pack, load
`references/hubspot-aeo-gap-to-action.md`. It maps all 12 source points into these
existing workflows and supplies `assets/aeo-gap-action-map.csv` and
`assets/aeo-site-evaluation-brief.md`. Reuse current evidence, panels, tickets, and
source custody; source results are self-reports, not promised uplifts. Research and
drafts do not authorize external writes, spend, publication, schedules, or deployment.
