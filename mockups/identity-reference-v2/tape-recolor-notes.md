# Tape strip recolor + quality fix: notes

Spec: `tape_recolor_fix_spec.md`. File patched: `the-lull-earth-rebuild.html`. Only lines 122–124 changed, which are the `tape-carbon`, `tape-chalk` and `tape-pumice` `<pattern>` defs. I checked this with a line-by-line diff against the backup. Strip markup, CSS, labels, the other five tapes and the rest of the page are byte-identical.

Backup of the pre-fix page: `assets/the-lull-earth-rebuild.pre-tape-recolor.html.gz`.

## Root cause of the pixelation (all three strips, worst on Chalk)
Each pattern used `patternContentUnits="objectBoundingBox"` with a 1×1 `<image … preserveAspectRatio="xMidYMid slice">`. The browser fitted the image into a 1×1 unit square, which kept only the central 57% of its width. It then stretched that square non-uniformly to the strip's box (713.4 × 46 px). The art was therefore squashed about 8.8× vertically compared with horizontally. Fine hatching squashed that hard turns into stair-stepped blocks, which is the defect seen on Chalk.

Fix: each pattern now has a `viewBox` equal to its asset's real pixel size, with `preserveAspectRatio="xMidYMid slice"`, and the image sits at that native size. The art now scales uniformly. The vertical band shown is still the centre of each approved image, as before, but undistorted.

## Recoloring method
Script: `assets/tape_recolor.py`. Rule: t = relative luminance normalised from darkest ink (0) to paper (1). New colour = lerp(label colour, strip bg colour, t), in sRGB. Each tone level of the source keeps its own distinct output tone, so the shading and hatching survive. Paper maps exactly onto the strip's own bg var, so there is no white box.

- **SVGs (Carbon, Chalk):** each `fill="rgb(…)"` on the 595 / 432 posterized paths is remapped. The c2pa metadata blob is dropped from the derived files. The approved originals are untouched. Recolored vectors: `assets/tape-carbon-recolor.svg` and `assets/tape-chalk-recolor.svg`.
- **PNG (Pumice):** a PIL luminance map is levelled on its 1st/99th percentile and pushed through the same two-stop ramp as a smooth continuous interpolation, so there is no banding.

### Exact mappings
**Carbon / scarp**: ink → `--clay` #B98B6F, paper → `--carbon` #1E1C1A

| source | → |
|---|---|
| rgb(30,28,26) | rgb(185,139,111) |
| rgb(78,74,69) | rgb(152,116,93) |
| rgb(100,96,90) | rgb(137,104,85) |
| rgb(129,125,117) | rgb(116,90,73) |
| rgb(167,163,153) | rgb(89,71,59) |
| rgb(206,203,186) | rgb(62,51,43) |
| rgb(249,247,242) | rgb(30,28,26) |

**Chalk / downs**: ink → `--carbon` #1E1C1A, paper → `--chalk` #F9F7F2. The source already used exactly this pair, so mid-tones only shift by a few points: 88,81,75→84,82,79; 112,106,99→109,107,103; 134,129,122→131,129,126; 156,152,145→154,152,148; 186,183,176→185,183,179. The visible fix for this strip is the quality fix.

**Pumice / blown cone**: ink → `--chalk` #F9F7F2, paper → `--pumice` #9D988F. Mid-tones are a continuous interpolation between the two.

## Resolution
The strip renders at 713.4 × 46 CSS px (measured in Chrome at the page's fixed 1440 width).
- **Carbon and Chalk:** the recolored SVG is rasterized in Chrome at 4280 × 2446, giving 2× supersampling. The centre band is then Lanczos-downsampled to **2140 × 138**, which is 3× the CSS size. Embedded as PNG: `assets/tape-carbon-3x.png` and `assets/tape-chalk-3x.png`.
- **Pumice:** the source is only 1376 px wide. Per the spec it is not upscaled; the centre band is Lanczos-resampled at native resolution to **1376 × 89** (about 1.93× CSS, close to retina 2×). File: `assets/tape-pumice-native.png`.

The page shrank from 2.03 MB to 1.15 MB.

## Self-check
I rendered the page with headless Chrome via Playwright at 1440 px wide, at DPR 1 and DPR 2, and cropped the `.tapes` block. Before: `assets/tape-selfcheck-before-2x.png`. After: `assets/tape-selfcheck-2x.png`. I did two checks:
- **Visual:** I looked at the 2× render and at the 1× render enlarged 2× with nearest-neighbour.
- **Pixels:** I counted pixel colours across each strip's art area to back up the visual check.

| strip | bg = CSS var | line art = label var | no pixelation | result |
|---|---|---|---|---|
| Carbon / scarp | yes: 42.6% of pixels are exactly #1E1C1A | yes: 25.0% exactly #B98B6F, the rest are clay/carbon blends from shading and antialiasing | yes: clean diagonal hatching at 1× and 2×, no stair-steps | **PASS** |
| Chalk / downs | yes: 23.3% exactly #F9F7F2 | yes: 45.2% exactly #1E1C1A | yes: the blocky stair-stepping is gone and the hatch lines are smooth tapered strokes at 1× and 2× | **PASS** |
| Pumice / blown cone | yes: 22.5% exactly #9D988F (+7% within 1 step) | yes: 22.6% exactly #F9F7F2 | yes: smooth at 1×; 2× is very slightly soft, as expected from the ~1.93× source; no blocks or banding | **PASS** |

No strip shows a white box. The label chips still sit on their own strip colour.

## Observations for Nadil (not changed)
- The strips show the vertical centre band of each approved image, the same band as before but now undistorted. The peaks and skylines therefore run off the top of the strip. Showing the whole silhouette would mean a horizontally tiled frieze crop, like the five vector tapes. That is a framing choice, so I left it.
- At this crop the Chalk strip reads as mostly dark: about 45% carbon ink against 23% chalk. That comes from the approved art's dense centre band.
