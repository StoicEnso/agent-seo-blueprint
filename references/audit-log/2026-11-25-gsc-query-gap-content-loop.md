---
title: "Audit: GSC query-gap content loop"
date: 2026-11-25
source: "Hridoy Reh, X post (Nov 2026): pull 12 months of Search Console data, find queries you rank for but have no content for, then write that content."
status: adopted-with-narrowing
---

# Audit: GSC query-gap content loop

## Source claim

Pull a long Search Console window, list queries the site already ranks for, find the ones with no
dedicated content, and create that content. The post presents this as a quick-win hack.

## Adopted

- Long-window query discovery joined to observed ranking pages (`query`, `page`, `query+page`).
- Current-final-window confirmation before any candidate is called a quick win.
- A gap taxonomy that separates missing content from intent mismatch and from cannibalization/CTR.
- Structural patterns (regional clusters, brand-form mismatch, tool-intent-on-a-guide).
- Drafts-only execution with an explicit approval list; fleet execution with durable handoffs and one
  compiled report that marks non-reporting lanes `NOT RECEIVED`.

## Narrowed / rejected

- "12 months" is not always available. New properties have shorter history; report the actual window
  and never fabricate earlier data.
- Named-query table totals are a floor, not the property total: Search Console withholds anonymized
  rows. The table-vs-card coverage gap must be stated, not reconstructed.
- Missing content is not the same as low CTR. On content-rich sites most high-impression queries
  already have comprehensive pages; those are cannibalization/CTR work, not new-page gaps. Automatic
  duplicate-page creation is rejected for this skill.
- No automatic publication. No claim that one edit causes a ranking gain; GSC rows are observed
  performance evidence only.
- These are not independently controlled or transferable benchmarks; the loop is a discovery
  procedure, not a ranking formula.

## Validation

Validated 2026-11-24 in a four-property fleet run using both the API route and the authenticated
read-only browser fallback. Exercised cases: a new property with ~2 months of history, a 91-day-old
domain property, hidden-row floor reporting, domain-vs-URL-prefix access differences, historical-only
spike rejection, wrong-geo rejection, and cannibalization reclassification on a content-rich site.
Per-site private metrics stay in the owner workspace and are deliberately not reproduced in this
public repository.
