# Oat / Dune — generate via Higgsfield, recolor, wire into code

Nadil has explicitly authorized Fable for this task (D-012 opt-in satisfied).

## Tooling access
The Higgsfield CLI is installed and authenticated at `/Users/nadilperera/.local/bin/higgsfield` (account: estystore25@gmail.com, paid plan, credits available). You have Bash access — use it directly:

```
higgsfield generate create ideogram_vector \
  --operation generate \
  --prompt "<your prompt>" \
  --quality high \
  --aspect_ratio 16:9 \
  --wait --json
```
This returns JSON with a `result_url` (SVG) and `min_result_url` (webp preview) once generation completes (can take 30-90s). Cost ~10 credits/image — fine to iterate 2-3 times if the first result isn't right, but don't go wild.

Reference the already-approved style (3 images already wired into the page for Carbon/scarp, Chalk/downs, Pumice/blown-cone — same `ideogram_vector` model, same "engraved woodcut, rich internal hatching, strictly black and white, tileable edge to edge" visual language). Match that exact style for consistency.

## Task
1. Generate ONE new image for **Oat / Dune**: sand dunes, smooth soft windward slopes rising to a ridge then falling steeply on the leeward side, repeating rhythmically varying in size, rich internal detail (fine contour hatching lines following wind-carved ripples on each dune face), engraved woodcut print style, consistent line weight, tileable edge to edge, strictly black and white (you will recolor it after — black-and-white is just the clean source to recolor from, per the proven pipeline below).
2. Download the result SVG locally (e.g. into `/tmp/oat_dune_src.svg` or similar working dir).
3. **Recolor it** to match the Oat/Dune tape strip's actual brand pair — background `var(--oat)` = `#E8E0D4`, line/label color `var(--umber)` = `#6A5446` (check the live CSS vars in `the-lull-earth-rebuild.html` to confirm — do not hardcode blindly if they've changed). Use the SAME recoloring method you just built/used for the Carbon/Chalk/Pumice fix in this same session (luminance-preserving remap from near-black line art to the target brand color, background to transparent or the brand bg color, avoiding flattening the internal hatching detail into a single flat tone). Reuse your working pipeline/script rather than reinventing it.
4. **Fix for scale/pixelation up front**: rasterize/export at a resolution appropriate for the tape strip's real on-page size (~46px tall, full card width) at ~3x for retina sharpness — same approach as your Chalk fix.
5. **Wire it into the real page**: `/Users/nadilperera/Taurra/Website/shrine-work/mockups/identity-reference-v2/the-lull-earth-rebuild.html`, section "04 / Sketch B", replace the `tape-oat` `<pattern>` definition (currently a code-drawn vector dune shape) with this new recolored image, following the exact same embedding method you used for tape-carbon/tape-chalk/tape-pumice (image-fill pattern, not changing the surrounding `.tape` div markup or any other section).

## What must NOT change
- Only the Oat/Dune tape strip. Leave Carbon, Chalk, Pumice (just fixed) and Clay, Umber, Sage, Bay (still old code-drawn, untouched, not in scope) exactly as they are.
- Do not touch `animations_type` / license settings — not applicable here but a hard rule regardless.
- Don't change layout, copy, fonts, or any other section of the page.

## Self-check requirement (mandatory before finishing)
Render the actual HTML file, screenshot the Oat/Dune tape strip specifically, and visually confirm:
1. Background reads as Oat (#E8E0D4), not overwritten by a stray white/black box.
2. Line art reads as Umber (#6A5446), not black.
3. No visible pixelation/blockiness at real rendered size.
4. It genuinely looks like dunes (soft rolling sand shapes), not something else.
Log exact findings (pass/fail, what you saw) in the notes file below. Include the Higgsfield job's `result_url` so the source is traceable.

## Deliverables
- Patched `the-lull-earth-rebuild.html` (same file, in place).
- `oat-dune-notes.md` next to it in `mockups/identity-reference-v2/` documenting: the exact prompt used, the Higgsfield result_url, the recolor method/mapping, and the self-check results above.
