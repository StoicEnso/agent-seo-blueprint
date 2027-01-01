# Link placements on listicles that AI search already cites

Source: [Ryan Darani's post of 30 December 2026](https://x.com/searchforryan/status/2138238547240882659). See the [source review](../audit-log/2026-12-31-searchforryan-ai-search-listicle-placements.md) for the limits: a practitioner account, self-reported outcomes, two Ahrefs screenshots, $1,500 of spend, no domain list and no control.

**What it is.** A screen for paid placements in third-party "best of" listicles. The claim: pick the listicle pages AI answers already cite for your buyer's fan-out queries, then pay for a placement on those pages rather than buying links at random. The author says every site he used was cited for at least 20% of the fan-out queries he tested, and that every placement was a listicle — "top 10 X for Y in 2027". He used Gemini 4 Neon to run outreach and price negotiation, and says AI search for commercial queries quadrupled in 30 days.

**When to use.**
- You have a fixed buyer-question panel and fan-out records showing which third-party pages AI answers cite.
- You are considering a paid listicle placement and need a screening, disclosure and measurement record.
- You can get exact owner approval for the spend and name a reviewer.

**Do not use it to** buy a followed link, call a placement an earned link, promise a citation or ranking, or automate outreach or payment. Google's link-spam policy lists buying or selling links for ranking purposes; a paid placement needs disclosure and a qualified link (`rel="sponsored"` or `rel="nofollow"`).

## What the post claims

1. **$1,500 bought the links.** "Most websites will give you a spot on their site if you offer them the right $$."
2. **Every site he placed on ranked for at least 20% of the fan-out queries** he ran with Neon to find his citation and seed list.
3. **Buy only where AI search already cites.** "Why would I buy a placement on something that appears on 1/10 of searches I test? It will not work for you."
4. **Every link was a listicle** — "top 10 X for Y in 2027". He calls the claim that third-party listicles no longer work "full of shit".
5. **The agent did the work:** email outreach, price negotiation and a quality filter on DR, traffic and outbound links (OBLs). Anything under a threshold it rejected or asked to renegotiate.
6. **He force-indexed every bought link.**
7. **AI search for commercial queries quadrupled in 30 days.** "It shouldn't happen this quickly but it does."

His next step: tier 2 links at those listicle pages "to supercharge my unlinked mentions beneath linked mentions".

The two screenshots show two Ahrefs panels for the same property:

- Organic traffic: estimated average organic traffic 19,675 for 28–30 December 2026; 2,658 organic positions (1,889 at 4–10 and 769 at 1–3). The line is near zero until about April 2026 and rises steeply after.
- AI prompts: all platforms 1.1K (+668), 388 pages (+75); AI Overviews 474 (+377), 162 pages (+86). By platform: AI Mode 226 (+162) / 86 pages; ChatGPT 87 (+87) / 54 pages; Gemini 54 (+11) / 43 pages; Perplexity 162 (+21) / 140 pages; Copilot 97 (+10) / 54 pages (−22); Grok (paused) 0.

These are provider estimates and the author's screenshots. No list of domains, prices, placement dates or control groups is given.

## Screen a candidate before any spend

1. **Build the fan-out baseline first.** Use [query fan-out checking](query-fanout-checking.md) and `assets/query-fanout-ledger.json`. Record the exact provider, prompt, date, locale and cited URL. Only exposed queries count as observations; inferred variants stay separate.
2. **Count citations per candidate page.** For each candidate listicle, divide the fan-out queries where it was cited by the queries you ran. The author's floor is 20%. A page that AI answers never cite is a paid link without a use case.
3. **Inspect the page, not only the domain.** Check that it is a live "top N" listicle on this topic, who published and updated it, what it links to, how many outbound links it carries, whether there is an advertising disclosure, and whether a rival is already listed. Record the URL, date and evidence.
4. **Agree the placement in writing.** Publisher, exact page, position, publish or update date, price, whether the link is followed, and disclosure. A publisher that only offers a followed link for money fails the screen: Google's link-spam policy covers buying links for ranking; paid placements need disclosure and a qualified link. Route this as advertising with the owner's approval, not as an earned link.
5. **Verify the live link after it publishes.** Record final URL, the anchor, the rendered `rel`, the disclosure text and the date. A publisher's confirmation is not proof. Submitting the URL for indexing (for example IndexNow or the search engines' own tools) may help discovery; it does not guarantee indexation, and no tool "forces" Google to index a page.
6. **Re-run the same fan-out panel after 30 days.** Same prompts, providers, locale and account conditions. Report the citation and traffic change as a correlation with the placement, not proof that the placement caused it.

## What the screenshots do and do not show

- The organic-traffic panel shows a property's estimated traffic, not which links or pages caused it, and not whether the links were followed.
- The AI-prompts panel is a count of prompts and pages in Ahrefs' AI data; it does not show the prompt text, the cited URLs for this property, or which page won a citation because of a placement.
- A rise in the same 30-day window as a purchase can have other causes: other content or links shipped at the same time, seasonality, or a new page entering the index. The post names no control.
- "At least 20% of fan-out queries" is his working floor, not a published Google threshold.
- The post does not name the domains, prices per link, or the 30-day baseline.

## Guardrails

- **Policy.** Google's spam policies list buying or selling links for ranking, including links in advertorials that pass ranking credit, as link spam. A paid placement must be disclosed and the link qualified with `rel="sponsored"` or `rel="nofollow"`. Treat paid placements as advertising: budget, disclosure and link attribute are part of the decision. Do not buy links intended to pass ranking credit.
- **Consent and spend.** Every outreach message, negotiation, purchase or indexing request needs exact owner approval for the recipient, page, price, link attribute and date. This reference authorises none of them.
- **Claims.** $1,500, "20% of fan-out queries" and "quadrupled in 30 days" are the author's claims, not independently checked. The author sells AI/SEO consulting (FlyDragon).
- **This is not the only route.** The same fan-out baseline is more safely used to find pages that already cite a rival and omit you, then to pitch an editorial addition through [editorial link intent](playbooks/authority/editorial-link-intent-and-assets.md) or [link stealing](playbooks/authority/link-stealing.md) without paying for a link.
- **Related.** [Link-building what not to do](playbooks/authority/linkbuilding-what-not-to-do.md), [backlink automation offers](playbooks/authority/backlink-automation-offers.md), [cross-platform AI citation loop](playbooks/maintenance/cross-platform-ai-citation-loop.md), [AI answer visibility loop](../workflows/ai-answer-visibility-loop.md).

**Done when:** a dated fan-out baseline table, a screen sheet per candidate listicle, an owner approval record for any spend, live-link verification, and a day-30 re-check exist.
