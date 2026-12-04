# Umber / staircase → badlands swap (2026-11-29)

Nadil flagged the Umber strip's "staircase" motif twice: "its supposd to be landscape nature
based not staircase" and later "you also need fo add the dune... you also need to replace the
stair part like i asked before". Root cause: the Umber strip's AI art was a literal architectural
staircase (sharp right-angle steps), which the earlier self-check (`remaining-landforms-notes.md`)
had already flagged as the weakest of the four latest strips. Direction approved by Nadil via
clarify(): swap to badlands/hoodoo eroded-earth pinnacles — nature-coded, no literal steps.

**Target:** `the-lull-earth-rebuild.html`, patched in place.
**Backup:** `assets/the-lull-earth-rebuild.pre-umber-badlands.html.gz`
**Not touched:** Carbon, Chalk, Pumice, Oat, Clay, Sage, Bay tape patterns and their cutout
masks — byte-identical, checked by grep. CSS and layout untouched (page height 5959px before
and after at 1440 width).

## 1. Generation (Higgsfield)
- Model: `ideogram_vector`, operation `generate`, quality `high`, aspect `16:9` (2048×1152).
  One generation, no retries needed.
- Job id: `4d8f498e-758d-498d-b724-97a748f83245`
- result_url: https://d8j0ntlcm91z4.cloudfront.net/user_3JvSMh0Tz43h83FzMue4ZCD0Ol9/hf_20261129_160206_4d8f498e-758d-498d-b724-97a748f83245.svg
- Prompt: "Badlands eroded earth landscape frieze: tall narrow hoodoos and eroded earth
  pinnacles of varying width and height standing side by side on a common ground line,
  weathered fins and gully-cut ridges between them, formations repeating rhythmically across
  the full width, rich internal detail with fine horizontal erosion-banding hatching on every
  pinnacle face and short vertical hatching in the gullies, engraved woodcut print style,
  consistent line weight, tileable edge to edge, strictly black and white, no text, no sky
  objects"
- Ink/paper levels: #040407 (darkest) / #feffff (paper), 40 distinct tones.
- vision_analyze confirmed before wiring: reads as natural badlands/hoodoo terrain (not
  architecture, not mountains, not trees), tiles cleanly left-to-right, premium woodcut quality.
  Shown to Nadil as raw files before any code touch (`assets/badlands_test.svg` /
  `badlands_test_min.webp`), per the higgsfield-vector-icon-generation skill's approval gate.

## 2. Tape strip recolor (`assets/tape_recolor.py`, same script, same mapping as Umber/Clay)
- ink #040407 → Clay #B98B6F, paper #feffff → Umber #6A5446 (identical pair to the old staircase
  strip, so the tape row's colour story is unchanged).
- Output: `assets/tape-umber-badlands-recolor.svg`.
- Rasterized at 2x (4096×2304) via headless Chrome, cropped to the strip's 2140:138 band
  (`tape_recolor.band()`, vertical-centre crop), Lanczos-downsampled to **2140×138** —
  identical method to every other strip. Output: `assets/tape-umber-badlands-3x.png`.
- Swapped into the existing `<pattern id="tape-umber">` `<image>` href. Pattern wrapper
  attributes (width/height/viewBox/preserveAspectRatio) untouched.

## 3. Cutout masks for the non-tape use sites (`assets/landform_cutout.py` method, same crop box)
The tape strip only covers the Tissue Wrap row. Three more sites use the OLD `#staircase`
flat-path shape via alpha-mask cutouts (`m-staircase-330`, `m-staircase-174`), which needed the
same badlands source but rasterized from the **original black-and-white SVG**, not the
recolored one (masks derive alpha from luminance; colour comes from the page's own
`fill`/`currentColor`).

- Rasterized `badlands_test.svg` (the unrecolored B&W source) at 2x → `badlands_bw_raster_2x.png`.
- Reused the old staircase crop box `(320,680)→(2150,1584)`, aspect 2.0233 (same as
  `landform_cutout.py`'s `SHAPES['staircase']`), so the existing `viewBox="0 0 202.33 100"` on
  both rects still fits exactly — no geometry changes needed anywhere that references
  `#staircase-art-330` / `#staircase-art-174`.
- Output: `assets/lull-badlands-alpha-330.png`, `-174.png`, `-96.png` (full alpha range 0–255
  confirmed, i.e. both full ink and full paper present in each).
- Swapped into `<mask id="m-staircase-330">` and `<mask id="m-staircase-174">`'s `<image>` href.
  Mask wrapper attributes and the `<rect id="staircase-art-*">` ids/dimensions left exactly as
  they were, so every `<use href="#staircase-art-174/330">` site needed zero changes.

## 4. Label copy updated (art-only swap would have left stale text)
- Umber `.sw` swatch card: `<i>Staircase · Clay</i>` → `<i>Badlands · Clay</i>`.
- Tissue Wrap tape row caption: `Umber / staircase` → `Umber / badlands`.
- Observations list: "scarp, caprock, staircase" → "scarp, caprock, badlands".
- Swatch-row SVG diagram label: `STAIRCASE` → `BADLANDS`.
- The `#staircase` path id, `staircase-art-*` rect ids, `m-staircase-*` mask ids and
  `tape-umber` pattern id were all LEFT AS-IS (internal plumbing, not visible copy) — only
  visible/readable text was changed, to avoid any risk of breaking a reference.

## 5. Self-check (headless Chrome via browser_exec, 1440px wide, DPR 2)
- Page height identical before/after: 5959px.
- `grep`/`innerText` check: zero occurrences of the word "staircase" anywhere in rendered
  body text after the fix (was 1, in the SVG diagram label, found and fixed on a second pass).
  4 occurrences of "badlands" (swatch card, tape caption, observations list, SVG diagram).
- `vision_analyze` on the live-rendered Tissue Wrap tape strip (cropped screenshot): confirmed
  reads as "rugged arid landscape... badlands or canyon", NOT a literal staircase; colour pair
  confirmed correct (deep warm umber background, lighter clay-brown line art); no pixelation.
- `vision_analyze` on the live-rendered swatch-card row: confirmed the Umber card's icon "looks
  like a natural eroded badlands landscape... does not resemble a literal, man-made staircase";
  no defects, no pixelation, no blank art.
- Confirmed via DOM query all 3 real `<use>` sites for `#staircase-art-174`/`#staircase-art-330`
  (swatch card, construction/lockup diagram, site-band) render through the new mask images.

## Honest flags
- This swap only touched the Umber/staircase motif, per the explicit approval. The separate,
  larger gap Nadil also flagged in the same message — the `#dune` mark being AI-art only in the
  Tissue Wrap tape row while every other use site (Oat `.sw` card, wordmark lockup/construction
  diagram, tags, avatars, header punctuation) still renders the old hand-coded flat bezier path
  — is a SEPARATE, not-yet-started task. So is removing the "SLIP 34°" dune-angle construction
  diagram Nadil said no longer fits. Tracked next in `oat-dune-notes.md` follow-up / this repo's
  open-tasks list, not done in this pass.
