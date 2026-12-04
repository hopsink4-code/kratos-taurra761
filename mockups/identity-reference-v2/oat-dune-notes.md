# Oat / Dune tape strip: Higgsfield art, recolor, wiring

Spec: `oat_dune_higgsfield_spec.md`. File patched: `the-lull-earth-rebuild.html`. Only one line changed: the `tape-oat` `<pattern>` def. I checked this with a line diff against the pre-edit copy. Carbon, Chalk and Pumice are untouched. Clay, Umber, Sage and Bay are untouched. So are the `.tape` markup, CSS, labels and every other section. The `#dune` symbol def was also left alone, because the Oat swatch in the palette section still uses it.

Backup of the pre-edit page: `assets/the-lull-earth-rebuild.pre-oat-dune.html.gz`.

## Source (Higgsfield)
- Model: `ideogram_vector`, operation `generate`, quality `high`, aspect `16:9` (2048 × 1152). One generation; no retries were needed.
- Job id: `459092b0-1e8e-49a6-9aa9-a010c611768e`
- result_url: https://d8j0ntlcm91z4.cloudfront.net/user_3JvSMh0Tz43h83FzMue4ZCD0Ol9/hf_20261129_053701_459092b0-1e8e-49a6-9aa9-a010c611768e.svg
- min_result_url: https://d8j0ntlcm91z4.cloudfront.net/user_3JvSMh0Tz43h83FzMue4ZCD0Ol9/hf_20261129_053701_459092b0-1e8e-49a6-9aa9-a010c611768e_min.webp
- Exact prompt:

> Sand dunes landscape frieze: smooth soft windward slopes rising to a sharp crest ridge then falling steeply on the leeward side, dunes repeating rhythmically and varying in size across the full width, rich internal detail with fine contour hatching lines following wind-carved ripples on each dune face, engraved woodcut print style, consistent line weight, tileable edge to edge, strictly black and white, no text, no sky objects

The result is a single band of five or six crescent dunes. Each has a sharp crest line, contour hatching on its faces and a white sky above it. It has 1,319 posterized paths in 31 grey tones.

## Recolor method and mapping
I reused `assets/tape_recolor.py`, the same script as Carbon, Chalk and Pumice. The rule is unchanged: t = relative luminance normalised from darkest ink (0) to paper (1), and new colour = lerp(label colour, strip bg colour, t). Each of the 31 source tones keeps its own output tone, so the hatching is not flattened, and paper maps exactly onto the bg var. There is no white box.

I confirmed the CSS vars in the page: `--oat:#E8E0D4`, `--umber:#6A5446`. The pair is ink → `--umber` #6A5446, paper → `--oat` #E8E0D4.

I made two small additions to the script. Neither changes the output for the existing strips.
- Added `OAT`, `UMBER` and the `'oat'` pair, plus an endpoint assert. Running `python3 tape_recolor.py` prints `ok`.
- `svg()` now also accepts hex fills, which is the Ideogram output format. It also takes optional per-source `lo`/`hi` ink and paper levels. For this source they are ink #040407 and paper #feffff. The defaults are still the Carbon/Chalk constants.

Key mappings (all 31 are a continuous ramp between these):

| source | → |
|---|---|
| #040407 (darkest ink) | rgb(106,84,70) = #6A5446 |
| #0d1218 (main line tone) | rgb(113,91,77) |
| #282e35 | rgb(121,100,86) |
| #42474d | rgb(138,119,106) |
| #6e6f75 | rgb(160,144,131) |
| #b1b2b4 | rgb(193,181,168) |
| #fafbfc | rgb(230,222,210) |
| #feffff (paper) | rgb(232,224,212) = #E8E0D4 |

Recolored vector: `assets/tape-oat-recolor.svg`.

## Resolution and framing
The strip renders at 713.4 × 46 CSS px, measured in Chrome at the page's 1440 px width. I used the same approach as Chalk:
1. Rasterized the recolored SVG in Chrome at 4096 × 2304 (2× supersample), with `/tmp/tape/rast.js` from the earlier fix.
2. Cut a band with the strip's aspect ratio (2140:138), then Lanczos-downsampled it to **2140 × 138**, which is 3× the CSS size. The result is `assets/tape-oat-3x.png`, embedded as a base64 PNG.
3. Embedding is identical to tape-carbon and tape-chalk: `<pattern width="1" height="1" viewBox="0 0 2140 138" preserveAspectRatio="xMidYMid slice"><image … width="2140" height="138"/>`.

**One framing deviation, and why.** Carbon, Chalk and Pumice show the vertical centre band of their art. I tried that band for Oat first: it showed only diagonal hatching with no crests, and it did not read as dunes (check 4 below). The Oat asset is therefore cut from the crest band instead, at source y = 715–979 of 2304 in the 2× raster. This band shows the dune ridges against Oat sky with the hatched faces below. The embedding method is the same; only the crop of the asset differs.

## Self-check (rendered page, headless Chrome via Playwright, 1440 px wide, DPR 1 and 2)
Evidence: `assets/oat-selfcheck-strip-2x.png` (the strip) and `assets/oat-selfcheck-tapes-2x.png` (whole tapes block). Also `assets/oat-selfcheck-strip-1x-nearest3x.png` (the 1× render enlarged 3× with nearest-neighbour) and `assets/oat-selfcheck-before-2x.png` (before).

| # | check | what I saw | result |
|---|---|---|---|
| 1 | Background reads as Oat #E8E0D4 | Sky and gaps are Oat. In the art area, 42.5% of pixels at 1× and 47.1% at 2× are exactly rgb(232,224,212). No pixel is near-white (min channel > 245), so there is no stray white or black box. The label chip sits on Oat as before. | **PASS** |
| 2 | Line art reads as Umber #6A5446, not black | Crest outlines and hatching are warm brown. The darkest 2% of pixels average rgb(111,88,74), and the single darkest pixel is rgb(106,83,69), which is Umber. There are zero neutral grey or black dark pixels. | **PASS** |
| 3 | No pixelation at real size | At 1× (nearest-neighbour ×3) the crest lines are smooth and antialiased, and the hatching shows no stair-steps or blocks. At 2× the lines are crisp. | **PASS** |
| 4 | Looks like dunes | You can see repeated crescent dunes of different heights. Each has a sharp crest, a long soft windward slope and a steeper hatched leeward face, with smaller dunes behind. It reads clearly as sand dunes. | **PASS** |

## Observations for Nadil (not changed)
- Oat is the only one of the four AI strips that shows its skyline. The other three crop through the middle of their art. If you want them consistent, either the other three get a crest-band crop or Oat goes back to centre. Centre does not read as dunes.
- Oat is much lighter and quieter than Carbon and Chalk. That matches the Oat/Umber pair and "everyday ground", but it is the softest strip in the stack.
- Page size: 1.48 MB before the edit. The 319 KB Oat PNG is embedded as base64, which adds about 425 KB.
