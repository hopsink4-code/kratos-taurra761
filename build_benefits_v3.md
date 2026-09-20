# Task: Rebuild sections/taurra-benefits-pro.liquid to EXACTLY match the approved mockup

## Source of truth (Nadil-approved)
The approved design is `/Users/nadilperera/Taurra/Website/shrine-work/mockups/benefits-manscaped-v1.html`
(bone-background version, v3). Open it in a browser or read it directly — replicate its
layout, CSS treatment, animations, and content 1:1 as a Shopify section.

Renders for reference: `/tmp/benefits_mock_desktop.png` (1440), `/tmp/benefits_mock_mobile.png` (412).

## What the section must be
- REPLACE the existing `sections/taurra-benefits-pro.liquid` entirely (the old absolute/grid callout version is retired).
- Bone `#FAF7F2` section background (via schema setting `section_bg`, default #FAF7F2).
- Center: real product cutout image (schema image picker `main_image`, currently will be wired to the pink cutout by @taurra-shop after push). Render with soft warm radial glow behind + diffuse floor shadow + soft drop-shadow (rgba(26,23,20,.18)), exactly like the mockup CSS.
- 4 `feature` blocks (schema blocks, limit 4): number 01-04 auto from block index, title, description, `image` (circular close-up crop, white circle tile + subtle border + soft shadow), plus `hotspot_x`/`hotspot_y` (0-100, percent coordinates on the main image where the connector-line endpoint dot lands).
- Connector lines: thin clay #C46A4A lines from each callout tile to the endpoint dot at (hotspot_x%, hotspot_y%) on the main image, with glowing clay endpoint dots (bone border, glow kept). Desktop: absolutely-positioned dot markers over the image container + rotated line segments from tile inner edge (reuse the mockup's line technique).
- Badge pill: solid clay bg, bone text ("WHY IT'S BETTER"), heading "Explore The Polish." (onyx) + italic serif accent "Feature by feature." (clay, DM Serif Display italic).
- Entrance animations: IntersectionObserver, staggered fade/translate (product first, then tiles), `prefers-reduced-motion` respected. All transform/opacity only.
- Numbered tiles: 01-04 small clay numerals, uppercase onyx feature titles, sans descriptions.
- Layout desktop (>=990px): CSS grid, product center column, 2 tiles left + 2 right (grid rows 1 and 3, product spanning all rows in column 2) — reuse the mockup's grid CSS.
- Mobile (<990px): product on top, tiles become 2x2 grid below, no connector lines (hidden), like the mockup.
- All JS scoped: IIFE, class names prefixed `tbp--{{ section.id }}`, no globals. Liquid: escape all dynamic text. Use `image_url` filters with width params for the picker images.

## Quirks (hard rules)
- Margins in steps of 3. Block names <= 25 chars. No scheme tokens needed (custom colors via settings).
- Do NOT touch config/settings_data.json. Never edit animations_type.
- overflow: clip on the section root; minmax(0,1fr) columns (avoid grid blowout).

## Deliverables
1. Rewritten sections/taurra-benefits-pro.liquid matching the mockup.
2. `shopify theme check`: zero NEW offenses vs the 222 baseline.
3. Commit locally (clear message). Do NOT push — @taurra-shop pushes via API.
4. Report: what changed, theme check delta, commit hash.
