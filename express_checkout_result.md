# Express checkout result

**Approach:** variant of A. Instead of un-hiding the theme's native form (hidden by `html.tbb-on`, tied to the sticky bar), `snippets/taurra-buybox.liquid` now renders its own small `{% form 'product' %}` (hidden `id` + `quantity`) with `{{ form | payment_button }}` under "Buy it now". `show_dynamic_checkout` left false in main-product settings (untouched). Custom ATC logic unchanged and still primary.

**Variant sync:** the hidden form's `id` is set to scrubber 1's variant (`state.c[0]`) on every render and a `change` event is dispatched so Shopify's button rebinds. Color switches update it.

**Two-set: NOT covered.** Two is a custom multi-line `/cart/add.js` (1 or 2 variants, discount applied automatically) and cannot be one native variant id. The wallet block is hidden when Two is selected; Two keeps ATC / Buy it now.

**Payment icons:** `shop.enabled_payment_types` rendered via `payment_type_svg_tag` under the free-shipping line (12 icons live). Admin API reports digital wallets enabled: Shop Pay, Apple Pay, Google Pay.

**Mobile/layout:** wallet min-height reserved (48px, 51px mobile), full-width, 10px radius, renders on load. Shopify's own button styling used.

**Checks:** Theme Check 68 errors + 148 warnings = 216 (baseline, no new). Pushed via Admin API to theme 193475608946. Live PDP HTML contains `shopify-payment-button` and `shopify-payment-button__button`, plus the icon row. settings_data.json untouched.

**Nadil must test on phone:** (1) switch color, confirm wallet checkout shows the chosen color; (2) switch One/Two, wallet hides on Two and returns on One; (3) tap Shop Pay / Apple Pay / Google Pay in a real wallet through to the payment sheet; (4) confirm no layout jump on load. Note: wallet buttons appear only on devices/browsers with a wallet; otherwise Shopify shows its generic button.
