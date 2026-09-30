# Task: Benefit chips → black line-art SVGs, moved under the gallery

## Goal
Replace the six buy-box benefit chips (currently gold 3D icon images in two
text-with-icon-new blocks inside the Details block) with BLACK LINE-ART SVG
icons (Lucide-style, ~1.75px stroke, #26241F), relocated to sit UNDER the
product gallery (left column) — per Nadil's request ("replace these on the
product page, make them black, relocate under the picture area").

## Current state (live product.json)
- `main.blocks.Details.blocks.benefit_row_1`: Anti-Mold / Non-Porous / Rinses Clean
  (icons: water_drop, do_not_disturb_on, timer)
- `main.blocks.Details.blocks.benefit_row_2`: Gentle Exfoliation / Hangs to Dry / Lasts Years
  (icons: brush, anchor, all_inclusive)
- `main.blocks.Gallery` is the gallery block (children: media-gallery, bestseller, happy_customers)

## Implementation
1. Add a NEW custom-liquid block `benefit_grid` as a child of `main.blocks.Gallery`
   (block type `custom-liquid` — theme blocks/ folder has one) with block_order
   after media-gallery but BEFORE bestseller/happy_customers (chips sit under
   the gallery image, badges overlay top-right, order in DOM matters only for flow).
   Self-contained markup + scoped CSS + inline SVGs. No external assets.

2. The six items — Lucide SVG paths (stroke #26241F, stroke-width 1.75,
   fill none, stroke-linecap round, 28px render size), 2-row 3-col grid
   (single row of 6 on wide desktop if it fits gracefully; 2x3 grid mobile 2-col):
   - Anti-Mold → droplet + check overlay (use lucide `droplet` path + small check)
   - Non-Porous → `circle-off` (lucide path)
   - Rinses Clean → `timer` (lucide path)
   - Gentle Exfoliation → `sparkles` or textured oval (lucide `sparkles`)
   - Hangs to Dry → `anchor` (lucide path)
   - Lasts Years → `infinity` (lucide path)
   Get exact path data from the Lucide set (memory of exact path data is fine;
   render must be correct — verify visually in the screenshot).

3. Item layout: icon centered above label (13px, #26241F), matching the
   BOTANIQUE reference (clean, generous padding). Panel: transparent (no card
   bg) — sits directly under the gallery, thin top rule #EDE6DA optional.

4. REMOVE `benefit_row_1` and `benefit_row_2` from Details blocks + block_order
   (delete from BOTH the blocks map and block_order in one push).

5. Scoped CSS under a unique class (e.g. `.taurra-benefit-grid`) so nothing leaks.

## Verification
- Playwright screenshot desktop 1440: chips under gallery, black line icons,
  gold chips GONE from buy box. scrollWidth === 1440.
- Mobile 412: grid 2-col, no overflow.
- Confirm `.taurra-icon-img` count inside the new grid is 0 (no gold images).

## Deliverables
- Commit locally (do NOT push to Shopify — parent pushes via API).
- Report: files changed, theme check delta vs 222 baseline, screenshot paths.

## ADDITION (post-spec): gallery thumbnails
- desktop_thumbnails_position is now 'left' (vertical column) — DONE by parent.
- The new benefit_grid block must sit UNDER the whole gallery column (below
  thumbnails + main image), not inside the buy box. Place the block as a
  Gallery child so it renders in the left column.


## REVISION (Nadil, final): DO NOT relocate.
- The six benefit chips STAY in the buy box (Details block, current position).
- Only restyle: replace the gold 3D icon IMAGES with BLACK line-art SVGs
  (Lucide paths per the mapping above, stroke #26241F, 1.75px, 28px) rendered
  inline in the two existing text-with-icon-new blocks' markup context.
  Approach: keep blocks, but replace their icon rendering — simplest is to add
  a scoped inline-SVG swap via a small custom-liquid block placed right after
  Details? NO — instead: patch the two text-with-icon-new blocks' icon setting
  names to unmapped names and inject the SVG via CSS-free inline markup.
  PREFERRED: build the six chips as a self-contained custom-liquid block
  ('benefit_grid') placed in Details block_order at the SAME position the two
  old rows occupy, then REMOVE benefit_row_1/benefit_row_2. Same visual slot.
- DO NOT touch Gallery. DO NOT add anything under the gallery.
- Also: hide the Shopify 'Pay over time' installments line on the PDP via
  scoped CSS in the same block: .shopify-payment-terms / shop-pay-installments
  banner display:none (scope to the product section).
