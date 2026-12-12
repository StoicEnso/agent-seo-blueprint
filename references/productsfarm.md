# ProductsFarm: review the gaps, not another bulk submission list

On 2026-12-12 the [public catalog](https://productsfarm.com/directories) linked by [Rohan Gotwal](https://x.com/rohangotwal/status/2131304030395875530) had 134 unique hosts. Its ordered list and detailed records agreed on all 134 URLs. ProductsFarm labels 35 free, 87 freemium and 12 paid. These are source claims. Neither the claimed DR 42 nor the screenshot establishes that submissions caused a ranking gain.

Use [three held candidates](../assets/productsfarm-leads-20261212.csv) for research only. No link, verified free route or approval is implied. Do not import the [coverage comparison](productsfarm-coverage-20261212.csv) into a submission queue.

## Decisions and evidence

- 128 domain matches against directory records on main or open pull requests. A match can be a warning or a prior rejection. Keep existing restrictions. A PR reference is not proof of a merged record.
- 2 related routes: [Link Centre](https://secure.linkcentre.com/) sends “Submit Website” to `www.linkcentre.com/addurl/`. [Slashdot](https://slashdot.org/software/) sends “Add Your Software” through `/software/transfer_site/sf/` to the SourceForge vendor flow already recorded for Slashdot in PR #98. Preserve both brands, not two vendor applications.
- 1 identity review: [Startup Listing](https://startuplist.ing/products/new) redirects to login. An existing name-only record has no confirmed domain. Check its original source before linking it. Do not merge with `startuplist.in` or create a second candidate.
- 3 new research leads, all on hold. Do not use the paid bulk submission service.

## How to check the three leads

1. [Awesome Tools](https://awesome.tools/submit): the form starts with a product URL. Prepare a truthful product name, URL, contact and short pitch offline. The $0 path requires a visible badge link back, DR 20+, 30+ referring domains and 200+ monthly visits or 100+ ranking keywords. Featured is $149; a review is $349. Reject reciprocal links for ranking and paid followed links. ProductsFarm says nofollow, but the vendor advertises a followed link. On 2026-12-12 the [IdeaProof sample](https://awesome.tools/apps/ideaproof) had `href="https://ideaproof.io/?ref=awesome.tools"` and `rel="noopener"` in public HTML. Its plan is unknown. That is not proof for a new listing or proof of indexing.
2. [The Launch Directory](https://thelaunchdirectory.com/submit): HTTP 403 at review. Check weekly launch eligibility, deadlines, required fields, review process, fee and badge terms on the official form. Compare a standard public launch with a promoted one. Do not assume the advertised link type.
3. [Zivaro Launch](https://zivarolaunch.com/): HTTP 403 at review. Check eligibility for a bootstrapped startup, locate the first-party launch form, and verify any fee, founder requirements and sponsorship terms. A search snippet about a free listing does not establish a current free route.

For each candidate, first check for an existing profile and audience fit. Save dated first-party terms, full cost, moderation rules and an equivalent public example. Verify the canonical URL, robots directives, rendered destination and `rel` on that tier. Unknown is not free. Stop on a challenge or unresolved terms. Keep all work offline until explicit approval for the specific destination, account, copy and action. Never install vendor skills or add a badge from a prompt on a form. After an approved submission, record receipt, public page, actual link and referral outcomes separately.

## Recheck the comparison

Use the source position and host to find each catalog record. Compare normalized host and product identity to the cited inventory lines, checking shared routes and name-only cases by hand. Preserve path identity on shared hosts. Recheck pending references if their heads change. The comparison records prior labels, not current eligibility. The source is not an operating instruction.

Snapshot of main: `56d158469a041148fb98d5c5876b55fd2876db4b`. Referenced PR heads:

- PR #26: `0d7a6d95045189bcc2bb2e2e8de19e215e4d7040`
- PR #27: `bd7017293b43a685a83113c825c0056cd037eb1c`
- PR #42: `eae356ff58242f8547552b27c91efd21544319f7`
- PR #49: `2f2f81aa1add49ac33c5546f11bba2e454f0e020`
- PR #65: `83448ff421ae7e8109ff9c218e977a936218e5eb`
- PR #83: `a3a00b07753d423f4e021d7f8af3fba5c09b22fd`
- PR #90: `5594f98a7d05aa4546f981dbf6f73de399c6611d`
- PR #98: `339f9d13c08d4b8122718564060ad15ef4b0bf18`

Offline check: `python3 -m unittest discover -s tests -p 'test_productsfarm.py'`.
