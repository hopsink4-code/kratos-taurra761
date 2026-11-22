# Spec: Slanted "BLACK FRIDAY" sticker badge on PDP urgency widget

## File to edit
`snippets/taurra-urgency-widget.liquid` ONLY (contains both the markup and the `<style>` block inside `.tbb__foot`; do not touch `taurra-buybox.liquid` call site).

## Current state (verified live)
The widget root is `.tuw` (class `tuw is-in`), a rounded card (18px radius) with:
- `.tuw__top` — "BLACK FRIDAY SALE" label + live countdown
- `.tuw__bar` / `.tuw__fill` — progress bar with "98% SOLD" baked into the rose (#D97B5A) fill
- `.tuw__note` — "Selling out fast — quantities are limited."

Nadil's feedback: the widget "looks good but basic" — add a slanted sticker-style badge reading "BLACK FRIDAY" in BLACK, positioned at the top-left corner, overlapping the rounded corner (classic sale-sticker look), per Shrine Pro's badge quirk (badges are absolute-positioned only).

## What to add
A new element, e.g. `<span class="tuw__badge">Black Friday</span>` (or BLACK FRIDAY all-caps — match existing label casing/weight for consistency), inserted as the FIRST child of `.tuw` in the markup.

### CSS requirements
- `position: absolute` (required — Shrine badge quirk), anchored to the top-left corner of `.tuw`, e.g. `top: -10px; left: -10px;` so it overlaps/hangs off the rounded corner like a sticker.
- `transform: rotate(-8deg);` (slanted sticker look). Keep rotation subtle, -6deg to -10deg range — do not overdo it.
- Background: solid black `#1F1410` (brand ink, NOT pure #000 — stay on-brand) or pure black if ink reads too brown on the beige card; prefer ink `#1F1410` first for brand consistency, use judgement if contrast is weak against the sandstone card.
- Text: white or sand `#F5E6D8`, bold, uppercase, small letter-spacing (match `.tuw__label` tracking: `letter-spacing: .12em`), font-size ~11-12px, `font-weight: 700`.
- Padding: ~6px 14px. `border-radius: 4px` (small — sticker/ribbon look, NOT a pill — do not reuse the 17px/22px pill radius used elsewhere in the widget/footer).
- Add a subtle `box-shadow: 0 2px 6px rgba(31,20,16,0.25);` for the "sticker popping off the card" depth effect (matches what a reference sticker-style badge screenshot showed).
- `.tuw` needs `position: relative;` if not already set (it currently is not — add it) so the absolute badge anchors correctly to the card, not the page.
- `z-index` high enough to sit above `.tuw` border/background (e.g. `z-index: 2`).
- Must not get clipped — check `.tuw` for `overflow: hidden` (it does NOT have this currently; `.tuw__bar` does, but that's a separate element, confirm the badge's negative-offset corners are NOT inside an overflow:hidden ancestor).
- Respect `prefers-reduced-motion` block already present — this badge has no animation, so no extra work needed there, but do not break the existing reduced-motion rules below it.

## Shrine Pro theme constraints (hard rules — do not violate)
- Badge block pattern: absolute positioning only — confirmed compatible with this ask.
- Margin/offset values in steps of 3 where used for margins specifically (the badge's own negative top/left offsets for sticker placement are positioning offsets, not margin utility values — use judgement, but if using actual `margin` properties keep them in steps of 3).
- Block/element class names max 25 characters — `tuw__badge` is fine (10 chars).
- NEVER touch `config/settings_data.json` `current.animations_type` (Shrine license token) — unrelated to this task, just confirming no accidental edits.
- Do not change the live countdown logic, the fill bar, the 98% value, or the note text — this is purely an additive badge element.

## Verification required before calling this done
1. `shopify theme check` in repo root — current baseline is 217 offenses (68 errors, 149 warnings). Confirm ZERO new offenses introduced in `taurra-urgency-widget.liquid`.
2. Confirm JSON files (if any touched) stay valid — n/a here, this is a liquid/CSS-only snippet.
3. Commit with a clear message describing what changed and why.

## Out of scope
Do not touch other files. Do not edit `templates/product.json` (disabled blocks, not live). Do not touch footer, accordion, or any other section.
