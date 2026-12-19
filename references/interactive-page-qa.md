# Interactive page QA: make the next step clear and the result trustworthy

Use this optional [Site Audit](../workflows/site-audit.md) check on a priority page where a visitor needs to do something: run a calculator, use a lookup, open a comparison, or try a demo. Skip it for a content-only page with no important interaction. Existing on-page, internal-link and Core Web Vitals checks still apply; this adds a check of the actual user task.

## Run one bounded check

1. Pick one URL or private preview, one important task and one clear completion state. Start where a search visitor would land. Use a scoped read-only path in production; reproduce simulated network failures and any state-changing actions only in an authorized private preview or test fixture using synthetic data. Report untested paths as `not checked`.
2. **Information scent and progressive disclosure.** Can a visitor tell what a link or button will do before using it? Keep the core answer, decision facts, and next step easy to find. Put optional detail behind clear labels, not critical constraints or pricing. Check meaningful page text and links in delivered and rendered HTML where appropriate. Do not equate delayed or collapsed content with indexing; verify delivery separately.
3. **Perceived latency and feedback.** Check whether the page acknowledges input and distinguishes pending, confirmed, empty, and failed states. Inspect a representative phone and keyboard path. Record how soon the interface responds and how long a useful result actually takes. Keep a local interaction trace separate from field [Interaction to Next Paint (INP)](https://web.dev/articles/inp), which is not the time for the server to finish the task. Loading indicators must not imply completion or mask a failed request.
4. **Optimistic UI and graceful degradation.** Show an immediate provisional state only for low-risk, reversible actions; undo it or explain how to recover if it fails. For payments, account changes, submissions, or anything consequential, show pending until the service confirms success. Check that retries do not duplicate an action and that users can recover after a timeout. Preserve the main answer and a useful fallback where feasible if JavaScript, an enhancement, or a service fails. Test keyboard operation, visible focus, meaningful status messages and reduced-motion behavior where applicable against [WCAG 2.2](https://www.w3.org/TR/WCAG22/). A sample is not a full accessibility audit.
5. **Record and route.** Add URL/version, task, device/input, network or failure condition, expected and observed behavior, evidence, status, owner, proposed fix and matched retest to the existing audit findings. For a tool, distinguish the immediate loop (input → valid result → refine) from the reason to return later. Propose changes only when they help the task. Track completed tasks, conversions, web performance and search evidence separately. An audit does not authorize implementation, analytics changes, an experiment on live traffic, or publication.

**Example (synthetic):** On a calculator preview, a single submit shows “Calculating,” then the result and assumptions. A simulated timeout preserves inputs, explains the failure, and exposes an accessible retry without showing a stale result as current. A spinner alone is not a successful calculation. The check says nothing about rankings or citation gains.

## What the sources add—and what stays out of SEO

[Lauren Tan’s 12 terms](https://x.com/poteto/status/2128224903812006072) and [Ziwen’s expanded game-development glossary](https://x.com/ziwenxu_/status/2129076297951322265) are vocabulary sources, not search-engine guidance. Link to the originals for the full lists.

| Source area | Blueprint disposition |
|---|---|
| Interface and responsiveness | Use the checks above for information scent, progressive disclosure, readable status, keyboard access, perceived latency, optimistic UI, progressive enhancement and graceful degradation. |
| Game feel; fun and motivation | Optional only for a genuine game or interactive demo. Terms such as coyote time, jump buffering, hitstop and impact frames belong in the product brief. Core and meta loops describe gameplay or progression; a micro loop is a related term, not wording in Ziwen’s post. A normal SEO page does not need these effects or mechanics. |
| Multiplayer, liveness, deadlock freedom, linearizability and vacuously true | Product engineering and verification vocabulary, not SEO audit checks. Record observable user-facing failures and send engineering issues to the product owner; do not infer system correctness from a browser sample. |
| Performance, production and quality | Keep existing web performance checks. Reproduce key states and compare before/after in the same conditions; product-specific profiling, playtesting, feature flags and visual regression belong in product QA. |
| Rendering and audio | Shading, light, shadows, materials, reflections, sky/air/water, camera, geometry, nature and audio belong in game or media production. Check reader access, fallbacks and page performance only where they affect the web task. |

None of these terms is a ranking factor, a citation guarantee, or a reason to add decorative motion.
