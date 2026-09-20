# Task: Add product images to comparison table column headers

## Request (Nadil, with screenshot)
The comparison table (`sections/taurra-comparison-pro.liquid`, live on the Polish
PDP as section `taurra_cmp_pro`) has text-only column headers: "THE POLISH"
(clay pill) and competitor labels. Nadil wants a product image ABOVE each
header label — stacked layout: image centered on top, label below it.

## Required changes (ONLY in sections/taurra-comparison-pro.liquid)

### 1. Schema additions
- Section setting: `us_image` (image_picker) — The Polish column image
- Block `header_col` (the extra competitor columns): add `image` (image_picker)
- The base "others" column (the one driven by section setting `others_label`):
  add section setting `others_image` (image_picker)

### 2. Liquid changes
- In the header rendering: if an image exists for a column, render it as a
  circular (border-radius 50%) product image, ~56-64px wide, centered, with a
  1px border rgba(185,139,111,0.35) and the label below it (small margin-top 8px).
  The us column's image should sit INSIDE the existing clay pill header or just
  above it — choose whichever looks cleaner with the clay pill: recommended =
  image above the pill, pill stays as-is under it.
- Use `image_url` with width 144 for the small round crops.
- Columns without an image keep exactly the current text-only rendering.

### 3. Styling
- Scoped under the existing `.tcp--{{ section.id }}` classes.
- Image circles must not distort (object-fit cover, aspect-ratio 1/1).
- Mobile: images scale down slightly (~48px) so the sticky columns stay compact.

## Wire-up data (I will set these in the template after your code change — do NOT edit templates/product.json)
- us_image: the hero packshot (final-01) — leave setting empty; I'll assign via template.
- others_image (base "Loofah" column): `shopify://shop_images/polish-cmp-loofah.png`
- header_col block "Plastic Pouf": `shopify://shop_images/polish-cmp-pouf.png`
- header_col block "Washcloth": `shopify://shop_images/polish-cmp-washcloth.png`

## Rules
- Edit ONLY sections/taurra-comparison-pro.liquid. Never touch settings_data.json.
- `shopify theme check`: zero new offenses.
- Commit locally, do NOT push.

## Report
Exact schema fields added, rendering approach, theme-check result.
