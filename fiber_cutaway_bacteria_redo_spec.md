# Task: Rebuild the fiber_cutaway icon's bacteria/virus shapes as clean inline SVG

## Context
A new reference image was delivered by @taurra-ads via Kie.ai (nano-banana-pro model):
`/Users/nadilperera/Taurra/Brand/icons/icon-refs/fiber_cutaway_v1.png` (4096x4096 PNG).

This image shows the EXACT bacteria/virus shapes Nadil wants inside the fiber_cutaway icon,
replacing the plain dark dots currently used in that icon. It depicts, inside a circular frame:
- 3 spiky coronavirus-style spheres with club-shaped surface projections and internal hook-like
  markings (colors: vivid red, pinkish-mauve/light purple, deep maroon)
- 2 elongated rod-shaped bacteria (bacilli) each with 3-4 whip-like flagella trailing from one end
  (colors: muted olive green, warm golden brown/tan)
- ~15-20 small plain circular dots scattered in the gaps (muted purplish-grey/dusty rose)
- Plain light beige/cream background, dark brown circular outline, no text/labels

IMPORTANT BRAND EXCEPTION (explicitly approved by Nadil for this one icon only): normally Taurra
icons use a strict single-accent palette (sandstone/rose/ink earth tones, no other hues). For
THIS icon's bacteria/virus shapes specifically, Nadil approved breaking that rule and using full,
vivid color like a biology textbook illustration — red, mauve, maroon, olive green, golden brown,
dusty rose, as shown in the reference. Do NOT desaturate or force these into brand earth tones.
The surrounding fiber-weave strands and the icon's outer circle/frame should stay in the existing
brand palette (that part is NOT changing) — only the bacteria/virus shapes themselves get full
color.

## Target file
`/Users/nadilperera/Taurra/Website/shrine-work/snippets/taurra-animated-icon.liquid`

Find the `{%- when 'fiber_cutaway' -%}` block. It currently contains:
- An outer circle outline
- A woven fiber network (tangled over-under crossing strands) — KEEP THIS AS-IS, do not touch
  the weave geometry, it was already Fable-verified at IoU 0.871 in a prior pass
- Plain dark dots scattered in the open spaces representing trapped bacteria — REPLACE THESE

Your job: replace ONLY the plain-dot bacteria markers with small SVG versions of the 5 distinct
organism types from the reference image (3 spiky virus spheres + 2 flagella rods), scaled down
to read clearly as tiny icon-scale shapes (the whole icon renders around 58-74px in production,
same deployment context as the other icons in this file), plus keep a handful of small plain dots
too if there isn't room for all 5 distinct shapes at that scale — use your judgment on composition,
but prioritize at least 2-3 of the distinct shapes being recognizable, not just a wash of blobs.

Do NOT touch any other `{%- when -%}` block in the file (loofah, mesh_pouf, washcloth, konjac,
polish_pill are all done and verified — leave them alone).

## Method (same as prior successful passes in this file)
1. Read the reference image at `/Users/nadilperera/Taurra/Brand/icons/icon-refs/fiber_cutaway_v1.png`
2. Measure real proportions/positions of each organism type in the reference
3. Hand-draw clean, smooth SVG paths/shapes for each organism (do NOT dump raw contour/pixel
   points as bezier curves — that produces jagged garbage, as was learned the hard way on this
   project before). Smooth, simplified, deliberate curves only.
4. Render your SVG in headless Chrome, crop to just the bacteria-shape region, overlay against a
   matching crop of the reference image, compute IoU (intersection-over-union) on shape/color
   placement, and iterate until you hit at least 0.75 IoU — ideally in the 0.80-0.87 range achieved
   on this project's other icons.
5. Also render at actual deployment size (58px and also 74px, matching the two size contexts used
   elsewhere in this file) and confirm the shapes are still legible, not mush, at that tiny size.
   If full detail doesn't survive at 58px, simplify (e.g. drop internal hook-markings on the virus
   spheres, keep just the spiky silhouette + color) rather than keeping detail that turns to noise.
6. Save your render comparison images to `/tmp/iconwork/` (same location as before) so they can be
   independently reviewed afterward — a reference|yours|diff-overlay triptych per organism type is
   ideal, consistent with the `cmp_*.png` convention already used in this repo.

## Also required
- Run `shopify theme check` in the repo root after your edit and confirm your change adds ZERO
  new offenses vs the existing baseline (currently 217 total, do not increase it).
- Do not touch `config/settings_data.json` or the `animations_type` field under any circumstances.
- Do not commit or push anything — leave the change as an uncommitted local edit; the push/commit/
  live-verify step will be handled separately after manual QC.
- Report your final IoU score(s) and a plain description of what you changed, honestly flagging
  any shape that didn't reach the target score or any legibility compromise you made.
