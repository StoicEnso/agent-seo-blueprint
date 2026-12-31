# Internal-linking automation with seven agents

Source: [Mila Chervenkova's post of 30 December 2026](https://x.com/milachervenkova/status/2138264781148622998), which quotes her 27 December 2026 design post and full Codex prompt. See the [source review](../audit-log/2026-12-31-milachervenkova-internal-linking-automation.md) for the limits: an early self-report, a tier diagram but no dashboard, results or data.

**What it is.** A way to split the tiered internal-link programme across seven named agent roles, with ten capabilities the author says her system now supports. It is a design checklist for a multi-agent setup, not a new linking rule.

**When to use it.**
- The site already has a tier map and the existing internal-link playbooks in this skill provide the baseline.
- One agent is doing planning, drafting and checking; you want a clear owner per step and an independent check.
- You manage several sites and need a repeatable portfolio loop.

**Do not use it to** auto-apply links, auto-publish content, bulk-create pages, buy links, or promise a ranking gain. Her "8–12 week control group" experiment is a suggestion for an owner who agrees to hold sites back; it does not authorise you to withhold changes on revenue pages.

## The ten capabilities, turned into checks

1. **Tier assignment from reviewed page intent and business evidence.** Every tier has a stated reason, the evidence used, and a confidence level. A page without evidence is provisional, not "tier 2".
2. **Classification of existing link directions.** Up, lateral and down; contextual vs navigation/footer. Record direction for existing links, not only proposed ones.
3. **GSC query, impression, CTR and position analysis.** Record property, window, filters and capture date. CTR is page-and-query, not proof of link effect.
4. **Search volume enrichment.** Provider, location, date and "estimate" are mandatory fields.
5. **Conversion evidence.** Affiliate clicks, signups, revenue where available; `unknown` is not zero.
6. **Semantic relevance assessment.** A similarity score ranks candidates for reading; it never approves an edge by itself.
7. **Detection of missing contextual links.** Candidate edges from the ledger comparison in `scripts/internal_link_opportunities.py`; read the paragraph before accepting.
8. **Prioritized internal-linking opportunities.** Rank by reader next step and business value; no link quota.
9. **Evidence confidence levels.** Define what raises or lowers confidence (fresh GSC row, verified conversion, vague intent match). Confidence is reviewer language, not a probability.
10. **Protection against competing page recommendations.** Before proposing a link to target A, check whether another URL already owns that query or intent. If it does, fix the owner page first; do not send a second page after the same intent. Implement as a manual or scripted check; the source does not define it.

## The seven roles and their boundary

| Role | Owns | Must not |
|---|---|---|
| Strategist | Tier map, analysis, recommendations | Edit pages or publish |
| Website Manager | Implementation queue and performance monitoring | Approve its own placements |
| Affiliate EMD Builder | Approved placements and architecture checks | Change unapproved placements |
| AI Visibility Writer | Drafts supporting informational content and contextual links | Publish without the content workflow and owner approval |
| Affiliate Content Writer | Connects commercial pages with supporting evidence | Claim evidence that is not recorded |
| Editorial Reviewer | Independently verifies placements and reader value | Be the builder of the same change |
| Link Building Agent | Lists tier 2 assets suitable for backlinks | Contact anyone, buy links or publish |

In this skill those are roles on one work item, not seven services. One agent may hold two roles only if the Editorial Reviewer is a separate pass or model.

## Run it

1. **Baseline.** Use `references/playbooks/content/internal-link-routing.md` and `references/playbooks/content/topic-architecture-and-internal-link-ledger.md` for the tier map and ledger. Run `scripts/gsc_pull.py` for the evidence and `scripts/sitemap_snapshot.py` for a bounded crawl; record coverage and missing access.
2. **Tier map.** Use `assets/internal-link-ledger.csv` and add a tier, reason and confidence column with one line of evidence per page.
3. **Candidate edges.** Generate with `scripts/internal_link_opportunities.py` or an approved embedding model. Add the competing-page guard before the list is ranked.
4. **Split the work.** Give the Strategist the tier map and candidate list; the writers draft anchors and sentences; the builder prepares a branch or PR only after approval; the Editorial Reviewer checks reader value and facts.
5. **Approve and verify.** A named human or owner approves each placement. Check the rendered page, not the CMS preview as proof of a live link.
6. **Monitor.** Review on the 14-day loop used by the existing internal-link playbooks. If a control group is agreed, define it in writing first; otherwise describe observed change without causal language.
7. **Close.** Record misses, reverses and rejected recommendations; they are the evidence for changing the system.

## Guardrails

- No live edit, publication, indexing request, outreach or purchase from this reference.
- Never copy the source's Codex prompt wholesale. Our data path is `scripts/gsc_pull.py`, `sitemap_snapshot.py`, `internal_link_opportunities.py`, `ahrefs_client.py` and `dataforseo_client.py`; her tool list (Screaming Frog, Bing, Kanban, affiliate reports) is her stack.
- "Automatic" means the agent prepares candidates and evidence. It does not mean unattended changes.
- Reject recommendations that create duplicate contextual links, downward links, exact-match anchor repetition, or links without a reader reason.
- Keep private GSC rows, revenue and affiliate data out of external services.

## What is not verified

- That the dashboard exists, runs on schedule, or has produced any approved link.
- Any effect on rankings, traffic, revenue or hours saved. She shows a tier diagram, not a dashboard screenshot or a result.
- That "competing page protection" or "confidence levels" work as described; neither is defined.
- That the seven agents are distinct models or people. The roles, as described, could be one agent's steps.
- Her portfolio size, the course launch in January and the "mind-blowing" outcome; all are her claims.

**Done when:** the tier map has confidence and evidence, each proposed edge records the competing-page check, an independent reviewer has checked the shortlisted placements, and every live change has exact approval and a rendered-page verification.
