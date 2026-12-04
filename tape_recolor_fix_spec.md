# Tape strip recolor + quality fix — explicit Fable authorization

Nadil has explicitly asked for Fable on this task (D-012 opt-in satisfied: "can you get fable to do it properly").

## File to edit
`/Users/nadilperera/Taurra/Website/shrine-work/mockups/identity-reference-v2/the-lull-earth-rebuild.html`
Section "04 / Sketch B" (~line 293-314), the `.tapes` / `.tape` elements and their `<pattern>` defs (~line 122-129).

## The problem (verified via vision on a live screenshot)
Three tape strips (Carbon/scarp, Chalk/downs, Pumice/blown cone) were just swapped from code-drawn vector silhouettes to AI-generated (Higgsfield) line-art images, embedded as flat raster/SVG `<image>` fills inside each `<pattern>`. Two real defects:

1. **Wrong color relationship.** The AI images are strictly black-and-white (black line art on white/cream bg) because an earlier step in this session forced "black and white only" into the image-gen prompt for an unrelated reason (volcano clarity). That flat black-on-white image is now sitting on top of the `.tape` div's intended background color, which defeats the whole point of this design: each tape strip's CSS already sets a correct contrasting pair, e.g.
   - `.tape[Carbon]` → `background:var(--carbon)` (#1E1C1A) with `color:var(--clay)` (#B98B6F) label
   - `.tape[Chalk]` → `background:var(--chalk)` (#F9F7F2) with `color:var(--carbon)` (#1E1C1A) label
   - `.tape[Pumice]` → `background:var(--pumice)` (#9D988F) with `color:var(--chalk)` (#F9F7F2) label
   The embedded images need their line-art color RECOLORED to match each strip's label color (not raw black), while the background of the image itself should either be transparent or match that strip's own background var, so the strip's actual brand background color still reads through. Do NOT regenerate the images — recolor the existing approved artwork. Source files (already approved by Nadil, do not swap for different artwork):
   - `~/Taurra/Website/shrine-work/mockups/identity-reference-v2/assets/carbon-scarp-approved.svg` (also copied in from `/Users/nadilperera/Library/Application Support/Hermes/composer-images/hf_20261129_014808_a0720ce4-97e3-4683-b8ae-3def8b596e67_2_0767ea.svg`)
   - Chalk/downs source: `/Users/nadilperera/Library/Application Support/Hermes/composer-images/hf_20261129_044945_7aa0c2ff-85fa-4374-8e16-8884cb82f0a9_1_9d798f.svg`
   - Pumice/blown-cone (volcanoes) source: `/Users/nadilperera/Library/Application Support/Hermes/composer-images/hf_20261129_050839_939583ed-c8a8-40d1-ae70-284b0be6c4e4_68e8fc.png`
   These are flat black (#000 or near-black like rgb(30,28,26)) line art on a near-white background. You need to recolor programmatically:
   - For SVGs: parse the SVG, find the dark fill/stroke color(s) (near-black, e.g. rgb(30,28,26) / #1E1C1A and its tonal variants used for depth/shading), remap each to the strip's correct label color using a consistent luminance-preserving mapping (so the internal hatching/shading detail is NOT lost — map each distinct shade of black to a correspondingly-lightened/darkened version of the target brand color, not a single flat recolor that erases the shading). Set the background/white areas to transparent (or to the strip's own `var(--X)` background color) so the strip's real background shows through, not a white box.
   - For the PNG (pumice/volcanoes): since it's raster, convert via PIL/Pillow — build a luminance map from the grayscale image, then remap luminance to a two-stop gradient between the strip's background color and its label color (dark pixels → label color, light pixels → background color, preserving mid-tones for the hatching gradient). Export as PNG with alpha if needed, or flatten onto the correct background. Must not introduce visible banding/pixelation — use smooth interpolation, and don't upscale a low-res image, downscale carefully if needed to avoid moiré in the tiny 46px-tall tape strip.

2. **Pixelation/quality defect** (confirmed by Nadil's screenshot + vision check): the Chalk/downs strip specifically showed blockiness/pixelation when viewed at the actual tape height (~46px tall, full card width). Likely cause: the SVG's fine hatching lines create moiré when scaled down that small, or the raster embed is being stretched non-uniformly. Fix: render/rasterize each recolored asset at a resolution appropriate for the strip's actual on-page pixel dimensions (export at ~3x the final CSS pixel size for retina sharpness, not larger), and use clean antialiasing — test by rendering the actual page and visually inspecting the strip at 100% and 2x zoom.

## What must NOT change
- Everything else on the page (layout, all other sections, copy, fonts, the other 5 tape strips which are still the old code-drawn vector version — leave those alone, they are not part of this fix) stays exactly as-is.
- Do not touch `animations_type` / license settings anywhere (not applicable to this mockup file, but a hard rule regardless).
- Do not regenerate new AI artwork — Nadil already approved these three source images; this task is strictly: recolor + fix quality + wire in cleanly as real code.

## Self-check requirement
Before finishing, render the actual HTML file in a headless browser / screenshot tool, crop to the Carbon/Chalk/Pumice tape strips, and visually confirm:
1. Each strip's background color now actually matches its CSS var (not overwritten by a white image box).
2. The line-art color in each strip matches that strip's label color (var), not black.
3. No visible pixelation/blockiness at the strip's real rendered size.
Log this self-check (what you saw, pass/fail per strip) in the deliverable notes file.

## Deliverables
- Patched `the-lull-earth-rebuild.html` (in place, same file).
- `tape-recolor-notes.md` next to it in `mockups/identity-reference-v2/` — document the recoloring method used, exact color mappings per strip, and the self-check results above.
