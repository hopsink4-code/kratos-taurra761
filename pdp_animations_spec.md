# Spec: Luxurious button/scroll animations for the new PDP (Phase 3)

## Scope
File: `sections/taurra-redesign-preview.liquid` ONLY (the new hero now live at the top of
`/products/silicone-body-scrubber-taurra`). Do NOT touch the native Shrine Pro buy-box
(`main-product` section further down the same page) — that is proven-working real
cart/checkout code and must not be modified in this task.

## Goal
Add smooth, premium, "luxurious" motion to:
1. The in-section CTA button (`a.trp-cta`, id `trp-cta-{{ section.id }}`) — currently has
   a basic 150ms transform/background transition (see existing CSS around line 155-157).
   Elevate it: a subtle shine-sweep on hover (a ::after pseudo-element translating across
   the button, 600-800ms, clip to border-radius), a slightly slower/smoother easing curve
   (cubic-bezier, not linear), and a refined press-state (scale .97, 150ms ease-out) if not
   already present. Respect `prefers-reduced-motion: reduce` — disable the shine sweep and
   any non-essential motion entirely in that case (CSS `@media (prefers-reduced-motion: reduce)`).
2. Any other clickable/CTA element within this section (e.g. `.trp-vs-cta` at line 728,
   any carousel nav buttons) — same treatment: smooth hover/press states, no jank, premium feel.
3. Scroll-triggered reveals: as the viewport scrolls into each major sub-block of this
   section (hero, feature carousel slides, comparison table, reviews/cloud strip), add a
   subtle fade + rise entrance (12-16px translateY + opacity 0->1, ~400ms, ease-out-quart,
   trigger once via IntersectionObserver — do not use a heavy animation library, vanilla JS
   IntersectionObserver + CSS classes is sufficient and matches the existing code style in
   this file, which already uses plain JS IIFEs scoped to the section).
   - Stagger child elements within a revealed block by ~60-80ms where there are multiple
     (e.g. comparison table rows, review cards) for a premium cascading feel.
   - NEVER animate layout properties (width/height/margin) — transform/opacity ONLY, to
     avoid reflow jank.
4. The existing horizontal-scroll carousel/reel elements (`.trp-reel`, `.trp-vs-track`,
   feature carousel) already have scroll-snap — leave the snap behavior as-is, only add a
   smooth fade-in for the whole carousel block on first scroll-into-view if it doesn't
   already have one.

## Hard constraints
- All motion is transform/opacity only (per the project's own MOTION.md law: easing
  tokens, no linear easing, scene-entrance ~400ms, micro ~150-250ms)
- No gradients, no glow effects (brand law — Nadil's visual rules ban glow/shadow on
  logo and this extends to the general no-glow aesthetic)
- `prefers-reduced-motion: reduce` must drop the IntersectionObserver reveals to immediate
  full-opacity/no-transform (no animation at all) and disable the button shine-sweep
- Keep all new CSS/JS scoped to `#shopify-section-{{ section.id }}` (the `{{ s }}` Liquid
  variable already defined near the top of the file) — never touch global selectors
- Zero new theme-check offenses in this file (re-derive baseline fresh: current repo
  baseline is 68 errors / 149 warnings total; confirm no increase after this edit)
- Margin/spacing values in steps of 3 (Shrine Pro quirk)
- Do not modify the native `main-product` section, `templates/product.json`, or any
  file outside `sections/taurra-redesign-preview.liquid`

## Verification required before reporting done
1. `shopify theme check -o json` on the repo, confirm total offense count unchanged vs
   fresh baseline, and this file shows 0 new entries.
2. Push the updated file to the LIVE theme (`193475608946`) via Admin API, byte-verify
   (REST GET the pushed value back, compare).
3. Live browser verification on `https://taurra.store/products/silicone-body-scrubber-taurra`:
   - Hover the CTA button, confirm a visible shine-sweep/transition (check computed
     animation/transition properties via getComputedStyle, don't rely on a screenshot alone)
   - Scroll the page and confirm at least 2 distinct sub-blocks fade+rise into view (check
     via `getAnimations()` or a class toggle check, sampled at two scroll positions)
   - Emulate `prefers-reduced-motion: reduce` via CDP and confirm the reveal animations do
     NOT fire (elements are immediately visible, no transition classes applied)
   - Confirm the NATIVE buy box (further down the page) still works: click a variant swatch,
     click Add to cart, confirm `/cart.js` item_count increases — THIS IS NON-NEGOTIABLE,
     if this check fails, the change must be reverted immediately before reporting anything
   - Check `scrollWidth <= clientWidth` at both 1440px and 390px widths (no overflow regression)

## Report back
Confirm: theme-check delta, byte-verify result, each live-browser check result explicitly
(shine-sweep confirmed/not, reveal animations confirmed/not, reduced-motion respected
confirmed/not, add-to-cart STILL WORKS confirmed/not). If add-to-cart broke, say so
immediately and do not claim the task is done.
