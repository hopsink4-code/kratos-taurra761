# TASK: FINISH converting the live unified buy box from Option A (one card) to Option B (open, no container). RESTYLE ONLY; keep all behaviour.

READ FIRST: mockups/buybox-proposal.html (the RIGHT-hand column is Option B), the current files snippets/taurra-buybox.liquid and assets/taurra-buybox.css (commit 216c0a4), DESIGN.md, COMPONENTS.md, MOTION.md.
Rules: live read-modify-write via Admin API (token /private/tmp/taurra_token; refresh /Users/nadilperera/Taurra/Docs/shopify-token.sh). Read the LIVE copies of every file first (assets were edited live today, e.g. assets/taurra-animated-icons.css): never push a stale local copy. Push specific files only, never a wholesale theme push, never touch animations_type. Do not use "disabled" on taurra_hotspot (it must stay disabled) or re-enable the Duo block. Desert Rose law: sandstone page, surface #FBF1E5, rose #D97B5A on CTAs only, ink #1F1410, hair rgba(158,123,110,.40), Libre Caslon title, Inter 400/700, flat matte, no gradients, no emoji, one 10px control radius.
Skills advisory only. scrollWidth == viewport at 1440, 412 and 390 after every push. Playwright: NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules node <script>.js . NOTE: use waitUntil:'commit' plus a 7s wait; 'networkidle' and 'domcontentloaded' time out because of the Orbit video.

## WHAT CHANGES (visual structure only)
Remove the card container (no outer border, no outer background, no outer radius, no shadow) but the Choose-your-set ROWS keep their own borders. The page sand shows through. Structure now comes from hairline rules (1px hair) and whitespace only, in this order, matching Option B in the mockup:
 1. Rating, title, 3 bullets (unchanged content).
 2. PRICE ROW directly under the bullets: current price large and bold (28px, 700), compare price struck through (16px, ink 78%), "SAVE 28%" ink pill (ink bg, surface text, 6px radius), vertically centred on the baseline row. The price row is LIVE: One = $24.99 / $34.99 / SAVE 28%; Two = $37.49 / $49.98 / SAVE 25% (compute from variant price: second unit 50% off; round to whole percent; never hard-code).
 3. Hairline, then "CHOOSE YOUR SET": KEEP THE TWO RADIO ROWS (owner explicitly asked to keep this part; he sent a screenshot of it). Do NOT use a segmented toggle.
    IMPORTANT STATE WARNING: an earlier interrupted run already pushed a HALF-FINISHED Option B live (assets/taurra-buybox.css and snippets/taurra-buybox.liquid differ from git HEAD 216c0a4) in which the rows were replaced by a segmented "SET" toggle. RESTORE the original rows (markup, CSS, JS wiring, aria, MOST POPULAR tag) from `git show 216c0a4:snippets/taurra-buybox.liquid` and `git show 216c0a4:assets/taurra-buybox.css`, then apply the rest of this spec on top. Make sure the JS that reads the chosen set (One/Two) works with the restored rows.
    Keep: the "CHOOSE YOUR SET" label, row 1 "The Polish / One scrubber" with $24.99 and struck $34.99, row 2 "Two scrubbers / Second one 50% off" with $37.49 and struck $49.98, the radio dots, the selected state (1px ink border + inset 1px ink, surface background), the unselected state (hair border, sand background), 10px radius, 15px/16px padding, and the "MOST POPULAR" ink tag on row 2 at its top-right edge.
    Only requirement: with the outer card gone, the tag must still never clip (no overflow:hidden on the rows or any ancestor), and stay fully inside the viewport at 360px.
    Do not change the row copy.
 4. Hairline, then "COLOR" (One: existing swatches with the chosen name on the right; Two: Scrubber 1 / Scrubber 2 pickers side by side with chosen names + the "Black + Pink" two-dot summary). Swatch hit areas stay >= 44px, visible >= 28px.
 5. Hairline, then Add to cart (56px, ink on rose, label "Add to cart" WITHOUT the price now, since the price row shows it), "Buy it now" secondary (50px, ink border), "Free shipping on every order" (13.5px, ink 78%, centred).
 6. (MOVED, see order override below.)
 Spacing: 18px between rows with a 1px hair rule on top of each row (rows 3-6), 15-18px rhythm, margins in steps of 3.
Mobile (<=749px): the two Choose-your-set rows stack full width as now; the MOST POPULAR tag must stay fully visible at 360, 390, 412.

## KEEP (do not change)
All JS/cart behaviour: One -> 1 line, Two -> single /cart/add.js with two items, Buy it now custom checkout, drawer refresh, sticky-atc sync, sold-out handling, reduced motion, live pricing from product data, the cart drawer cross-sell and discount line, gallery, badges, Orbit, derm card, bullets copy, shipping checkpoints, accordions, the Shopify discount "Second Polish 50% off", CJ variants/SKUs. The sticky ATC label may stay as-is.
If a selector or id used by sticky-atc/analytics changes, keep the old hooks (class/data attributes) so nothing breaks.

## VERIFY (real)
Playwright at 1440x804, 412x915, 390x844 and 360x740: screenshots of states One/Black, Two/Black+Pink, Two/Gray+Gray, keyboard focus on the toggle, and the cart drawer after a Two add (total 37.49, discount line shown). Assert cart.js totals (2499 One, 3749 Two), no horizontal overflow, the "Choose your set" rows unchanged from live (compare to a screenshot taken BEFORE your edit), MOST POPULAR tag fully visible, no outer card border/background on .tbb, contrast >= 4.5:1 on all new text, tap targets >= 44px, reduced-motion emulation static. Vision-check your own screenshots for clipping. Theme check on touched files (report new offenses only; fix any you introduce). One commit with a clear message. Save screenshots to /private/tmp/buybox_b_*.png.
Report per-item PASS/SKIP with measured evidence, the mobile ATC top number, the commit hash, and anything you could not do.

## ALSO FIX WHILE YOU ARE IN THERE (found on the live page)
- The benefit icon strip at the bottom of the buy box looked CLIPPED at top/bottom on desktop (Non-Porous and Gentle Exfoliation icons cut off). Make sure the row has enough height/padding and no overflow:hidden that crops the icons; verify with a screenshot of the icon row at 1440 and 390.
- Keep the sticky ATC bar working and not overlapping the icon row at rest.

## ORDER OVERRIDE (owner request, latest word; supersedes the numbered order above)
The benefit icon grid (6 animated icons, Anti-Mold / Non-Porous / Rinses Clean / Gentle Exfoliation / Hangs to Dry / Lasts Years) goes DIRECTLY BELOW THE BULLET POINTS, above the price row, NOT at the bottom of the box.
Final top-to-bottom order on desktop AND mobile:
 rating, title, 3 bullets, ICON GRID (3x2, existing size, animated icons keep their current loop/speed behaviour; do not change their CSS timings), hairline, price row, hairline, Choose your set (the 2 radio rows), hairline, Color, hairline, Add to cart + Buy it now + free shipping line.
Notes: the grid is currently rendered by the benefit_grid / benefit_grid_mobile blocks and/or inside snippets/taurra-buybox.liquid; there is a mobile-only copy that sits after the buy buttons (a previous audit fix to keep Add to cart above the fold). That mobile arrangement is now superseded by the owner's order: icons go under the bullets on mobile too. Keep exactly one visible copy of the grid at each breakpoint (no duplicates), hide the other with CSS and keep the DOM so nothing breaks. Report the mobile Add-to-cart top position (it will be lower than before; just report the number).
Keep the animated icons clipping fix (icons must not be cropped at top/bottom).
