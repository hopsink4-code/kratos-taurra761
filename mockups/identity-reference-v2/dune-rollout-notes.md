# Oat / Dune full rollout + 34° slip-face annotation removal (2026-11-29)

Spec: `dune_full_rollout_spec.md`. Model: claude-opus-5-5.
**Target:** `the-lull-earth-rebuild.html`, patched in place.
**Backup:** `assets/the-lull-earth-rebuild.pre-dune-rollout.html.gz`
**Pre-flight:** file mtime 11:29 (the end of the Umber pass), 14 min before this run started. The only other live
`claude -p` run was `brand_mission_identity_spec.md`, and its spec forbids edits to this HTML. Safe to proceed.

**Not touched:** I checked with a regex extract before and after. All 8 `tape-*` patterns are byte-identical,
including `tape-umber` with the badlands art. All 13 non-dune `m-*` masks are byte-identical, including
`m-staircase-330/174` with the badlands art. CSS, fonts and layout are unchanged. The Badlands label copy is
unchanged. The old `<g id="dune">` flat path is still defined but nothing references it any more (same as the
`#caprock` and other paths after their passes).

## 1. Source and crop
- `assets/oat-dune-raw.svg` (Higgsfield job `459092b0-…`, not regenerated). Rasterized in Chrome at 2x
  (4096×2304) with `/tmp/tape/rast.js`. Output: `assets/dune_bw_raster_2x.png`. Ink/paper levels: #040407 / #feffff.
- **Crest-band crop tried first and rejected.** This is the tape strip's band (y 715–979), cut at 4.23:1
  (1300,715 → 2417,979). It shows one crest sliced through its faces, with no ground line. As a mark, it floats.
- **Used: full-height crop `(300,736) → (3771,1556)`, aspect 4.2329** (the old symbol's aspect is 4.2326, so
  `viewBox 0 0 423.26 100` still fits). Ink spans y 740–1554. The crop runs from the tallest tip to the ground
  line and is bottom-anchored, the same rule as every other cutout. It shows about 3.5 crests.
- `assets/landform_cutout.py`: extended, not duplicated. It adds the `'dune'` SHAPES entry (source index 7), a
  LEVELS entry `('#040407','#feffff')`, and argv now takes 8 sources before outdir.
  Command: `python3 landform_cutout.py - - - - - - - dune_bw_raster_2x.png .`
- Output files: `lull-dune-alpha-330.png` (1397×330), `-150.png` (635×150), `-96.png` (406×96). The assert
  confirms the full alpha range 0–255 in each.

## 2. Tiers vs measured sizes (Chrome, 1440 wide)
The rule is roughly 3× the largest use, with small marks downsampled by Lanczos here rather than by the browser.
The 330/150/96 tiers are the same set caprock uses.

| # | Site | Use box (CSS px, w×h) | Fill | Before → after href |
|---|---|---|---|---|
| 0 | Hero swatch-row diagram, Oat | 211.6×50 | Clay #B98B6F | #dune → dune-art-150 |
| 1 | Oat `.sw` card | 117.7×27.8 | Umber (currentColor) | #dune → dune-art-96 |
| 2 | Construction panel (`cons`) | 480.0×113.4 | Umber (currentColor) | #dune → dune-art-330 |
| 3 | Size ladder 160 px | 160×37.8 | Umber | #dune → dune-art-150 |
| 4 | Size ladder 64 px | 64×15.1 | Umber | #dune → dune-art-96 |
| 5 | Size ladder 32 px | 32×7.6 | Umber | #dune → dune-art-96 |
| 6 | Size ladder 16 px | 16×3.8 | Umber | #dune → dune-art-96 |
| 7 | Oat hang tag | 92×21.7 | Umber | #dune → dune-art-96 |
| 8 | Headline stop glyph (`lull stop`) | 85.3×20.2 | Umber | #dune → dune-art-96 |
| 9 | Site band, lit dune (`lull on`) | 465.6×110 | Umber | #dune → dune-art-330 |
| 10 | Tissue-wrap `<pattern id="wrap">` ×3 uses | about 127×30 per tile | solid #D9CCBA (pattern fill) | #dune → dune-art-96 |

That is 13 `<use>` refs in total: 3 in the wrap pattern and 10 sites. Mechanics are identical to the
other landforms: `<mask id="m-dune-{h}" mask-type="alpha">` plus `<rect id="dune-art-{h}" width="423.26" height="100">`,
inserted after `iceberg-art-204`. The rect has no fill of its own, so every site inherits its own fill.

**Wrap-pattern special case: it works.** The `<use>` elements inherit the pattern's `fill="#D9CCBA"`, the same
way the Chalk seal does. No flat-path fallback was needed.

## 3. Step 3: what was removed and what was kept
Removed:
- Construction panel: the 34° arc (`M466 410A54 54…`), the `34°` label, and the 3-line callout "SLIP FACE, ONE LINE, /
  AT THE ANGLE SAND / STOPS SLIDING".
- Construction panel: **"WINDWARD, / ONE CURVE"**. The spec said to keep it if coherent, and it wasn't: on the AI
  art it sat on top of the hatching, and "one curve" describes the old hand-coded single-bezier path, not the art.
  Easy to restore from the backup if Nadil wants it back somewhere else.
- Hero swatch-row diagram: a second 34° annotation next to the Oat dune (its arc `M638 272A22…` and its `34°`
  label). It is the same angle callout and would now point at nothing.

Kept: x-height and baseline dashed rules and labels, the WIND arrow and label, the "OAT · THE DUNE, THE BRAND MARK" caption,
and **CREST** with its tick. The tick and label moved from x 351.87 (the old path's crest) to **x 338.59**, which is
the measured crest of the AI art nearest the old spot. Without the move they pointed 13 units off any crest.

**Page height delta from Step 3: 0 px.** It was 5959 before and after at DPR 1 and DPR 2, because everything removed was inside a fixed SVG viewBox.

**Kept on purpose: 34° copy outside the panel.** The spec bars copy changes outside Step 3, so I listed these for Nadil instead of changing them.
1. Observations prose: "…one fact measured in the field…: 34 degrees, one ninth, the tree line."
2. Construction rules, item "Source.": "the slip face is 34 degrees, the iceberg shows a ninth…"
3. DM Mono type specimen: "DUNE / SLIP 34°".
All three now refer to an angle the page no longer shows. Each is a single-line edit if Nadil wants them gone.

## 4. Self-check
Method: Playwright with Chrome, 1440 wide, DPR 2 and DPR 1. Script: `assets/dune-selfcheck/shot.js`. Evidence is in
`assets/dune-selfcheck/`: `before-NN-*x.png`, `after-NN-*x.png`, `*-measure.json`, `*-text.txt`, contact sheets
`cs-a.png` (sites 0 and 2), `cs-b.png` (small sites), `cs-wrap.png`, and `cons-crop.png`.

- Page height: 5959 → 5959 (DPR 1 and 2).
- Every use box and host box is identical before and after (max delta 0.00 px). Every computed fill is unchanged.
- innerText: "SLIP FACE", "STOPS SLIDING", "WINDWARD" and both diagram `34°` labels are gone. The 3 kept
  references are listed in §3.

| # | Site | AI dune visible (not flat path) | Colour | Pixelation at real size | Result |
|---|---|---|---|---|---|
| 0 | Hero swatch row | yes | Clay | none | PASS, the lightest of the 8 landforms in the row (see flags) |
| 1 | Oat `.sw` | yes | Umber on Oat | none | PASS |
| 2 | Construction panel | yes | Umber | none | PASS, CREST realigned, no overlaps |
| 3 | Ladder 160 | yes | Umber | none | PASS |
| 4 | Ladder 64 | yes, crests readable | Umber | none | PASS |
| 5 | Ladder 32 | silhouette only | Umber, pale | none | PASS, weak |
| 6 | Ladder 16 | a smudge | pale | n/a | WEAK, see flags |
| 7 | Hang tag | yes | Umber | none | PASS |
| 8 | Headline stop | yes | Umber | none | PASS |
| 9 | Site band, lit | yes, best render | Umber (darkest px #6F594B) | none | PASS |
| 10 | Tissue wrap pattern | yes, tiled | #D9CCBA | none | PASS |

## 5. Honest flags
- **Small sizes:** at 32 px wide (7.6 px tall) the mark is a pale ridge silhouette. At 16 px (3.8 px tall) it is an
  indistinct smudge. Hairline hatching cannot survive that size. The old flat path was solid there, so this is a
  step back in legibility. If 16/32 px use matters (favicon, the headline stop at smaller type), a solid
  silhouette variant built from the same crest outline would read better.
- **Weight:** the dune art is mostly light hatching, so at the same fill it reads paler than scarp, downs and cone in
  the hero row (site 0). That is consistent with the Oat strip being the softest tape.
- The mark now shows about 3.5 dunes rather than the single dune the old path drew. That is unavoidable at a 4.23:1
  aspect without cropping through faces. A single-dune crop would need a new aspect and viewBox changes at every site.
- File size: 4.5 MB → 5.0 MB (three base64 PNGs).
