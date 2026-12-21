# Gustavo Hermont / Empresa 1P: AEO and GEO video (source note)

- X post: https://x.com/gustavo_hermont/status/2134786388931264979 — 20 December 2026 23:01 UTC, Gustavo Hermont (@Gustavo_Hermont), linking to the video.
- Video: https://www.youtube.com/watch?v=OU_c5kebFuo — "Como Ser Citado pelas IAs? Guia Completo de AEO e GEO para Gemini, Claude, ChatGPT (Com Resultados)", Empresa 1P - Automação e I.A. Published 20 December 2026 21:00 UTC. Length 27:40. 586 views at capture.
- Captured: 21 December 2026. Transcript: YouTube auto-generated Portuguese captions from the page transcript panel; English translation made for review. Corrected provider names (ChatGPT, Claude, Gemini, Z-API); [unclear] marks unclear speech in the translation.
- Source claim review: [audit-log/2026-12-20-gustavo-hermont-aeo-geo-video.md](../../audit-log/2026-12-20-gustavo-hermont-aeo-geo-video.md).

## Summary

A Portuguese-language Empresa 1P lesson about AEO (answer engine optimisation) and GEO (generative engine optimisation). It explains how AI systems search the web before answering and shows a manual browser check for seeing the search queries a ChatGPT session runs. It then uses those queries to plan articles; its worked example is a comparison site about air conditioner brands, made during an earlier class.

The lesson is also a sales pitch for the channel's courses and its Site no Ar hosting product. It reports results from the speaker's own dashboard after two weeks. Those numbers are not independently verified; the revenue forecast is a projection.

## Key claims

- AEO vs GEO: AEO is optimisation for answers in apps such as ChatGPT, Claude and Gemini; GEO is optimisation for AI answers inside search, such as Google's AI Overview. The speaker says they overlap and should not be treated as separate tricks.
- He says Google's AI Overview summarises the top-ranked Google results, so ordinary SEO still matters. He says ChatGPT and Gemini run live searches and cite what they read; Gemini leans heavily on YouTube because Google can read video transcripts. These are the speaker's claims, not sourced to provider documentation in the video.
- Browser method: open a fresh ChatGPT conversation, copy the session ID from the URL after the slash, open DevTools (F12) and the Network tab, reload, open the response and search for `queries`. The response shows the searches run; nearby data shows the URLs visited. A new conversation gives a new session ID to repeat the check.
- Pasted into Claude (he mentions MCP), the response is used to find the queries and the pages read, then to plan content. The query pattern shown is "best <category>" plus brand or provider names; the proposed article is a comparison with brands, warranty and test references.
- Site no Ar features shown: per-page text versions for AI, a site guide (map and architecture for AI), search engine notification, and an automatic blog. The speaker says these raise the chance of being cited.
- Reported results for the "marcas de ar condicionado" comparison site after two weeks: 536 visitors, 832 Google visits, 17,000 AI accesses, 316 visits attributed to AI assistants, and six human visitors from AI. The speaker also gives a projection of about R$5,000/month within up to two years.

## What the video does not show

- Any independent evidence for the dashboard numbers; an export or fixed date range; a definition of "AI access" (likely includes crawler requests); or any conversion or revenue data.
- Any provider documentation for the claims about Google AI Overview, Gemini or YouTube transcripts.
- Any controlled test that the browser method, the Site no Ar features, or a published article caused a citation.
- Any testing of the browser method beyond one account and one session.

## Promotion in the source

- Claude Fácil course: https://empresa1p.com.br/claude-facil/
- Site no Ar hosting: https://sitenoar.dev/
- Caminhos da Automação: https://empresa1p.com.br/caminhos-da-automacao/
- Community and lesson notes: links in the video description.

## Where it fits in this repository

`references/query-fanout-checking.md` section 2 lists `visible_query_ui`, `official_api_query_metadata` and `approved_export` as the accepted methods for actual query-text evidence. The browser network-response check shown in the video is a provider-internal response, so it is recorded there as a lead only, not an accepted method. The existing cross-platform citation loop and the validator are unchanged.
