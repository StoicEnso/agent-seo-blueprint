---
title: Comparison and Alternatives Pages
area: content
operational_addition: true
source_scope: Competitor facts change; every claim needs a capture date and a source
official_source: https://developers.google.com/search/docs/essentials/spam-policies
field_lead: https://github.com/Illyism/seo-skills (vs-and-alternatives, commit 805c9c8)
---

# Comparison and Alternatives Pages

Use this when a buyer chooses between products and the site has no page for that decision. These pages convert better than blog posts because they meet the buyer at the moment of choice. They are also the easiest pages to make legally and reputationally expensive.

## Page types

- `/<competitor>-alternative` — one competitor, one honest switch case.
- `/vs/<competitor>` — head to head, feature and price table, who each product suits.
- `/best-<category>` — a shortlist that includes the site and its competitors.

One page per competitor per intent. Do not publish three near-identical pages to cover spelling variants; canonicalise or consolidate.

## Structure that survives a sceptical reader

1. One-line verdict at the top, naming who should pick each product.
2. Who this is for, in the buyer's words, not the brand's.
3. Comparison table: capability, price model, limits, support, data handling, contract terms. Every cell sourced and dated.
4. Where the competitor is better. A page with no conceded ground is read as an advert and cited by nobody.
5. Migration or switching path, including what breaks.
6. Pricing reality: what the buyer pays at their likely volume, not the entry tier.
7. FAQ answering the objections the sales team already hears.

## Evidence rules

- Every competitor claim must come from the competitor's own public page, captured with a URL and a date. Screenshot or archive it.
- Price comparisons must state the tier and billing period. "Cheaper" without a volume is a false claim.
- Never state or imply a competitor is insecure, unlawful or failing. Compare published facts only.
- Do not use a competitor's trademark in a way that suggests endorsement. Naming a product for comparison is ordinary use; implying partnership is not.
- If a claim cannot be sourced, cut it. One unsourced claim damages the whole page's credibility.

## Internal linking

These pages need links or they do not rank. From every relevant blog post, link to the comparison page with descriptive anchor text, placed in the body where the reader is already comparing options. Use the internal-link routing playbook rather than a footer block.

## Measurement

Track in `seo/comparison-pages.csv`: url, competitor, publish date, impressions, clicks, position, assisted conversions where analytics allows. Review at 30 and 90 days. A comparison page with impressions but no clicks has a title or verdict problem.

## Gates

- Publishing requires the owner's explicit approval. Draft, review, then publish.
- Legal review for any claim about a named company's pricing, contract or data practices.
- No auto-generated comparison pages at scale. Programme templates are fine; invented facts are not.
