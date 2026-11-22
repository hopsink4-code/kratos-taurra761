# TASK: Icon correction pass — replace cut-off batch icons with v2 individually-generated set

## Background
The previous icon swap used icons from a batch grid whose automated cropping cut them
(the customer noticed fragments/merges: truck appeared on "Gentle Exfoliation", a
hand-with-cloche on shipping, wavy-line slivers). A NEW set was generated ONE ICON PER
GENERATION and each passed visual QC — complete, matte Desert Rose style, transparent bg.

## New v2 icon URLs (uploaded to Shopify Files)
- droplet  https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-droplet.png?v=1792097627
- stopwatch https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-stopwatch.png?v=1792097628
- infinity https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-infinity.png?v=1792097628
- truck    https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-truck.png?v=1792097629
- hook     https://cdn.shopixfy placeholder-check: real URL below
- hook     https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-hook.png?v=1792097629
- scrubber https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-scrubber.png?v=1792097630
- handwash https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-handwash.png?v=1792097609
- soapbar  https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-soapbar.png?v=1792097610

(If any URL 404s, query Shopify Files for `taurra-dr2-<name>.png` and use the READY url.)

## What to do
1. Everywhere the FIRST swap placed taurra-dr-*.png (v1 batch) icons, replace with the
   matching taurra-dr2-*.png (v2) by name. Search templates + section settings for
   "taurra-dr-" references.
2. The ritual section card "WORKS WITH ANY WASH" uses a stock Material glyph
   (hand-with-bubbles): replace it with the handwash icon above. If another ritual card
   shows a stock glyph representing soap/wash, use soapbar.
3. AUDIT: scan the PDP + homepage + contact + collection for any remaining VISIBLE
   feature-card icons that are stock Material glyphs (thin generic line glyphs in
   benefit/benefit-chips/why/stat cards). Replace each with the closest matte icon from
   the set by meaning; if no match exists, leave it and REPORT it (do not improvise).
   EXCEPTIONS — leave untouched: accordion toggle glyphs (Nadil rule), search/cart/
   account/menu header icons, arrows/chevrons in sliders, form icons, the ticker's
   white custom icons, gold stars, money-back medal artwork, logo.
4. Keep display sizes; contain-fit; never distort.

## Verify + commit
- Live PDP + homepage at 1440×804 + 412×915: no cut-off icons; the four benefit cards
  (Anti-Mold Silicone / Gentle Exfoliation / Rinses in Seconds / Ships in 1-3 Days)
  each show ONE complete icon matching its heading meaning; scrollWidth === innerWidth.
- Screenshots: /private/tmp/dr2fix_benefit_desktop.png, dr2fix_pdp_icons.png.
- shopify theme check zero NEW offenses. Push via live read-modify-write only.
- Commit: "Icon correction: v2 one-per-generation matte set + handwash glyph replacement".
- Report: list of every slot changed (section, block, old->new), any stock glyphs left
  and why.
