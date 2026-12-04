# Landform rollout: approved AI art on every scarp, downs and cone use

Spec: `landform_rollout_spec.md`. File patched in place: `the-lull-earth-rebuild.html`. Pre-change backup: `assets/the-lull-earth-rebuild.pre-landform-rollout.html.gz`.

Before editing, I checked for anyone else working on the file. The page was last written at 23:22, by the tape fix that had already finished. No other agent process was running. I did not touch the Oat/Dune work or its files.

## What changed (full diff: 10 lines added, 11 lines swapped)
- **Added to `<defs>`, right after `<g id="cone">`:** 5 `<mask mask-type="alpha">` elements, each holding one cutout PNG as a data URI. Each mask has a matching `<rect id="{shape}-art-{px}">` the same size as the old path (scarp 275×100, downs 313.55×100, cone 209.09×100). These rects have no fill of their own.
- **Each `<use href="#scarp|#downs|#cone"/>`** now points at one of those rects. Nothing else on any of those lines changed.
- **Left as they were:**
  - the old `#scarp`, `#downs` and `#cone` path defs (now unused, but harmless);
  - the Sketch B `.tapes` section and the `tape-*` patterns, which are byte-identical;
  - dune, caprock, staircase, treeline and iceberg;
  - all CSS and all copy.

### Why masks instead of separate per-colour images
The art is a single-colour alpha cutout used as a mask, so the old fill rules still paint it:
- `fill="#B98B6F"` on the swatch row;
- `color:` / `currentColor` on the cards, tags, seal and punctuation;
- the faint `.site .band` colour.

Each site therefore gets exactly the colour its flat shape had, with no colours hard-coded. If a page colour changes later, the art follows it. This gives the same per-context colours the spec asked for, from 5 cutout files instead of about 9 per-colour PNGs.

## Method (`assets/landform_cutout.py`)
- **Tone mapping:** same luminance mapping as `tape_recolor.py`. The script imports its `LO`/`HI` ink and paper levels. t = 0 is the darkest ink and t = 1 is paper. The output is white RGB with **alpha = 1 − t**, so paper becomes fully transparent. The in-between tones keep partial alpha, which preserves the hatching.
- **Sources (the approved images, not regenerated):**
  - the scarp and downs SVGs, rasterized in Chrome at their native 2688×1536 (c2pa metadata stripped);
  - the cone PNG as-is (1376×768), levelled on its 1st and 99th percentiles, the same way as the tape PNG.
- **Crops:** each crop keeps the old path's aspect ratio, so every existing `viewBox` still fits exactly. The bottom of each crop sits on the art's ground line, which matches the old baseline at y = 100.
  - scarp: (628,505)–(1948,985), centred on the tallest peak.
  - downs: (325,543)–(2363,1193).
  - cone: (227,180)–(1137,615). This is the central smoking volcano, from the top of the smoke down to its foot.
- **Sizes:** each size is Lanczos-downsampled in PIL straight from the full-resolution crop, at 3× or more of the on-page height. The tiny punctuation marks get their own small files, so the browser never has to shrink the hatching much.
  - `lull-scarp-alpha-150.png`
  - `lull-downs-alpha-184.png`, `-80.png`, `-24.png`
  - `lull-cone-alpha-330.png`
- **Script self-check:** asserts that each crop keeps the old aspect, and that each output has both full ink (alpha 255) and full paper (alpha 0).
- **Rebuild:** `python3 assets/landform_cutout.py scarp_2688.png downs_2688.png cone.png assets/`

## Self-check
Rendered in headless Chrome (Playwright, channel chrome) at 1440 px wide, DPR 2 and DPR 1. I measured each site's host `<svg>` and `<use>` box and computed fill, before and after. Crops are in `assets/landform-selfcheck/`:
- `before-NN.png` / `after-NN.png` for each site;
- contact sheets `sheet-sites-00-06.png` and `sheet-sites-07-12.png`;
- `tiny-1x-nearest-4x.png`, which shows the DPR-1 render enlarged 4× with nearest-neighbour.

The spec listed 8 sites, but they contain **13 instances**. All 13 are listed below.

Layout: page height is 5959 px before and after. Every host `<svg>` box is identical. The `<use>` boxes differ by at most 0.01 px, which is the old path's float extent against the rect's rounded width.

| # | site (spec item) | art | colour (computed, same before/after) | AI art shows | colour right | no pixelation | layout same | result |
|---|---|---|---|---|---|---|---|---|
| 00 | swatch row, scarp (1) | scarp-150 | #B98B6F | yes | yes | yes | yes | PASS |
| 01 | swatch row, downs (1) | downs-184 | #B98B6F | yes | yes | yes | yes | PASS |
| 02 | swatch row, cone (1) | cone-330 | #B98B6F | yes | yes | yes | yes | PASS |
| 03 | Carbon `.sw` card (2) | scarp-150 | Clay on Carbon | yes | yes | yes | yes | PASS |
| 04 | Chalk `.sw` card (2) | downs-184 | Carbon on Chalk | yes | yes | yes | yes | PASS |
| 05 | Pumice `.sw` card (2) | cone-330 | Chalk on Pumice | yes | yes | yes | yes | PASS |
| 06 | "kept" punctuation, 20.6 px tall (3) | downs-80 | Carbon | yes | yes | yes | yes | PASS |
| 07 | lockup card, 61.4 px (4) | downs-184 | Carbon | yes | yes | yes | yes | PASS |
| 08 | seal, 84 px wide (5) | downs-80 | Carbon (inherited from `.seal`) | yes | yes | yes | yes | PASS |
| 09 | "time" punctuation, **7.4 px tall** (6) | downs-24 | Carbon | yes, but reads as texture | yes | no blocks, but too small to read the hatching | yes | PASS* |
| 10 | Carbon tag (7) | scarp-150 | Clay on Carbon | yes | yes | yes | yes | PASS |
| 11 | Chalk tag (7) | downs-80 | Carbon on Chalk | yes | yes | yes | yes | PASS |
| 12 | site band, cone (8; dune, caprock and staircase not touched) | cone-330 | #DCD1C1, the faint "off" state, same as before | yes | yes | yes | yes | PASS |

\* At 7.4 px there are only about 7 rows of pixels, so the downs hatching blurs into a grey woven band. It is clean (no stair-steps or blocks), but it is not legible as hills. The old solid silhouette read better at this size. Nadil might prefer to keep the flat shape for sub-10 px punctuation.

## Open observations for Nadil (not changed: these are framing choices)
1. **Hard side edges.** The approved art is a continuous frieze, so any crop cuts through mountains and hills at its left and right edges. The old silhouettes tapered to the baseline. The new ones end in vertical cuts, most visible on the swatch row and the `.sw` cards. Options:
   - a short horizontal alpha fade at each end (one line in `landform_cutout.py`);
   - new single-landform art.
   I left this alone because it changes how the approved art is presented.
2. **Paper becomes transparent, as the spec asked.** The lit faces of the scarp peaks and the downs slopes therefore show the background through them. The forms read through hatching and the ink shadow masses, not as solid shapes. This is most noticeable on the dark Carbon card and tag.
3. **The cone crop includes background volcanoes.** The central volcano's two neighbours, with their smoke, and the far ridges sit inside the 2.09:1 frame. A tighter crop would cut the central cone's own slopes.
4. **Page size grew from 1.15 MB to 1.48 MB** because of the 5 embedded cutouts (about 250 KB of PNG as base64).
