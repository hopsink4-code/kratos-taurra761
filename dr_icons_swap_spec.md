# TASK: Swap gold 3D icons → Desert Rose matte icon set (after dr_phase2_spec completes)

## New icons (already uploaded to Shopify Files)
- droplet (Anti-Mold / lather) https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-droplet.png?v=1792096095
- stopwatch (30 Sec / rinse) https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-stopwatch.png?v=1792096095
- infinity (Years of use) https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-infinity.png?v=1792096096
- truck (shipping) https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-truck.png?v=1792096097
- hook (rinse and hang) https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-hook.png?v=1792096097
- scrubber (pressure/technique) https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr-scrubber.png?v=1792096098

## What to do
1. Find EVERY gold 3D glossy icon image in the theme: grep sections/templates for the
   old gold icon CDN URLs (files named like *icon*, *gold*, or referenced image_url
   settings in taurra-benefits-pro blocks f_*, the statsbar/benefit cards
   (Anti-Mold/30 Sec/Years/1-3 Days), the ritual tips (water_drop/cleaning_services/
   dry currently Material glyphs — if those render as gold images, swap to the new
   matte set: droplet/scrubber/hook), homepage trust bar + timeline icons.
2. Map replacements by MEANING, not position:
   - droplet-check/mold/water-drop → droplet
   - stopwatch/30-sec/rinse-timer → stopwatch
   - infinity/years/longevity → infinity
   - truck/shipping/delivery → truck
   - hook/hang → hook
   - scrubber/chevron pad/pressure → scrubber
   Leave genuinely different concepts (star, headset, house from the ticker — those are
   the WHITE ticker icons, do not touch) untouched.
3. Read-modify-write the affected templates/settings via themeFilesUpsert. Update
   settings image_url fields; do not restructure sections.
4. Icon display size: keep the existing slot sizes; new PNGs are square with
   transparency — if a slot expects non-square, contain-fit via CSS (object-fit) in a
   scoped class; never distort.

## Also in the same pass
- The black line-art benefit chips under the gallery (Anti-Mold, Non-Porous, Rinses
  Clean, Gentle Exfoliation, Hangs to Dry, Lasts Years) stay line-art, but if their
  stroke color is pure black (#000), restyle strokes to ink #1A1714/#1F1410 so they
  harmonize with the Desert Rose ink token. Do NOT change shapes or boldness
  (Nadil: bold thick lines, keep readable at small size).

## Verify + commit
- Live check PDP + homepage at 1440/412: no gold icons remain anywhere except
  deliberate artwork (moneyback medal is artwork — LEAVE), stars gold (leave),
  gold 3D icons in header/trust/timeline — swap those too if they are the glossy set.
- scrollWidth === innerWidth all four combos; screenshots
  /private/tmp/dr_icons_pdp.png + /tmp/dr_icons_home.png.
- Commit: "Desert Rose icon set swap: matte icons replace gold 3D set".
