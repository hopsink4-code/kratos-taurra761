# Task: Upgrade the Taurra icon set from stroke-line icons to DUOTONE gradient-filled icons

## Context
snippets/taurra-icon.liquid currently renders stroke-based line SVGs (1.7px strokes, fill none).
Nadil: "they still look basic — want better looking, more complete icons." Upgrade the SAME 9 icon
drawings to a premium duotone style. Keep the same snippet structure and case mappings.

## New design language (strict)
- viewBox "0 0 24 24", rendered at 1em (existing scaling intact)
- **Duotone construction, two layers per icon:**
  1. BASE layer: the main silhouette — filled with the gold gradient. Use a `<linearGradient>`
     defined ONCE per SVG: id must be unique per icon instance (append the icon name to the
     gradient id, e.g. `tg-waterdrop`, to avoid duplicate-id collisions when 9 icons render
     on one page). Gradient: #E3B341 → #B9821F, 135deg.
  2. DETAIL layer: negative-space/inner details cut out of the silhouette in the page background
     color. Since section bg is #FAF7F2, use fill="#FAF7F2" for cut-out shapes (do NOT use
     currentColor for these). This creates the "carved" premium look.
  3. Small ACCENT details (a check, a spark, motion arcs) can use a deep onyx-brown #4A3F2A
     stroke 1.6 rounded for a two-tone contrast.
- Soft depth: add a subtle darker inner shadow via a second path at 12% black opacity where the
  form needs it (keep minimal — 1 per icon max)
- Keep drawings recognizable and clean at 20-28px. Test mentally at small size: strong silhouette first.

## The 9 icons (same concepts as before, now filled)
1. water_drop → filled droplet, carved check inside
2. do_not_disturb_on → filled circle, carved slash + carved dots
3. timer → filled stopwatch body, carved face marks, onyx accent hand + motion arcs
4. exfoliation/scrubber → filled rounded-oval scrubber tilted, carved chevron rows
5. hook → filled J-hook, carved highlight, 2 small accent drops (onyx outline)
6. infinity → filled infinity loop with carved center crossing, tiny sparkle accent
7. shield-check → filled shield, carved check
8. magnifier-check → filled lens ring + handle, carved check in lens
9. truck → filled truck silhouette, carved window + wheel circles

## Implementation rules
- Edit snippets/taurra-icon.liquid in place (same case names, same fallback to material-icon)
- width/height 1em preserved so icon_scale keeps working
- All inline, no external refs. Escaping valid Liquid.
- Theme check: ZERO new offenses vs 222 baseline
- Commit locally, do NOT push. Report files + icons + theme check delta.
