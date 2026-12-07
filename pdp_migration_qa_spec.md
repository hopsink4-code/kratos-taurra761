# Spec: Insert redesign hero section into real PDP template (QA theme test)

## Goal
On theme `gid://shopify/OnlineStoreTheme/196852842866` (QA copy, NOT live), insert the
existing `taurra-redesign-preview` section at the TOP of `templates/product.json`'s
`order` array, ABOVE `taurra_pdp_color_lock` and `main`. Do not modify the section's
own liquid file. Do not modify `main` (the real buy-box/variant-picker/add-to-cart
block) in any way — it must render byte-identical to how it renders today, just
further down the page.

## Exact change
1. Fetch `templates/product.json` from theme 196852842866 (REST GET,
   `?asset%5Bkey%5D=templates%2Fproduct.json`, URL-encode the brackets).
2. In the `sections` map, add a new entry:
   ```json
   "taurra_redesign_hero": {
     "type": "taurra-redesign-preview",
     "settings": {}
   }
   ```
3. In `order`, insert `"taurra_redesign_hero"` as the FIRST entry (before
   `taurra_pdp_color_lock`).
4. Leave every other section/order entry completely untouched.
5. PUT the modified JSON back to theme 196852842866 (body-only, no query-string key —
   see theme-file-push-api.md pitfall).

## Verification (must pass before reporting done)
1. REST GET the pushed file back, confirm byte-exact match to what was sent.
2. Fetch the QA theme's PREVIEW URL for the real product
   (`https://meks3s-ff.myshopify.com/products/silicone-body-scrubber-taurra?preview_theme_id=196852842866`)
   via browser_exec, confirm:
   - The redesign hero renders at the top (check for a distinctive class like `.trp-hero`
     or similar — grep the section file for its top-level wrapper class first).
   - Scrolling down reaches the ORIGINAL native buy box (variant picker, price, Add to
     Cart / Buy it Now buttons) completely unchanged.
   - Click a variant option (e.g. a color swatch), confirm the price/selection updates.
   - Click "Add to cart", confirm `/cart.js` reflects the item added (fetch `/cart.js`
     via the browser session and check `item_count` increased).
   - Confirm NO JS console errors on page load.
3. Run `shopify theme check` against the local repo copy (no local file changed by this
   task since this is a template-structure-only edit, not a liquid/CSS edit — confirm
   this via `git status --short` showing nothing, per the "content-only changes are
   git-invisible" rule).

## Report back
State explicitly: did Add to Cart work on the QA theme, did the cart item count
increase, and the exact preview URL used for the check.
