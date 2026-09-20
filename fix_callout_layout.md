# Task: Fix MANSCAPED callout layout — vertical overflow, callouts clipped at edges

## Problem (from Nadil's screenshot, live at 1440px)
The 4 feature callouts overflow the section container:
1. "Grip Pad" and "Bristle Edges" (bottom two) circular images clipped at the bottom
2. "Chevron Texture" description truncated
3. Left edges of callouts slightly clipped
4. The section is too tall — content extends past the container boundary

## Root cause (likely)
The callouts use absolute positioning with fixed offsets around a centered
product image. The bottom callouts are positioned too low (large top-offset),
pushing them past the container's height. The container probably has a fixed
height or the callouts use absolute positioning without the parent growing to fit.

## Required fix (in sections/taurra-benefits-pro.liquid)
1. **Ensure the container grows to fit all callouts** — if using absolute
   positioning, the parent must have an explicit min-height that accommodates
   the lowest callout (or switch to a layout that doesn't need explicit height,
   like CSS grid with the product image in a center cell and callouts in
   surrounding cells).
2. **Reduce the vertical spread** — bring the bottom callouts closer to center
   so everything fits within a reasonable container height (~700px max).
3. **Add horizontal padding** — give the callouts enough room from the edges
   (min 20px from the section boundary) so circular images don't clip at the
   left/right.
4. **Verify descriptions don't truncate** — either give more room for text or
   shorten the copy to fit the available space.

## Suggested approach
Switch from absolute positioning to a **CSS grid layout**:
- Grid: 3 columns × 3 rows
- Row 1: [callout 1] [product image top] [callout 2]
- Row 2: [empty] [product image continues] [empty]
- Row 3: [callout 3] [product image bottom] [callout 4]
- The product image spans rows 1-3 in column 2
- Callouts sit naturally in columns 1 and 3
- Connecting lines via ::after extending from each callout toward the center
- The grid auto-sizes to fit all content — no fixed heights, no absolute
  positioning, no clipping

This approach is inherently responsive and won't clip regardless of content length.

## Verify criteria
At 1440px: all 4 callouts fully visible (circular image + title + description),
connecting lines visible, no clipping at any edge, product image centered.
At 412px: mobile 2×2 grid stacks cleanly, no overflow.

## Rules
- Edit ONLY sections/taurra-benefits-pro.liquid
- theme check: zero new offenses
- Commit locally, do NOT push

## Report
The layout approach used, exact CSS changes, theme check result.
