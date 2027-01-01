# agent-seo-blueprint

A comprehensive, **agentic SEO skill** for Claude Code (and compatible agents). It pairs a distilled SEO
**methodology** — mirrored from a full SEO course and made searchable — with **runnable pipelines** that execute that
methodology against live data (Ahrefs, Google Search Console, GA4, live SERP, PageSpeed/Lighthouse) and write artifacts
into a per-project workspace.

Think of it as two planes that reference each other:

1. **Knowledge layer** — 96 original-wording playbooks covering the entire course (62 lessons, proven
   coverage) plus operational article-production QA, directory/entity-submission, hosted-publishing experiments, press-release distribution, and technical/AI-search playbooks,
   plus a searchable course index so any agent can answer
   *"what does the course say about X?"* and pull the right playbook.
2. **Pipeline layer** — 13 workflows total: 5 core pipelines, 4 operational deep dives, 1 recurring delivery wrapper, 1 bounded change-and-sitemap review, and 2 end-to-end planning
   workflows that compose those playbooks, drive the data integrations, summon customer-persona subagents for ideation, and produce concrete
   deliverables.

> **Self-contained:** clones and runs with **no API keys and no `pip install`** — data access and full-text search are
> optional add-ons. Independent reimplementation; not affiliated with, sponsored by, or endorsed by any course author.

---

## Table of contents

- [Highlights](#highlights)
- [How it works](#how-it-works)
- [Repository layout](#repository-layout)
- [The knowledge layer](#the-knowledge-layer-98-playbooks)
- [The workflows](#the-workflows-15-runbooks)
- [Proposed requirements for ongoing SEO maintenance](docs/seo-maintenance-prd.md)
- [Data integrations](#data-integrations)
- [ICP persona subagents](#icp-persona-subagents)
- [Scripts reference](#scripts-reference)
- [Per-project workspace](#per-project-workspace)
- [Install](#install)
- [Quick start](#quick-start)
- [Self-contained design & the private `_source/`](#self-contained-design--the-private-_source)
- [Guardrails](#guardrails)
- [Extending the skill](#extending-the-skill)
- [Methodology, attribution & license](#methodology-attribution--license)

---

## Highlights

- **Searchable course brain** — `search_course.py "<topic>"` ranks all 62 lessons (titles, intent aliases, takeaways,
  summaries) and returns the matching **distilled playbooks** to read. Natural phrasing works: *"niche to build a
  startup"*, *"latent semantic keywords"*, *"keyword gap analysis"*.
- **98 playbooks**: 37 course distillations plus 61 operational additions for article QA, schema/E-E-A-T,
  programmatic patterns, authority acquisition, statistics-page link earning, contextual internal-link audits, agent-readable delivery and privacy-safe
  request evidence, technical maintenance, GSC opportunity mining, GSC query-gap content discovery, Google-only AI visibility, cross-platform citation
  evidence, mechanic-first experiments, topic architecture, evidence-led hosted publishing and press releases, government supplier registry screening, deterministic planning,
  SERP-regime grading, and adversarial rollout design;
  `coverage-map.md` proves all 62 lessons map to at least one course-derived playbook.
- **AI-search evidence stays separated** — provider citations, ordinary search, optional self-reported discovery, privacy-safe
  request logs, and business outcomes are distinct evidence lanes. HTML stays first-class; optional Markdown, content
  negotiation, and `llms.txt` need a real user job and do not become ranking or citation claims. Agent-native interfaces
  must use consent and safe confirmation boundaries; connectors, schema, and community content are never recommendation-manipulation shortcuts.
- **13 workflows**: five core pipelines, four operational deep dives, one recurring delivery wrapper, one bounded product-code/competitor-sitemap review queue, and two end-to-end planning workflows for a full
  SEO master plan and a BOFU→MOFU→TOFU rollout.
- **10 integration references** covering Ahrefs, GSC, Bing Webmaster Tools (saved exports/browser only), GA4, live SERP, PageSpeed/Lighthouse, DataForSEO, CWV thresholds, Linkdr review, and public social research.
- **Dual-engine page-query coverage** — optional [Google + Bing review](references/playbooks/maintenance/content-opportunity-audit-and-measurement.md#optional-google--bing-page-query-coverage-review), [ledger template](assets/gsc-bing-query-coverage.json), and [synthetic worked example](examples/gsc-bing-query-coverage.md). Discover queries together; keep metrics separate; draft only after page/intent checks.
- **ICP persona subagents** — summon Opus subagents that role-play ideal customers to ideate content angles, surface the
  exact phrases people search, and pressure-test niches.
- **Per-project workspace** — config + dated artifacts (audits, keyword maps, briefs, source packets, drafts,
  content-QA reports, monitoring history, outreach).
- **Zero dependencies** — every script is Python 3 standard library only. **No `pip install`, no API key required** to
  start.

---

### Dated directory discovery inventory

The [RankInPublic source inventory](assets/rankinpublic-directory-source-20261023.csv) retains all 201 publicly delivered records from Antonio Escudero's 23 October comment link, with main/open-PR/name-only coverage and per-type fit gates. It is discovery-only, not 11,464 verified directories or permission to submit. See the [directory playbook intake](references/playbooks/authority/directory-submissions.md#rankinpublic-comment-list-intake--23-october-2026) before promoting any lead.

## How it works

```
User intent ─▶ SKILL.md (router)
                  │
                  ├─▶ "what does the course say about X?" ─▶ scripts/search_course.py ─▶ lessons + playbooks
                  │
                  └─▶ a job (research / content / audit / authority / monitoring)
                          │
                          ├─ resolve/create the per-project workspace (scripts/workspace.py)
                          ├─ load the relevant playbooks for the *method*  (references/playbooks/…)
                          ├─ pull live data (scripts/*  ⇄  references/integrations/*)
                          ├─ (optional) summon ICP persona subagents (agents/…)
                          └─ write artifacts to the workspace (scripts/report.py ⇄ assets/ templates)
```

Workflows **orchestrate**; playbooks hold the **method**. This keeps concepts in one place and lets pipelines stay thin.

---

## Repository layout

```
SKILL.md                       # intent router + how-to-use (the entry point)
DESIGN.md                      # architecture & design spec
README.md                      # this file
references/
  playbooks/                   # 98 playbooks (37 course distillations + 61 operational additions)
    research/        (12)       # keyword research, intent, metrics, winnability, number reconciliation…
    content/         (29)       # programmatic SEO, topic architecture, schema/E-E-A-T, image search, articles…
    authority/       (23)       # editorial intent, statistics pages, supplier registries, hosted publishing, press releases, directories, Wikipedia, affiliate, outreach…
    foundations/     (7)        # SEO philosophy/process + AI guidance + mechanic-first/adversarial experiments
    maintenance/     (27)       # updates, technical/internal-link SEO, GSC query gaps, agent delivery, SERP features, AI evidence
  course-index/
    course-index.json          # searchable index: 62 lessons → summary, takeaways, aliases, playbooks
    course-index.md            # human-readable mirror (6 chapters, 62 lessons)
  integrations/                # 10 source/threshold references, including Bing, DataForSEO, CWV, Linkdr review, and public social research
  coverage-map.md              # proof: every lesson → its playbook(s)
workflows/                     # 15 runbooks, including the ongoing internal-link tiering programme (table below)
  research-and-ideation.md  content-production.md  site-audit.md
  authority-and-links.md    monitoring.md         technical-seo-maintenance.md
  geo-audit.md              category-citation-loop.md
  ai-answer-visibility-loop.md
  full-master-plan.md       full-funnel-rollout.md
  recurring-work-delivery.md
  change-and-sitemap-review.md
agents/
  icp-persona.md               # launcher template for ONE persona subagent
  synthesizer.md               # merges N persona outputs into ranked insights
  personas/                    # reusable persona library + 2 examples
scripts/                       # Python 3 stdlib only — no pip deps
  search_course.py  workspace.py  report.py            # core
  weekly_gsc_actions.py                              # saved work-list validation; no execution
  ahrefs_client.py  gsc_pull.py  ga4_pull.py           # data (API or browser fallback)
  dataforseo_client.py  serp_capture.py  pagespeed_run.py
  forecast.py  master_plan_workflow.mjs  master_plan_cascade.mjs  funnel_rollout_cascade.mjs
  prompt_panel.py  social_fetch.py  geo_metrics.py  rank_social_opportunities.py  approval_queue.py
  change_review.py  sitemap_snapshot.py  review_inputs.py
assets/                        # fill-in templates emitted into the workspace
  audit-report.md  content-brief.md  keyword-map.csv
  directory-discovery-sources.csv  directory-submission-tracker.csv
  startup-backlink-candidates.csv  # 194 directory mentions + one hosted-publishing intake → 190 research leads
  startup-backlink-candidates.csv  # 146 directory mentions + one hosted-publishing intake → 142 research leads
  backlink-method-research.csv  # 26 source-attributed research rows; not submission approval
  backlink-method-source-review-20261024.json  # quoted chain, observed comments and exact sample limits
  voidyaps-missing-candidates.csv  # 77 additional unverified leads, deduplicated against main and open intakes
  voidyaps-directory-intake-20261103.csv  # all 186 source rows, coverage, exclusions and provenance
  hosted-publishing-experiment.csv  # per-site fit, approval, rendered-link, index, referral, and outcome evidence
  topic-architecture-map.csv  internal-link-ledger.csv  internal-link-opportunity-review.csv
  press-release-distribution-registry.csv  statistics-page-brief.csv
  search-led-expert-answer-map.csv  content-opportunity-ledger.json  organization-entity-identity-audit.csv  outreach-email.md  monitoring-snapshot.md
  search-led-expert-answer-map.csv  content-opportunity-ledger.json  vendor-owned-commercial-citation-audit.csv  outreach-email.md  monitoring-snapshot.md
  search-led-expert-answer-map.csv  content-opportunity-ledger.json  outreach-email.md  monitoring-snapshot.md
  sitemap-cohort-evidence.csv     # bounded index/child reporting evidence; no GSC writes
  search-led-expert-answer-map.csv  content-opportunity-ledger.json  weekly-gsc-action-queue.json  outreach-email.md  monitoring-snapshot.md
  source-to-page-map.json  competitor-sitemap-snapshot.schema.json
_source/                       # PRIVATE, gitignored — paid-course transcripts (NOT in this repo)
```

---

## The knowledge layer (98 playbooks)

After collecting scored buyer answers, [review cited sources](references/playbooks/maintenance/buyer-citation-review.md) to choose an evidence test, page update or factual correction.

Before a site change, use the [AI visibility checklist](references/playbooks/maintenance/aeo-baseline.md) and [blank worksheet](assets/aeo-baseline.csv) to record citations, visits and sales separately.

Each playbook is original wording with a consistent shape: **What it is · When to use · Method · Decision criteria /
heuristics · Example · Pitfalls · Related**. Frontmatter tags the `source_lessons` and any `tools` it uses.

**research/** — `keyword-fundamentals` · `search-intent` · `match-and-exceed` · `seo-metrics` ·
`keyword-research-tools` · `finding-and-validating-niches` · `competitor-research` · `keyword-to-sitemap` ·
`research-for-existing-sites` · `number-reconciliation` · `winnability-and-serp-regimes`

**content/** — `content-fundamentals` · `youtube-aeo-and-editorial-links` · `content-types-overview` · `cross-platform-commercial-intent-distribution` ·
`programmatic-seo` · `free-tools-strategy` · `content-pages` · `landing-pages` · `articles` · `content-rings` ·
`on-page-optimization` · `content-what-not-to-do` · `image-search-optimization` · `agent-article-production-qa` · `search-console-first-article-writing` ·
`programmatic-pattern-library` · `topic-architecture-and-internal-link-ledger` · `full-funnel-rollout` ·
`eeat-framework` · `schema-types-reference` · `organization-entity-reconciliation`
`programmatic-pattern-library` · `topic-architecture-and-internal-link-ledger` · `internal-linking-optimisations` · `full-funnel-rollout` ·
`eeat-framework` · `schema-types-reference`

**authority/** — `understanding-authority` · `link-stealing` · `outdated-resource-replacement` · `editorial-link-intent-and-assets` · `statistics-page-link-earning` · `affiliate-programs` ·
**authority/** — `guest-article-discovery-and-validation` · `understanding-authority` · `link-stealing` · `editorial-link-intent-and-assets` · `statistics-page-link-earning` · `affiliate-programs` ·
`acquiring-domain-authority` · `haro` · `manual-outreach` · `building-an-audience` · `content-rings-for-links` ·
`directory-submissions` · `startup-backlink-directory-submissions` · `government-supplier-registry-profiles` ·
`hosted-publishing-experiments` · `wikipedia-dead-link-building` · `press-release-distribution` ·
`other-link-building` · `linkbuilding-what-not-to-do`

**foundations/** — `agent-discoverable-product-growth` · `seo-philosophy` · `seo-and-ai-future` · `google-generative-ai-search-official` ·
`seo-process-overview` · `adversarial-agent-orchestration` · `mechanic-first-growth-experiments`

**maintenance/** — `buyer-citation-review` · `local-business-profile-audit` · `navigating-google-updates` · `keyword-intent-evolution` · `staying-ahead-with-backlinks` ·
`measuring-seo-results` · `seo-operational-checklist` · `technical-seo-maintenance` ·
`gsc-position-4-20-opportunity-mining` · `gsc-query-gap-content-loop` · `content-opportunity-audit-and-measurement` · `weekly-gsc-action-queue` · `google-generative-ai-visibility` · `ai-search-commerce-readiness` ·
`cloudflare-agent-readiness-and-aeo` · `cross-platform-ai-citation-loop` · `vendor-owned-commercial-query-citations` · `ai-overviews-and-serp-features` · `gsc-zero-click-untargeted-query-triage` ·
`change-and-sitemap-review` ·
`agent-readable-web-delivery` · `contextual-internal-link-architecture`

> **Flagship play:** proactive niche discovery — mining search data for a low-KD, buildable gap with a real LSI cluster
> behind it, to build a product/startup around. See `research/finding-and-validating-niches.md` (the Ahrefs data-dump
> hunt + validation gauntlet + cluster sizing + walk-away rules).

---

## The workflows (15 runbooks)

Each runbook has frontmatter (`goal`, `playbooks`, `scripts`, `integrations`, `outputs`) and concrete numbered steps.

| Workflow | What it does | Key outputs |
|---|---|---|
| **research-and-ideation** | niche find/validate → keyword research → competitor gaps → match-and-exceed → keyword→sitemap/topic architecture; can evaluate observed tactics and summon ICP personas | keyword map, sitemap, optional topic/link ledgers |
| **content-production** | content-type and SaaS-family selection → brief/topic architecture → optional cross-platform map → optional evidence packet, draft, anti-slop rewrite, lint, bounded QA | content brief; optional topic/link ledgers, distribution map, source packet, review draft, QA report |
| **internal-link-tiering** | the main ongoing internal-link programme: tier pages by money value, add contextual up-tier links, review every 14 days with Search Console evidence | tier map, edge ledger, 14-day review note |
| **site-audit** | technical + on-page + content + opportunity + authority audit; optional contextual-link/orphan evidence | prioritized, severity-ranked fix list; optional internal-link architecture ledger |
| **authority-and-links** | pick tactics, including one-site hosted-publishing pilots and bounded press-release distribution → ranked opportunity list → **drafted** outreach/releases (never auto-sent) | opportunity list, outreach drafts, optional hosted-publishing/press-release plans |
| **monitoring** | rank/traffic snapshots + GSC 4–20 and recurring measured content opportunities + optional Google AI, Cloudflare agent/AEO, provider citation, privacy-safe request-log, and internal-link evidence + update response + ROI measurement | ordinary-search, opportunity, request, architecture, and separated AI-evidence snapshots |
| **change-and-sitemap-review** | pinned product-code changes and dated saved competitor sitemap comparisons; no automatic edits or ranking claims | candidate review queue and source fingerprints |
| **technical-seo-maintenance** | recurring indexation, crawlability, schema, CWV, rendering, hygiene, optional agent delivery, and contextual-link review | evidence ledger and prioritized maintenance report |
| **geo-audit** | Platform-scoped AI-search audit with official Google eligibility/reporting plus optional Cloudflare, provider citation, agent-readable delivery, and privacy-safe request lanes | readiness report and raw findings |
| **category-citation-loop** | choose a truthful category phrase, build evidence, and monitor platform-specific buyer-question citations | category/citation baseline and loop plan |
| **ai-answer-visibility-loop** | freeze buyer questions, measure provider-separated answer visibility, collect public social evidence, and review evidence-led community reply drafts | answer metrics, social candidates, non-executing approval queue and reply-review packet |
| **full-master-plan** | build an evidence-grounded end-to-end SEO plan; use the adversarial cascade for exhaustive work | master plan, executive summary, source data, reconciled forecast |
| **full-funnel-rollout** | extend an existing plan into gated BOFU→MOFU→TOFU delivery waves | rollout plan, funnel map, entry/exit/kill gates |
| **recurring-work-delivery** | manual daily/weekly/monthly/release-triggered preparation; route bounded work to existing workflows without activating timers or writes | reviewed-work ledger, weekly change review, monthly outcome review |

---

## Normal and optional Tibo paths

The normal research -> content -> authority -> monitoring plan stays the default. For the complete eleven-lesson source review, read `references/tibo-growth-lessons.md` and use `assets/tibo-growth-lessons.csv`. Each row reuses an existing workflow and playbook; no vendor subscription is required.

For an explicitly requested coordinated Tibo pilot, use `workflows/ai-answer-visibility-loop.md#optional-tibo-path`. It returns to the same normal workflows, holds external actions for exact approval, avoids review/engagement manipulation and measures provider observations separately from product outcomes. This adds no new workflow count, scheduler or installed integration.

## Data integrations

Each source has a reference doc (`references/integrations/<src>.md`) covering **what it provides**, the **API path**
(env-var auth + endpoints), the **browser-fallback procedure** (driven by Claude's Chrome integration when no key is
present), rate limits/ToS notes, and the **JSON output shape** that plugs into `report.py`.

| Source | Script | API? | Notes |
|---|---|---|---|
| Ahrefs | `scripts/ahrefs_client.py` | API if `AHREFS_API_KEY`, else browser | site explorer, keywords, backlinks, content gap |
| Google Search Console | `scripts/gsc_pull.py` + browser export | API/browser for ordinary Search; browser/export for limited-rollout AI report | clicks/impressions/positions plus separate Google AI impression snapshots |
| GA4 | `scripts/ga4_pull.py` | API if creds, else browser | traffic & conversions for ROI |
| Live SERP | `scripts/serp_capture.py` | browser only (Chrome) | match-and-exceed, intent, content-type research |
| PageSpeed / Lighthouse | `scripts/pagespeed_run.py` | public API (key optional) | Core Web Vitals for audits |
| DataForSEO | `scripts/dataforseo_client.py` | API if `DATAFORSEO_LOGIN` + `DATAFORSEO_PASSWORD` | bulk keywords, SERPs, backlinks, and structured research |
| Public social research | `scripts/social_fetch.py` | Reddit RSS/Atom in v0.1 | public thread/search evidence; read-only, cached, no authentication |

The skill **never** enters passwords or completes OAuth itself — it directs you to log in / authorize, then reads the
session. Secrets are referenced by env-var name in the workspace `project.json`, never stored in plaintext.

---

## ICP persona subagents

- `agents/icp-persona.md` — launcher template for one persona; fill the `{{PLACEHOLDERS}}` (persona, context, the
  product/niche). Dispatch **3–6 in parallel** via the Agent tool with `model=opus` for divergent ideation.
- `agents/synthesizer.md` — merges the persona outputs into ranked content angles, intent-clustered keyword seeds, and
  a niche-validation verdict. Feeds the research-and-ideation workflow.
- `agents/personas/` — reusable persona library (README + two distinct examples).

Each persona surfaces jobs-to-be-done, pains, the literal queries they'd type (short- and long-tail), buying triggers,
objections, where they hang out, and willingness-to-pay signals.

---

## Scripts reference

All command-line tools use the Python 3 standard library and support `--help`. Shared `review_inputs.py` is a library, not a command.

The offline change-review workflow has no network, paid service, website write, schedule or auto-merge path.
See [its runbook](workflows/change-and-sitemap-review.md) for baseline setup and bounded commands.
Commercial query discovery: [method and input contract](references/gsc-commercial-query-triage.md). Run `python3 scripts/gsc_commercial_queries.py assets/gsc-commercial-query-example.json --as-of 2026-10-21` for a synthetic, offline review. Keep live query exports private; matching terms are not proven intent.


All Python 3 standard library only. Every script supports `--help`.

```bash
# Course search — "what does the course say about X"
python3 scripts/search_course.py "programmatic seo"            # lessons + playbooks
python3 scripts/search_course.py "haro" --json                 # machine-readable
python3 scripts/search_course.py "user intent" --full          # also search transcripts (needs local _source/)

# Per-project workspace
python3 scripts/workspace.py status --path ./seo-workspace/mysite
python3 scripts/workspace.py init  --path ./seo-workspace/mysite --name mysite --domain mysite.com --niche "ai tools"
python3 scripts/workspace.py show  --path ./seo-workspace/mysite

# Offline product-copy and saved sitemap review (explicit inputs; no website writes)
python3 scripts/change_review.py --repo /path/to/product --base LAST_REVIEWED_COMMIT --head CURRENT_COMMIT --map /path/to/source-to-page-map.json --output review.json
python3 scripts/sitemap_snapshot.py snapshot --input saved.xml --source https://competitor.example/sitemap.xml --observed 2026-10-14T09:00:00+01:00 --output current.json
python3 scripts/sitemap_snapshot.py compare --baseline previous.json --current current.json --output comparison.json

# Render artifacts (templates in assets/)
python3 scripts/report.py keywords   --workspace ./seo-workspace/mysite --data keywords.json   # → CSV
python3 scripts/report.py audit      --workspace ./seo-workspace/mysite --title "Audit" --data findings.json
python3 scripts/report.py monitoring --workspace ./seo-workspace/mysite --data snapshot.json

# Data sources (API where available, else they print the browser-fallback procedure)
python3 scripts/pagespeed_run.py https://example.com           # public API, no key needed
python3 scripts/ahrefs_client.py overview --domain example.com # needs AHREFS_API_KEY, else browser fallback
python3 scripts/serp_capture.py "ai headshot generator"        # prints the Chrome capture procedure
python3 scripts/dataforseo_client.py --help                     # bulk structured SEO data when credentials exist
python3 scripts/forecast.py --help                              # deterministic click-curve + AIO-haircut forecast
python3 scripts/prompt_panel.py panel.csv --json                # validate a versioned buyer-question panel
python3 scripts/social_fetch.py fetch <reddit-thread-url>       # normalized public Reddit evidence
python3 scripts/geo_metrics.py answer-runs.jsonl --brand acme   # provider-separated answer metrics
```

---

## Per-project workspace

One folder per site holds `project.json` (domains, niche, competitors, data-source config, monitoring settings) plus
dated artifacts in `audits/ keywords/ briefs/ monitoring/ outreach/ research/`. Workflows always resolve the workspace
first and **ask before creating one** if none exists.

---

## Install

```bash
git clone https://github.com/StoicEnso/agent-seo-blueprint.git ~/.claude/skills/agent-seo-blueprint
```

The skill is then available to Claude Code immediately. Verify:

```bash
cd ~/.claude/skills/agent-seo-blueprint
python3 scripts/search_course.py "find a niche to build a startup"
python3 scripts/workspace.py status --path ./seo-workspace
```

No `pip install`. No API key required to start.

---

## Quick start

Ask the agent things like:

- *"What does the course say about programmatic SEO?"* → search returns the lessons + `content/programmatic-seo.md`.
- *"Find me a buildable niche to start a product around."* → runs `research-and-ideation` (the data-dump hunt + validation).
- *"Do a keyword-gap analysis for mysite.com vs competitorA.com, competitorB.com."* → Ahrefs Content Gap → triaged keyword map.
- *"Audit mysite.com's SEO."* → `site-audit` → prioritized, severity-ranked fix list.
- *"Find link opportunities for mysite.com."* → `authority-and-links` → opportunity list + drafted outreach (you approve before sending).
- *"Can Telegra.ph give all my sites dofollow links?"* → `hosted-publishing-experiments` + `authority-and-links` → evidence-led fit rows and one held pilot; no dofollow/indexing promise and no automatic page creation.
- *"Set up weekly rank/traffic monitoring."* → `monitoring` → snapshots + optional schedule.
- *"Which pages appear in Google AI Overviews or AI Mode?"* → `monitoring` + `google-generative-ai-visibility` → Google AI impressions, clicks and CTR when exposed; Insights query groups and property-group data stay in separate views.
- *"What does Cloudflare show about agent access, AI citations, and operator traffic?"* → `geo-audit` or `monitoring` + `cloudflare-agent-readiness-and-aeo` → three separate evidence lanes with access state and limitations.
- *"Show me how ChatGPT/Copilot/Perplexity/Claude cite us for buyer questions."* → `geo-audit` or `category-citation-loop` + `cross-platform-ai-citation-loop` → provider-specific observation sets with separated metrics.
- *"Do vendor-owned comparison pages get cited for commercial queries?"* → `vendor-owned-commercial-query-citations` + `category-citation-loop` → source-owner audit, fair page gate, and provider-specific retest with no citation promise.
- *"Track AI answers and find relevant Reddit discussions without posting."* → `ai-answer-visibility-loop` → a versioned question panel, public social evidence, separated metrics, ranked research candidates, and a non-executing approval queue. Optional reply packets require verifiable authority, a useful answer, mechanism detail, respectful correction, value-led follow-up, clear affiliation, and exact approval before posting.
- *"Which queries rank in positions 4–20 and are worth improving?"* → `monitoring` + `gsc-position-4-20-opportunity-mining`.
- *"Audit whether my product data and checkout are ready for AI agents."* → `geo-audit` + `ai-search-commerce-readiness`.
- *"Check our Brave Search coverage or submit these approved URLs."* → existing `site-audit` / `technical-seo-maintenance` + the supplemental Brave procedure; submission acceptance is not indexing, a backlink, or traffic.
- *"Set up a recurring technical SEO maintenance pass."* → `technical-seo-maintenance`.

---

## Self-contained design & the private `_source/`

This repo is **self-contained**: a fresh clone validates and runs (search, workspace, report, all data scripts) with no
extra setup. What's *not* shipped is the paid-course **transcripts** — they are private and never redistributed.

- The included `references/course-index/` provides summaries, key takeaways, and playbook links, so search and routing
  work fully **without** transcripts.
- Only `search_course.py --full` (transcript full-text search) needs a local `_source/transcripts/`, and it degrades
  gracefully when absent.
- If you own the course, drop your own `.txt` per lesson (named `<chapter>-<lesson>_<slug>.txt`) into
  `_source/transcripts/` to enable `--full`. See `_source/SOURCE.md`.

---

## Source review: backlink tactics

The [31 October Borja review](audit-log/2026-10-31-borja-backlink-tactics.md) maps all 69 numbered source entries to 12 existing method families. It rejects exchange conditions, separates author claims from evidence, and avoids duplicating open PRs. Research and drafts only; no outreach or publication is authorized.

## Guardrails

- **Irreversible actions** (publishing content, sending outreach/email, submitting forms, disavow uploads) are **drafted
  only** and require explicit user confirmation. Nothing is auto-sent or auto-published.
- **AI-search evidence** stays provider-specific: Google-reported AI clicks, impressions and CTR stay separate from cross-platform citation observations. Neither dataset implies conversions, revenue, or a universal GEO score.
- **Cross-platform citation tactics** must stay truthful: no fabricated mentions, spam, fake discussion, or undisclosed influence. The vendor-authored 14.7K Copilot-citation field claim is treated only as unverified input, never as a benchmark or causal proof.
- **Agent-readable delivery is optional infrastructure**: preserve HTML, require a real consumer for Markdown,
  negotiation, or `llms.txt`, use `Vary: Accept` when negotiating, and keep sanitized request evidence separate from
  indexing, training, citations, and business outcomes. User-agent text alone does not verify provider identity.
- **Internal-link field thresholds are not ranking laws**: separate contextual from template/navigation edges, verify
  orphan candidates against site inventories, use natural accessible anchors, and never automate a fixed four-link rule.
- **Topic architecture** maps distinct user jobs and contextual links; it never fabricates a topical-authority score or creates thin pages to inflate depth.
- **Hosted-publishing/API experiments** use one original, useful, site-specific pilot. Telegra.ph submission is technically possible through its official API, but inspected external links were `nofollow`; `index, follow` is crawl eligibility, not guaranteed indexing. Verify rendered public HTML and business outcomes. Reject unlimited, duplicated, spun, doorway, or exact-match-anchor batches, and require exact-write approval.
- **Press-release distribution** is for real news with current first-party terms, rights-safe copy, an owned evidence hub, and explicit submission approval. It compares the actual job—zero-cost rehearsal, measured broad syndication, Google Business Profile map support, or journalist reach—rather than buying on headline outlet/backlink counts. It never promises followed links, fast indexing, Google News, ranking, traffic, citations, or sales.
- **Creator tactics** are observations. The agent extracts the proposed mechanism, records alternative explanations, and pre-registers one bounded reversible test before adoption.
- **SERP/Google reads** are for personal research — modest volume, respect bot detection, never bypass CAPTCHAs.
- **Auth** is always performed by you (login/OAuth); the skill reads the authorized session and never handles passwords.

---

## Guest-article discovery and validation

Use [guest-article-discovery-and-validation](references/playbooks/authority/guest-article-discovery-and-validation.md) for a bounded niche search, current first-party rules, sample articles and truthful DRAFT pitches. Copy `assets/guest-article-opportunity-ledger.json`. `scripts/guest_article_review.py queries --keyword "garden design"` produces query ideas only; `scripts/guest_article_review.py validate <ledger.json> --evidence-root <packet-dir>` checks saved evidence offline. Unknown fees are not free. No network collection, outreach, payment, publication, scheduler or merge authority is added.
## Railway marketing and agent discovery

The [interview source guide](references/sources/railway-interview-source-guide.md) links all 24 lessons to the official full transcript and video. It contains short exact quotations and original source summaries, not a republished transcript. The updated PDF includes this guide as an appendix.

Read the [complete 24-mechanism marketing playbook](references/playbooks/foundations/agent-discoverable-product-growth.md), the [Linkdr skill review](references/integrations/linkdr-review.md), and the [source/coverage map](references/railway-marketing-source-map.json). Copy the non-executing [experiment worksheet](assets/agent-product-growth-experiment.csv). The [full PDF field guide](docs/field-guides/railway-marketing-playbook.pdf) contains the playbook, vendor review and source appendix. Founder reports, current documentation, sales claims and proposed tests remain separate. No installations, checkout, outreach, payment, schedules, production writes or merges are authorised.

## Evidence-led buyer shortlists

Use the [buyer-shortlist production guide](references/playbooks/content/evidence-led-buyer-shortlists.md), [14-step and six-idea source map](references/commercial-shortlist-source-map.json), and non-executing [brief template](assets/commercial-shortlist-brief.json). This supplements existing citation-audit and content workflows. Creator results remain unverified; no publication, outreach or purchase is authorised.

## Extending the skill

1. Add a playbook under `references/playbooks/<area>/` using the standard frontmatter + section shape.
2. Map it to its lesson(s) in `references/course-index/course-index.json` (and add `aliases` for searchability).
3. Reference it from the relevant `workflows/*.md`.
4. Validate: `python3 ~/.claude/skills/skill-creator/scripts/quick_validate.py .`

---

### Optional buyer-recommendation check

The existing [citation loop](references/playbooks/maintenance/cross-platform-ai-citation-loop.md#optional-buyer-recommendation-mini-panel) now distinguishes sole buyer picks, ties, options, mentions and citations. Use the [unconfigured mini-panel](assets/buyer-recommendation-panel.json) and offline `scripts/recommendation_panel.py` summarizer for saved, manually reviewed observations. No provider requests or site changes run. Small samples, missing answers and contexts stay explicit; source income, 8x conversion and 57% prevalence claims are not benchmarks.
## Recent source-led extensions

- [AEO buyer-intent/entity review and conditional LobeHub MCP directory path](references/audit-log/2026-11-08-aeo-positioning-and-lobehub.md): original source assessment, an empty approval-gated test template and one unverified marketplace candidate. No new playbook or live automation.

## Methodology, attribution & license

The methodology is **distilled in original wording** from a paid SEO course. Methods, processes, and facts are not
copyrightable; the course **transcripts themselves are not included** and are never redistributed. Everything shipped
here (playbooks, index summaries, workflows, scripts) is original synthesis. Not affiliated with, sponsored by, or
endorsed by the course author.

**License:** MIT — see [`LICENSE`](LICENSE). Covers the original work in this repo (playbooks, course index, workflows,
scripts, templates). Course transcripts are not included and are not covered.

## Launch-site source audit (20 September 2026)

The [94-site reconciliation](assets/launch94-readme.md) separates 47 existing entries, 11 entries in pending LaunchRepo changes, 35 new unverified research leads, and one deferred site. The [supplemental candidate data](assets/launch94-missing-candidates.csv) contains source claims only, not approved submission targets.

## Source-backed questions and YouTube briefs

Use [question research and YouTube](references/question-research-and-youtube.md) to join permitted PAA, review, YouTube-comment/transcript, GSC and support observations to existing page ownership and video briefs. This extends the current research/content/distribution workflows.

- `dataforseo_client.py` now retains raw PAA and video groups in normalized SERPs, even when organic results are truncated.
- `question_research.py import-serp ... --evidence ... --locale en-US` imports a saved normalized response.
- `question_research.py merge ...` / `check-bank ...` validate evidence and deduplicate records, not people or market demand.
- `question_research.py brief bank.json plan.json` prepares an incomplete draft packet linked to sources and an owned page.
- `question_research.py check-brief ...` checks draft completeness; it never grants publication approval.

The new script is offline. It is not a live review/YouTube collector, video generator or publisher. Examples are synthetic and must be replaced. A script is not a recorded transcript. Run `python3 -m unittest tests.test_question_research -v` for the new fixture tests; use `python3 -m unittest discover -s tests` for all regressions.
## Local AI evidence audit

For real local businesses, load [the first-party evidence playbook](references/playbooks/maintenance/local-ai-first-party-evidence.md).
It screens BrightLocal's domain-share and citation-volume claims, preserves methodology discrepancies, audits truthful
owned-page facts, and keeps Maps and AI services separate. The saved-record validator is offline and read-only.

```bash
python3 scripts/local_ai_evidence_check.py assets/local-ai-evidence-ledger.json
python3 -m unittest discover -s scripts -p "local_ai_evidence_test.py"
python3 -m unittest discover -s tests -p "test_*.py"
```

The empty template is not a live observation. Synthetic fixtures do not demonstrate customer visibility or results.
### Local-profile evidence templates

The local-profile audit includes [evidence-quality guidance](references/local-profile-evidence-quality.md),
a [verified business brief](assets/local-business-context.json), an [observation ledger](assets/local-profile-observations.csv),
and a [rights-aware photo plan](assets/local-photo-plan.csv). These blank examples belong in private project workspaces when filled.
Keep unavailable fields unknown, review counts sample-scoped, and every profile edit approval-gated.
### Sitemap cohort evidence

For an applicable indexation question, run the cohort pass in `workflows/technical-seo-maintenance.md`. Copy the empty `assets/sitemap-cohort-evidence.csv` into the existing project workspace, not back into this repository. It retains the exact property/filter, report metric and observation state, membership limits, representative inspection, proposed action and actual receipt. Valid indexes remain supported; child submission is conditional and separate from read-only inspection. No collector, executor, live GSC access or additional permission is provided.
### Weekly GSC work list

Use `references/playbooks/maintenance/weekly-gsc-action-queue.md` to turn saved, authorized GSC evidence into specific, capped review tasks. Copy `assets/weekly-gsc-action-queue.json`, replace its illustrative placeholders, and run `python3 scripts/weekly_gsc_actions.py <queue.json>`. The placeholder template intentionally fails closed. The CLI checks freshness against today; `--as-of YYYY-MM-DD` is for an explicit historical review. Validation does not verify source files, connect GSC, execute a task, publish, or create a schedule.
## Internal-linking optimisations

Use [Google discovery and programmable review](references/playbooks/content/internal-linking-optimisations.md) to find relevant existing text that lacks a useful contextual link. The original offline `scripts/internal_link_opportunities.py` uses saved HTML only, with zero network requests and no site edits. It does not install MaillageBooster or scrape Google. Candidates require intent, protected-page, live-source and PR review. Five exact anchors are not a ranking rule.

### Process-first and citation-source evidence review

The existing site-audit runbook can map the completed customer job before proposing more acquisition or automation. Its process-first section distinguishes public proposals from validated internal work, records unknown baselines, and requires safe pilot and exception checks. The existing GEO/citation loop adds product-fit, source-page, byline/editorial-contact, paid-call and retest controls. No new universal GEO score or automatic outreach workflow is introduced.

Run `python3 scripts/audit_evidence_review.py --input assets/process-first-audit-input.json` for an offline evidence-state summary. The helper never fetches, spends, sends or changes production. See `assets/citation-source-opportunities.csv` for the source/author review ledger.
### Source-led backlink method review — 24 October 2026

The [authority playbook](references/playbooks/authority/other-link-building.md#source-led-product-and-resource-methods--24-october-2026) now covers Fern documentation reports and 11 related product-distribution methods, plus previously saved resource, case-study, widget, publicity and directory methods. The [26-row research inventory](assets/backlink-method-research.csv) and [source review](assets/backlink-method-source-review-20261024.json) preserve provenance and observed comment coverage. These are research leads, not 26 verified backlinks or permission to install, submit, publish, send or spend. Existing directory review PRs and completed submissions stay separate.


### Backlinks: agent-friendly surfaces and citations

The existing authority workflow now includes a reuse-first agent-surface lane in
`references/playbooks/authority/other-link-building.md`. The complete 27-post Taras source is
preserved at `references/sources/2026-11-09-taras-complete-quote-chain.md`. Its 26 listing posts
map to 12 existing plus 14 new methods in `assets/agent-friendly-surface-research-20261109.json`;
`assets/backlink-method-research.csv` now has 40 research methods in total, not 40 backlinks.
Real API/docs, skills, MCP/OAuth connectors, native apps, CLI packages and useful extensions come
first. Public links, usable integrations, measured provider citations and business outcomes stay
separate. Source DR/dofollow/cost/approval claims remain unverified. No new playbook, workflow,
installed skill, account, package, production integration or submitted listing is created here.
### Optional AI-search page-structure review

For a source-led review of openings, real data, semantic comparisons, honest authorship, buyer FAQs, provider discovery and bounded signup usability, use the existing [article QA playbook](references/playbooks/content/agent-article-production-qa.md#optional-ai-search-page-structure-review) with [the empty evidence template](assets/ai-search-page-review.json). The ten-claim assessment corrects universal ranking and citation claims; the infographic is an optional design menu, not a compulsory template. No site, account, bot policy or monitoring job is changed.
### Product-led AEO gap diagnosis

The [HubSpot gap-to-action guide](references/hubspot-aeo-gap-to-action.md) preserves
the [full source post](references/source-notes/2026-10-25-jam-hubspot-aeo-post.md),
cross-checks first-party self-reports, and maps all twelve points into the existing
visibility/content/authority workflows. Use the inert gap map and full-site review
brief for an evidence-led evaluation, not a page quota or expected uplift.

The same guide now includes a **Runpod acquisition evidence extension**: check full
page-body delivery, choose provider attention using first-party referrals, preserve
a matched question cohort, distinguish conversions from mature paid accounts, and
compare full stack costs. Use `assets/aeo-acquisition-review.json` as a draft-only
record. The [Runpod source audit](audit-log/2026-10-26-jam-runpod-aeo.md) reconciles
all twelve source points; reported 2025 vendor results are not forecasts or current prices.
## Historical search-led launch review

The 2023 Danny Postma/Figcomponents thread mostly restates existing research, useful-product,
internal-link, authority and monitoring methods. `assets/danny-search-led-claim-map.csv`
reconciles all 20 posts. New checks qualify country-volume/sales arithmetic, fixed backlink
and ranking claims, asset rights, free-tier assumptions and Product Hunt link evidence.
See `audit-log/2026-10-27-danny-search-led-launch.md`. Examples are not measured outcomes.

### Hedra use-case and alternatives page review

The [Hedra source audit](audit-log/2026-12-19-jam-hedra-aeo.md) reviews jam's 19 December 2026 post about Hedra's AEO programme (use-case, alternatives and model pages, a reported 18-pages-per-month cadence and reported growth). The [The 66th press release](https://www.einpresswire.com/article/923095811/the-66th-and-hedra-196-organic-revenue-and-1-150-chatgpt-revenue-growth-in-four-months) confirms the three headline revenue figures as an agency self-report; the purchase-rate, visit and valuation claims are source-only. The cited hedra.com use-case and alternatives pages returned HTTP 410 on 20 December 2026. Read the [full post](references/source-notes/2026-12-19-jam-hedra-aeo-post.md). Descriptive source only; no new workflow, quota or experiment.

### MacPip 17-directory DR claim — 20 December 2026

The [directory-submissions playbook](references/playbooks/authority/directory-submissions.md#macpip-17-directory-dr-claim--20-december-2026) now covers Justinas Rolando's [20 December post](https://x.com/justinasroland0/status/2134642282045276541), which claims macpip.com reached DR 0 → 71 in 50 days from 17 directory listings. The [source audit](audit-log/2026-12-20-justinas-macpip-17-directories.md) reconciles twelve hosts with DIR-2026-12-13-01 and names five new leads. The list is discovery only; DR is a third-party domain metric and the claim is self-reported, not ranking proof.

### Keyless agent tools claim review — 20 December 2026

The [AI search commerce playbook](references/playbooks/maintenance/ai-search-commerce-readiness.md#keyless-agent-tools--20-december-2026) now covers Yahia Bakour's [20 December post](https://x.com/mynameisyahia/status/2134689534168215807) and its quoted claim about Context.dev's keyless tier. The [source audit](audit-log/2026-12-20-yahia-keyless-agent-tools.md) confirms the keyless tier is documented, but treats the 7% signup share as a self-reported vendor anecdote. No new workflow, account or signup was created.

### Webflow existing-page experiment review

The [existing product-led AEO guide](references/hubspot-aeo-gap-to-action.md#webflow-existing-page-and-matched-experiment-extension)
now covers high-intent template copy and bounded matched URL experiments for
tables of contents or question headings. Read the [full source audit](audit-log/2026-10-28-jam-webflow-aeo.md)
and use [the inert review record](assets/aeo-page-experiment-review.json).
This extends the existing HubSpot/Runpod reviews; it does not add a workflow,
promised uplift, live experiment, automatic edit or publishing authority.

## YouTube channel Posts claim review
The existing [hosted-publishing playbook](references/playbooks/authority/hosted-publishing-experiments.md) now includes a review-only YouTube Posts branch. See the [dated source review](audit-log/2026-10-29-youtube-posts-review.md) and [inert pilot form](assets/youtube-post-review.json). A distinctive-query screenshot is not a competitive-rank, backlink, local-SEO or revenue guarantee. No live publication or indexing experiment is included.
## Journalist-ready data packets

For a relevant news follow-up, read `references/playbooks/authority/journalist-ready-data-packets.md`. Use `assets/journalist-data-brief.csv` to record source, rights, privacy, editorial-fit and separate approval evidence. Run `python3 scripts/journalist_data_packet.py --input examples/journalist-data-public.csv --output /path/to/new-packet` for a deterministic offline SVG, CSV, findings and DRAFT pitch. The public example is government-data reanalysis, not customer research. No network, database query, publication or email is performed.

### Eight-plus-word GSC query review

Use [the long-query review guide](references/gsc-long-query-review.md) to export final query+page rows, review high-impression/low-click candidates, and prepare narrow existing-page PRs without automatic publication. `python3 scripts/gsc_long_query_review.py assets/gsc-long-query-export.example.json --as-of 2026-11-02` runs a synthetic offline example; it is not a live export or a ranking forecast.
## Field notes

- [Tibo GTM Playbook](references/field-notes/tibo-gtm-playbook.md): pick a SaaS acquisition test for the revenue stage.
- [The Boring Marketer: AEO evidence](references/field-notes/boring-marketer-aeo-evidence.md): check which sources appear repeatedly in AI answers without treating citation counts as outcomes.

## Source reviews — 20 December 2026

The [quiz funnel review](audit-log/2026-12-20-carl-weische-quiz-funnels.md) adds a conversion note to the [landing-pages playbook](references/playbooks/content/landing-pages.md#quiz-funnels-conversion-notes--20-december-2026): self-reported 2–3% CVR claim, no SEO/AEO evidence, and consent/claim cautions.

The [ProductArena directory review](audit-log/2026-12-20-zaim-productarena-26-directories.md) reconciles the 26-host list with existing records and adds [assets/directory-priority-20261220.csv](assets/directory-priority-20261220.csv) as an unverified, source-ordered research queue.
The [Bing Topics Portfolio review](audit-log/2026-12-20-jam-bing-webmaster-tools-top-opportunity-queries.md) adds a monthly Opportunity Queries loop to the [AEO baseline playbook](references/playbooks/maintenance/aeo-baseline.md#bing-topics-portfolio-opportunity-loop--20-december-2026).

The [reused high-DR list review](audit-log/2026-12-20-sami-copied-high-dr-platform-list.md) records the shortened copy of the Launch Llama list and the paid backlink offer quoted in the post.
