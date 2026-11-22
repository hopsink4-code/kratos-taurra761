# TASK: Build the unified "one card" buy box on the PDP (LIVE theme 193475608946). Option A from mockups/buybox-proposal.html + mockups/buybox-duo-state.html

READ FIRST: mockups/buybox-proposal.html (Option A card), mockups/buybox-duo-state.html (two-picker state), DESIGN.md, COMPONENTS.md, MOTION.md, UX_AUDIT_REPORT.md section 6 (Do NOT change).
Rules: live read-modify-write via Admin API (token /private/tmp/taurra_token; refresh /Users/nadilperera/Taurra/Docs/shopify-token.sh); push specific files only, NEVER a wholesale theme push;
never touch animations_type; Shopify requires every block id to stay in block_order (disable a block with "disabled": true instead of removing it from block_order). Block names <=25 chars, margins in steps of 3.
Design law: Desert Rose (sandstone #F5E6D8, surface #FBF1E5, rose #D97B5A CTAs only, ink #1F1410, hair rgba(158,123,110,.40)), Libre Caslon title, Inter 400/700, flat matte, no gradients, no emoji, borderless inputs (no 3px focus ring), ONE radius (10px for controls, 14px for the card).
Skills advisory only: make-interfaces-feel-better, ux-laws-reviewer, impeccable. scrollWidth == viewport (1440, 412, 390) after every push.
Playwright: NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules node <script>.js

## CURRENT STATE (already live, do not redo)
- Buy box top: rating, title, buy_bullets, benefit_grid (animated icons), price, then variant picker / quantity / buy_buttons / benefit_grid_mobile / taurra_duo (DISABLED) / shipping checkpoints / sticky-atc / description / accordions.
- The Duo PRODUCT (the-polish-duo-2-pack) is UNPUBLISHED and the PDP Duo block is disabled. DO NOT re-enable or use them. Do not delete anything.
- A native Shopify automatic discount "Second Polish 50% off" is ACTIVE (BXGY: buy 1 Polish, get 1 Polish 50% off). Verified: any 2 Polish scrubbers in the cart (any colors, incl. same) = $37.49; one = $24.99.
  The cart splits a qty-2 same-variant line into 2 lines; that is normal.
- Variants of the single product (silicone-body-scrubber-taurra): Black 62322120982898, Gray 62322121015666, Pink 62322121048434, price $24.99 (compare $34.99). SKUs are CJ codes: keep these variants untouched, CJ maps them 1:1.

## GOAL
Everything is bought on ONE page (the PDP) in ONE card. The customer chooses "One" or "Two" (second 50% off), picks the color of EACH scrubber, and Add to cart puts ordinary single-scrubber lines in the cart so CJ receives normal orders with its own SKUs.

## 1. Card structure (desktop and mobile), top to bottom, hairline dividers, one rhythm
 sec1: rating, title, bullets (keep existing blocks' content/copy exactly).
 sec2 "Choose your set": two selectable rows (radio): "The Polish" One scrubber $24.99 (compare $34.99)  and  "Two scrubbers" with the line "Second one 50% off", price $37.49, compare $49.98, a "MOST POPULAR" ink tag (must not clip: do NOT set overflow:hidden on the card). Default selected: ONE.
 sec2 "Color": One -> the existing swatches (Black/Gray/Pink, selected ring 2px ink offset 3px, label shows the chosen name). Two -> two side-by-side cells "Scrubber 1" / "Scrubber 2", each with the 3 swatches and the chosen color name, plus a one-line summary with two dots ("Black + Pink").
 sec3: Add to cart (full width, 56px tall, ink text on rose, label "Add to cart · $24.99" / "Add to cart · $37.49", live), then "Buy it now" secondary (ink border, 50px), then "Free shipping on every order". Keep the existing loading/disabled/success button states from COMPONENTS.md.
 footer strip (sand): the 6 animated benefit icons (existing benefit_grid snippet, already animated). Desktop: one row of 6 at the existing icon size is allowed to wrap to 2 rows of 3 if it would shrink icons below 44px; do NOT shrink icons. Mobile: keep the existing audit arrangement rule only if it still serves; the goal on mobile is price + Add to cart visible in the first viewport at 412x915 where possible; report the measured ATC top.
 Quantity stepper: REMOVE the separate stepper from the buy box (the One/Two choice replaces it). Keep sticky-atc working: on mobile it must show correct price/qty summary for the current set and add the same lines.
 Existing price block: fold the price display into the set rows + button label; hide the standalone price block to avoid duplicate price (keep the SAVE badge only if it still reads sensibly, otherwise drop it). Hide the standalone variant picker, quantity selector and buy_buttons blocks visually in favour of the unified card, but keep their DOM/blocks so Shopify's form, sticky-atc and analytics still function (the pickers may drive the real <product-form> input if simplest).
 Hair rule: ONE border, ONE radius, ONE spacing scale across the card (use 3-step margins). Card bg surface #FBF1E5, border 1px hair, radius 14px, no shadow.

## 2. Behaviour
 - Selecting "Two" shows the two pickers; selecting "One" shows the single picker. State persists across variant switches and survives page re-render; works with keyboard (arrow keys within radios, space/enter on swatches, visible 2px ink focus ring offset 3px) and screen readers (radiogroup/radio roles, aria-checked, labels "Scrubber 1 color").
 - Add to cart: ONE -> POST /cart/add.js (or the theme's own product-form pipeline) with the selected variant qty 1. TWO -> a SINGLE /cart/add.js call with items:[{id:colorA,quantity:1},{id:colorB,quantity:1}] (if both colors are equal, one item with quantity 2 is fine). After success open/refresh the theme cart drawer natively (use the theme's own section re-render/cart-drawer events as the existing PDP form does) so the drawer shows both lines and the discount ("Second Polish 50% off").
 - "Buy it now": add the same items then window.location = '/checkout'. (Shopify's dynamic checkout button cannot do multi-line, so this is a custom button.) Verify the checkout page shows the discount.
 - Sold-out / unavailable variant: disable that swatch with a clear unavailable style (no crossed-out confusion), and block add if a chosen color is unavailable.
 - No JS fallback: One set + the real <product-form> still works.
 - Reduced motion respected; state changes use 150-250ms transitions on transform/opacity only; no layout shift when switching One/Two (reserve height or animate with opacity).
 - Pricing shown in the UI must come from Liquid/product data ($24.99/$34.99) with the 50% second-unit math ($37.49/$49.98) computed from the variant price, not hard-coded text where avoidable. The discount itself is Shopify's; the UI must not promise it if the discount is inactive.

## 3. Cart drawer
 The drawer must display the automatic discount line clearly ("Second Polish 50% off  -$12.49") and the original compare totals correctly with two lines. Verify by adding Black+Pink and Gray x2 via the new UI and screenshotting the open drawer at 1440 and 412. The previous Duo cross-sell in blocks/cart-drawer_items.liquid references the unpublished product and currently renders nothing: CONVERT it into a cross-sell for a single-scrubber cart: when the cart holds exactly ONE Polish unit, show a compact row "Add a second Polish, 50% off" with a one-tap add of a second scrubber in a color the customer picks (3 swatches), hidden once the cart has 2+ Polish units. Do not reference the unpublished product anywhere (search all assets for the-polish-duo-2-pack / taurra_duo / taurra-duo and neutralize every live reference; keep files, remove renders).
 Also remove nothing else from the drawer.

## 4. Do NOT change
 Gallery and slide order, badges logic, Orbit section, derm card under the gallery, bullets copy, animated icon behaviour, shipping checkpoints block, accordions, description, reviews, the Shopify discount, any product/variant/SKU data, CJ-facing data, config/settings_data.json (animations_type). Truth-only copy: no new claims. Sticky ATC stays (update it for the new flow).

## 5. Verify with real checks
 - Playwright at 1440x804, 412x915, 390x844: screenshots of the card in states: One/Black, Two/Black+Pink, Two/Gray+Gray, focus state; the open cart drawer after each Two add (Black+Pink, Gray+Gray); the checkout page after Buy it now (take it to the first checkout page, do not place an order).
 - Assertions: cart.js after each add shows the right variant ids/quantities and total_price 3749 for Two, 2499 for One; scrollWidth equals viewport; MOST POPULAR tag fully inside the card; contrast of all new text >= 4.5:1; tap targets >= 40px (swatches >= 28px visible with >=44px hit area); keyboard walk works; reduced-motion emulation static.
 - Run the vision check on screenshots yourself for clipping/overlap. Theme check on touched files (report new offenses only).
 - Commit in logical groups with clear messages. Save screenshots under /private/tmp/buybox_*.png.
Report per-item PASS/SKIP with measured evidence, the mobile ATC top number, commit hashes, and anything you could not do. If anything in the spec conflicts with how the theme's product-form/cart works, make the smallest compatible choice and say what you chose.
