# Dylan Oliva: Google January 2027 core update pre-announcement and article date updates — 20 December 2026

## Request, source and placement

Ihusan Telegram40625: save Dylan Oliva's post, raise source-review PRs and add a maintenance note about updating articles. Source: [Dylan Oliva's post](https://x.com/DylanOlivaGrows/status/2134619833954160821), published 20 December 2026 12:00 UTC. The post has one attached screenshot. Full text and image are in [the source note](../references/source-notes/2026-12-20-dylan-oliva-google-january-2027-core-update-dates-post.md).

This review supports `references/playbooks/maintenance/navigating-google-updates.md` and the FRESH-01 row of `seo-operational-checklist.md`; the full repository also adds a dated note to `references/article-refresh-dates.md`. It adds no schedule, editing workflow or publishing action.

## Claim

Dylan Oliva says Google pre-announced the January 2027 core update and that it focuses on how Google's systems evaluate content, including freshness. He says Google already asks whether dates are changed to make pages look fresher without real changes. For pages that show a date, he gives four steps: make a meaningful update, change the date, label it "Last updated", and make `dateModified` match the visible date. He recommends updating content every three months and points readers to Google's Search Status Dashboard.

## What the evidence shows (checked 21 December 2026)

- The [Google Search Status Dashboard incident](https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp) "January 2027 core update" is a ranking incident that began 16 December 2026 10:00 PST. Its update at 16 December 2026 14:51 PST says: "Preannounced the January 2027 core update, which focuses on improving how our systems evaluate content, including freshness, especially when people ask longer, more complex questions. This core update applies to all locations and languages where Google Search is available, and our guidance about general core updates applies. This update is scheduled to be released in January 2027." The attached screenshot shows that highlighted line. So the pre-announcement is real; the update is scheduled for January 2027, not released.
- Google's [Publication dates](https://developers.google.com/search/docs/appearance/publication-dates) guidance tells publishers to add a prominent user-visible date, label it with text like "Publish" or "Last updated", and keep the visible date and structured values (such as `dateModified`) consistent. Dates must describe when the page was published or updated, and must not be future dates.
- Google says it "doesn't depend on a single date factor" and uses several factors to estimate when a page was published or significantly updated. It does not promise that any date will appear in results.
- The three-month update cadence is Dylan Oliva's advice. Google's publication-date guidance reviewed here sets no fixed refresh interval.
- "Google already asks us if we're changing the date..." is his paraphrase. The guidance reviewed here states truthfulness and consistency rules rather than asking that question directly.

## Disposition

- Add a dated section to `references/playbooks/maintenance/navigating-google-updates.md` with the status-dashboard notice and the date-change guardrails.
- Update the FRESH-01 row in `seo-operational-checklist.md` to require a labelled visible date and matching structured date.
- In the full repository only, add this evidence note to `references/article-refresh-dates.md`, stating that a fixed three-month schedule is not a Google rule.

No account, content edit, schedule or publishing action was created.
