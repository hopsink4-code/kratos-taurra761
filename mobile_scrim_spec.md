# Task: Mobile-only bottom scrim on homepage hero (readability fix)

## Context
Homepage hero (Shrine `slideshow-hero.liquid`, template index.json section `taurra_hero_v2`,
block `slide_main`). Desktop is fine. On MOBILE (<= 749px) the small hero text
(rating line, checkmark features, social pill, guarantee) sits over busy photo texture
and is hard to read. The hero currently has NO overlays on desktop and must stay that way.

## Goal (user-approved Option 1)
On MOBILE ONLY: add a bottom-anchored scrim so the lower part of the hero (where the
text stack sits) reads on clean solid bone, fading to transparent ~55% up the hero.
The top of the photo (badge + headline zone) stays untouched full-bleed photo.
DESKTOP UNCHANGED — the scrim must render only at <= 749px.

## Implementation (CSS-only, no liquid logic changes)
1. In `assets/base.css` (Taurra hero block, near the existing `.hero-pro-*` rules),
   add a rule scoped exactly like the neighboring hero rules:
   - Element: an overlay on the hero slide background, e.g.
     `[id*="taurra_hero_v2"] .hero-slide__background::after` with
     `content:""; position:absolute; inset:0; pointer-events:none;
     background:linear-gradient(to top, #FAF7F2 0%, #FAF7F2 30%, rgba(250,247,242,0) 60%);`
   - Wrap it in `@media (max-width: 749px) { ... }` so desktop is untouched.
2. Ensure `.hero-slide__background` has `position:relative` (or confirm the media
   wrapper is positioned — check the existing rules; Shrine's `.media` is positioned).
3. z-index: the scrim must sit above the background image but BELOW the text content
   (text is in `.hero-slide__content-container`, a separate stacking context — verify
   visually that the scrim doesn't cover text).
4. Run `shopify theme check` — zero NEW offenses in base.css vs baseline (~222).
5. Commit: "Mobile hero: bottom scrim for text readability (desktop untouched)".
6. Report the exact rule added and any positioning adjustments made.

## Do NOT
- No desktop rules (nothing at >749px)
- settings_data.json / animations_type / templates / liquid — untouched
- No color changes to text; no size changes
