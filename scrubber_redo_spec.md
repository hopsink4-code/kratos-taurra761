# Task: Rebuild ONLY the scrubber/polish_pill icon as clean inline SVG

## Context
You already rebuilt 5 icons in this file in a prior run (loofah, mesh_pouf,
washcloth, konjac, polish_pill), using headless-Chrome render + pixel-overlay
IoU scoring against reference crops. 4 of those 5 scored 0.80-0.87 IoU.
polish_pill scored 0.806 — the lowest of the batch. This run is a dedicated,
focused pass on ONLY that one icon to push it higher and double check the
pink color and badge legibility specifically, since this icon sits large
(58-74px, bigger than the other 4's ~44-54px) in a dark "Polish card" on the
product page and needs to hold up at that size.

## Reference image
`/Users/nadilperera/Taurra/Brand/icons/icon-refs/polish-1to1-v2.png`
— 1:1 trace of the real product photo. Squat rounded paddle shape, trapezoid
hand-hole near top, herringbone/chevron texture, oval "taurra" wordmark badge
in the center. Source color in the reference is orange/terracotta — the fill
MUST be recolored to `#ECA3B5` (confirmed genuine brand pink, used elsewhere
in `assets/cart-drawer_items.liquid`). Do NOT use `#D97B5A` — that token is
actually orange/terracotta on screen despite being labeled "dusty-rose" in
old brand notes.

## Target file
`snippets/taurra-animated-icon.liquid` — find the ONE block
`{%- when 'polish_pill' -%} ... <svg>...</svg>` and replace only that block's
SVG content. Do NOT touch any other `{%- when -%}` block in this file
(loofah, mesh_pouf, washcloth, konjac, droplet, stopwatch, infinity, truck,
scrubber, hook, handwash, antimold, nonporous, cart_plus, gift_box,
fiber_cutaway) — all of those are correct and already shipped, byte-identical
required.

## Method (same rigor as your prior run, use it again)
1. Read the reference image with your vision-capable Read tool.
2. Crop just the scrubber region, grid it, read pixel positions for the
   silhouette, the hand-hole cutout, the chevron texture lines, and the oval
   badge + "taurra" wordmark.
3. Write Python that generates SVG path `d` strings from measured anchor
   points (smooth cubic beziers — no raw cv2.findContours pixel dumps, no
   jagged/self-intersecting paths).
4. Render your SVG in headless Chrome at actual deployment sizes: 58px
   (homepage Problem-section "Polish card", the larger use) AND 44-54px
   (if it's reused smaller elsewhere — check the file for other `polish_pill`
   render calls first).
5. Overlay your render against the reference crop, compute IoU, iterate
   parameters until the match beats 0.806 (the prior score). Report the
   final IoU number — do not claim done without it.
6. Specifically verify at zoomed-in resolution: is the fill genuinely pink
   (not orange/tan)? Is "taurra" legible inside the badge at 58px? Is the
   hand-hole a true cutout (background shows through, not just an outline)?

## Hard requirements
- Inline hand-coded SVG (`<path>` etc.), fill `#ECA3B5`, stroke `#1F1410`.
- viewBox `0 0 100 <H>` matching natural aspect ratio (prior version used
  `0 0 100 129.16` — you can keep or refine this).
- class name `tai--polish-pill` (already used, keep it, ≤25 chars).
- No animation classes — this is a static/matte icon.

## Verification before you report done
1. `shopify theme check` in this repo root — baseline ~217-222 offenses.
   Your edit must add ZERO NEW offenses. Confirm total count unchanged.
2. Print the final IoU score vs the 0.806 baseline.
3. Do NOT touch the Shopify Admin API, do NOT push to the live theme, do NOT
   commit to git. Just edit the local file. A human (Nadil, via @taurra-shop)
   will review your diff, verify it live, and push it themselves.

## Output
Print exactly what changed, the final IoU score, and your own honest
assessment of whether this is actually better than the 0.806 prior version
or just different.
