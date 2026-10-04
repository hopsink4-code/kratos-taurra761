# Task: Bolder small text on the homepage hero (CSS-only)

## User request
Make the hero's smaller letters bolder so they read clearly against the photo:
- `.hero-pro-rating__text` ("4.9/5 — rated by early customers")
- `.hero-pro-check` feature texts ("Anti-mold by design", etc.)
- `.hero-pro-guarantee` ("30-Day Money-Back Guarantee")
- the social pill text (`.hero__social` — the "Loved by 5,000+ customers" span)

Target weight: 600 (semibold). Do NOT change the headline (already bold), the
"NOW ON SALE" badge, or any colors/sizes. If font-weight 600 renders thin because
the family lacks a 600 cut, use 700.

## Steps
1. In `assets/base.css` (Taurra hero block) add or bump font-weight for those four
   selectors, scoped like the existing hero rules (same scoping pattern as the
   neighboring `.hero-pro-*` rules). Keep specificity consistent with existing rules.
2. `shopify theme check` — zero NEW offenses in base.css vs baseline (~222).
3. Commit: "Hero small text semibold for photo-overlay readability".
4. Report the exact selectors changed.

## Do NOT
- settings_data.json / animations_type / templates / slideshow-hero.liquid — untouched
- No color or size changes
