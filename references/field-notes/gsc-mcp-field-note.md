# Google Search Console MCP: field report and evaluation

**Status (23 December 2026): community-reported, not a supported Blueprint integration.** [Fabien's post](https://x.com/fabienr34/status/2135464623382184244) and [Search Engine Roundtable's coverage](https://www.seroundtable.com/google-search-console-mcp-42834.html) describe a remote Model Context Protocol (MCP) endpoint at `https://searchconsole.googleapis.com/mcp`. Search Console was not listed in [Google's remote MCP catalogue](https://docs.cloud.google.com/mcp/supported-products) when reviewed. The Blueprint has not verified authenticated access, tool schemas, pricing, quotas, or availability for this route. Use the [existing Search Console collection paths](../integrations/gsc.md) by default. This note does not add a connector or change `scripts/gsc_pull.py`.

## Keep the interfaces separate

- **Reported MCP:** `sites_list` and `query` were reported as read-only tools. Reports describe ordinary Search clicks, impressions, CTR and average position, with query, page and date breakdowns. For generative AI, testers reported `GENERATIVE_AI` with page and date views; verify the exact tool name, arguments and available dimensions before relying on them. No URL Inspection or sitemap tools were reported. Do not infer access to settings, writes, or Insights query groups and share bands.
- **Documented Search Analytics API:** Google [documents `"scope": "generativeAi"`](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) for clicks, impressions and CTR, with history starting 18 May 2026. That spelling is for the REST API, not an MCP example. Search AI Overviews and AI Mode are reported together; Discover is separate. Exact queries and average position are not available in generative AI performance data. Do not read the initial report as confirmation that every documented REST feature works through MCP.

## If the owner separately approves a read-only evaluation

1. Select one already verified property and an identity with no unrelated properties if possible. Check current first-party documentation, endpoint identity, client setup and data handling before granting access. The owner handles OAuth consent. Use only Google's [read-only Search Console OAuth scope](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing), `https://www.googleapis.com/auth/webmasters.readonly`. Do not bypass consent warnings or widen permissions to get a connection working. Keep secrets in the client's approved credential store, never in the repo, prompts, or logs.
2. Review the discovered tool schemas. Allow only the intended reads. If property discovery is needed, keep the list private and do not query unrelated properties. Run a small query on one complete date window for ordinary Search and, if supported, a separate generative AI query. Match each sample to an authorized Search Console UI export or documented API read: same property, search type, Pacific-time date range, dimensions, filters and aggregation. Compare totals separately from rows. If the schema, scope or results cannot be verified, stop the evaluation and use the documented routes.
3. Keep the approved property's raw requests and responses private. Record transport, tool name, as-of time, exact scope and returned fields, freshness, row limits and errors. Missing rows, access failures or unsupported fields are not measured zero. Use the existing [Google AI visibility snapshot](../playbooks/maintenance/google-generative-ai-visibility.md); do not add AI and ordinary Search totals, or use ordinary clicks to compute AI CTR. No scheduled collection, indexing, sitemap changes, CMS edits or other writes are part of this evaluation.

## Adapt the post's review prompts

These are analysis tasks over verified data, not reasons to connect MCP. Keep thresholds optional and document the sample behind each result.

| Question | Review rule |
|---|---|
| Where is there ranking or CTR headroom? | In ordinary Search, try positions 4–15 and >1,000 impressions as a starting filter. Use site CTR from comparable position, device, country and intent segments. Low CTR on a top-five page is a reason to check the SERP and query fit, not proof of a title fault. Keep title variants as drafts. |
| Which pages lost clicks, and did a core update coincide? | Compare two complete, like-for-like windows; inspect clicks, impressions, CTR and position at the same scope. For an update, exclude the rollout window and flag seasonality and site changes. Timing alone is not causation. |
| Are multiple URLs competing for one query? | Inspect ordinary query+page rows on multiple dates. Check intent, canonical pages and changes in the leading URL; more than one URL on its own does not prove cannibalization. |
| Which pages are visible in Google AI features? | Compare clicks, impressions and CTR by page over complete periods. A page with >500 AI impressions and explicitly reported zero AI clicks is a review candidate, not proof of a page problem. Omit unknown metrics. |

Use GA4 sessions, conversions and revenue as separately scoped evidence, not as MCP metrics or proof that Google AI caused an outcome. Keep crawler findings and competitor estimates separate too. Multi-site monitoring, scheduling and publishing are outside this note.
