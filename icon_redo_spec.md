# Task: Redo 5 Taurra bathroom-product icons as clean inline SVG

## Why this task exists
A previous pass hand-coded these icons from text descriptions of the reference
images instead of actually tracing them, and later from raw `cv2.findContours`
pixel output. Both produced icons the user rejected as "look like shit" /
"looks nothing like the reference" — tangled overlapping shapes, broken/jittery
outlines, wrong colors. Your job: actually look at the reference images with
your Read tool (vision-capable) and redraw clean, correct SVG paths that match
them, not guessed or jittery-traced geometry.

## Reference images (READ THESE FIRST with your vision-capable Read tool)
1. `/Users/nadilperera/Taurra/Brand/icons/icon-refs/other4-v5-simplified.png`
   — 4 icons left to right: **loofah, mesh pouf, washcloth, konjac sponge**.
   Flat sandstone/tan fill, dark brown line art, moderate complexity (already
   simplified/approved by Nadil — don't add more detail than what's there).
2. `/Users/nadilperera/Taurra/Brand/icons/icon-refs/polish-1to1-v2.png`
   — scrubber/polish icon, 1:1 trace of the real product photo. Squat rounded
   paddle shape, trapezoid hand-hole near top, herringbone/chevron texture,
   oval "taurra" wordmark badge in the center. Source color is orange/terracotta
   — **recolor the fill to `#ECA3B5`** (the genuine brand pink already used
   elsewhere in this codebase — grep for `ECA3B5` in `assets/cart-drawer_items.liquid`
   to confirm. Do NOT use `#D97B5A` for this icon — that token is actually
   orange/terracotta on screen despite being labeled "dusty-rose" in old notes).

## Target file
`snippets/taurra-animated-icon.liquid` — this file already has a `{%- case name -%}`
block with many icons. Find and REPLACE only the 5 blocks:
`{%- when 'loofah' -%}`, `{%- when 'mesh_pouf' -%}`, `{%- when 'washcloth' -%}`,
`{%- when 'konjac' -%}`, `{%- when 'polish_pill' -%}` (each is one `<svg>...</svg>`).
Do NOT touch any other icon block (droplet, stopwatch, infinity, truck, scrubber,
hook, handwash, antimold, nonporous, cart_plus, gift_box, fiber_cutaway) — those
are correct and already shipped.

## Hard requirements
- Inline hand-coded SVG (`<path>`, `<circle>`, etc.) inside the Liquid case block —
  NOT a raster `<img>`, NOT an auto-traced/autotraced path dump. Use smooth,
  clean bezier curves — no jagged/self-intersecting paths, no visual "tangle."
- Each icon is static (no `.tai-` animation classes) — these 5 are matte,
  no-motion icons per Nadil's standing rule. You do not need to add any CSS.
- Match the reference images' actual shapes 1:1 as closely as a clean hand-drawn
  SVG can: loofah = scalloped barrel/capsule with diagonal crosshatch texture;
  mesh pouf = clustered bean/petal shapes radiating from a center knot (no stray
  hang loop unless the reference clearly shows one — check the image); washcloth
  = folded rectangle/square shape with a visible second layer peeking out + a
  small tag/fold detail; konjac = irregular pebble/kidney shape with scattered dots.
  **Do not guess — actually look at the reference image pixels for each shape's
  proportions and layout before drawing.**
- Fill color for loofah/mesh_pouf/washcloth/konjac: `#D9C4A8` (tan), matching the
  reference's own fill. Stroke/outline: `#1F1410` (brand ink), stroke-width ~4-5
  in a 0-100 viewBox scale. Keep this consistent with other icons in the file.
- polish_pill fill: `#ECA3B5` (brand pink, confirmed above). Outline `#1F1410`.
- viewBox: use `0 0 100 <H>` where H matches each icon's natural aspect ratio
  (look at other icons in the file for the pattern, e.g. `viewBox="0 0 100 148.95"`).
- Shrine Pro quirks: badge blocks are absolute-positioned only (not relevant here,
  no badges in these icons). Block/class names max 25 chars. These are not an
  issue for plain SVG paths but keep class names like `tai--loofah` short.

## Verification before you report done
1. Run `shopify theme check` in this repo root. Baseline is ~217-222 pre-existing
   offenses across the whole theme. Your edit must add ZERO NEW offenses in
   `snippets/taurra-animated-icon.liquid`. Confirm the total offense count after
   your edit is not higher than before (or if it is, the new ones are not in
   this file).
2. Build a small local HTML file that renders all 5 new icons at actual
   deployment size (44-54px, matching how they render live) using the exact SVG
   markup you wrote, and take a screenshot (you can use a headless browser via
   Bash/Puppeteer if available, or just visually sanity-check the path math).
   If you cannot screenshot, at minimum re-read the SVG you wrote and manually
   verify viewBox proportions, path closure (every path should be a properly
   closed, non-self-intersecting loop), and that coordinates stay within the
   viewBox bounds.
3. Do NOT touch the Shopify Admin API, do NOT push to the live theme, do NOT
   commit to git. Just edit the local file. A human (Nadil, via @taurra-shop)
   will review your diff, verify it live, and push it themselves.

## Output
When done, print a summary of exactly what you changed per icon and why you
believe it now matches the reference (specific shape/proportion observations
from actually reading the reference image, not generic claims).
