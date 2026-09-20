# Task: Fix mobile hero typography + spacing after Hero Pro stack (Nadil: "does not look good, use the same fonts and style, make sure everything fits")

## Problems (from live mobile 412px inspection of taurra.store homepage hero)
1. **Font chaos**: badge, stars-text, checks, guarantee render in a different
   font than the rest of the page. Everything must use the THEME fonts: headings
   use var(--font-heading-family), body uses var(--font-body-family) — the new
   pseudo-element/rule content must explicitly inherit/declare these theme vars,
   NOT default system sans.
2. **Guarantee line is cut off** at the bottom of the hero — the mobile hero
   height (templates/index.json taurra_hero_v2 settings: min_mobile_height_type
   "pixels", mobile_pixels_height 600) no longer fits the taller content stack.
   Fix: raise mobile_pixels_height to ~780 AND/OR tighten vertical spacing so all
   content (badge, heading, description, stars, checks, CTA, guarantee) fits with
   breathing room. Desktop: verify nothing overflows at 100vh/adapt.
3. **Cramped spacing**: badge margin-bottom, stars margin, checks word-spacing,
   guarantee margin — tune so the stack has consistent rhythm (12-16px between
   rows). Badge sits too close to screen edge on mobile.
4. **Contrast**: body copy rgba ~0.75 over the tile image is weak — bump the new
   elements' text color to rgba(250,247,242,0.95) / solid where needed, and add a
   subtle text-shadow (0 1px 12px rgba(38,36,31,0.35)) to the new elements for
   readability over the image.

## Required changes
- `assets/base.css`: ONLY the TAURRA HERO PRO CONTENT block — rework it so:
  - every element explicitly sets `font-family: var(--font-body-family)` (badge
    may use the heading var for weight)
  - consistent sizes: badge 11px/700, stars 14px, rating text 13px, checks 13px,
    guarantee 12px
  - margins tuned to the rhythm above; mobile-specific overrides inside the
    existing mobile media query
  - keep ALL styling scoped under `[id*="taurra_hero_v2"]` (do not leak)
- `templates/index.json`: taurra_hero_v2 settings — bump mobile_pixels_height as
  needed (and only that, plus min_desktop/mobile types if required)
- Do NOT touch: heading rendering, CTA button styling, transparent header, the
  zellige image, config/settings_data.json (license).

## Verify criteria (report against)
- Desktop 1440x900: all stack elements visible, headline hierarchy clean, fonts
  match the rest of the page.
- Mobile 412x915: guarantee line FULLY visible, nothing cut off, content
  centered, scrollWidth === 412, no cramped edges.
- `shopify theme check`: zero new offenses in touched files.

## Rules
- Edit ONLY assets/base.css (the hero-pro content block) and templates/index.json
  hero settings. Commit locally, do NOT push. Never touch settings_data.json
  animations_type.
- Report: exact changes + theme-check result.
