# TASK: Restructure the TOP of the PDP buy box (LIVE theme 193475608946). Part 1 of 2; the lower buy box is a LATER build.

Rules: live read-modify-write via Admin API (token /private/tmp/taurra_token; refresh via /Users/nadilperera/Taurra/Docs/shopify-token.sh), push specific files only,
NEVER a wholesale theme push, never touch animations_type. DESIGN.md / COMPONENTS.md / MOTION.md are law (Desert Rose: sandstone #F5E6D8, rose #D97B5A CTAs only,
ink #1F1410, Libre Caslon Display headings, Inter 400/700 only, flat matte, no gradients, no emoji, no outline on inputs). Shrine quirks: custom-liquid block names <=25 chars,
margins in steps of 3. scrollWidth == viewport (1440, 412) after every push. Playwright: NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules node <script>.js
Skills available and advisory only: make-interfaces-feel-better, ux-laws-reviewer, impeccable, animation-vocabulary.

## SCOPE (ONLY this)
Details block order today: rating-stars, title, derm_badge, benefit_grid, price, [variant picker], [quantity], buy_buttons, benefit_grid_mobile, taurra_duo, shipping, sticky-atc, description, accordions.
DO NOT TOUCH: variant picker, quantity selector, buy_buttons, taurra_duo, shipping checkpoints, sticky-atc, accordions, benefit_grid_mobile placement logic (the mobile
audit fix: icons sit AFTER buy buttons on <=749px), the badge-visibility job (badge_move_spec) results, Gallery slide order.

## 1. Bullets (new), directly under the title
New block `buy_bullets` (custom-liquid rendering a new snippet `taurra-buy-bullets.liquid`). Three one-line checkmark bullets, Sud Scrub-style: custom monochrome ink SVG
checkmark 16px (no emoji, no font glyph), Inter 400 15px, ink, line-height 1.45, gap 9px between items, margin-bottom 15. Copy must be TRUTH-ONLY and drawn from claims
ALREADY LIVE on the PDP (read the live description/accordions/benefit labels/gallery slides first). Draft, verify each against live copy, adjust wording if a claim is not already published:
  - Gentle on skin, tough on grime. No scratching.
  - Non-porous silicone: nothing gets in, nothing grows.
  - Rinse it, hang it, done.
Banned: any % or invented number, "72H", "30X", "No Bacteria", 99.99%, patented, "medical-grade". Do not duplicate the icon labels word-for-word (icons: Anti-Mold, Non-Porous,
Rinses Clean, Gentle Exfoliation, Hangs to Dry, Lasts Years). Desktop text left, mobile left (owner rule: left on desktop, centered mobile applies to marketing sections, buy box stays left).

## 2. Icons: keep the 2x3 grid at its CURRENT size (owner asked for bigger earlier; do not shrink), position it directly BELOW the bullets and ABOVE the price on desktop.
On <=749px keep the existing audit arrangement (grid after buy buttons); bullets still show above the price on mobile. Report the mobile ATC top at 412x915 (was 894).
If bullets push it past 915, DO NOT fix by hiding content; just report the measured number, we resolve it in the combined build.
ANIMATE the six icons (web-native SVG, transparent bg, Desert Rose matte ink/rose palette, same style as the existing .tai-* set in assets/taurra-animated-icons.css):
  Rinses Clean -> existing droplet; Hangs to Dry -> existing hook; Lasts Years -> existing infinity; Gentle Exfoliation -> existing scrubber.
  Anti-Mold and Non-Porous have NO animated version: BUILD two new ones matching the set (Anti-Mold: e.g. a spore/dot cluster that retreats or a slashed spore;
  Non-Porous: a drop that beads and rolls off a solid surface). Tell me what you drew. Keep detail readable at the grid's rendered size.
Animation behaviour (this overrides the old infinite loops for THIS grid): play ONCE when the grid scrolls into view (IntersectionObserver adds a class), replay on hover/focus
(only inside @media (hover:hover) and (pointer:fine); on touch, replay on tap), then rest. NO infinite loops here. prefers-reduced-motion: fully static. Durations 150-250ms
micro or up to ~900ms for the icon's own story; ease-out-quart cubic-bezier(.165,.84,.44,1); transform/opacity only. If the grid currently uses the old black line-art chips,
replace them with the animated set in the same cells; keep labels exactly as they are today. Do not change animations elsewhere on the site (stat bar, ritual tips keep their current behaviour).

## 3. Dermatologist badge
Remove `derm_badge` from the buy box. Show it as a quiet card UNDER the gallery (below the thumbnails/main image, in the media column, desktop and mobile): the existing
derm-choice logo image, sandstone surface, 1px hair border, COMPONENTS radius token, generous padding, no shadow, no new copy and NO new claims. Do not reword the badge. Implement either as a block in the
Gallery static block if Shrine allows, or in snippets/product-media-gallery.liquid beneath the gallery. Must not overlap the sticky thumbnail strip or the slide counter. Mobile: below the gallery counter.

## 4. Remove the "Pay over time for orders over $35.00 with shop" line
It is Shopify's payment-terms/installments widget rendered under the price (blocks/product_price.liquid, form id product-form-installment-*). Hide it on all viewports with CSS
(or by removing the render if it is clean and reversible). Do not touch real checkout/Shop Pay buttons (dynamic checkout is already off). Verify the line is gone and nothing collapses oddly.

## 5. Final order (desktop): rating, title, buy_bullets, benefit_grid (animated), price, then everything below UNCHANGED.

## Verify (real, not claims)
Playwright 1440x804 and 412x915: screenshots of the buy box fold + full PDP top; the order of elements via DOM y-positions; derm card below the gallery in both; shop-pay line
absent (query text); animation proof: capture frames of each of the 6 icons at 0ms / mid / end after scrolling into view, and confirm reduced-motion emulation is static; scrollWidth equals viewport;
measure contrast of the bullet text; check keyboard focus ring still ink 2px/3px. Run theme check on touched files. One commit per logical group with clear messages.
Report: per-item PASS/SKIP with measured evidence, the final bullet copy and where each claim is already live, what the two new icons are, mobile ATC top number, commit hashes.
