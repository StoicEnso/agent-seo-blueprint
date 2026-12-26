---
title: First-Hand Proof Knowledge Base
area: content
operational_addition: true
source_scope: Internal evidence only; never publish a customer detail without consent
official_source: none (internal practice)
field_lead: https://github.com/Illyism/seo-skills (proof-kb, commit 805c9c8)
---

# First-Hand Proof Knowledge Base

Use this before writing any page that makes a claim about the product, the market or a competitor. The proof base is the difference between a page that can only be written by us and a page any competitor could publish with different nouns.

An agent writing from memory invents specifics. A proof base makes invention unnecessary: every claim has an owner, a date and a source.

## What belongs in it

Store one atomic claim per entry in `seo/kb/`. Atomic means one fact, one sentence, one source.

Categories:

- **Product behaviour.** What the product does, measured: latency, limits, supported formats, failure modes. Source is a test run, a benchmark or a code path.
- **Customer outcome.** What a real customer achieved, with permission. Source is an interview, a support thread or a dashboard export the customer shared.
- **Market fact.** A price, a rule, a deadline. Source is the primary regulator, provider or contract.
- **Our own history.** A decision, an incident, a reversal. Source is the commit, the incident report or the dated note.
- **Failure evidence.** What we tried that did not work. The most credible category and the least used.

## Entry format

```yaml
id: proof-0007
claim: "Batch exports above 50,000 rows time out at 90 seconds."
category: product-behaviour
source: "load test 2026-11-04, results in reports/load/2026-11-04.json"
captured_at: 2026-11-04
owner: henry
confidence: measured | reported | inferred
publishable: yes | no | redact
redaction: "customer name removed"
review_after: 2027-02-04
```

`confidence: infered` is not publishable. Confidence only moves up with a new capture, never with repetition.

## How to use it

1. Before drafting, list the claims the page will make.
2. Match each claim to a proof entry. No entry, no claim. Rewrite the sentence until it is true without the specific, or cut it.
3. Cite the source in the draft, even if the published page omits the citation. The reviewer needs it.
4. After publishing, record which proof entries the page used in `seo/kb/usage.md`.

## Maintenance

- Review at the `review_after` date. A stale measurement is a false claim.
- Never delete a proof entry. Mark it `superseded_by`.
- Keep customer identity out of the file. Use a pseudonymous key that maps to the CRM, not the person.
- Every entry needs an owner. An orphan entry is a rumour.

## Gates

- Publishing a customer outcome needs the customer's consent, recorded.
- Publishing a number needs the measurement method, not just the result.
- Never publish a claim that a competitor is worse on a dimension we have not measured on our own product too.
- If the proof base is empty for a topic, the correct output is research, not a draft.
