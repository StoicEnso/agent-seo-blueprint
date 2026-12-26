# Turn buyer citations into an evidence plan

Use this step after [reviewing the original buyer answers](../../../workflows/ai-answer-visibility-loop.md). It connects observed losses to existing pages, reproducible tests and appropriate editors. Use the existing project workspace, approval queue and review cadence. There is no additional provider call.

## Prepare a run

Use separate panels for markets, surfaces and materially different settings. Keep a stable version for each exact prompt. Preserve all planned slots, including unavailable runs. Retain raw responses and honest search visibility privately. After saving each first response, [challenge the recommendation](cross-platform-ai-citation-loop.md#challenge-the-first-recommendation) once where permitted. Keep every second turn and its sources outside these inputs. Never infer ranking effects from a conversation.

Export UTF-8 CSV from reviewed first turns. For Blueprint JSONL use the run ID as `run`, the panel's prompt ID as `id`, provider as `engine`, the exact prompt as `question`, and one row for each exposed cited URL. Add the human-reviewed recommendation fields before scoring. Represent complete first responses as `captured`.

| Input | Fields and interpretation |
|---|---|
| `--ledger` | `run,engine,id,replicate,type,question,status,picked,recommendations`. One row per slot. Positive integer repeat. Use `branded` when the question names the product. Use 1, 0 or blank for picked. List explicit picks separated by a vertical bar. Leave the list empty for no selection. Score a shortlist as a pick, first only for a clear first choice. |
| Additional ledger fields | `named,linked,first` use the same 1, 0 or blank convention. Blank means unscored. Supply `turn=1`, `version,mode,locale,surface,account_state,model` where available. Never use personal account details. |
| `--citations` | `run,url` for each cited page. Optional `id,engine,turn` must agree. Preserve meaningful query parameters. Remove private URLs and secrets upstream. Retain the exact cited URL and verify equivalence before grouping fragments or campaign parameters. |
| `--provenance` | Optional `run,mode,prompt_sha256`. Keep the answer locator and immutable source evidence with the dated study. |
| `--targets` and `--tickets` | Optional `id,path` plus buyer-intent `cluster` and exact `question`. Supply `buyer` or `segment` and manually verified `role_fit` (existing, missing or unknown) for persona review. Ticket rows use `ticket,question_ids` with space-separated IDs. Preserve existing owners. |
| `--sources` | Optional exact `url,kind,brand_in_text,http_or_error`. Use yes, no match or unknown. Record the check date, publisher and supporting evidence in the source audit. Unknown stays unresolved. For manually verified decisions add `coverage` (covered_accurate, covered_wrong_facts, missing_coverage or unknown), `checked_at` and a redacted `proof_ref`. Keep detailed evidence in the private register. |

Run from the skill root with Python 3.10+ and tldextract 5.4.0. The script pins its dependency for uv. Once installed, analysis uses the bundled public suffix list offline. Set project-specific domains, aliases, restricted IDs, run date and paths. For example, with the first three files in a private research folder:

```sh
uv run scripts/buyer_citations.py --ledger research/runs.csv \
  --citations research/citations.csv --targets research/targets.csv \
  --owned example.com --rival example.net --restricted q03 \
  --run 2026-01-09-0900 --out research/2026-01-09-buyer-citations
```

Repeat `--owned`, `--rival` and `--restricted` as needed. Omit a flag with no matching entries. Use a fresh output folder for each revision. Include relevant optional exports above and, for comparable runs, `--prior-ledger`, `--prior-citations` and the matching `--prior-provenance`. Retain the run arguments, script revision and input hashes. Reuse a completed run when the inputs match.

## Read the results

Open the dated review HTML locally. The four CSVs retain domain and exact URL rankings, a question-to-page and ticket map, and matched comparisons. The summary JSON gives the reviewed denominator for each metric and input hashes. Keep the dated raw evidence accessible by run ID. An owned URL with `owned_cited_not_picked` can include an answer with no recommendation at all. Check it against `other_picks` before attributing the loss to another product. A domain can have many articles and one answer can cite many sources. Use the union of run IDs when reporting combined reach.

- Each URL and each registrable domain count once per answer, including private hosting boundaries. Per-engine `cited_*` counts discovery answers citing that source. `other_*` counts the subset explicitly choosing others without the product. Do not interpret the latter as total visibility.
- Open choices exclude questions restricted to two or more named alternatives. Keep those questions in the frozen discovery panel for continuity. Separate branded checks and unscored answers. No recommendation is different from a recommendation for another product.
- Sort by distinct open questions, then engine and question pairs with at least two such answers, then answer counts. One repeated source is a lead for investigation. No score establishes causation, quality, willingness to cover a product or permission to contact anyone.
- Compare only identical, complete groups of three under matching conditions. A repeated gain requires 000 to 111 and a repeated loss requires 111 to 000. Incomplete or changed modes stay unmatched. New and lost domains describe source turnover in a matched group. For other sample sizes use the project's predeclared comparison rule outside this report.

### Check the buyer role and the site identity

Compare each persona within each engine and surface. The questions file flags zero primary citations only for complete slots with explicit linked scores. Incomplete evidence stays unknown. A rival domain cited in an open loss is a clue. Open the answer and confirm which product was actually chosen. Check the exact search intent, site inventory and work in progress before deciding a role page is missing. A general pricing page can be the right destination for some roles.

Audit a representative set of live templates. Count product and unrelated navigation links separately in the header and footer, with denominators. Check visible business and product names against public facts and machine-readable summaries where present. Look for duplicate JSON-LD entities and conflicting IDs. Distinguish Organization profiles from SoftwareApplication profiles in sameAs. Record discrepancies and preserve protected copy. A link share or a zero is a reason to investigate, never an automatic deletion or rewrite.

## Make a decision for each material gap

1. **Choose the destination.** Cluster by the decision the buyer must make and map each cluster to its existing canonical URL. Check the live page, internal links, index evidence, sitemap, historical redirects, search query overlap and open changes. Refresh the best match first. Check [entity consistency](../content/organization-entity-reconciliation.md) across navigation, footers, public facts and structured data. Apply [date changes](../../article-refresh-dates.md) only for substantive updates. For a new page, require distinct buyer value, product fit and a useful next step. Protect existing high-converting routes and local release gates.
2. **Design the test.** Name the strongest alternative, one task and a falsifiable outcome. Use the same authorised input, plan class, output standard and time budget. Record date, settings, uncropped originals, timing, consecutive attempts and failures. Compare what the buyer can actually obtain. Distinguish observed limitations from unknown rights or pricing. Expand to more independent examples before making a broad claim.
3. **Produce a reusable evidence pack.** Lead with the answer. Include the input, result, precise measures and a limitation. When motion explains the task, show the starting constraint for 5 seconds, the real controls for 6, matched results for 11 and the decision for 8. Capture the actual workflow, mark edits, add captions, a transcript and stills. Follow the [video playbook](../content/youtube-aeo-and-editorial-links.md) for a longer discovery video if justified. Track video discovery separately from embedded proof and text-answer citations. Keep `transcript.status=pending_recording` until capture. [Check the final narration and captions](../../question-research-and-youtube.md) manually for brand spelling, limits and units.
4. **Run editorial QA.** Apply [article production checks](../content/agent-article-production-qa.md) including source-to-claim mapping, mechanical lint, bounded revision and final review. Check usage rights, reader access without video, and every plan or price against current evidence. Hold unresolved claims for the actual owner. Never stage activity to imitate human research.
5. **Qualify the publication.** Open the exact cited article and confirm who owns it, editorial independence, date, criteria and current coverage. Use vendor pages for research. Keep directories and communities on their own routes. For verified errors, prioritise a correction with the exact incorrect wording and canonical proof. Monitor accurate coverage without an inclusion pitch. An unchecked mention warrants an accuracy check. For a genuine omission, offer the editor a test they can repeat, tailored to their existing method. Verify a live proof URL, permitted contact path, previous outreach and opt-outs. Record qualified opportunities in [the existing register](../../../assets/citation-source-opportunities.csv). Keep drafts in the approval queue. No link requirement, bulk sending, paid activity or publication follows from this review.
6. **Close the loop.** Reconcile the backlog before proposing work. Attach affected question and answer IDs, exact URLs, claim evidence, owner, dependencies and a measurable retest to one matching issue. A new issue needs an uncovered actionable gap and existing authority. Retain dated evidence and update current pointers in a separate documentation review. Keep production releases, index confirmation, AI referrals, self-reported discovery and conversion outcomes distinct. Keep first_seen_at, last_seen_at and dropped_on by provider, surface and URL in the project history. A missing observation cannot mark a drop. Check repeated changes again on the next comparable panel.
