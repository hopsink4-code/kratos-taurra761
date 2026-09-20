# Task: Fix page overflow in taurra-testimonials-pro carousel

## Problem (measured live at 412px viewport on the live PDP)
`document.documentElement.scrollWidth` = 1237 (must be 412). Offenders are ALL
`.ttp__*` elements inside `sections/taurra-testimonials-pro.liquid`: the card
carousel track (`.ttp__track` or equivalent flex container) does NOT have
`overflow-x: auto`, so cards 2-4 sit off-screen at x=1221-1603 and stretch the
whole page. The track uses scroll-snap but scroll-snap does nothing without
overflow scrolling on the track.

## Required fix
- The carousel track element (the flex container holding the figure cards) must
  get `overflow-x: auto` + `overflow-y: hidden`, `-webkit-overflow-scrolling: touch`,
  plus keep the existing `scroll-snap-type: x mandatory`.
- Also ensure the section wrapper has `overflow: hidden` (or `clip`) as a second
  containment layer so nothing can escape even after theme-editor re-renders.
- Guard the chain: the `.shopify-section` inner wrappers may need `min-width: 0`
  if they're flex/grid children — diagnose the actual live DOM chain if needed.
- Keep the arrow JS working (it scrollBy()s the track — that still works with
  overflow-x: auto; verify the disabled-at-ends logic still references the track).
- Desktop layout must remain unchanged (3 cards visible, arrows scroll).

## Verify criteria (I will run these on live)
At 412px: documentElement.scrollWidth === 412 (±2). At 990px: unchanged layout.

## Rules
- Edit ONLY `sections/taurra-testimonials-pro.liquid`.
- `shopify theme check`: zero new offenses.
- Commit locally, do NOT push.

## Report
Exact rule changes + theme-check result.
