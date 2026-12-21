# Gustavo Hermont / Empresa 1P: AEO and GEO video — 20 December 2026

## Request, source and placement

Ihusan Telegram40784: download, transcribe, translate and report what to add to the agent SEO repos. Source: [Gustavo Hermont's post](https://x.com/gustavo_hermont/status/2134786388931264979), 20 December 2026 23:01 UTC, linking to the [YouTube lesson](https://www.youtube.com/watch?v=OU_c5kebFuo): "Como Ser Citado pelas IAs? Guia Completo de AEO e GEO para Gemini, Claude, ChatGPT (Com Resultados)" by Empresa 1P - Automação e I.A.

Length 27:40; published 20 December 2026 21:00 UTC; 586 views at capture on 21 December 2026. Transcript: YouTube auto-generated Portuguese captions, captured 21 December 2026 from the transcript panel. English translation made for review. Private full transcript and translation: `vault/knowledge-base/videos/2026-12-21-empresa1p-como-ser-citado-pelas-ias-aeo-geo.md`.

This review adds a source note (`references/source-notes/2026-12-20-gustavo-hermont-aeo-geo-video.md`) and one bounded paragraph to `references/query-fanout-checking.md`. It adds no workflow, script, account, test, submission or spend.

## Claim

The lesson is an Empresa 1P class on AEO and GEO. It uses the speaker's own "marcas de ar condicionado" comparison site as the worked example.

- AEO vs GEO: AEO is optimisation for answers in apps such as ChatGPT, Claude and Gemini. GEO is optimisation for AI-generated answers in search (Google AI Overview). The speaker says they overlap.
- He says Google's AI Overview summarises pages that already rank top in Google, so ordinary SEO still matters. He says ChatGPT and Gemini search live; Gemini tends to use YouTube because Google can read video transcripts. These are the speaker's claims, not sourced to provider documentation in the video.
- Browser method: open a fresh ChatGPT conversation; copy the session ID from the URL; open developer tools (F12) > Network > reload; open the response and search for `queries`. The response shows the searches run and the URLs visited. A new conversation gives a new session ID, so the check can be repeated.
- He pastes the response into Claude (mentions MCP), asks it to find the queries and the pages read, and uses the answer to plan content. The query shapes shown are "best <category>" plus brand terms; the suggested article is a comparison ("Melhores marcas de ar condicionado no Brasil") with brands, warranty and test references.
- Site no Ar features shown: a text version of each page for AI; a site guide for AI; search-engine notification; an automatic blog. The speaker says these raise the chance of being cited.
- Reported results for the comparison site after two weeks: 536 visitors; 832 Google visits; 17,000 AI accesses; 316 visits attributed to AI assistants; six human visitors from AI (his own words: "only six"); a projection of about R$5,000/month in up to two years.

## What the video shows and does not show

- The video is promotional: it sells the Claude Fácil course (R$19), Caminhos da Automação (R$10), lessons inside the community and the Site no Ar hosting product.
- The numbers are read out from the speaker's own analytics; no export or date range is shown in the transcript. "AI access" is not defined (likely includes crawler requests). 17,000 AI accesses beside six human visits is a large difference in what the two counts represent. Nothing is independently verified; the revenue line is a projection.
- The browser network check reads a provider-internal response, not the visible UI, a documented API, or an export approved for this purpose. It is not an accepted evidence method in `references/query-fanout-checking.md`. Response fields can differ or disappear by account, locale, surface and rollout.
- "Gemini uses YouTube because Google owns it" and "AI Overview uses top-ranked pages" are the speaker's claims. Neither is a provider rule; check provider docs before acting.
- The Site no Ar features are product statements, not evidence. The video has no control group, no before/after, and no test showing a content change caused a citation.
- The query shapes ("best X", brand names) are an example from one session, not a complete query log or measured demand.

## Disposition

- Keep as a dated practitioner lead. Do not adopt browser network-response inspection as an accepted evidence method, and do not change the ledger validator: `visible_query_ui`, `official_api_query_metadata` and `approved_export` remain the only methods.
- Add a bounded lead paragraph to `references/query-fanout-checking.md` section 2 that says what the method is, why it is not accepted, and what an owner-approved manual trial would need.
- Add the source note. No extra workflow.

## Live check (21 December 2026)

- YouTube video present; 27:40; 586 views; title as above. Portuguese, English and Spanish auto-generated captions available.
- `https://sitenoar.dev/` and `https://empresa1p.com.br/claude-facil/` returned HTTP 200.
