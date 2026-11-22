# Task: express checkout (Shop Pay / Apple Pay / Google Pay) + payment icons in the Taurra buy box

The Polish PDP, theme id 193475608946 (live). The custom buy box lives in
`snippets/taurra-buybox.liquid` + `assets/taurra-buybox.css`. It currently renders a custom
form and the theme's native product form is hidden in the DOM — so
`{{ form | payment_button }}` never renders and the live page has no `shopify-payment-button`.
Audit fix #2. show_dynamic_checkout is false in the main-product settings.

Goal: give mobile buyers a one-tap wallet checkout without losing the custom set selector.

## Requirements
1. **Render the dynamic checkout button for the SELECTED variant** inside the buy box area:
   - Approach A (preferred): un-hide the theme's native product `product-form` form element
     inside the buy box region and render `{% if settings.show_dynamic_checkout %}{{ form |
     payment_button }}{% endif %}` there, styled to match the buy box (or flip
     show_dynamic_checkout true in main-product settings if that's cleaner).
   - The wallet button must update when the shopper switches variant color AND when they
     switch the set selector (One vs Two — the Two set maps to the Duo/2-pack offering in the
     buy box logic; if the wallet button can only bind to the main product form's variant,
     ensure switching set updates the hidden form's variant id so the wallet checkout checks
     out the right item).
   - Verify with the codebase how the set selector writes its selection (it likely posts a
     custom cart add). If Two-set selection cannot be represented in the native form variant
     id, then show the wallet button ONLY for the One-set state and hide it when Two is
     selected (Two keeps its existing custom flow) — and say so plainly in the result file.
   - Never break the existing ATC flow: keep the custom ATC as the primary button. The
     wallet button(s) render below it, styled per Desert Rose (flat, ink or card background,
     no gradients). Shopify's own wallet button styling may be used as-is if overriding
     breaks it.
2. **Payment icons**: render Shopify's `shopify`-provided payment icons (or the theme's
   payment-icon snippet if it has one) in a small row directly under the guarantee line /
   above the fold of the buy box: Visa, Mastercard, Amex, PayPal, Shop Pay, Apple Pay,
   Google Pay — whatever the shop actually has enabled (check settings via API:
   `payment_settings`/enabled card brands; do not invent providers). Small, muted, on-brand.
3. **Mobile**: wallet buttons full-width, stacked under ATC, thumb-friendly. No layout shift
   (reserve the space; the buttons render on page load, not lazily).
4. Do not touch: ATC logic, guarantee badge, price row, set selector markup beyond the
   minimal sync needed, other sections, config/settings_data.json (animations_type).
5. Shrine quirks + Theme Check zero new offenses vs 216 baseline. Margins steps of 3.
6. Push via Admin API (2026-01, token in $SHOPIFY_ACCESS_TOKEN). Commit locally starting
   "Express checkout:". No remote push.

## Verify & report
- Fetch the live PDP; confirm `.shopify-payment-button` (or `shopify-payment-button__button`)
  renders in the HTML and payment icons are present.
- State clearly in express_checkout_result.md: which approach you took, whether the wallet
  button covers the Two-set selection or only One-set, and what Nadil must test on his phone
  (switch color, switch set, tap Apple Pay/Shop Pay in a real wallet).
