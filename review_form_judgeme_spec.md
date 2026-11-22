# Spec: Customer review form connected to Judge.me ("Option A hybrid")

Owner: @taurra-shop for Nadil · 2026-11-15 · Build: Claude Code (Sonnet). Commit only — do NOT push, do NOT run shopify/push/admin commands.

## Goal
The live "What customers say" section (`sections/taurra-face-reviews.liquid`, Proposal A "All twelve") is curated and static: 12 real review blocks, no way for a customer to submit a review. Nadil wants customers to be able to leave their own reviews **permanently via Judge.me**, surfaced from this section. Keep the curated design intact; add a "Write a review" entry point that opens Judge.me's native review form (reviews submitted there are stored permanently by Judge.me and become verified-buyer reviews).

## Context / prior art
- Commit `1152100` removed a `judgeme_reviews` custom-liquid block from `templates/product.json` because the widget rendered empty/ugly. That block contains the exact Judge.me widget embed markup (data-widget='review', data-entry-point='review_widget.js'). It is a good reference for how Judge.me is embedded on this store. Restore it (reversibly) as part of this build — see below.
- Judge.me docs to check first (WebFetch/WebSearch allowed for this): https://judge.me/help — look up the documented JS API for opening/scrolling to the review form from a custom button (e.g. `jdgm.scrollToReviews(...)`, `jdgm-btn--revform`) and any "link directly to review form" guidance. Use ONLY what the docs actually say; if the API is uncertain, prefer the robust fallback below and note it in your summary.
- Judge.me's JS is loaded store-wide by the app (script tag), so the widget container must exist on the page for the API to work.

## Required changes

### 1. `sections/taurra-face-reviews.liquid`
- Add section settings:
  - `write_review_label` (text, default "Write a review")
  - `form_mode` (select: `inline-modal` default | `scroll`) — inline-modal hides the widget until the button opens it as a centered overlay panel; scroll mode just scrolls to it.
- Add a "Write a review" button in the section header area (visually: solid ink button, 10px radius, Inter, consistent with the section's existing buttons; on mobile it sits under the aggregate column). Placement: right column under the aggregate/distribution, or below the credibility line — pick the cleanest, no pills/bubbles.
- Button behavior (inline-modal mode):
  - The section renders a hidden container `<div class="tcs__form-host" hidden> ... </div>` placed INSIDE the section, into which the Judge.me review widget markup is rendered (see change 2 for where the widget lives).
  - On click: unhide the host as a fixed, centered modal overlay (max-width ~640px, surface bg, 20px radius, 24px padding, 1px ink@12% hairline, page scroll locked, Escape + backdrop click close, `aria-modal` dialog with a visible close button). Inside it the Judge.me widget loads and its review form is shown.
  - If the form renders with a review list too, hide the list via a scoped CSS override (only the form area shows) — scope under `#shopify-section-{{ section.id }}` like existing overrides in this file.
- `prefers-reduced-motion` respected for open/close (no animation, instant).
- No-JS fallback: the button is an anchor to the widget anchor if you use one; if not feasible, hide the button entirely when JS is unavailable (progressive enhancement — do NOT leave a dead button).

### 2. `templates/product.json` — re-add the Judge.me widget (reversible, hidden by default)
- Re-add the `judgeme_reviews` custom-liquid block EXACTLY as it was in commit `1152100` (same markup), placed directly BEFORE `taurra_face_reviews` in the block order (order doesn't matter much since it's hidden), and add it back to the order array.
- The widget must be visually hidden by default (page must look identical to today when the modal is closed). Scope the hiding so it doesn't leak into other templates: the safest pattern is CSS in taurra-face-reviews.liquid targeting the widget container inside that section's sibling, or an inline style/class on the block itself. Keep the license rules intact — NEVER touch `config/settings_data.json`.
- If the widget markup placement outside a section breaks anything, alternative: add the widget markup inside taurra-face-reviews.liquid itself (Liquid can render the same jdgm widget div with `product.metafields.judgeme.widget` etc.) — that is actually preferred (single file, fully scoped). If you take this route, `templates/product.json` stays untouched. Decide based on what renders correctly; state which route you took.

### 3. Verification (render harness)
- Confirm the button renders in the header area and opens/closes the modal.
- Confirm with the widget markup present that `jdgm` JS wiring (data-entry-point etc.) matches the reference markup from commit `1152100` character-for-character where applicable.
- Run `shopify theme check` — ZERO NEW offenses in touched files vs baseline (~222 pre-existing). Fix your own; never "fix" Shrine's.
- Commit with a clear message. Do not push.

## Hard rules
- No new palette/fonts (Libre Caslon Display + Inter only, already loaded via assets/taurra-desert.css — no imports). No gradients, no exclamation marks, no pills/bubbles. Margins/paddings steps of 3. Block names ≤ 25 chars. OS 2.0 structure intact.
- Never touch `config/settings_data.json` or any file other than taurra-face-reviews.liquid (+ product.json only if route 2 chosen).
- No fabricated Judge.me API: cite in your summary which doc/API call you used; if docs were unreachable, say so and describe the fallback implemented.

## Report back
- Which route (widget in section vs product.json), which Judge.me API call the button uses, theme check delta, commit hash.
