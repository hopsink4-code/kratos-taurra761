# Task: Fix page-level horizontal overflow caused by taurra-comparison-pro on mobile

## Problem (measured live, must be fixed exactly)
On https://taurra.store/products/silicone-body-scrubber-taurra at 412px viewport,
`document.documentElement.scrollWidth` = 1237 (must equal 412). The
`taurra_cmp_pro` section (sections/taurra-comparison-pro.liquid) pushes the page
wide on mobile. The testimonials section is fine.

## Required end state (verify with these exact criteria)
At 412px viewport on the live product page:
- `document.documentElement.scrollWidth === 412` (±2)
- The comparison card still shows the "Feature" + "The Polish" columns pinned, and the competitor columns scroll HORIZONTALLY INSIDE the card's own scroll container (user can swipe the table within its box)
- The sticky label column still works while that inner scroll happens
- Desktop (>=990px) unchanged: all 4 columns visible, no inner scroll needed

## Likely causes (diagnose in the file, don't guess)
- The `.tcp--*` section or card wrapper lacks `overflow: hidden` at the SECTION level, so the inner `overflow-x: auto` scroll container's content (min-width table) still expands the parent chain. Remember Shrine wraps every section in generated `-padding` divs.
- The sticky columns (`position: sticky; left: ...`) inside an `overflow-x: auto` container are fine ONLY if every ancestor between the scroll container and `.shopify-section` allows it; check for `display: grid/flex` ancestors or missing `min-width: 0` that break the scroll containment chain.
- A `width: max-content` or `min-width` on the table/card may be escaping the container.

## Fix rules
- Edit ONLY `sections/taurra-comparison-pro.liquid`.
- The fix must hold for BOTH the 3-column default config and configs with 1-2 extra header columns (sticky label + sticky us + scrolling extras).
- Do not break: sticky columns, clay highlight, check/cross rendering, desktop layout.
- Run `shopify theme check` — zero new offenses in this file.
- Do NOT push to Shopify. Commit locally.

## Report
Exact CSS changes, why the containment chain was broken, theme-check result.
