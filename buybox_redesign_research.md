# Buy box redesign research — set picker + colour swatches

Research only. No theme files were edited, no theme check run, nothing committed.
Date: 2026-11-17. Spec: `buybox_redesign_research_spec.md`.
Complete (written incrementally, then §2 moved into numeric order).

---

## 0. Premise correction (read this first)

The spec says the live buy box "is NOT custom Liquid — it is Shrine Pro's native
`product_quantity-selector` block". **That is not what is live.** Verified three ways:

1. `templates/product.json:632-637` — block `taurra_buybox` is a `custom-liquid` block rendering
   `{% render 'taurra-buybox', product: product %}`. It sits 4th in the `Details` `block_order`
   (`templates/product.json:639-658`), ahead of the native price, variant-picker, quantity-selector
   and buy-buttons blocks.
2. `assets/taurra-buybox.css:40-46` hides the native blocks once the snippet's inline script adds
   `html.tbb-on` (`snippets/taurra-buybox.liquid:35`):
   `.product-page-price`, `variant-selects`, `.product-form__quantity` and the main `product-form`
   wrapper are all `display: none !important`. They stay in the DOM only so `<product-form>`, the
   sticky bar and analytics keep working (`snippets/taurra-buybox.liquid:5-8`).
3. Live HTML fetched 2026-11-17 from `https://taurra.store/en-ca/products/silicone-body-scrubber-taurra`:
   `tbb__tag` ×1, `MOST POPULAR` ×1, `Choose your set` ×1, `taurra-buybox.css` ×1, and **zero**
   occurrences of `quantity-break` or `BUNDLE &amp; SAVE` (the native block's headline at
   `templates/product.json:233`).

The strings in Screenshot 1 ("CHOOSE YOUR SET", "The Polish", "Two scrubbers", "Second one 50% off",
"MOST POPULAR") exist only in `snippets/taurra-buybox.liquid:55-75`. The native block's copy is
`"<strong>Buy [quantity]</strong>"` (`templates/product.json:335, 351`) and is never shown.

**Consequences for this research:**

- The redesign is **not** a theme-settings exercise. Almost every visible change is a small edit to
  two custom files: `snippets/taurra-buybox.liquid` (514 lines) and `assets/taurra-buybox.css`
  (240 lines). Under the Oct 22 routing rule these need a build spec.
- The purple hexes (`#a16ac0`, `#6d388b`, `#f2eaf6`, `#e6dcf0` at `templates/product.json:250-283`)
  are **dead settings**: the block they style is hidden, and the block is also set to
  `"colors": "theme"` (`templates/product.json:241`), so the custom hex set would not apply even if it
  were visible (to be confirmed against the block schema in §3). They are still worth cleaning, for
  two reasons: (a) if the inline script fails, `.tbb` stays `display:none`
  (`assets/taurra-buybox.css:19`) and the native blocks become the fallback buy box; (b) anyone who
  flips `colors` to `custom` in the theme editor gets Shrine demo purple on a Desert Rose page.
- The swatch picker the customer sees is **not** block `5fcc0428-…` either
  (`templates/product.json:188-227`, also hidden). It is the snippet's own radio group
  (`snippets/taurra-buybox.liquid:79-93`). That block still carries the demo list
  `"#000000, #6D388B, #0000FF, #FFCC00"` (`templates/product.json:197`) — purple, pure blue and
  yellow, none of which are product colours.

Every proposal in §6 therefore lists three buckets, not two: **settings-only** (JSON hygiene on the
hidden native blocks), **custom-code** (the two `taurra-buybox` files), and **store-admin**
(compare-at price, discount) where relevant.

---

## 1. Current state, measured (first-hand read of the live snippet + CSS + live storefront)

### 1.1 What is live

Live product data (`/products/silicone-body-scrubber-taurra.js`, fetched 2026-11-17):
option `Color` = Pink, Black, Gray (Pink first, as intended — untouched). All three variants:
price **$24.99**, compare-at **$34.99**, available.

| Element | Live value | Source |
|---|---|---|
| Price row | `$24.99` + struck `$34.99` + pill "SAVE 28%" (One); `$37.49` + struck `$69.98` + "SAVE 46%" (Two) | `taurra-buybox.liquid:48-52, 280-291` |
| Header | "Choose your set" rendered uppercase, Inter 12.5px / 700 / 0.14em, ink 78% | `taurra-buybox.liquid:55`, `taurra-buybox.css:61-66` |
| Card 1 | radio dot · **The Polish** / One scrubber · `$24.99` + struck `$34.99` | `taurra-buybox.liquid:57-65` |
| Card 2 | radio dot · **Two scrubbers** / Second one 50% off · `$37.49` + struck `$69.98` · tag "MOST POPULAR" | `taurra-buybox.liquid:66-75` |
| Card style | 1px hairline border, 10px radius, sand fill; selected = surface fill + 2px ink border (via `::after`) + filled dot | `taurra-buybox.css:71-98` |
| Tag | absolute, `top:-11px; right:15px`, ink fill, surface text, 11.5px / 700 / 0.1em, radius 10px | `taurra-buybox.css:105-110` |
| Colour (One) | label "COLOR" + live value "Pink" on the right; 3 swatches, 32px dot in a 44px hit area | `taurra-buybox.liquid:81-93`, `taurra-buybox.css:117-136` |
| Colour (Two) | "COLORS — Mix any two"; two bordered cells "Scrubber 1 / Scrubber 2", 28px dots, name under each, summary "Pink + Black" | `taurra-buybox.liquid:95-120`, `taurra-buybox.css:140-149` |
| Add to cart | 56px, rose fill, **ink** text, 10px radius, uppercase 16px / 700 | `taurra-buybox.css:164-167` |
| Buy it now | 50px, transparent, 1px ink border | `taurra-buybox.css:178-181` |
| Wallet button | express checkout, One mode only | `taurra-buybox.liquid:133-140` |
| Under the buttons | shield icon + "30-Day Money-Back Guarantee — Try It, Love It or Return It." then "Free shipping on every order" then payment icons | `taurra-buybox.liquid:142-153` |

How the Two price works: a Shopify automatic discount "Second Polish 50% off" (buy 1, get 1 at 50%),
mirrored in Liquid as `price − floor(price / 2)` (`taurra-buybox.liquid:12-24`), with a kill switch
`tbb_discount_live` (`:17`). `pdp_conversion_audit.md:22` records the discount as active since
2026-10-17 with no end date.

### 1.2 Drift against DESIGN.md / COMPONENTS.md

| # | Item | Spec | Live | Verdict |
|---|---|---|---|---|
| D1 | Accent use | Rose is "the sole driver for interaction… exactly one action per screen" (`DESIGN.md:60, 72`) | Rose only on Add to cart; selection states, tag and SAVE pill are ink | **Compliant.** Better than Grovo+, which spends its accent on border, badge and per-day price at once |
| D2 | Button text on rose | DESIGN.md: ink, 5.95:1; bone fails at 2.71:1 (`DESIGN.md:59`). COMPONENTS.md §1: "text #FBF1E5" (`COMPONENTS.md:8`) | Ink (`taurra-buybox.css:165`) | Live follows DESIGN.md. **COMPONENTS.md:8 is stale and contradicts DESIGN.md** — open question, fix the doc not the button |
| D3 | Swatch size | 32px solid circles (`COMPONENTS.md:31`) | 32px in One mode; **28px** in Two-mode cells (`taurra-buybox.css:144`) | One: match. Two: 4px under spec |
| D4 | Swatch colours | `#1A1714 / #9C9C9C / #ECA3B5` (`COMPONENTS.md:31`) | Same three hexes (`taurra-buybox.css:125-127`) | Match |
| D5 | Selected ring | 2px ink, offset 2px, scale .8→1 in 200ms; hover 40% (`COMPONENTS.md:31-32`) | 2px ink ring at `inset:-5px` = **3px gap**, scale .8→1, 200ms, hover .4 (`taurra-buybox.css:128-135`) | 1px wider gap than spec; everything else matches |
| D6 | Focus ring | 2px ink, offset 3px on every interactive element (`COMPONENTS.md:82`) | Cards and buttons: 2px ink / 3px (`:88, :183`). Swatch: selection ring shown + 2px outline offset **2px** (`:136`) | Swatch focus offset 1px off; and focus looks close to "selected" (see §5) |
| D7 | Radii | 4 / 10 / 20px only (`DESIGN.md:30-33`) | Cards, buttons, tag 10px ✓. **SAVE pill 6px** (`taurra-buybox.css:54`) | 6px is off-scale → 4px or 10px |
| D8 | Label type | Inter 0.72rem, 0.1em (`DESIGN.md:26-29`); raised to 0.85rem by `dr_type_size_spec.md:9` after "labels too small" feedback | 12.5px, 0.14em (`taurra-buybox.css:64`) | Between the two documented sizes; tracking 0.04em wider than token. DESIGN.md was never updated to the 0.85rem decision — open question |
| D9 | Spacing | 8 / 16 / 32px (`DESIGN.md:34-37`) | 9 / 12 / 15 / 18px — Shrine "steps of 3" rule (`CLAUDE.md`) | **Two rules collide.** The snippet followed the Shrine quirk. Needs one ruling, not a silent pick |
| D10 | Card recipe | Card = surface fill, **20px** radius, 24px padding (`DESIGN.md:44-48`, `COMPONENTS.md:49`) | Set rows: 10px radius, 15px padding | Defensible — these are controls, and the CSS header calls 10px the "one control radius" (`taurra-buybox.css:1`) — but it is undocumented. No radio-card component exists in COMPONENTS.md |
| D11 | Heading face | Libre Caslon Display for headings | No serif anywhere in the buy box; card titles are Inter 700 | Not drift per se (labels are Inter), but the box has no brand-voice moment; `--dr-display` is defined and unused here |
| D12 | Price shown twice | — | One mode shows `$24.99` + `$34.99` in the price row **and** again in card 1 | Redundant; Grovo+ shows each price once |
| D13 | Under-button lines | User removed an under-ATC "evidence stack" as clutter on 2026-10-06 (`a9f1d18`); a single guarantee line was re-added 2026-10-22 (`31ac483`) | Guarantee line + shipping line + payment icons = 3 rows under the buttons | Not a token drift, but it is creeping back toward what was removed |

"MOST POPULAR" tag vs the Shrine quirk "badge block: absolute-positioned only": the tag is not a
Shrine badge block at all (it is a `<span>` in the custom snippet), and it is absolutely positioned
anyway (`taurra-buybox.css:106`). No conflict. Its colour is ink, not accent — correct under the
single-accent rule.

### 1.3 Honesty state (already measured by an earlier audit in this repo)

`pdp_conversion_audit.md:17` records an Admin API check: **the store had exactly 1 order in total**
when audited. The same audit (lines 81, 190, 206) already concluded "MOST POPULAR" is unsupported
and recommended "BEST VALUE". It is still live a month later. The audit also asks whether `$34.99`
was ever a real selling price (`pdp_conversion_audit.md:189, 250`) — still unanswered, and it now
matters more because the Two card strikes through `$69.98` and the pill says "SAVE 46%"
(commit `a830ac3`). Full treatment in §4.

Adjacent, outside the buy box but in the same viewport: gallery badges "BEST SELLER" and
"5,000+ Happy Customers" (`templates/product.json:72-108`) are still live (confirmed in live HTML)
and were flagged false by the same audit (`pdp_conversion_audit.md:35`). An honest buy box sitting
under a "5,000+ Happy Customers" badge does not read as honest.

### 1.4 Duo / bundle / upsell state

- `upsell_1/2/3_product` are all `""` (`templates/product.json:306, 314, 322`) — unpopulated, and the
  block is hidden anyway. Not a planned feature in progress; Shrine defaults.
- `enable_quantity_discounts: false` (`templates/product.json:232`) — the native tier mechanism is off.
- `taurra_duo` custom-liquid block is `disabled: true` (`templates/product.json:433-439`); the Duo
  product `the-polish-duo-2-pack` is unpublished and the snippet renders nothing
  (`pdp_conversion_audit.md:188`).
- The working "bundle" today is the Two mode: two cart lines (or one line qty 2) plus the automatic
  discount. It supports mixed colours, which a fixed Duo SKU cannot.

So a duo structure already exists and is live; the open decision is whether to keep exactly two
tiers, not whether to start bundling.

---

## 2. Competitor / pattern scan (track 1)

**Limits, stated up front.** Pages were read as fetched text, not rendered pixels: structure, copy,
prices and badge wording are observed; swatch shape, ring styling and exact layout are not. Blocked
or unusable: Necessaire, Dieux, Harry's, Billie, Ridge, Manscaped, Nutrafol, Hims, Aesop, Huel, LMNT,
Our Place, Seed, Lumin, Quip, AG1. Five brands were read directly. All conversion-lift numbers found
are vendor-reported and are not relied on.

### 2.1 Examples

| Brand (read directly unless noted) | URL | What the buy box does |
|---|---|---|
| **Grovo+** — Sleep Gummies | https://grovoplus.com/products/sleep-gummies | Quantity "1 / 2" with "Buy 2 Save 5%". Two offer cards: "Subscribe & Save" badged "Most popular", "get 49% off", $36.99 against $49.95, **$1.32/day**; "One Time Purchase" $49.95 against $59.95, **$1.78/day**. Benefit bullets sit above the picker. **The "49% off" label does not match $36.99 vs $49.95 (≈26%)**, and another section says "25.95% off" |
| **Grovo+** — home | https://grovoplus.com | Sells gummies; 30-day guarantee and pause/cancel language. The exact picker in Screenshot 2 ("BEST VALUE", "BUILD YOUR STACK", CA$1.15/day, in-card check row) **was not found live** — likely a regional, dated or A/B variant. Screenshot 2 is therefore taken as given, not verified |
| **Caraway** — Cookware Set | https://www.carawayhome.com/products/cookware-set | Colour: label "Select Color: Cream", name repeated near Add to cart; six named colours. Badges "Best Seller" and "Best Value" in the set-size selector; "Save $319" / "(47% off)" at the price. Reassurance row "Free Shipping $90+ / 30-Day Trial & Returns / 1-Year Limited Warranty" **directly after the Add to cart block** |
| **Ritual** — Essential for Women | https://ritual.com/products/essential-for-women-multivitamin | "Best Seller" above the title. One line under the price: "30-day money-back guarantee. Free shipping." **No per-day price stated** on the page read, despite being a daily subscription product |
| **Salt & Stone** — Body Wash | https://saltandstone.com/products/body-wash | Option label with the selected value ("Scent: …"), six named scents; "Best Seller" and "Top Rated" near the images. No per-unit price, no benefits row in the buy box |
| **Blueland** — Clean Essentials Kit | https://www.blueland.com/products/clean-essentials-kit | Fixed kit, no tiers. Badge "25% Kit Savings" — arithmetic, checkable. Certifications live lower on the page, not in the buy box |
| Azuna (secondary, vendor write-up) | https://blendcommerce.com/blogs/ab-tests-shopify/popular-subscription-badges-increase-pdp-revenue | "Popular" badge vs "Recommended" on a subscription PDP: +2% conversion reported by the agency that ran it |

### 2.2 Answers to the four questions

**(a) Per-day price.** Seen on Grovo+ only — a consumable taken daily, where price-per-day is a real
unit. Ritual, the closest premium comparison, does not use it. No evidence was found, in either
direction, for a per-day price on a one-time durable under $30. For The Polish it would also need an
invented lifespan ("years of use" ÷ price), which is a claim, not arithmetic. **Does not transfer.**
The multi-unit equivalent does: Baymard's price-per-unit guidance says items sold in several
quantities need two price points, the total kept dominant and the unit price secondary, and that 86%
of sites omit it (https://baymard.com/blog/price-per-unit — written about product lists; applying it
to a two-card picker is an extrapolation). **"$18.74 each" on the Two card transfers.**

**(b) Benefit-row placement.** Observed: after Add to cart (Caraway), under the price (Ritual), lower
on the page (Blueland), above the picker as product benefits (Grovo+ live). **Inside the selected card
only** appears in Screenshot 2 alone and could not be verified live. No Baymard or NN/g source
comparing placements was found. Taurra already has reassurance in four places: the stats bar
("1-3 Days / Processing, ships free", `templates/product.json:30-36`), the two lines under the buttons
(`taurra-buybox.liquid:142-146`), the `taurra_moneyback` section, and the shipping accordion. The
question is not where to add a row but which of the existing ones to keep.

**(c) Badges.** Checkable arithmetic: "Save $319", "25% Kit Savings", "Buy 2 Save 5%". Checkable only
with data the customer cannot see: "Best Seller", "Top Rated", "Most popular". True by construction
if it means lowest per-unit price: "Best Value". Instruction, not a claim: "Build your stack".
Regulators treat sales-rank wording as objective (ASA, §4.3); Canada's ordinary-selling-price page
says a regular price used in a savings claim must be one the product actually sold at
(https://competition-bureau.canada.ca/deceptive-marketing-practices/types-deceptive-marketing-practices/ordinary-selling-price);
the FTC has acted on faked best-seller badges
(https://ftc.gov/news-events/news/press-releases/2023/02/ftc-charges-supplement-marketer-hijacking-ratings-reviews-amazoncom-using-them-deceive-consumers).
No evidence was found on one badge vs a badge on every card; "one badge" is design judgment.

**(d) Colour: swatch vs radio.** The premium brands read all use a labelled option group with the
selected value printed beside the label (Caraway "Select Color: Cream", Salt & Stone "Scent: …").
A design-system source recommends the same visible selected-name label
(https://design-systems.sainsburys.co.uk/components/colour-swatch/). Baymard's swatch research
(https://baymard.com/blog/mobile-interactive-color-swatches) covers list pages, not PDP pickers.
Card-style radios are used for plans and quantities; colour is a swatch with a name. Taurra already
does exactly this split.

### 2.3 What transfers from Screenshot 2 to a one-time, single-option, two-tier box

| Grovo+ ingredient | Transfers? | Why |
|---|---|---|
| Full-width cards, radio dot left, price right | Already built | — |
| Emphasised border on the selected card | Already built, in ink | In accent it would fail contrast (2.48:1) and the single-accent rule |
| One badge on the recommended card | Yes, if the wording is true | "BEST VALUE" is arithmetic here |
| Second badge on the other card ("BUILD YOUR STACK") | No | Stack language is subscription-specific; two badges on two cards cancel out |
| Struck reference price | Yes, against a price actually charged | $49.98, not $69.98, unless $34.99 is real |
| Per-day price | No | Consumable logic; needs an invented lifespan |
| Per-unit price | Yes | Baymard; makes "BEST VALUE" self-evident |
| Accent-coloured secondary price | No | Fails AA as text; spends the one accent |
| Dotted divider + benefits inside the selected card | Possible, with a cost | Only by moving the two lines that already sit under the buttons; causes a layout shift (see Proposal B) |
| "Cancel anytime" | No | No subscription |

---

## 3. Shrine Pro settings audit (track 2, spot-checked against the block schemas)

Block files: `blocks/product_quantity-selector.liquid` (schema lines 109-2136) and
`blocks/product_product-variant-picker-block.liquid` (schema lines 26-844). Renderers:
`snippets/quantity-breaks.liquid`, `snippets/product-variant-options.liquid`,
`snippets/product-variant-picker.liquid`.

### 3.1 Why none of the native settings reach the customer today

| Gate | Evidence | Effect |
|---|---|---|
| `enable_quantity_discounts: false` | `templates/product.json:232`; branch at `blocks/product_quantity-selector.liquid:8` | Native tier cards are **not rendered at all** — the block falls back to a plain quantity stepper |
| `colors: "theme"` | `templates/product.json:241`; custom `<style>` only emitted when `colors == 'custom'` (`snippets/quantity-breaks.liquid:52`) | The purple `selected_*` / `non_selected_*` hexes would not apply even if the cards rendered |
| `html.tbb-on` hide rules | `assets/taurra-buybox.css:41-46` | Native price, variant picker, stepper and buy buttons are `display:none` |
| `picker_types: "swatches, dropdown, dropdown"` | `templates/product.json:191` | Every `breaks_*` setting in the picker block (`:199-222`, including `"breaks_badges": "[empty], Most popular, [empty]"` at `:207` and `"Free Shipping"` benefits at `:216`) is inert |
| `swatches_custom_colors: "enabled"` | `templates/product.json:196`; schema options are `disabled / image_alt / custom / predefined / metafield` (`blocks/product_product-variant-picker-block.liquid:268-292`) | **Invalid value** — falls through to no colour mapping. The list at `:197` is never used |

### 3.2 Purple / off-brand inventory (all in hidden blocks)

| Lines (`templates/product.json`) | Keys | Values |
|---|---|---|
| 245-249 | `non_selected_border_color`, `_background_color`, `_background_gradient`, `_text_color` | `#d9d9d9`, `#fbfbfb`, `linear-gradient(#ffffff, #f5f5f5)`, `#565656` |
| 250, 252, 253, 255 | `non_selected_accent_color`, `_badge_bg_color`, `_benefit_text_color`, `_benefit_border_color` | `#a16ac0` ×4 |
| 257, 262, 264, 265, 267 | `selected_border_color`, `_accent_color`, `_badge_bg_color`, `_benefit_text_color`, `_benefit_border_color` | `#6d388b` ×5 |
| 259, 260 | `selected_background_color`, `_background_gradient` | `#f2eaf6`, `linear-gradient(#FBF4FF, #E6D5F1)` |
| 268, 274, 276, 282 | `upsells_*_bg_color` / `_badge_bg` | `#6d388b` ×4 |
| 272, 280 | `upsells_secondary_style_bg_color` (+ selected) | `#e6dcf0` ×2 |
| 197 | `swatches_custom_colors_list` | `#000000, #6D388B, #0000FF, #FFCC00` |
| 671 | section `pattern_color` (`pattern_bg` is `none`, so unused) | `#6d388b` |

Two gradients (`:248`, `:260`) also break "Don't introduce gradients" (`DESIGN.md:74`), though
`*_background_type` is `color` so they are unused.

Token mapping for a clean-up (all hexes are `DESIGN.md` values; `--dr-*` names from
`assets/taurra-desert.css:6-13`). Colour settings take hex only, so the token name is the intent and
the hex is what gets stored:

| Role | Token | Hex |
|---|---|---|
| Unselected border | `--dr-taupe` (`colors.secondary`) | `#9E7B6E` |
| Unselected fill | `--dr-sand` (`colors.neutral`) | `#F5E6D8` |
| Selected fill | `--dr-surface` (`colors.surface`) | `#FBF1E5` |
| Selected border, all text, accent, badge fill, benefit text/border | `--dr-ink` (`colors.primary`) | `#1F1410` |
| Badge text, benefit fill | `--dr-surface` | `#FBF1E5` |
| Upsell primary fill / text | `--dr-ink` / `--dr-surface` | `#1F1410` / `#FBF1E5` |
| Upsell secondary fill / text | `--dr-sand` / `--dr-ink` | `#F5E6D8` / `#1F1410` |
| Swatch list (Pink, Black, Gray order) | `COMPONENTS.md:31` | `#ECA3B5, #1A1714, #9C9C9C` |

`--dr-rose` deliberately appears nowhere in that mapping: rose stays on Add to cart only.

### 3.3 Ingredient table

"Settings only" = what Shrine's native block could do **if** it were switched back on
(`enable_quantity_discounts: true`, `colors: custom`) and the custom buy box retired. On the page as
it is live, every row is a custom-code change.

| Grovo+ ingredient | Native settings could do it? | Live custom buy box | Drift from DESIGN.md |
|---|---|---|---|
| Selected-card emphasised border | Yes — `selected_border_color`, `border_width` | Have it: 2px ink (`taurra-buybox.css:81-87`) | Native value is purple. Live is ink, correct |
| Unselected-card border | Yes — `non_selected_border_color` / `_style` (solid, dashed) | Have it: 1px hairline | Native `#d9d9d9` is off-palette |
| Radio dot on the left | **No** — native hides the input; `display_selected_indicator` only adds a class | Have it (`.tbb__dot`, `:90-98`) | None |
| Badge text | Yes — `option_N_badge` (all empty today, `:334, 350, 366, 382`) | Hard-coded string (`taurra-buybox.liquid:67`) | Copy honesty, see §4 |
| Badge colour | Partly — `option_N_badge_color` is a scheme select (accent-1, accent-2, background-1, background-2, inverse); free hex only via `selected_badge_bg_color` | Ink fill, surface text | Native purple. Live correct |
| Badge top-right | Yes — `option_N_badge_style: 1` is absolute, but **rotated 3°** in Shrine's CSS | Absolute, no rotation | A rotated sticker is not quiet-premium |
| Badge on the other card too | Yes — `option_1_badge` | One extra `<span>` | — |
| Struck compare price | Yes — `option_N_compare_price`, `prices_layout` | Have it (`<s>`, `:63, :73`) | Honesty of the reference price, §4 |
| Per-unit price line | Yes — `[price_each]` token exists (`snippets/quantity-breaks.liquid:266`) usable in `option_N_caption` | **Not present** | — |
| Accent-coloured secondary price | Yes — `selected_accent_color` | Not present | **Should not be built**: rose text on sand is 2.48:1 (fails AA) and spends the single accent |
| Dotted divider inside the selected card | **No** — no divider setting | Not present; ~3 lines of CSS | Hairline token exists (`--dr-hair`) |
| Benefits row inside the selected card only | **No** — `option_N_benefit` is one pill per card, always shown | Not present; small Liquid + CSS | See §1.2 D13 — must replace, not add |
| Benefits row below all cards | **No** | Already exists **under the buttons** (`taurra-buybox.liquid:142-146`) | — |
| Card radius | Yes — `border_radius` 0-40 step 2 | 10px | 10px = `rounded.md` ✓ (20px card token is for content cards) |
| Card fill | Yes — `*_background_color` | Sand / surface | Native purple + gradients |
| Header text | Text only — `headline` (no size, weight or tracking control) | `.tbb__lbl` | 12.5px / 0.14em vs token 0.72rem / 0.1em |
| Mixed colours per unit | Partly — `enable_variant_selectors` gives per-unit dropdowns/pickers | Have it, with swatches and a live summary | — |
| Swatch size | Coarse — `swatches_size` small / medium / large / extra-large | 32px (28px in Two cells) | 28px cell |
| Swatch ring colour / width / offset | **No** setting; `assets/taurra-desert.css:160-171` restyles native swatches globally to 32px / 2px ink / `inset:-4px` | 2px ink, `inset:-5px` | Native CSS = 2px gap (on spec); custom = 3px gap. The two implementations disagree by 1px |
| Selected colour name in the label | Yes — `custom_labels` supports `[selected]` (`snippets/product-variant-picker.liquid:127`); currently `"[name]"` (`:193`) | Have it (`.tbb__lbl-val`) | Native fallback shows "Color" with no value |
| Add-to-cart colour / radius | Colour via `enable_custom_color` + `custom_color` on `buy_buttons` (`:413-415`); radius is global | Rose, ink text, 10px | Matches DESIGN.md; contradicts `COMPONENTS.md:8` |

**Reading of the table.** Shrine's native block can cover roughly 60% of the Grovo+ structure through
settings, but it cannot do the three things that make the reference feel considered (left radio dot,
in-card divider, selected-only benefits), it rotates its badge, and its mix-and-match is weaker than
what is already built. Going back to native would trade a working, on-brand, accessible custom
component for less control. The settings route is not the better route here; the settings work that
*is* worth doing is the hygiene in §3.2.

---

## 4. Badge and claim honesty (track 3)

### 4.1 "MOST POPULAR" is not substantiated

- No order or sales data in the repo supports it. The only hard datum points the other way:
  `pdp_conversion_audit.md:17` — Admin API `orders/count` returned **1** (audit dated 2026-10-27;
  may have moved since, not re-checked — this task had no Admin API step).
- The repo already ruled on it: "'MOST POPULAR' is itself an unsupported claim on a store with no
  sales history; rename to 'BEST VALUE'" (`pdp_conversion_audit.md:81`, repeated at `:190`, fix-list
  item 7 at `:206`). `git log -i --grep="most popular"` returns nothing; the rename never shipped.
- Standing house standard: "No fake or borrowed social proof. No invented review counts, star
  averages, 'sold' figures" (`pdp_conversion_audit.md:232`); "Not offered: any customer count, 'best
  seller', 'most loved'" (`before_after_research.md:483`).

A popularity claim is a claim about what other buyers did. It becomes usable when order data shows
the Two set is more than half of Polish orders over a stated window, and it has to be re-checked.
Until then it should not be on the page.

### 4.2 The arithmetic (cents, as the code and the cart compute it)

| Item | Value | Note |
|---|---|---|
| One | $24.99 | live variant price |
| Two at the single price | $49.98 | 2 × 24.99 |
| Discount on the second unit | $12.49 | `floor(2499 / 2)` (`taurra-buybox.liquid:20`); cart-verified 2026-10-17: total 3749 with a 1249 automatic discount |
| Two, as charged | **$37.49** | second unit effectively $12.50 |
| Per unit in the Two set | **$18.745** | rounds to $18.75; floors to $18.74 |
| Saving vs two singles | **$12.49 = 24.99%** | "25%" only as a rounded figure |
| Saving vs struck $69.98 (live) | $32.49 = 46.4% | depends entirely on `$34.99` being a real former price |

| Statement | True? | Checkable by a customer? |
|---|---|---|
| "Second one 50% off" | Yes (to the cent: 49.98% of $24.99) | Yes — it is the discount line in the cart |
| "2 for $37.49" | Yes | Yes |
| "Save $12.49" | Yes, vs buying two singly today | Yes |
| "Save 25%" | Rounded (24.99%) | Yes |
| "$18.75 each" | Rounded up by half a cent | Yes; "$18.74 each" is the never-overstated form, matching the snippet's own floor rule for percentages (`taurra-buybox.liquid:289-290`) |
| "BEST VALUE" | Yes within this selector: $18.74 < $24.99 per scrubber | Yes, from the two prices on screen |
| "MOST POPULAR" | Unknown, and unlikely at 1 order | No |
| "SAVE 46%" / struck "$69.98" | Only if `$34.99` was genuinely offered | **No** — see 4.3 |

### 4.3 The reference price is the bigger exposure

The Two card and the price row strike through `compare_at × 2` = `$69.98` and show "SAVE 46%"
(`taurra-buybox.liquid:25, 282-290`; commit `a830ac3`). That stacks the multi-buy discount on top of a
former-price claim. If `$34.99` was never a real selling price, the 46% figure is not real either.
`pdp_conversion_audit.md:189, 250` asked this a month ago; no answer is recorded in the repo.

- **Canada.** Competition Act s.74.01(1)(a) covers representations "false or misleading in a
  material respect"; s.74.01(2)-(3) make an ordinary-price representation reviewable unless a
  substantial volume was sold at that price, or it was offered in good faith at that price for a
  substantial period. https://laws-lois.justice.gc.ca/eng/acts/c-34/section-74.01.html
  (The fetch returned abridged text and the Bureau's own ordinary-selling-price guidance page 404'd —
  read the section wording before relying on this summary.)
- **US.** FTC Guides Against Deceptive Pricing, 16 CFR 233.1: a former price must be one at which
  the article was "actually offered to the public on a regular basis for a reasonably substantial
  period". https://www.law.cornell.edu/cfr/text/16/part-233 — and objective claims need a reasonable
  basis before they are made (FTC substantiation policy):
  https://www.ftc.gov/sites/default/files/attachments/training-materials/policy_substantiation.pdf
- **UK (persuasive only).** ASA treats "best-selling" as an objective claim needing documentary
  evidence. https://www.asa.org.uk/advice-online/types-of-claims-best-selling.html
- **Not found / not verified:** no FTC or ASA text addressing the words "most popular" specifically
  (treating it like "best seller" is an inference); Quebec Consumer Protection Act price-display
  rules were not located. This is research, not legal advice.

The lower-risk comparison for the Two card is `$49.98` — two singles at the price charged today. It
is not a former-price claim at all, anyone can check it, and it makes "Save $12.49" and
"BEST VALUE" line up with what the card says. Whether the single `$34.99` strike stays is a separate
decision that only Nadil can make (open question 2).

### 4.4 Is a badge needed at all?

On a two-card selector, "Second one 50% off" already states the offer and the price states the
result. A badge repeats it a third time. The honest options, in order of preference for a
quiet-premium page: **(1) no badge**, let the subtitle and a per-unit line carry it;
**(2) "BEST VALUE"**, true by arithmetic; **(3) "SAVE $12.49"**, most concrete but only once the
struck price on that card is `$49.98` — next to "SAVE 46%" it would contradict itself.

### 4.5 Copy bank (all strings verified against the repo; no exclamation marks)

| Slot | Pick | Alternates |
|---|---|---|
| Header | Choose your set (15) — keep | One or two (10) |
| Card 1 | **The Polish** / One scrubber — keep | — |
| Card 2 | **Two scrubbers** / Second one 50% off — keep | Second at half price |
| Card 2 badge | none, or BEST VALUE (10) | SAVE $12.49 (11) |
| Per-unit line | $18.74 each (11) | About $18.75 each (17) |
| Benefits (only two are verifiable) | "30-day money-back guarantee" (`taurra-buybox.liquid:144`), "Free shipping" (`:146`; no threshold — `COMPONENTS.md:64`) | — |
| Colour label | Color + live value "Pink" — keep | "Colour" for en-CA (open question 7) |
| Button | Add to cart — keep | — |

Not drafted because not verifiable from the repo: return-shipping cost, delivery-speed chips
(the accordion says 8-15 business days US, 10-20 Canada — `templates/product.json:628` — not a
selling point to chip), any material claim.

French: the store has a live fr-CA market (`fr_ca_spec.md`, `locales/fr.json`), but every buy-box
string is hard-coded English in the snippet with no locale keys. Any copy change is a good moment to
move the strings to `locales/*.json`; draft equivalents ("Choisissez votre ensemble", "Meilleure
valeur", "Ajouter au panier") need a native check, and no French term for "scrubber" was found in
the repo.

---

## 5. Accessibility (track 4; contrast ratios recomputed independently)

### 5.1 Contrast (WCAG relative-luminance formula)

| Pair | Ratio | Needs | Result |
|---|---|---|---|
| Ink `#1F1410` on sand `#F5E6D8` (rings, borders, text) | 14.75 | 3 / 4.5 | pass |
| Ink on surface `#FBF1E5` | 16.14 | 3 / 4.5 | pass |
| Ink 78% on sand (labels, subtitles) | 7.93 | 4.5 | pass |
| Ink on rose `#D97B5A` (Add to cart label) | 5.95 | 4.5 | pass |
| Surface on ink (tag, SAVE pill) | 16.14 | 4.5 | pass |
| Surface `#FBF1E5` on rose (the `COMPONENTS.md:8` button spec) | 2.71 | 4.5 | **fail** |
| White on rose | 3.03 | 4.5 | **fail** (large text only) |
| Rose text on sand (a Grovo-style accent price) | 2.48 | 4.5 | **fail** |
| Rose border on sand (a Grovo-style selected border) | 2.48 | 3 | **fail** |
| Taupe `#9E7B6E` on sand | 3.12 | 3 | pass (non-text only) |
| Card hairline (taupe 40% → `#D2BBAE`) on sand | 1.50 | 3 | below 3:1, but not the only cue |
| Pink swatch `#ECA3B5` on sand | 1.64 | 3 | **fail** |
| Gray swatch `#9C9C9C` on sand | 2.25 | 3 | **fail** |
| Swatch edge today (ink 15% inset) — pink / gray vs sand | 2.16 / 2.90 | 3 | **fail** |
| Swatch edge at ink 45% inset — pink / gray vs sand | 4.11 / 5.15 | 3 | pass |

### 5.2 Findings by success criterion

| SC | Verdict | Detail |
|---|---|---|
| 1.3.1 Info and Relationships | pass | Both groups are `role="radiogroup"` with `aria-labelledby` a visible label; native `<input type="radio">` inside `<label>` (`taurra-buybox.liquid:56-58, 83-90`). https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html |
| 4.1.2 Name, Role, Value | pass | Each swatch has a visually-hidden name incl. ", sold out"; decorative dot is `aria-hidden`. https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html |
| 1.4.1 Use of Color | pass, one gap | Selected swatch = ring + visible text "Pink". Selected card = border + filled dot + fill change. **Gap:** sold-out is opacity 0.35 only for sighted users (`taurra-buybox.css:138`). https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html |
| 1.4.11 Non-text Contrast | **needs change** | Pink and Gray swatch edges are under 3:1 on sand. The visible name and the ring carry identification, so this is arguably not a hard failure, but an unselected Pink dot is faint. https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| 2.5.8 Target Size (Minimum) | pass | Swatch label is 44 × 44 (`taurra-buybox.css:119`), above the 24px minimum and at the 44px of 2.5.5. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html |
| 2.4.7 Focus Visible | pass | Cards, buttons and swatches all have a `:focus-visible` treatment. https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html |
| 2.4.13 Focus Appearance (AAA) | partial | A focused, unselected swatch draws the full selection ring plus an outline (`taurra-buybox.css:136`) — it looks like "selected with a halo". Arrow keys move selection with focus in a radio group so the two usually coincide, but they should not share a shape. https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html |
| 2.4.11 Focus Not Obscured | not tested | The sticky bar could cover a focused control near the viewport bottom; needs a browser check. https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html |
| 1.4.3 Contrast (Minimum) | pass as built | Would fail if a proposal used rose text, or light text on rose. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| 2.3.3 Animation from Interactions | pass | `prefers-reduced-motion` strips every `.tbb` transition and animation (`taurra-buybox.css:237-240`). https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html |

Pattern reference: WAI-ARIA APG radio group — https://www.w3.org/WAI/ARIA/apg/patterns/radio/.
(Baymard / NN/g / GOV.UK swatch and radio guidance was cited from memory by the track and not
re-fetched; treated here as unverified and not relied on.)

### 5.3 Verdict on `COMPONENTS.md` §3

The written spec (32px, 2px ink ring, 2px offset, scale-in) passes on the one thing it specifies —
the ring is 14.75:1 — but is **silent** on five things accessibility needs: a visible colour name, an
edge on light swatches, a focus state distinct from selection, the 44px hit area (§11 demands it, §3
omits it), and a non-opacity sold-out cue. The implementation is already ahead of the document on
three of those. It also contradicts itself: §3 says ring offset 2px, §11 says focus ring offset 3px,
and the code uses 3px for one and 2px for the other, i.e. the reverse.

Minimal amendments (all custom CSS/Liquid in the two `taurra-buybox` files, plus a doc edit):

1. Swatch edge: `inset 0 0 0 1px` from ink 15% to ink 45% (`taurra-buybox.css:123`), or 1px
   `--dr-taupe` (3.12:1).
2. Focus ≠ selection: on `:focus-visible`, draw only the outline, at the §11 value (2px ink, offset
   3px); leave the selection ring to `:checked` (`taurra-buybox.css:136`).
3. Sold-out: add a diagonal hairline through the dot (`taurra-buybox.css:137-138`).
4. Ring gap to 2px (`inset:-4px`) so custom and native swatches match each other and the spec
   (`taurra-buybox.css:129` vs `assets/taurra-desert.css:165`).
5. Tier cards: keep the dot. Border-colour change alone would not be enough, and a rose border would
   be 2.48:1.
6. Document: `COMPONENTS.md` §3 gains the name label, 44px hit area, edge rule and sold-out cue;
   `COMPONENTS.md:8` button text corrected to ink.

---

## 6. Three ranked proposals

All three assume the single-accent rule holds: `colors.tertiary` / `--dr-rose` appears on Add to
cart and nowhere else in the box.

### Shared token assignment (applies to A and B; C notes its deltas)

| Element | Type | Colour | Radius / spacing |
|---|---|---|---|
| Section label ("CHOOSE YOUR SET", "COLOR") | `typography.label` — Inter, 0.1em, uppercase | ink 78% (`DESIGN.md:58` prose; **no token**) | — |
| Card title | Inter 700, 16px (**no token**; nearest is `typography.body` 1rem) | `colors.primary` / `--dr-ink` | — |
| Card subtitle, per-unit line | Inter 400, 14.4px (**no token**) | ink 78% | — |
| Card price | Inter 700, 17px (**no token**) | `--dr-ink` | — |
| Struck price | Inter 400, 14.4px | ink 78% | — |
| Card, idle | — | fill `colors.neutral` / `--dr-sand`; border `--dr-hair` 1px | `rounded.md` 10px |
| Card, selected | — | fill `colors.surface` / `--dr-surface`; border `--dr-ink` 2px; dot `--dr-ink` | `rounded.md` |
| Tag / SAVE pill | `typography.label`, 700 | fill `--dr-ink`, text `--dr-surface` (16.14:1) | tag `rounded.md`; pill `rounded.sm` 4px |
| Swatch | — | fills per `COMPONENTS.md:31`; ring `--dr-ink` 2px, gap 2px; edge ink 45% | 32px dot, 44px target |
| Add to cart | Inter 700, uppercase, 0.08em | fill `colors.tertiary` / `--dr-rose`; text `colors.on-primary` / `--dr-ink` (5.95:1) | `rounded.md` |
| Buy it now | Inter 700 | transparent, 1px `--dr-ink` border, ink text | `rounded.md` |

Missing tokens, raised as open questions rather than invented: an ink-78% colour token (the snippet
defines its own `--tbb-ink78`); price and card-title type sizes; a radio-card component and a badge
component in `COMPONENTS.md`; a swatch-edge rule. `--dr-display` (Libre Caslon) is not assigned to
anything in the buy box in any proposal — every string here is a label or a control, and DESIGN.md
reserves the serif for headings.

### Settings hygiene common to A and B (settings-only, `templates/product.json`, hidden blocks)

No visible effect while the custom box runs; fixes the no-JS fallback and removes the purple.

| Line | Key | Now | New |
|---|---|---|---|
| 193 | `custom_labels` | `[name]` | `[name]: [selected]` |
| 196 | `swatches_custom_colors` | `enabled` (invalid) | `custom` |
| 197 | `swatches_custom_colors_list` | `#000000, #6D388B, #0000FF, #FFCC00` | `#ECA3B5, #1A1714, #9C9C9C` |
| 207 | `breaks_badges` | `[empty], Most popular, [empty]` | `[empty], [empty], [empty]` |
| 216 | `breaks_benefits` | `[empty], Free Shipping, Free Shipping` | `[empty], [empty], [empty]` |
| 245 | `non_selected_border_color` | `#d9d9d9` | `#9E7B6E` |
| 247 | `non_selected_background_color` | `#fbfbfb` | `#F5E6D8` |
| 249 | `non_selected_text_color` | `#565656` | `#1F1410` |
| 250, 252, 253, 255 | `non_selected_accent_color`, `_badge_bg_color`, `_benefit_text_color`, `_benefit_border_color` | `#a16ac0` | `#1F1410` |
| 251, 254 | `non_selected_badge_text_color`, `_benefit_bg_color` | `#ffffff` | `#FBF1E5` |
| 257, 262, 264, 265, 267 | `selected_border_color`, `_accent_color`, `_badge_bg_color`, `_benefit_text_color`, `_benefit_border_color` | `#6d388b` | `#1F1410` |
| 259 | `selected_background_color` | `#f2eaf6` | `#FBF1E5` |
| 261 | `selected_text_color` | `#121212` | `#1F1410` |
| 263, 266 | `selected_badge_text_color`, `_benefit_bg_color` | `#ffffff` | `#FBF1E5` |
| 268, 276 | `upsells_primary_style_bg_color` (+ `selected_`) | `#6d388b` | `#1F1410` |
| 269, 277 | `upsells_primary_style_text_color` (+ `selected_`) | `#ffffff` | `#FBF1E5` |
| 270, 278 | `upsells_primary_style_badge_bg` (+ `selected_`) | `#121212` | `#F5E6D8` |
| 271, 279 | `upsells_primary_style_badge_text_color` (+ `selected_`) | `#ffffff` | `#1F1410` |
| 272, 280 | `upsells_secondary_style_bg_color` (+ `selected_`) | `#e6dcf0` | `#F5E6D8` |
| 273, 281 | `upsells_secondary_style_text_color` (+ `selected_`) | `#121212` | `#1F1410` |
| 274, 282 | `upsells_secondary_style_badge_bg` (+ `selected_`) | `#6d388b` | `#1F1410` |
| 275, 283 | `upsells_secondary_style_badge_text_color` (+ `selected_`) | `#ffffff` | `#FBF1E5` |
| 671 | section `pattern_color` | `#6d388b` | `#1F1410` |

Left alone on purpose: the two gradient values (`:248`, `:260`) — `*_background_type` is `color`, and
a `color_background` setting may reject an empty value; `colors: "theme"` (`:241`);
`enable_quantity_discounts: false` (`:232`). Nothing here touches `config/settings_data.json`.
One check for the build: the custom box drives the native picker by clicking
`variant-selects input[type="radio"][value="Pink"]` (`taurra-buybox.liquid:330`); changing the swatch
colour source should not alter those inputs, but the colour-race path
(`buybox-color-race-fix`) must be re-verified after the change.

---

### Proposal A (top pick) — Keep the structure, make every claim checkable

The live box already has Grovo+'s skeleton. A changes what it says and how it reads, in about 25
lines across the two custom files.

```
$37.49  $49.98  [SAVE 25%]                       <- Two selected

CHOOSE YOUR SET
( ) The Polish                           $24.99
    One scrubber
                                  [BEST VALUE]
(•) Two scrubbers                        $37.49
    Second one 50% off · $18.74 each     $49.98

COLORS                              Mix any two
[ Scrubber 1  o o o ]  [ Scrubber 2  o o o ]

[            ADD TO CART            ]
[            BUY IT NOW             ]
 ⛨ 30-day money-back guarantee · Free shipping
```

**Settings-only:** the hygiene table above. Nothing else — no setting reaches the visible box.

**Store-admin (depends on open question 2):** if `$34.99` was not a genuine selling price, clear
compare-at on the three variants. The One price row then shows `$24.99` alone and the pill hides
itself (`tbb_has_save`, `taurra-buybox.liquid:43-47`) with no code change.

**Custom code needed (future build spec):**

| # | Change | Where |
|---|---|---|
| A1 | Tag text "MOST POPULAR" → "BEST VALUE" (or delete the tag, open question 1) | `taurra-buybox.liquid:67` |
| A2 | Per-unit line on card 2: subtitle becomes "Second one 50% off · $18.74 each", computed (`tbb_two_price / 2`, integer floor), never typed; JS keeps it live for mixed prices | `taurra-buybox.liquid:24, 70, 292-297` |
| A3 | Two-set reference = two singles at today's price: `tbb_two_compare = tbb_price × 2`; JS `cmp = p + q` → `$49.98`, pill "SAVE 25%" | `taurra-buybox.liquid:25, 282` |
| A4 | Swatch edge ink 15% → 45% | `taurra-buybox.css:123` |
| A5 | Ring gap 3px → 2px (`inset:-4px`) | `taurra-buybox.css:129, 145` |
| A6 | Focus draws outline only (2px ink, offset 3px); ring reserved for `:checked` | `taurra-buybox.css:136` |
| A7 | Sold-out: diagonal hairline through the dot, in addition to opacity | `taurra-buybox.css:137-138` |
| A8 | Two-mode cell dots 28px → 32px (three 44px targets fit a ~185px cell at 412px; verify) | `taurra-buybox.css:144` |
| A9 | SAVE pill radius 6px → 4px (`rounded.sm`) | `taurra-buybox.css:54` |
| A10 | Under the buttons: two lines → one, sentence case: "30-day money-back guarantee · Free shipping" | `taurra-buybox.liquid:142-146`, `taurra-buybox.css:194-200` |
| A11 | Label size and tracking to whatever open question 6 rules (0.72rem or 0.85rem; 0.1em) | `taurra-buybox.css:64, 142` |

A3 has an honest side effect to decide on: with `$34.99` kept on One and `$49.98` on Two, the pill
reads "SAVE 28%" for One and "SAVE 25%" for Two, which undersells the better deal. That is exactly
why commit `a830ac3` moved Two to `$69.98`. The clean resolutions are: `$34.99` is real → keep
`$69.98 / 46%` and skip A3; or it is not → clear compare-at, and Two is the only card with a saving.
A3 as written is the safe default until that is answered.

**Exact copy:** header "Choose your set" · card 1 "The Polish" / "One scrubber" · card 2
"Two scrubbers" / "Second one 50% off · $18.74 each" · tag "BEST VALUE" · colour label "Color" + value
· buttons "Add to cart", "Buy it now" · footer "30-day money-back guarantee · Free shipping".

**Better than the Grovo+ reference:**
- Every figure can be checked from the page: 2 × $24.99 = $49.98, minus $12.49, ÷ 2 = $18.74. Grovo+'s
  own live page labels a ≈26% saving "49% off" (§2.1).
- "BEST VALUE" is arithmetic; Grovo+'s live card says "Most popular", the claim being removed here.
- Per-unit instead of per-day: the unit a one-time buyer actually compares (Baymard, §2.2a).
- One accent, on one action. The reference spends orange on border, badge and per-day price.
- Mix-and-match colours per scrubber with a live "Pink + Black" summary; the reference has no
  equivalent.
- Accessible by construction: native radios, 44px targets, visible colour name, 3:1 swatch edges,
  focus distinct from selection, reduced-motion static.
- No rebuild: small edits to a component that is already live and verified.
- Fewer lines under the button, not more.

**Shrine quirks for the spec:** margin edits stay in steps of 3 (A10/A11 touch spacing); no new block
is added, so the 25-character block-name rule is not engaged; the tag stays absolutely positioned;
`settings_data.json` untouched; theme check baseline applies to both files; verify at 1440 and 412
plus the nine colour combinations from `buybox-color-race-fix`.

---

### Proposal B — Card-carried offer (closest to the Grovo+ structure)

Everything in A, plus the structural ingredient from Screenshot 2: each card owns its price, and the
selected card opens to show its terms.

```
CHOOSE YOUR SET
( ) The Polish                           $24.99
    One scrubber
                                  [BEST VALUE]
(•) Two scrubbers                        $37.49
    Second one 50% off · $18.74 each     $49.98
    · · · · · · · · · · · · · · · · · · · · · ·
    ✓ Free shipping   ✓ 30-day money-back guarantee

COLORS ...

[       ADD TO CART · $37.49        ]
[            BUY IT NOW             ]
```

**Settings-only:** the hygiene table. **Store-admin:** as A.

**Custom code needed, beyond A1-A9, A11:**

| # | Change | Where |
|---|---|---|
| B1 | Remove the top price row; cards carry the prices (fixes the duplicate price, D12) | `taurra-buybox.liquid:43-52, 280-291`; `taurra-buybox.css:48-56` |
| B2 | Live total moves into the button label: "Add to cart · $37.49" — the sticky bar already does this (`taurra-buybox.liquid:309`) | `taurra-buybox.liquid:126, 260-264` |
| B3 | Selected card gains a dotted hairline (`1px dotted --dr-hair`) and a two-item row with check icons (ink 78%, 13px) | `taurra-buybox.liquid:57-75`; new rules after `taurra-buybox.css:110` |
| B4 | **Remove** the guarantee and shipping lines under the buttons — they are relocated, not duplicated | `taurra-buybox.liquid:142-146` |

**Exact copy:** as A, plus in-card row "Free shipping" · "30-day money-back guarantee" (the only two
benefits verifiable from the repo; no third is invented to fill the row), and button
"Add to cart · $37.49". No footer line.

**Better than the Grovo+ reference:** everything in A, plus each price appears once; two benefits
that are true and sourced rather than three with a filler ("Cancel anytime" has no meaning here);
the benefits row uses ink, not a second accent.

**Why it ranks second:**
- **Layout shift.** A selected-only row changes card height by roughly 40px on every toggle, moving
  the colour row and Add to cart under the thumb. `COMPONENTS.md:3` allows transform and opacity
  motion only, so the height change cannot be eased. The fix (reserve the row in both cards, or
  place it once under both) stops being "selected only".
- **The two benefits are identical for both cards**, so tying them to the selected one conveys
  nothing. In the reference the rows differ per plan.
- **Clutter precedent.** An under-button stack was removed as clutter on 2026-10-06. B is a
  relocation with a net of minus one row, but it puts check-icon microcopy back into the most
  prominent part of the box. Needs an explicit yes.
- **Removing the price row** undoes a deliberate Option B decision (`77df9a7`, "live price row") and
  drops the SAVE pill; the wallet button and sticky summary read from the same render path and need
  re-verifying.
- Unverified in the reference itself: the in-card benefits pattern was not found on Grovo+'s live
  site or on any other brand read (§2.2b).

**Shrine quirks for the spec:** as A; additionally the button label change must not break the
loading state's locked min-width (`COMPONENTS.md:11`) and must be mirrored in the Two-mode custom
cart flow.

---

### Proposal C — Retire the custom box, run Shrine's native tier block from settings

The route the task brief assumed. It is feasible, and it is the only proposal with zero custom code
to maintain, but it is a downgrade in four specific ways.

**Settings-only changes (`templates/product.json`):**

| Line | Key | New value |
|---|---|---|
| 643 | `block_order` | remove `"taurra_buybox"` |
| 160, 427 | `benefit_grid`, `benefit_grid_mobile` `disabled` | remove (the icon grid is currently rendered inside the custom box) |
| 232 | `enable_quantity_discounts` | `true` |
| 233 | `headline` | `CHOOSE YOUR SET` |
| 241 | `colors` | `custom` |
| 244-283 | colour keys | as the hygiene table |
| 333 | `option_1_compare_price` | `price` or `compare_price`, per open question 2 |
| 335 | `option_1_label` | `<strong>The Polish</strong>` |
| 337 | `option_1_caption` | `One scrubber` |
| 338 | `option_1_price_text` | `<strong>[price]</strong>` |
| 348 | `option_2_fixed_amount_off` | `12.49` |
| 349 | `option_2_compare_price` | `price` (strikes $49.98) |
| 350 | `option_2_badge` | `BEST VALUE` |
| 351 | `option_2_label` | `<strong>Two scrubbers</strong>` |
| 353 | `option_2_caption` | `Second one 50% off · [price_each] each` |
| 354 | `option_2_price_text` | `<strong>[price]</strong>` |
| 356 | `option_2_badge_style` | `2` (style 1 is rotated 3°) |
| 362, 378 | `option_3_quantity`, `option_4_quantity` | `0` (schema: "Set to 0 to disable") |
| 193, 196, 197 | picker label and swatch colours | as the hygiene table |
| 402 | `show_dynamic_checkout` | `true` (to keep the wallet button) |

Tokens `[price_each]`, `[price]`, `[amount_saved]`, `[percentage_saved]` are supported in every tier
text field (`snippets/text-with-price.liquid`). `option_2_fixed_amount_off: "12.49"` reproduces
`$37.49` exactly (`snippets/quantity-breaks.liquid:255-258`); a percentage of `25` would give
`$37.485` and a possible 1¢ mismatch with the automatic discount.

**Custom code still needed to meet DESIGN.md and WCAG (so "settings-only" does not survive):**
- No radio dot: the native card hides its input and has no dot setting. Selection would be border +
  fill only.
- Every native tier radio is named `aria-label="Quantity"` (`snippets/quantity-breaks.liquid:275`) —
  screen readers hear "Quantity, Quantity". Fixing it means editing Shrine's vendored snippet.
- One `border_width` for both states (`:240`, range 1-5); the 1px idle / 2px selected distinction is lost.
- Header type is not controllable (`headline` is text only); CSS needed to hit `typography.label`.
- Native price block and buy buttons reappear with their own settings
  (`"custom_badge_text": "[icon_1] SPECIAL OFFER"`, `templates/product.json:177`) and need restyling.

**Regressions against what is live:** per-scrubber colour swatches with the "Pink + Black" summary
become Shrine's numbered per-unit pickers (`pickers_number_text: "#[index]"`, `:288`; exact
rendering unverified); the sticky-bar Two summary and the colour-race guard are discarded;
`$12.49` becomes a hard-coded string that silently goes wrong if the price changes (the custom box
computes it); `[price_each]` rounding (`$18.74` vs `$18.75`) is whatever Shrine's money filter does
— unverified.

**Exact copy:** as the table. **Better than the Grovo+ reference:** honest badge and per-unit price
as in A; settings-driven, so @taurra-shop can edit copy in the theme editor without a spec. That last
point is C's one real advantage.

**Shrine quirks for the spec:** block margins in steps of 3 (schema `margin_top/bottom` 0-45 step 3);
`border_radius` in steps of 2 (10 is valid); badge colour selects are scheme-bound unless
`colors: custom`; the local repo cannot be previewed with `theme dev` — render-test via a live-theme
pull, per the existing dev-server note.

---

## 7. Recommendation

**Go with Proposal A.** The research turned up one fact that reframes the task: the live buy box is
already a custom, Desert-Rose-compliant, accessible component with Grovo+'s skeleton — cards, radio
dot, struck price, one badge — and it is already better than the reference on accent discipline and
mix-and-match. What it lacks is not structure but honesty and finish: a popularity badge with one
order behind it, a "SAVE 46%" that leans on an unconfirmed `$34.99`, swatch edges under 3:1, a focus
state that looks like selection, and a few off-scale values. A fixes all of that in about 25 lines,
adds the one Grovo+ ingredient the evidence supports (a per-unit price that makes "BEST VALUE"
provable on sight), and removes a line under the button instead of adding any. B is worth a mockup
only if the card-opens-on-select moment is wanted for its own sake; it costs a layout shift and
walks back toward the stack removed in October. C answers the brief's original framing and should
not be built: it trades a verified component for a rotated badge, mislabelled radios and a
hard-coded discount. Independently of which proposal is chosen, the settings hygiene table should
ship — it is invisible, cheap, and removes the last purple from the template.

## Open questions for Nadil

1. **"MOST POPULAR" badge.** It has no sales data behind it (1 order at the last audit) and the
   October audit already recommended removing it. Replace with "BEST VALUE" (true by arithmetic),
   or drop the badge and let "Second one 50% off · $18.74 each" carry the card? Either is honest;
   keeping "MOST POPULAR" is not.
2. **Was `$34.99` ever a real selling price?** If yes, for how long — "$69.98 / SAVE 46%" then
   stands and A3 is skipped. If no, clear compare-at in admin; the One card shows `$24.99` alone and
   the Two card shows the only saving on the page, against `$49.98`.
3. **Duo / bundle structure — pursue at all?** A duo already exists and is live as the Two mode
   (two lines + the "Second Polish 50% off" automatic discount, mixed colours allowed). The separate
   Duo product (`the-polish-duo-2-pack`) is unpublished and its block disabled; Shrine's
   `upsell_1/2/3` are empty defaults, not a plan in progress. Recommended: keep the two-tier picker
   as the only bundle, retire the dormant Duo product and block, add no subscription. Confirm, or
   say if a third tier (three scrubbers) or a real Duo SKU is wanted.
4. **Gallery badges "BEST SELLER" and "5,000+ Happy Customers"** are still live in the same viewport
   and fail the same standard. Out of scope here; they undercut an honest buy box. Remove in the
   same build?
5. **Under-button lines.** One merged line (A), relocated into the selected card (B), or removed
   altogether given the October clutter call? The guarantee also has its own section lower down.
6. **Label size.** DESIGN.md says 0.72rem; `dr_type_size_spec.md` raised labels to 0.85rem; the buy
   box uses 12.5px. Which is law, and should DESIGN.md be updated to match?
7. **Spacing rule.** DESIGN.md says 8 / 16 / 32px; the Shrine quirk says steps of 3, and the custom
   CSS follows the latter (9 / 12 / 15 / 18). Does steps-of-3 apply to custom CSS, or only to Shrine
   margin settings?
8. **COMPONENTS.md corrections.** Line 8 specifies `#FBF1E5` text on rose (2.71:1, fails) against
   DESIGN.md's ink (5.95:1, what is live). Approve fixing the doc, and adding to §3: visible colour
   name, 44px target, swatch edge, focus distinct from selection, sold-out cue, plus a radio-card and
   a badge entry?
9. **Per-unit rounding.** `$18.745` — show "$18.74 each" (never overstated; recommended) or
   "$18.75 each"?
10. **Spelling and French.** "Color" or "Colour" for the en-CA storefront? And should the buy-box
    strings move to `locales/*.json` in the same build so fr-CA is not shown English labels?
11. **Dead native blocks.** Clean their values (recommended) — they cannot be deleted, because the
    custom box drives the native variant radios and `<product-form>`. OK to proceed on that basis?
12. **Screenshot 2 provenance.** The Grovo+ picker shown could not be found on their live site
    (live cards read "Subscribe & Save / Most popular" and "One Time Purchase"). Not a blocker, but
    if there is a URL for the exact page, the in-card benefits row can be checked properly.

## Not verified in this research

- No rendered screenshots were taken of the live PDP or of any competitor; measurements come from
  the CSS and live HTML, competitor findings from fetched page text.
- Order count (1) is from the 2026-10-27 audit, not re-queried. The automatic discount's active
  state is from the same audit plus the 2026-10-17 cart check.
- Focus-not-obscured (2.4.11) under the sticky bar, and Two-mode hit areas at 412px, need a browser.
- Quebec price-display rules; the full wording of Competition Act s.74.01(2)-(3).
- Proposal C's rendered result (per-unit pickers, `[price_each]` rounding) — read from Liquid, not run.
