# Task: Rework taurra-moneyback to compact single-column card (no image)

## Reference (user-approved Quasi style)
ONE centered card, compact:
- max-width ~600px, centered horizontally (margin auto), NOT full-width
- NO product image anywhere — remove the image column/setting usage
- Stacked, all centered inside card: badge -> headline -> body -> button
- Badge: keep the existing SVG arc badge but scale to ~140px diameter
- Card: bone bg #FBF1EA, radius 24, moderate padding (~48px 40px)
- Headline + body + clay SHOP NOW button unchanged
- Much shorter vertical footprint than current two-column layout

## Changes
1. sections/taurra-moneyback.liquid:
   - Replace the 45/55 grid with a single centered card container
     (max-width: 600px; margin: 0 auto)
   - Remove/bypass the image rendering (keep the setting for backwards compat
     or remove it from schema — your call, but it must NOT render)
   - Badge SVG width ~140px
   - Keep IO fade-up, reduced-motion, overflow: clip
2. templates/index.json + templates/product.json:
   - Remove/blank the image settings on both taurra_moneyback sections
   - image_overlap setting can go too (obsolete)
3. Mobile: same single column, just narrower padding
4. shopify theme check: zero NEW offenses vs 222 baseline
5. Commit locally, do NOT push (parent pushes via API)

Report: files changed + theme check delta, concisely.