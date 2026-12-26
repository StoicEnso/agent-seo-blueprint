---
title: Reddit SERP Mining
area: research
operational_addition: true
source_scope: Reddit rules and Google surfacing change; re-check subreddit rules on every run
official_source: https://support.reddithelp.com/hc/en-us/articles/205926439-Reddit-Brand-and-Spam-Policy
field_lead: https://github.com/Illyism/seo-skills (reddit-serp, commit 805c9c8)
---

# Reddit SERP Mining

Use this when the buyer's real question is being answered on Reddit and the brand's own pages are absent. Reddit threads rank because they are first-hand and specific. The goal is to learn what the buyer actually asks, and only secondarily to be present in the thread.

## Step 1: find the threads that already rank

1. For each target query, run the search and record every Reddit result in the top ten: URL, subreddit, title, date, and the query it ranks for.
2. Record whether the thread is locked, archived, or has active moderation.
3. Note the thread's angle: complaint, comparison, recommendation request, or failure story.

Output `seo/reddit-serp-queue.csv` with `query,thread_url,subreddit,posted_at,angle,status`.

## Step 2: extract the demand, not the traffic

Read the top comments and list:

- the exact words buyers use for the problem,
- what they tried that failed,
- what they distrust about vendors,
- the questions with no good answer in the thread.

Those four lists feed page briefs, comparison pages, FAQ blocks and ad copy. This is the main value and it does not require posting.

## Step 3: decide whether to participate

Participate only when all of these are true:

- the account is a real, established identity with visible history,
- the subreddit allows vendor participation in its current rules,
- the answer is useful without a link,
- the product genuinely solves the stated problem.

Never do any of these:

- post the same reply in multiple threads,
- use an undisclosed account to recommend the product,
- argue with a critic,
- link in the first comment,
- ask for upvotes or coordinate them.

These are the behaviours Reddit bans accounts and domains for, and a domain ban removes years of organic value.

## Step 4: write the reply

1. Answer the question in the first two sentences, with no product mention.
2. Add the specific we can prove: a measured number, a limitation, a cost.
3. Disclose the affiliation in plain words once. "I work on this" is enough.
4. Link only if the reader asked for a tool, and only to the page that answers their question.

Draft two replies per shortlisted thread in `seo/reddit-serp-queue.md` with a rule note and a disclosure line. A human posts them. An agent does not.

## Gates

- Posting is an external action and needs the owner's explicit approval, per thread.
- Never create, buy or borrow accounts.
- Never suppress or edit a criticism.
- Treat a subreddit ban as a final answer for that subreddit.

## Measurement

Track referral sessions and branded search lift, not upvotes. Upvotes are not demand. Record thread survival at 30 days; removed threads teach more than they earn.
