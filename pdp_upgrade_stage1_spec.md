# Task: PDP Gold-Standard Upgrade — Stage 1 (buy box + bundle offer + sticky ATC + copy)

## Store context
taurra.store, Shrine Pro theme (LIVE theme id 193475608946, local working copy here).
Single product: "The Polish | Silicone Body Scrubber" $24.99 (handle silicone-body-scrubber-taurra, product gid 15222028075378's sibling — find by handle).
NEW bundle product: "The Polish Duo — 2-Pack" handle `the-polish-duo-2-pack`,
4 variants (Black + Pink / Black + Black / Gray + Gray / Pink + Pink), $37.49 vs compare $49.98.
Brand: quiet-premium, bone/onyx/clay palette (#FAF7F2 / #26241F / #B98B6F), DM Sans/serif accents,
no exclamation marks, truth-only claims. Existing Taurra sections live in templates/product.json
(read-modify-write — NEVER push local copies of templates).

## Build these 4 things (all CSS + Liquid sections/templates, no apps)

### 1. Duo bundle offer block in the PDP buy box (the AOV lever)
Under the Add to Cart button in the main-product buy box, add a compact bundle card:
- "The Polish Duo — second one 50% OFF" + price row: $37.49 with $49.98 struck through + "SAVE $12.49" badge
- One-click "Add Duo — $37.49" button that adds the selected Duo variant (default Black + Pink;
  allow quick color-pair choice via 4 small swatch-chips) directly to cart (AJAX /cart/add.js,
  shows Shrine's standard added feedback / opens cart drawer)
- Style: bone card, onyx text, clay CTA, matches existing Taurra PDP sections
- Mobile-friendly (stacks), no layout overflow (scrollWidth must equal innerWidth at 412 and 1440)

### 2. Buy-box evidence stack
a) Ships-by line under ATC: computed date, e.g. "Order today — arrives Oct 10–15" using
   JS Date: ship date = today (+1 day), delivery = ship + 8..15 days, rendered as a range.
   Format: small onyx text with a truck/pin glyph from the existing icon system.
b) Guarantee one-liner directly under the ATC (above the Duo block): a checkmark +
   "Don't love it? Full refund within 30 days — no questions."
c) Mini trust row under that: "Free shipping · 30-day returns · Dishwasher-safe"

### 3. Sticky ATC upgrade
Current sticky ATC shows just the button. Upgrade the bar to include:
- Product thumbnail (main variant image), price, quantity selector (- 1 +), then the ATC button
- Same behavior as now otherwise (appears on scroll past buy box, hidden when buy box visible)
- Mobile + desktop

### 4. Copy additions (truth-only, no exclamation marks)
a) "Free-from" list into the buy-box details area as small badge chips:
   No latex · No BPA · No phthalates · No microplastics · Cruelty-free
b) Skin-condition targeting line added to the details accordion:
   "Gentle enough for sensitive skin, eczema, keratosis pilaris and bacne."
c) New "Pro Tips" section under the ritual section (custom section `taurra-protips`):
   3 numbered tips with icons from the existing icon system:
   1. "Lather before you scrub" — work up suds on wet skin first
   2. "Pressure is optional" — the bristles do the work; light circles beat hard scrubbing
   3. "Rinse and hang" — a 5-second rinse and the hook keep it fresh between showers
   Use existing section styling conventions (scoped classes taurra-protips, bone bg card, onyx text).

## Rules
- LIVE read-modify-write for templates/product.json and templates/index.json (fetch live, mutate, push FULL JSON).
- base.css: add styles in the Taurra block; theme check zero NEW offenses vs baseline (~222).
- Do not touch settings_data.json / animations_type. Do not modify existing section content.
- No apps, no external scripts. Pure Liquid/CSS/JS (AJAX cart is already used by the theme).
- After building, report: sections/blocks added, template changes, and anything needing my decision.

## Verification (mandatory)
- PDP at 1440×804 and 412×915: Duo block renders, add Duo adds to cart (test with
  page.evaluate fetch to /cart/add.js then check /cart.js), ships-by dates render,
  sticky ATC shows thumb+price+qty, no horizontal overflow, existing sections intact.
- Save screenshots /private/tmp/pdp_upgrade_desktop.png + pdp_upgrade_mobile.png.