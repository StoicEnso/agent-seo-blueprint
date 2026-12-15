# Sergiu Chiriac’s directory shortlist

Source: [Sergiu Chiriac’s X post, 14 December 2026](https://x.com/s_chiriac/status/2132411533053276542). The [16-row source crosswalk](../assets/chiriac-directory-source-20261214.csv) preserves the author’s reported Domain Ratings (DR) and followed-link claims separately from our observations.

## Decision

Reuse existing research. The crosswalk checks all 16 source hosts against the existing Standard inventory and [open inventory PR #98](https://github.com/StoicEnso/agent-seo-blueprint/pull/98): 13 exact inventory matches, one redirect to a known directory, and two source hosts to hold. This does not add candidates to the submission queue or change route priorities.

- **PeerPush:** `peerpush.net` redirected to `peerpush.com` on 14 December 2026. Reuse the existing PeerPush record. The redirect says nothing about the cost, terms, or link attributes of a product listing.
- **Launch Llama:** `launchllama.com` served a registrar parking page despite returning HTTP 200. Existing research uses `tools.launchllama.co`. Do not assume both hosts have the same owner or use the parked domain as an intake route.
- **CodeHype:** `codehype.com` did not resolve from the review environment. The existing inventory records `codehype.ai`. Keep those hosts separate unless first-party evidence connects them.

## Before recommending a listing

Start with product and audience fit. Check the directory’s current submission route, total cost, account and eligibility requirements, and any badge, vote, review, or link condition. Inspect a public listing for accessibility, indexability signals, and the actual outbound anchor (`href` and `rel`). A high DR is not evidence that a link is followed, indexed, or valuable. Free access to a form does not establish that the listing or outbound link is free. Do not buy ranking links or trade links, badges, votes, or reviews to obtain them. Keep submission, outreach, and spending under separate approval.
