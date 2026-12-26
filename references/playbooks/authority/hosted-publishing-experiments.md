---
title: hosted-publishing-experiments
area: authority
source_lessons: []
tools: [serp, analytics, backlink-monitoring]
---

# Hosted publishing experiments

**What it is.** A controlled way to test a third-party publishing surface such as Telegra.ph without turning a creator claim, domain-level authority score, or easy API into a backlink promise. The output is one useful, original article for one suitable site, followed by rendered-link, index, referral, and business-outcome checks.

**When to use.**
- A platform offers public hosted pages and the user wants to know whether it can support discovery, referral traffic, citations, or links.
- A source claims “high-DA dofollow backlinks,” fast indexing, or unlimited automated pages and the claim needs live verification.
- A real guide, research note, launch explanation, or technical walkthrough would help readers even if the outbound link passes no ranking credit.

**Do not use it** to mass-produce thin pages, spin one article across many projects, create doorway pages, or manufacture links mainly to manipulate rankings.

## Evidence ledger: Telegra.ph, observed 2026-08-18

Keep creator claims separate from live facts.

| Evidence | Current observation | What it proves | What it does not prove |
|---|---|---|---|
| Source post | `https://x.com/jespernissenseo/status/2089076596531417229` claims unlimited “DA93 dofollow” links, API publishing, and indexing | A tactic worth screening | Link equity, indexing, traffic, ranking, safety, or suitability for every site |
| Official API | `https://telegra.ph/api` documents `createAccount`, `createPage`, `editPage`, `getPage`, and related methods | Submission can be automated through an official HTTP API | Permission to publish; that every submitted link remains intact or followed |
| Public rendering | The official API page returned HTTP 200, a canonical URL, and page-level `robots` content `index, follow` | That inspected page is crawl-eligible | That a new article will be crawled, indexed, retained, or ranked |
| Link qualification | Current external links on the inspected API page rendered with `rel="nofollow"` | The blanket “dofollow” claim is not supported by the inspected live page | A template-wide guarantee for every user article; verify the actual published pilot |
| Discovery files | `https://telegra.ph/robots.txt` and `/sitemap.xml` returned 404 during the check | No standard root robots/sitemap file was observed | A crawl block; page-level directives and crawler behavior still decide eligibility |

A third-party `DA` or `DR` score is a vendor metric at domain level. It does not prove that a page is indexed, that an outbound link is followed, or that ranking credit reaches the destination.

## GitBook: public documentation, not a directory

**Disposition:** Keep GitBook out of the directory candidate registry and submission tracker. GitBook hosts documentation you control; a link in that content is a self-published link, not an editorial vote or a directory listing. The [source post](https://x.com/jespernissenseo/status/2128838263016174035) claims unlimited DR74 links, followed links, and indexing in two to five minutes with PrimeIndexer. None of those claims is verified. The screenshot shows a search result, not a publish-to-index timeline or link HTML. A vendor domain rating does not transfer to each page or link.

**Read-only evidence, 4 December 2026:** [GitBook pricing](https://www.gitbook.com/pricing) displayed a $0 Free plan for individuals; check project eligibility and current limits before selecting a plan. The [publishing guide](https://gitbook.com/docs/publish/publish-a-docs-site) and [quickstart](https://gitbook.com/docs/getting-started/quickstart) document the native editor, public site, and default `https://<organization>.gitbook.io/<site>` address. GitBook's [SEO docs](https://gitbook.com/docs/publish/seo) say it cannot control indexing speed. These are platform facts, not a verified hosted pilot, followed backlink, or proof of indexation.

1. **Draft offline first.** Start at £0 in new spend. Copy the existing [hosted-publishing worksheet](../../../assets/hosted-publishing-experiment.csv) and record one project, one reader job, one original guide, one natural destination link, author/relationship disclosure, and one success measure such as qualified referral visits. Prefer existing docs if they already answer the task. Skip duplicated or thin articles, and stop if the only reason is a backlink. No SomePoster, forced indexer, or bulk posting is needed for this route.
2. **Prepare the exact review.** Record the intended site, page title, content revision, destination link, audience and cost. Verify current plan and terms. Check for credentials, customer data, and internal drafts in every visible section. Hold account/site creation, uploads, changes to visibility, and publishing until separately approved for that scope. Do not grant Git Sync or connect another vendor as part of this pilot.
3. **If approved, use GitBook directly.** From organization **Home**, use **+** beside **Sites** for a new site, or use the named existing site. Add the page in the native editor. Click **Preview** and check the article, link and complete site navigation. If public discovery is approved, confirm **Settings → Audience → Public** rather than an unlisted, share-link or authenticated audience. Recheck the approved revision and click **Publish** in the site header. Copy the live URL from **Overview**. Publish only the named scope; if the same action would expose other drafts, stop and return for review.
4. **Verify the live page without signing in.** Record the final URL and HTTP status, canonical, `robots` meta and `X-Robots-Tag`, and the actual visible anchor's destination `href`, `rel` tokens and redirect target. Check `robots.txt` and the published site's `/sitemap-pages.xml` where applicable. If there is no qualifying `rel` token, record that literal observation, not ranking credit. A preview, login-only page, redirect to an editor, or missing link is not a verified public placement.
5. **Keep outcomes separate.** Put the receipt and dated observations in the hosted-publishing worksheet. Record public availability, crawl eligibility, observed indexation, link survival, referral visits and qualified outcomes separately. Review in the existing cadence; no new timer. A search result is a dated observation, and no search result does not prove exclusion. Do not send indexing requests, pay an indexer or expand the pilot based on the source post. Unavailable outcomes stay unknown.

## Claude Explore and public profile links (11 December 2026)

**Decision: `REJECT_FOR_LINK_EQUITY`.** A public profile website field is not a link on the Explore landing page. Screen the `/u/<username>` profile, the shared artifact URL, the curated Explore **Everyone** collection, and the organization’s **Your org** collection separately.

| Evidence | Observation |
|---|---|
| [Creator post and screenshot](https://x.com/aarondelasy/status/2130967612334956742) | The screenshot shows a domain on the author's own `/u/` profile, not on Explore itself. |
| [Public example profile](https://claude.ai/u/delasy) | Signed-out HTTP `200`; `X-Robots-Tag: none`; HTML meta robots `noindex, nofollow`. The destination domain was absent from returned HTML. The live rendered `href` and `rel` were not verified. Do not claim a followed link or count an acquired backlink. |
| [Claude profile help](https://support.claude.com/en/articles/18519800) | Claude documents one website field. Recheck availability for the account, plan, organization and region. Editing links requires a paid plan. Choosing a username is not reversible and requires agreement to the displayed terms. |
| [Claude Explore help](https://support.claude.com/en/articles/18944521-use-explore-to-find-and-make-your-own-artifacts) and [sharing help](https://support.claude.com/en/articles/9547008-share-artifacts) | Anthropic picks the Everyone collection and asks search engines not to list Claude profiles or artifacts shown on Explore and profiles. A public share or an organization Explore entry does not guarantee inclusion in Everyone. |

**Referral test only.** Stop if the only justification is link equity. Check existing account eligibility read-only. No upgrade, username reservation, terms acceptance, public profile edit, or artifact publication follows from this evidence. If the audience has a real need, draft one original artifact that remains useful without the link, clearly discloses affiliation, and uses no private data or connectors. Hold the exact account, content, destination, and visibility for review. After separate publication approval, verify signed-out visibility, final URL, robots headers and meta, and the actual rendered `href` and `rel` if present. Measure qualified referrals separately from indexing and rankings. Do not claim Explore placement without live proof.

## LinkedIn Pulse and X long-form: fast-ranking claim (14 December 2026)

[Jake Ward's post](https://x.com/jakezward/status/2132467392533926090) claims page-1 Google ranking “in a few hours” from a long-form LinkedIn Pulse article with the keyword in its title and URL, plus a condensed X long-form post, a strong featured image and post hook. He reports a #1 result and AI Overview citations in under six hours for “2027 SEO predictions” (200 searches per month) and 42,000 LinkedIn impressions. The [source review](../../../audit-log/2026-12-14-linkedin-pulse-x-long-form.md) records the saved screenshot: it shows the LinkedIn article, an X post and an AI Overview for `seo predictions`, but not the timing, locale, volume or citation history. Treat it as one testable hosted-publishing hypothesis, not a guarantee. Use the same one-article, separately approved pilot in this playbook; LinkedIn and X control the URL, formatting and link attributes. Do not post duplicate or thin pages to multiple hosts for rank. See [cross-platform distribution](../content/cross-platform-commercial-intent-distribution.md).

## Launch Llama high-DR platform list (19 December 2026)

[Tom Otto's post](https://x.com/launch_llama/status/2134408724286750930) calls a "VERY simple SEO trick that almost nobody uses" and lists 22 domains with DR values (chromewebstore.google.com 99 down to indiepa.ge 67). The [source review](../../../audit-log/2026-12-19-launch-llama-high-dr-platforms.md) records what the list actually contains: link-in-bio pages, portfolios, directories, hosted blogs, a storefront and a few non-general pages. No method, example page, link HTML, index data or ranking outcome is supplied. Treat the list as discovery leads only; screen each destination live under this playbook and [directory submissions](directory-submissions.md), keep claimed DR unverified, and require explicit approval for any account, page or post. No blanket "high DR" shortcut is endorsed.

## Decision: can this be used for every site?

**No blanket rollout.** Screen every site separately. A site is eligible only when all of these are true:

1. There is a real reader job that fits a standalone hosted article.
2. The article has original evidence, examples, images, data, or a useful explanation that is not already duplicated elsewhere.
3. The destination page is the best natural next step for that reader.
4. The article can name the relationship and avoid false independence, fake endorsement, or hidden sponsorship.
5. The project can measure referral or business value even if the link is `nofollow`.

Reject a site when the only reason to publish is “get a high-DA link,” when the same copy would be reused across projects, or when no independent reader would value the page.

## Method

### 1. Define the job before the page

Choose one primary job:

- **Reader/referral test:** Can a genuinely useful article send qualified visitors?
- **Discovery test:** Can the article itself be found for a narrow query?
- **Citation test:** Will independent writers or answer systems discover and cite the evidence?
- **Link-observation test:** How does the platform render and qualify a natural outbound link?

Do not use ranking improvement as the sole primary metric. One third-party page cannot isolate ranking causality.

### 2. Complete the site-fit row

Copy `assets/hosted-publishing-experiment.csv` into the project workspace and add one row per site. Record:

- project and destination URL;
- unique reader job and article thesis;
- original evidence or asset;
- why the destination link helps the reader;
- duplicate/thin-content review;
- relationship disclosure;
- approval state;
- expected public URL and verification dates;
- actual canonical, robots directive, rendered `href`, rendered `rel`, and HTTP status;
- index observations, referral sessions, assisted conversions, and verdict.

`eligible` means “worth drafting,” not “safe to publish automatically.”

### 3. Draft one pilot, not an unlimited batch

Draft one article for the best-fit site first. Requirements:

- unique title, thesis, examples, and evidence;
- enough standalone value to remain useful if every outbound link is removed;
- one or a small number of natural destination links;
- brand or URL anchors by default, not repeated exact-match money keywords;
- no fake author identity, fake quote, fabricated result, or copied customer story;
- no spun variants, cross-site duplicate copy, or templated city/keyword doors;
- explicit disclosure when the author, product, or destination is connected to the article.

A successful pilot does not authorize cloning it for every site.

### 4. Prepare the API request but hold the write

Telegra.ph supports API-based account and page operations. A draft implementation may prepare:

1. `createAccount` with a truthful `short_name` and optional author data;
2. `createPage` with a unique title and Telegraph Node JSON content;
3. `editPage` for approved corrections;
4. `getPage` for read-only API verification.

Treat the access token as a secret. Never place it in source control, logs, screenshots, analytics URLs, or article content. Account creation, page creation, edits, and deletion are external writes. Obtain explicit approval for the exact account, article, links, disclosure, and destination before calling a write method.

### 5. Verify the rendered public page

After an approved publication, inspect the public result rather than trusting the request payload. Capture:

1. HTTP status and final URL;
2. canonical URL;
3. page-level robots directive;
4. rendered destination `href`;
5. rendered `rel` tokens such as `nofollow`, `ugc`, or `sponsored`;
6. whether the link is visible without login and works;
7. whether the article or link was edited, stripped, redirected, or removed;
8. a dated HTML or screenshot receipt.

If the actual destination link is `nofollow`, record it as `nofollow`. Do not rename it “dofollow” because the domain has a high third-party score.

### 6. Measure crawl, discovery, and business outcomes separately

Check on a pre-set schedule such as day 0, 7, 14, and 30:

- exact public URL discovery in more than one search surface when possible;
- cache/search snippets only as supplemental evidence;
- backlink discovery in available first-party or third-party tools;
- UTM-tagged referral sessions;
- engaged visits, sign-ups, assisted conversions, or other project outcome;
- article survival and unchanged link behavior.

A `site:` query is not a complete index ledger. An indexed article is not proof of transferred authority. A new backlink coinciding with a ranking change is not causal proof.

### 7. Decide before expanding

Use one of four verdicts:

- `ADOPT_FOR_REFERRAL_OR_CONTENT` — useful readers or business outcomes justify selective use.
- `REVISE_AND_RETEST` — the page is useful but the topic, destination, or distribution needs one bounded retry.
- `REJECT_FOR_LINK_EQUITY` — the rendered link is qualified/stripped, or there is no evidence supporting the dofollow premise.
- `INCONCLUSIVE` — the page is crawl-eligible but evidence is too weak or the observation window is incomplete.

Expansion means another unique, justified article after review. It never means an unlimited API loop.

## Decision criteria / heuristics

- **API availability is an execution fact, not an SEO result.**
- **`index, follow` is eligibility, not guaranteed indexation.**
- **A domain metric is not page-level link evidence.**
- **A `nofollow` link can still support referral or discovery goals, but not a dofollow claim.**
- **One good site-specific article beats a duplicated cross-site batch.**
- **Publishing for all sites requires a completed fit row and separate approval for every article.**

## Stop conditions

Stop or reject the rollout when any of these occurs:

- the content plan becomes spun, duplicated, thin, or doorway-like;
- exact-match anchors or page volume become the main strategy;
- the rendered link is stripped or qualified and the only goal was followed-link equity;
- the page is `noindex`, private, broken, or repeatedly removed;
- the platform terms or moderation state are unclear;
- there is no reader value beyond the backlink;
- the pilot produces no useful referral, citation, or business signal within the registered window;
- the user has not approved the exact external write.

## Example

A design software company has original before/after research and a public methodology page. It drafts one Telegra.ph article explaining the evaluation method, discloses the company connection, links once to the methodology for reproducibility, and adds UTM parameters. After approval it publishes, records the rendered `rel`, checks discovery on days 7/14/30, and measures engaged referrals. It does not clone the article for unrelated sites and does not call the link followed unless the live HTML proves it.

## Pitfalls

- Treating “unlimited pages” as a growth strategy rather than a spam warning.
- Reporting `DA93` as ranking value.
- Confusing crawl eligibility with indexation.
- Checking only the API response instead of rendered HTML.
- Creating an account or page before the content owner approves the exact write.
- Losing the edit token or exposing it in a repository.
- Publishing the same article for every owned site.
- Declaring success from one indexed URL without referral or business evidence.

**Related.** [[directory-submissions]] (destination verification), [[press-release-distribution]] (hosted distribution and link qualification), [[editorial-link-intent-and-assets]] (reader-first reasons to link), [[linkbuilding-what-not-to-do]] (scaled manipulation guardrails), [[measuring-seo-results]] (outcome separation). Official API: `https://telegra.ph/api`. Google spam policy: `https://developers.google.com/search/docs/essentials/spam-policies`.


## Parasite SEO and backlinks: 11-idea intake (26 October 2026)

For the exact Ira Bodnar source and all eleven claims, load `audit-log/2026-10-26-parasite-seo-11-idea-intake.md` and copy `assets/parasite-seo-idea-pilots.csv`. This extends this existing playbook; it does not add a second publishing workflow or make creator claims standing advice. Default is **DRAFT_RESEARCH_ONLY**, not an acquired backlink. No live experiment has run in this repository update.

Prioritise one useful, truthful, disclosed article, worksheet or open technical resource. Reject fake jobs, disguised promotional research, fabricated future tests, title bait-and-switch, biased undisclosed rankings, duplicate Gamma doorway decks, backlink-only extensions and expired-domain abuse. Respect GitHub Pages commercial/SaaS limits. Distinguish local prototype, approved external write, actual public link, indexing, citation, referral and business outcome. Exact publication approval, spend and redirect gates remain unchanged.


## YouTube channel Posts review (29 October 2026)

For a “YouTube community posts / parasite SEO” claim, use `audit-log/2026-10-29-youtube-posts-review.md` and copy `assets/youtube-post-review.json` into the existing project workspace. This is an extension of this hosted-publishing method, not a new link factory. Default is **DRAFT_RESEARCH_ONLY** and **NOT_RUN**; the JSON is an inert review form, not an approval validator or executable publishing contract.

1. **Identify the surface.** Channel **Posts** (formerly Community posts) support text, images/GIFs, polls, quizzes and shared videos. A video upload is not required. The separate subscriber **Communities** feature is not the same public Posts-tab surface. Record the exact channel, URL type, channel role, current official eligibility and locale availability. Recheck supervised/Made-for-Kids restrictions, daily limits and current region rules; never assume a subscriber threshold or unlimited posting.
2. **Check real demand and reader value.** Choose one useful, original post answering a supported audience question. Record demand evidence, product truth, original proof, rights and disclosure, and overlap with an owned page. Do not copy Jesper's exact headline as a demand proxy. Reject duplicate city pages, keyword stuffing, fake local presence, fake comments/engagement, hidden affiliation and content whose only purpose is exploiting host ranking signals. Ordinary audience posts are not automatically site-reputation abuse; Google still prohibits link spam and scaled manipulation.
3. **Draft and hold one pilot.** Record exact text/media, channel, destination and natural reader reason for any link. A no-link post is valid. Exact owner approval for that copy, media, channel and destination is required before posting or editing. A saved draft, API access or approved PR does not grant publication, account creation, payment or indexing-service authority. Do not submit to Primeindexer or any indexer under this review.
4. **Plan measurements before release.** Fill the primary reader/referral goal, demand-backed query panel, baseline, locale/device/account state, observation window, cost cap and success/stop threshold. Suggested manual checks at days 0/7/14/30 are a plan, not scheduled jobs. Separate exact-headline discovery from generic buyer/local queries. No universal timing or quota is inferred from one screenshot.
5. **Verify only after separate publication approval.** Capture actual public URL and receipt, login-free visibility, HTTP/canonical/robots where observable, and the rendered destination `href`/`rel` if there is a link. Missing DOM/link or index evidence stays unknown, not followed or indexed. Third-party YouTube URLs are not the project's own Search Console property. Search snapshots and `site:` checks are incomplete evidence; never assert URL Inspection access to someone else's property.
6. **Keep outcomes separate.** Record YouTube reach/engagement, ordinary Google visibility, Google AI Overview source-card/citation observations, other named answer-provider observations, qualified referrals, leads, conversions and revenue independently. Capture exact query, timestamp, locale/device/account context and result evidence for every search observation. An AI source card is not organic position; exact-phrase retrieval is not competitive demand; a public URL is not acquired link equity; correlation is not causation.
7. **Decide, do not clone.** Stop on missing approval, removal/restriction, misleading identity, weak reader value, spam or a failed registered window. A positive referral outcome can justify another unique draft for review, never an all-sites batch or standing approval. Primeindexer speed, entity reinforcement, local rank and aggregate traffic claims remain unverified without project-level evidence.

### Reused high-DR platform list — 20 December 2026

[Sami | SEO AI's post](https://x.com/samigrows/status/2134638946428829926) repeats eight entries from Tom Otto's 19 December list with the same DR values and no new evidence. The [source review](../../../audit-log/2026-12-20-sami-copied-high-dr-platform-list.md) treats it as the same unverified list. The post also quotes the author's own paid backlink offer; do not contact, buy or accept it, as buying links for ranking is link spam under Google's policy. No account, page or link was created.
