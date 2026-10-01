# Task: Build + wire `taurra-diagram` section (approved mockup: diagram-sudscrub-v1) + gallery slide 1 infographic

## Sources of truth
- Approved mockup: `mockups/diagram-sudscrub-v1.html` (user approved Oct 1) — copy its layout, CSS, connector-line
  geometry and responsive rules EXACTLY into a Shrine Pro section.
- Fidelity-anchored images (READY on Shopify CDN, base https://cdn.shopify.com/s/files/1/0996/9267/5442/files/):
  - `diagram-side-v2.png?v=1790867201`   → side profile (center stage, left)
  - `polish-cutout-clean.png?v=1789919486` → front view (center stage, right)
  - `diagram-hang-v2.png?v=1790867200`   → callout: Hanging Hook
  - `diagram-grip-v2.png?v=1790867201`   → callout: Center Grip Pad
  - `diagram-texture-v2.png?v=1790867200` → callout: Scrubbing Chevrons
  - `diagram-beads-v2.png?v=1790867201`  → callout: Non-Porous Silicone
  - `polish-sudstyle-slide1.png` (upload from /private/tmp/sudstyle_slide1_v3.png FIRST, get its real CDN URL) → gallery slide 1 infographic

## Part A — sections/taurra-diagram.liquid
1. Port the mockup 1:1: header "Everything in one <em>scrubber</em>." (pink underline on "scrubber"),
   936×560 stage, side (88×400) + front (150×430) images, 4 callouts (2 left: Scrubbing Chevrons,
   Non-Porous Silicone / 2 right: Hanging Hook, Center Grip Pad), 120px circles with object-fit:cover photos,
   2px #26241F connector lines + 4px dot terminators at the same anchors as the mockup
   (hook 527,94 → 744,86 · grip 508,276 → 746,340 · chevrons 326,260 → 177,124 · silicone 336,442 → 187,379),
   lines layer z-index:2 (mockup bug fix already proven).
2. Copy: chevrons "Gently exfoliates to unclog pores and remove impurities." · hook "Easy to hang for fast
   drying and convenient storage." · grip "Soft-touch grip stays secure even with soapy hands." ·
   silicone "Water beads off. Nothing gets in, nothing grows."
3. Scoped class prefix `tdia--{{ section.id }}` (Shrine Pro convention, no bleed). All colors as literals
   from the mockup (#F8F7F5 bg card NOT needed — section transparent over page bg; text/icon #26241F;
   accent pink #ECA3B5). Fonts inherit theme (DM Sans already global).
4. Mobile (<750px): stage on top scaled ~0.8, callouts 2×2 grid below (100px circles), connector lines
   HIDDEN, no horizontal overflow (scrollWidth must equal viewport at 412 and 1440 — verify both).
5. IntersectionObserver fade-up with --d stagger (0.08/0.15/0.22s), prefers-reduced-motion respected,
   no-JS safe (content visible without JS).
6. Schema: section name "Feature Diagram", settings: heading (default "Everything in one <em>scrubber</em>."),
   image_side / image_front / image_hook / image_grip / image_texture / image_silicone (image_picker each,
   DEFAULTS prefilled not required — wiring happens in template), padding top/bottom (steps of 3, default 36).
   NOTE Shrine margin steps are 3.

## Part B — template wiring (CRITICAL RULE: live read-modify-write)
1. Read LIVE `templates/product.json` via API (assets.json). NEVER write a local copy over it.
2. Insert `taurra-diagram` with the CDN image URLs above as settings, positioned directly AFTER the
   buy-box/main-product area (same slot where `taurra-benefits-pro` sits — put diagram right before
   `taurra-benefits-pro`? NO: place it after `taurra-moneyback` and BEFORE `taurra-testi-pro`? —
   DECISION: place `taurra-diagram` immediately AFTER `taurra-comparison-pro` and BEFORE `taurra-moneyback`).
   Order context (live): buy box → comparison-pro → [NEW diagram] → money-back → testimonials-pro →
   benefits-pro → ritual → problem → 5reasons → statsbar → reviews header → reviews.
3. Do NOT touch any other section/block. Preserve every existing key verbatim. Push the COMPLETE JSON back
   via GraphQL themeFilesUpsert.
4. Also update homepage `templates/index.json`? NO — homepage not in scope this run.

## Part C — gallery slide 1 infographic
1. Upload `/private/tmp/sudstyle_slide1_v3.png` to Files (PUT staged upload → fileCreate) as
   `polish-sudstyle-slide1.png`, wait READY, record CDN URL.
2. In the LIVE product template's main-product/buy-box gallery (Shrine media handling): add the infographic
   image as the FIRST media of product 1600877395816's media list? NO — do not mutate product media via
   template. Instead use GraphQL productUpdate media reorder: product 1600877395816
   (`gid://shopify/Product/1600877395816`) — create a MEDIA IMAGE from the file URL and move it to
   position 1 of product.media. Use productCreateMedia + productReorderMedia (move
   after nothing = first). Keep existing 9 gallery images untouched after it.
3. If productCreateMedia is unavailable/fails, STOP and report — do not fall back to template hacks.

## Verification (mandatory before reporting done)
1. Playwright (NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules):
   - PDP https://taurra.store/products/silicone-body-scrubber-taurra at 1440×900 and 412×915 dsf2 mobile
   - Screenshot the diagram section; assert: heading present, 6 images loaded (naturalWidth>0),
     4 dots visible, scrollWidth===innerWidth on both sizes
   - Gallery: first media/thumbnail is the infographic slide
2. Save screenshots /private/tmp/tdia_desktop.png + /private/tmp/tdia_mobile.png + /private/tmp/tdia_gallery.png
3. Report exact section key inserted + gallery order list.

## Hard rules
- NEVER touch settings_data.json or animations_type.
- Do not modify any other template/section.
- Report token usage in tokens, not dollars.
- If anything fails mid-way, revert the template change (re-push the pre-change JSON you read in step B1)
  and report honestly.
