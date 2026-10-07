# Task: Fix cart drawer — minus at quantity 1 must remove the line item

## User-reported bug
In the cart drawer, "The Polish Duo — 2-Pack (Black + Pink)" is stuck at quantity 1.
Pressing the minus button does nothing (the line item stays; no removal happens).
There is no visible "remove" control either. The user cannot empty the cart.

## Expected behavior (Shopify standard)
- Quantity 1 + minus → the line item is REMOVED from the cart (AJAX /cart/change.js
  with quantity: 0), the drawer re-renders to the empty state
- Alternatively/additionally: a small "Remove" link under the item title that calls
  the same change endpoint

## Likely cause (investigate, don't assume)
The drawer's quantity stepper logic probably clamps minimum at 1 (common pattern)
without wiring the removal path, OR the Duo product's cart item properties/selling
plan enforces min-quantity. Check:
1. The cart drawer liquid/JS for the minus handler and its minimum clamp
2. Whether the recent sticky-ATC / bundle additions touched the cart quantity code
3. Whether the Duo variant has any min-quantity setting (product-level selling plan)

## Fix requirements
- Quantity 1 + minus removes the line via /cart/change.js (quantity: 0), then
  re-renders the drawer (Shrine's existing drawer refresh mechanism)
- Also add a subtle "Remove" text link under the item's variant line (small onyx
  text, brand styling) with the same behavior — belt and suspenders
- Must work for BOTH products (The Polish single and the Duo 2-Pack) and all variants
- No layout shifts; keep the stepper styling intact
- Test: add Duo → drawer → minus at qty 1 → line disappears, drawer shows empty
  state; add 2 units → minus → qty becomes 1; plus/minus 1→2→1→0 removal all work

## Steps
1. Find the cart drawer code (sections or snippets; grep for the stepper markup)
2. Implement + handle edge cases (line item keys, re-render)
3. shopify theme check — zero NEW offenses
4. Commit: "Cart drawer: minus at qty 1 removes line item + Remove link added"
5. Verify live on taurra.store with Playwright (add Duo, click minus, confirm empty
   cart) and report PASS/FAIL with the /cart.js state

## Do NOT
- settings_data.json / animations_type
- Any other cart behavior (free-shipping lines, trust rows stay)