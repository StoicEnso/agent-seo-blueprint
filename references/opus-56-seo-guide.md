# Claude Opus 5.6 SEO workflow: the Paul Vengeons guide

Source: [Paul Vengeons (@VengeonsP), 25 December 2026](https://x.com/vengeonsp/status/2136550504968683790), linking his X Article [How to use Claude Opus 5.6 for SEO so well it feels illegal](https://x.com/i/article/2125509614615588864). Captured 27 December 2026: the post had 104,372 views, 268 likes and 1,085 bookmarks. See the [audit log](../audit-log/2026-12-27-opus-56-seo-guide.md) and [source note](source-notes/2026-12-27-opus-56-seo-guide.md).

**What it is.** A seven-part, prompt-heavy SEO system built around Claude Opus 5.6, live Search Console data and live SERPs. The author is Paul Vengeons, an SEO consultant since 2020 and co-founder of ChatSEO; the article promotes ChatSEO's MCP server and trial. It is a vendor guide, not a study.

**When to use.**
- You are setting up a data-connected SEO agent and want one worked example, from Search Console query to published page.
- You need a pre-publish QA gate for an AI-assisted page.
- You want a weekly Search Console routine.

**Do not use it to** quote its metrics as proven, sign up for a tool, or copy the vendor claims. Check the model facts and Google's current documentation before relying on them. No purchase, sign-up, publication or site change without the owner's approval.

## The claimed model facts

The article says Opus 5.6 has: $4 per million input tokens and $20 output; a 1M-token context; five effort levels (`low`, `medium`, `high`, `xhigh`, `max`); up to 256 strict tools (from 20 on Opus 5.5); and native interactive web tools. It also lists four quirks: it over-reads search tools; it calls tools before sharing a plan; it writes shorter drafts than 5.5 and overshoots strict character caps; editing earlier turns fails prefix checks. These are the author's statements; check Anthropic's current model docs.

## The seven parts

1. **Wire the agent to live SEO data.** Connect a live SEO MCP (here, the ChatSEO remote MCP) and write a one-page `CLAUDE.md` business context: domain, authority, products, named author, hard SEO rules. "Never ask a bare language model for SEO strategy." MCP server names must use only ASCII letters, digits, hyphens or underscores.
2. **Fog-of-War discovery and two filters.** Start in Search Console: find queries that already get impressions, few clicks, and land on a homepage or generic URL. Match the commercial pattern to the business: e-commerce collections; SaaS comparison/alternative/pricing pages; local service town pages plus People-Also-Ask pages. Then filter for buyer intent (top 3 are collections, buying guides, pricing or alternatives; skip definitions) and authority (under DR 20: long-tail; 20–40: mid-tail; above 40: head terms; under about 50 referring domains: low-competition patterns first). Check two page-1 signals: query word count, and whether the exact keyword is in any top-10 title. Never target a bare competitor brand; use brand plus modifier.
3. **Match effort levels to the job.** `low`: cleaning GSC exports, clustering, missing tags. `medium`: reading top-3 pages, page-1 features, critic audits, Monday loop. `high`: drafting the core commercial page and 3–5 internal-link paragraphs. `xhigh`: the interactive tool or a top-revenue page rewrite. `max`: multi-file technical migrations only. Switch with `/effort`; open a fresh session after a draft.
4. **Build a page the top 3 cannot copy.** First run a cannibalization check on the query (Search Console → Pages); upgrade an existing URL instead of adding a second. The five levers: intent and page format (put SEO text below a product grid); exact keyword first in `<title>` (target 48–55 characters; under 600 px); 3–5 contextual internal links with unique exact or close-variant anchors; domain authority; deeplinking once indexed. Add an interactive, zero-dependency HTML/JS tool only when it serves intent (for example a 3-click "grinder finder"). Human proof: a direct two-paragraph answer above the fold; a named real author; firsthand measurements and photos (use `[CHECK: ...]` placeholders, fill by hand); one attributed expert quote. Prompt hint: add "Make visuals look better."
5. **Pre-publish critic audit.** Open a fresh session at `medium` effort. Seven pass/fail gates: title pixel check; no `[CHECK]` leaks or fake proof; no above-the-fold fluff; named human proof; contextual internal links live; the widget works at 390 px with no CLS; indexability clean (canonical, `index, follow`, sitemap). The MCP checks single pages, not large crawls.
6. **Authority and AI citations.** Links: under about 50 referring domains, build free relevant homepage links first; deeplink once the page is indexed on page 2; anchor split 50–70% brand/URL/generic, 15–20% semi-optimized, 5% or less exact. Ignore "toxic link" disavow scares without a manual action. His three GEO myths to drop: `llms.txt`, artificial chunking, paid AI visibility scores. Never rank yourself #1 in your own comparison list (he says sites that did lost 29–49% of AI visibility). Track Bing Webmaster Tools AI Performance, Search Console's Generative AI filter and GA4 referrals from `chatgpt.com`, `perplexity.ai` and `claude.ai`.
7. **The Monday Search Console loop and the 90-day rule.** Do not rewrite a page within 90 days of publish. He claims a ~20-day dip, then a climb. Each Monday, for 15 minutes: new Fog-of-War queries; mature pages in positions 4–12 (over 90 days old); indexation health; brand search plus AI citations. Remember the 2–3 day GSC lag.

## His caveats

- SEO captures existing demand; an offer nobody searches for will not work.
- Zero-authority domains cannot win head terms on day one.
- Unedited AI drafts with fake authors and no proof get punished.
- Re-editing inside 90 days resets the evaluation clock.
- No guarantees: SEO and GEO are probabilities.

## What the checks found (27 December 2026)

- The post is real and the article is readable via the linked X Article; the article text was captured (25,486 characters).
- The article is a ChatSEO promotion: it links a 7-day trial and a 30% affiliate programme, and the author co-founded ChatSEO (he says 900 paying customers).
- Google does not publish a "90-day Transition Rank window" or "NavBoost runs on 13 months of click-satisfaction memory" in the form stated; treat those as his model, not documented fact.
- The 29–49% "AI visibility" figure has no named source in the article.
- Model prices and limits are his claims; check Anthropic's current documentation.

## Limits to carry into the reference

- One SEO consultant's guide, with his prompts and examples. No dataset, test or independent result.
- Vendor interests: ChatSEO MCP, trial, affiliate links. Do not sign up or install anything without the owner's approval.
- The guide's examples are US e-commerce; rules such as "never rank yourself #1 in your own list" and "do not rewrite within 90 days" need a check against our own evidence before we adopt them.
- No source pages or images were saved for this entry; the quotes and numbers come from the article text captured in the source note.
