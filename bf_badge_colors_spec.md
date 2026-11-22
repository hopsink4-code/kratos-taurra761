# Spec: Urgency widget badge/label color rework (round 2)

## File to edit
`snippets/taurra-urgency-widget.liquid` ONLY (same file as the previous badge build, commit 7180aa5). Do not touch any other file.

## Current live state (verified)
- `.tuw__badge` — slanted sticker badge, top-left corner of `.tuw` card, text "Black Friday", black/ink background `#1F1410`, text color sand `#F5E6D8` (white-ish), rotate(-8deg), 4px radius.
- `.tuw__label` — "Black Friday Sale" text inside `.tuw__top`, currently colored brand rose `var(--dr-rose, #D97B5A)`.
- Fill bar `.tuw__fill` stays brand rose `#D97B5A` with "98% SOLD" in sand — UNCHANGED, out of scope.

## Three changes required (Nadil-approved, exact)
1. **Badge text**: change from "Black Friday" to "Early Sale" (render as `EARLY SALE` visually via the existing `text-transform: uppercase` — keep markup as "Early Sale", CSS already uppercases it, same pattern as current "Black Friday").
2. **Badge text color**: change from sand `#F5E6D8` to orange `#EA580C` (vivid classic orange, NOT brand rose — Nadil explicitly wants a more saturated literal orange here, distinct from the rose used elsewhere). Badge background stays black/ink `#1F1410` — unchanged.
3. **`.tuw__label` ("Black Friday Sale") text color**: change from brand rose `var(--dr-rose, #D97B5A)` to black/ink `#1F1410` (reuse `var(--dr-ink, #1F1410)` token already used elsewhere in this file for consistency).

## Do NOT change
- Badge position (top-left, -10px/-10px offsets), rotation (-8deg), border-radius (4px), box-shadow, font-size/weight/letter-spacing, background color (stays black/ink).
- The countdown digits, countdown color, fill bar, 98% SOLD text/color, note text/color.
- `aria-label="Black Friday sale"` on the `.tuw` root — leave as is unless it visibly conflicts; if changing it improves accessibility accuracy given the badge now says "Early Sale", you may update it to something accurate, but this is optional and secondary to the 3 required changes above.
- `config/settings_data.json` `current.animations_type` (license token) — never touch.

## Verification required before calling this done
1. `shopify theme check` in repo root — current baseline is 217 offenses (68 errors, 149 warnings), confirmed matching after the previous badge build. Confirm ZERO new offenses in `taurra-urgency-widget.liquid` after this change too.
2. Commit with a clear message describing exactly what changed and why (badge copy + 2 color swaps, Nadil's explicit direction).

## Out of scope
Nothing else in this file or any other file should change.
