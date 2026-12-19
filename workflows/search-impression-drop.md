# Diagnose a search impression drop

Run this workflow when Search Console impressions fall abruptly, reach zero, or decline across important URLs. A young site or an AI-assisted draft is not proof of a penalty. Do not start with mass rewrites, removals, a domain migration, paid links or a recovery service.

## 1. Verify the signal

- Record the exact Search Console property, property type, search type, filters, report link/export and data timestamp. Check the right host/protocol coverage. Look for incomplete or delayed days and known reporting anomalies. Missing rows, filters, failed exports and partial data are **unknown**, not zero. Separate impression, click, and position changes.
- Compare complete, like-for-like periods (same day count and weekday mix; check a longer view or prior-year period when available). Record the first affected date and scope. Segment by page, query, device, country and search type as evidence allows. Use unfiltered totals and separate page slices; don't sum partial query rows into a property total.
- Select a small affected URL sample from the pre-drop page export, then comparable unaffected URLs where available. Record URL-level loss and prior queries. Check a new site's short baseline against normal volatility without assuming the site will recover by itself.

## 2. Rule out technical or enforcement issues

| Check | Evidence and decision |
| --- | --- |
| URL Inspection | Record indexed status, last crawl, declared and Google-selected canonical, and exclusion reason for each sample. A live test checks current access; it does not confirm indexation. |
| Page Indexing and sitemaps | Compare affected and control cohorts around the onset. Check sitemap membership and indexation reasons. Sitemap processing is not proof of indexing. |
| Crawl Stats and server evidence | Check host status, relevant errors, redirects, robots/noindex, and deploy or migration changes around the onset. Crawl Stats are aggregated; corroborate URL-level claims with inspections or logs. |
| Manual Actions and Security Issues | Check and timestamp both reports. Record actual findings if present. A clear Manual Actions report is not proof that all ranking systems or technical factors can be ruled out. |
| External context | Check Search Status Dashboard and demand/seasonality evidence. A coincident update is a lead, not a confirmed cause. |

Record each branch as **supported**, **not supported**, or **unknown**, with evidence and limits. If evidence is incomplete or tracking is delayed, keep the diagnosis open. Escalate verified access/indexation failures to [technical maintenance](technical-seo-maintenance.md). Do not let this workflow change indexing controls, request indexation, submit sitemaps or publish content without separate exact approval.

## 3. If technical evidence does not explain it, check relevance and value

- Start with a small sample (for example, up to five affected pages). For each lost query, inspect current ranking pages in the relevant locale. Compare intent, format, real source material, firsthand proof and user value. Record what the page could add: a worked example, direct experience, a calculator or original data when justified. No fixed word count or page quota.
- For related queries, compare actual ranking URLs and buyer intent. Similar results are a reason to consider one useful page, not proof that two existing pages should merge. Validate realistically competitive queries, plan one coherent cluster with purposeful contextual links, and route evidence-backed briefs to [content production](content-production.md). Include useful primary sources in any AI-assisted brief and apply normal fact and quality checks.
- If Bing data is available, track it separately in Bing Webmaster Tools. It does not diagnose Google's indexing or account for missing Google impressions. No submission is implied.

**Quality-signal review.** If affected pages are non-indexed, content publishing has grown quickly, or the domain is young or low-authority, load `references/playbooks/maintenance/google-quality-signals-and-content-scaling.md` and record its review. Treat the conditions as dated practitioner heuristics, not a confirmed penalty; route any pruning or content changes through the normal approval path.

## 4. Daily work during the incident

At each manual check (or on an already separately approved schedule), record one [incident snapshot](../assets/search-impression-drop-snapshot.md). Check for newly complete data; record the latest known good window and any new affected URLs. Retest only a changed lead or a small unresolved sample. Select one next action with owner, evidence, limit and follow-up date. Draft targeted changes for review; prioritize verified index/crawl failures before rewriting content. Do not treat daily publishing as the goal.

Close or return to normal [monitoring](monitoring.md) only after complete like-for-like data and a URL recheck show recovery or after a documented cause, remaining impact and next owner have been agreed. Keep results since the last intervention separate from any causal claim. No automation is created by this workflow.

## Sources

- [Google Search Central: Debug drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
- [Google Search Console: URL Inspection](https://support.google.com/webmasters/answer/9012289)
- [Google Search Console: Manual Actions](https://support.google.com/webmasters/answer/9044175)
- [Google Search Status Dashboard](https://status.search.google.com/)
- [Shubham Kshatriya: new-site diagnosis example](https://x.com/shubham_habib/status/2126738722112885027) — practitioner advice, not a ranking rule or proof about the cited site.
