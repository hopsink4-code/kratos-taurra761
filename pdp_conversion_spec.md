# TASK: PDP conversion upgrades for The Polish (store meks3s-ff.myshopify.com, live theme 193475608946)

WHY: Meta funnel verified — 33 landing views, 0 ATC, 0 checkout. Page itself is the leak. Implement 3 agreed changes on the product page (`templates/product.json`, buy box lives in `sections/main-product.liquid` with custom "open layout (Option B)" markup + `blocks/atc-button.liquid`).

## Change 1 — Risk-reversal badge at buy button
- Under the Add to Cart button in the buy box, add the line: "30-Day Money-Back Guarantee — Try It, Love It or Return It."
- Style: quiet-premium. Use scheme tokens (do NOT hardcode colors; do not use `*_scheme=custom-solid` unless unavoidable). Icon: our monochrome gold shield style is acceptable if trivially inline; otherwise text-only line with a small check glyph — NO emojis.
- Shrine quirk: badge blocks are absolute-positioned only. If implemented as a badge block, respect that; otherwise a plain text line under ATC inside the existing buy-box container is fine.
- Do not touch `animations_type` anywhere.

## Change 2 — Price framing
- Directly under the price row in the buy box, add:
  1. Subheadline (serif, slightly larger): "The last body scrubber you'll buy"
  2. Support line (smaller, muted): "Replaces ~12 loofahs a year ($48+) — pays for itself in months."
- Must render for all 3 variants (Black/Gray/Pink) — no variant-price mismatch.

## Change 3 — Mobile above-the-fold + message match
- Add 4 scannable benefit bullets near the top of the buy box (visible on mobile without scrolling):
  • Doesn't hold odor
  • Dries in seconds
  • No bacteria build-up
  • Gentle exfoliation
- Ensure the phrase "Gentle on skin. Tough on grime" appears on the page (it's the ad headline promise) — if not already present near the top, add it as a one-line message-match above the benefit bullets.
- Ensure Add to Cart is reachable without scrolling on mobile viewport (390x844). If the current open-layout pushes ATC below the fold on mobile, adjust layout order/spacing (margin steps of 3 only) — do not restyle the whole box.

## Rules
- THEME CHECK MANDATORY after edits: `shopify theme check` — zero NEW offenses in touched files vs the ~222 baseline.
- Keep OS 2.0 structure intact; Liquid + section JSON only.
- Do not add popups, spinners, or redesign the theme.
- Do not touch Judge.me's existing bottom widget section — social proof near ATC is the badge line only (no reviews exist yet, so no star widget can be shown honestly).
- Commit message: "PDP conversion: guarantee badge + price framing + mobile bullets".

Deliverable for the operator: summary of files changed + Theme Check result. Nadil verifies on phone after.
