# Task: Build taurra-hotspot section — interactive "Explore The Polish" (approved mockup)

## Reference (approved)
The approved mockup is `mockups/hotspot-card-v1.html` (commit a3a44bf) — port it
1:1 into a Shopify section. Nadil approved it visually; keep the design as-is.

## What it is
Interactive feature-by-feature showcase (BYQ Product Hotspot Card pattern):
- Header: clay pill "WHY IT'S BETTER" → heading "Explore The Polish." → serif
  italic clay accent "Feature by feature."
- LEFT: product cutout image (image_picker setting; live value will be
  shopify://shop_images/polish-cutout-clean.png) with 4 pulsing numbered dots
  at % coordinates (schema settings per block: hotspot_x, hotspot_y)
- RIGHT: numbered feature rows (number, title, description)
- Interaction: hover/click dot or row → both get is-active (clay-filled number,
  bold title, lift); inactive rows dim to 66%; 4s auto-cycle when idle, pauses
  on hover; prefers-reduced-motion disables pulse + cycle; dots/rows are real
  buttons with aria-pressed
- Accent color: clay #B98B6F (mockup's token — Nadil approved the mockup as-is)
- Bone #F8F7F5 panel, onyx #26241F text

## Implementation
1. NEW file: sections/taurra-hotspot.liquid
   - Port the mockup markup/CSS/JS verbatim, converted to Liquid:
     - section.settings: heading eyebrow, heading_main, heading_accent,
       main_image (image_picker), section_bg (#F8F7F5), padding_top/bottom
       (step 4)
     - block type "feature" (limit 4): title, description, hotspot_x,
       hotspot_y (0-100 step 1)
     - Scoped classes `.tsp--{{ section.id }}`, scoped CSS
     - IntersectionObserver fade-up optional, reduced-motion respected
     - overflow: clip; minmax(0,1fr) grids (overflow containment rules)
     - Image swap note: mockup uses a placeholder paddle — the real image is
       the Polish cutout; keep img styling (contain, transparent PNG friendly)
   - Mobile 412: image on top, list below, 42px tap targets, no overflow
2. templates/product.json:
   - Replace `taurra_benefits_pro` with `taurra_hotspot` (type taurra-hotspot)
     at the SAME position in order (after taurra_testi_pro)
   - Wire settings: eyebrow "WHY IT'S BETTER", heading_main "Explore The
     Polish.", heading_accent "Feature by feature.",
     main_image shopify://shop_images/polish-cutout-clean.png
   - Blocks h_1..h_4 with the current v3 copy:
     h_1 Hanging Hook "Rinse clean, hang to dry. Never sits in a wet puddle." (50, 8)
     h_2 Center Grip Pad "Soft-touch grip stays secure even with soapy hands." (37, 50)
     h_3 Textured Chevron Pattern "Raised V-pattern bristles exfoliate without irritation." (68, 74)
     h_4 Medical-Grade Silicone "Body-safe, hygienic, and gentle on skin." (9, 33)
     (hotspot coords in % of image, matching the current v3 section)
   - Leave taurra_benefits_pro section FILE in the theme (rollback safety);
     only remove it from the template order/blocks
3. Theme check: zero NEW offenses vs 222 baseline
4. Commit locally, do NOT push (parent pushes via API + verifies live)

## Verification (report concisely)
- Headless render at 1440 + 412: dots present (4), rows present (4), JS sync
  works (click dot 2 -> row 2 is-active), auto-cycle present, scrollWidth
  equals viewport on both