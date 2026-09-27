# Task: Build taurra-moneyback section — Quasi-style guarantee (2 placements)

## Reference (Quasi's guarantee section)
- Circular BADGE at top: metallic dark ring with small stars, rose-gold inner circle.
  Arc text: "MONEY BACK" (top arc) / "GUARANTEE" (bottom arc). Center: "30 DAYS" stacked, bold.
  Build this badge as an inline SVG (circular text on paths) — colors: outer ring #2B2622,
  inner circle #C89F7C, text white, small star details.
- Card: soft pink-warm bg (#FBF1EA — bone-family), radius 24, generous padding
- Headline (inside card, CENTERED): "Cleaner Skin In 30 Days Or Your Money Back"
- Body (centered): "Try The Polish for 30 days, risk-free. If you don't love it,
  we'll make it right — no questions asked."
- Button (centered): "SHOP NOW" — clay #B98B6F, white text, links to product
- LAYOUT: guarantee card on the LEFT (~45%), product image on the RIGHT (~55%,
  overlapping/adjacent like Quasi). On mobile: stack, image below card.
- The ONLY place centering is correct is INSIDE the guarantee card (matches Quasi).

## Placement 1: HOMEPAGE — very bottom (after existing footer? NO — last section
  in templates/index.json order, just BEFORE the footer-group / after the last
  content section). Read index.json order and append at the very end.
  Product image for homepage placement: final-01-hero packshot or the trio color story.

## Placement 2: PRODUCT PAGE — in templates/product.json, insert section
  taurra_moneyback JUST BEFORE taurra_testi_pro (the reviews section).
  Product image for PDP placement: polish-cutout-clean.png (the pink scrubber
  cutout already in Shopify Files).

## Schema (sections/taurra-moneyback.liquid)
- settings: badge_days ("30 DAYS"), headline, body, button_label, button_link,
  image (picker), card_bg (#FBF1EA), padding_top/bottom (step 3)
- Blocks: none needed (single panel)
- Scoped classes .tmb--{{ section.id }}, IntersectionObserver fade-up entrance
  (same pattern as taurra-benefits-pro), prefers-reduced-motion respected
- overflow: clip, minmax(0,1fr) grids (overflow containment rules)

## Quirks
- Margins in steps of 3. Never touch settings_data.json/animations_type.
- Badge SVG must be self-contained inline (no external assets).

## Deliverables
1. sections/taurra-moneyback.liquid
2. templates/index.json: section added at the very end (before footer-group if
   the footer is a group reference)
3. templates/product.json: section inserted before taurra_testi_pro (order + sections)
4. Wire image settings in both templates (homepage: colorstory; PDP: polish-cutout-clean)
5. shopify theme check: zero NEW offenses vs 222 baseline
6. Commit locally (do NOT push). Report files + theme check delta.
