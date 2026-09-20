# Task: Replace generic Material icons with a custom premium icon set in text-with-icon blocks

## Goal
Nadil: "the icons still look too simple and boring" — replace Google Material icons in the
buy-box benefit rows with a hand-crafted, consistent, premium icon set.

## Design language (strict — consistency is the whole point)
- Inline SVGs, viewBox "0 0 24 24", rendered at the block's current size
- Stroke-based: stroke="currentColor", stroke-width 1.7, stroke-linecap="round",
  stroke-linejoin="round", fill="none" (a couple of solid accent dots allowed at 0.9 opacity)
- Geometry drawn for OUR product (pink silicone scrubber: oval, chevron texture, grip pad, hook)
- currentColor so the existing gold (--icon-color: #C9A227) keeps working — do NOT hardcode colors

## Icons to draw (block type text-with-icon-new, snippet render 'material-icon')
The block renders icons via `{% render 'material-icon', icon: block.settings.icon_X, filled: ... %}`.
Create a new snippet `snippets/taurra-icon.liquid` with a case statement mapping icon names
to inline SVGs, then patch `blocks/text-with-icon-new.liquid` to render the custom snippet
INSTEAD of material-icon (keep material-icon as fallback for unknown names).

Mappings (icon setting value → drawing):
1. `water_drop` (Anti-Mold) → water droplet outline with a small "shield" check inside (anti-mold = protected)
2. `do_not_disturb_on` (No Bacteria) → circle with a diagonal slash + 3 tiny dots crossed out (bacteria killed)
3. `timer` (Rinses Clean) → stopwatch with motion arcs (fast rinse)
4. `brush` / any exfoliation icon (Gentle Exfoliation) → the scrubber oval seen at an angle with 4 chevron strokes on its face (it IS the product)
5. `anchor` / hook icon (Hangs to Dry) → shower hook (rounded J-hook) with 3 falling water drops below (dries itself)
6. `all_inclusive` / infinity (Lasts Years) → infinity loop with a small sparkle node at the crossing
7. `verified_user` / shield (30-Day Guarantee) → shield outline with "30" as small text? NO text — shield with a check
8. `checklist` / magnifier (Quality-Inspected) → magnifying glass with a check inside the lens
9. `local_shipping` (Ships in 1-3 Days) → minimal delivery truck, rounded, with 2 speed lines

## Also used in
The same snippet should be wired anywhere text-with-icon-new renders (benefit rows + trust badges
in the buy box). Do NOT touch other blocks this run.

## Rules
- Theme check: ZERO new offenses vs 222 baseline
- All SVGs inline (no external requests), attribute-escaped properly in Liquid
- Keep the block's existing icon_scale applying (wrap svg in the same span the material-icon used,
  or set width/height 1em so scaling still works)
- Commit locally with clear message; do NOT push (taurra-shop pushes)
- Report: files changed, icons drawn, theme check delta
