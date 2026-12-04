# Remaining landforms: Clay, Umber, Sage, Bay (2026-11-29)

**Spec:** `remaining_landforms_spec.md`
**Target:** `the-lull-earth-rebuild.html`, patched in place.
**Backup:** `assets/the-lull-earth-rebuild.pre-remaining-landforms.html.gz`
**Not touched:** Carbon, Chalk, Pumice and Oat. Their `tape-*` pattern defs are byte-identical before and after, checked by regex compare. The scarp, downs and cone mask defs are also unchanged. No CSS, copy or layout was edited. There is no `animations_type` anywhere in this mockup file.

## 1. Generation (Higgsfield)

All four jobs used the same model and settings:
- `ideogram_vector --operation generate --quality high --aspect_ratio 16:9`
- Output is an SVG at 2048×1152.

Every prompt ends with the same suffix:
> engraved woodcut print style, consistent line weight, tileable edge to edge, strictly black and white, no text, no sky objects

All result URLs share the base `https://d8j0ntlcm91z4.cloudfront.net/user_3JvSMh0Tz43h83FzMue4ZCD0Ol9/`. Each SVG also has a `_min.webp` twin.

| Landform | Job ID | Result file (append to base) | Paths |
|---|---|---|---|
| Caprock | 90ebed62-d3f9-40dd-b03e-08765a766a30 | `hf_20261129_150325_90ebed62-d3f9-40dd-b03e-08765a766a30.svg` | 8502 |
| Staircase | e0376ab9-7a5f-4ce3-960f-74022e119358 | `hf_20261129_150326_e0376ab9-7a5f-4ce3-960f-74022e119358.svg` | 4259 |
| Tree line | 0443f10d-401c-4817-b5fd-44d6aa969745 | `hf_20261129_150326_0443f10d-401c-4817-b5fd-44d6aa969745.svg` | 5610 |
| Iceberg | 5be9a9e5-6cf2-44c3-8328-8b1595b80926 | `hf_20261129_150326_5be9a9e5-6cf2-44c3-8328-8b1595b80926.svg` | 2255 |

Prompt bodies (each followed by the suffix above):
- **Caprock:** Desert caprock mesa landscape frieze: flat-topped mesas and buttes with hard horizontal caprock tops and steep near-vertical cliff sides, rock towers of varying width and height repeating rhythmically across the full width, talus slopes at their feet, rich internal detail with fine horizontal rock-strata hatching lines on every cliff face,
- **Staircase:** Stepped rock terrace landscape frieze: clear angular staircase cliffs rising and descending in sharp right-angle steps, flat horizontal treads and vertical risers, step formations repeating rhythmically and varying in height across the full width, rich internal detail with fine vertical hatching on every riser and horizontal hatching on every tread,
- **Tree line:** Conifer forest tree line landscape frieze: a horizon of varied evergreen tree silhouettes, tall narrow spruces, broad firs and small pines of different heights standing side by side on a common ground line, trees repeating rhythmically across the full width, rich internal detail with fine hatching on the layered branch tiers of each canopy and short vertical hatching on visible trunks,
- **Iceberg:** Icebergs floating on a calm sea landscape frieze: rounded icebergs of varying sizes, each with a small faceted tip above a flat waterline and a much larger rounded submerged mass below it, icebergs repeating rhythmically across the full width, rich internal detail with fine hatching describing the angular ice facets, lighter horizontal hatching on the submerged parts,

## 2. Tape recolor (`assets/tape_recolor.py`, extended)

The recolor preserves luminance. For each source tone:
- t = (lum − ink) / (paper − ink)
- the new colour is lerp(ink var, background var, t)

The ideogram sources contain gradient `stop-color`s, which the earlier sources did not. The regex now remaps `fill` and `stop-color` together. As a regression check, the Oat source re-run through the new code is byte-identical to `tape-oat-recolor.svg`.

| Strip | Source ink → var | Source paper → var | Tones mapped | Unmapped |
|---|---|---|---|---|
| Clay | #000000 → Carbon #1E1C1A | #FEFFFF → Clay #B98B6F | 42 | 0 |
| Umber | #000000 → Clay #B98B6F | #FFFFFF → Umber #6A5446 | 38 | 0 |
| Sage | #010102 → Bay #4E5A4B | #FEFFFF → Sage #A8B09D | 40 | 0 |
| Bay | #000000 → Oat #E8E0D4 | #FFFFFF → Bay #4E5A4B | 39 | 0 |

**Outputs:** `assets/tape-{clay,umber,sage,bay}-recolor.svg`, plus `tape-{k}-3x.png` at 2140×138.

**Crop:** each strip is a Lanczos crop from a 4096-wide raster, with a band 264.4 px high. The band starts at these y offsets:
- Clay: 870, so the mesa tops are kept (920 clipped them).
- Umber: 680, which keeps the stepped skyline.
- Sage: 680, which keeps the tree tips.
- Bay: 960, from the berg tips down to the waterline.

**Wiring:** each strip is embedded the same way `tape-oat` is: `<pattern width="1" height="1" viewBox="0 0 2140 138" preserveAspectRatio="xMidYMid slice"><image .../>`. The ids are unchanged. The old `#caprock`, `#staircase`, `#treeline` and `#iceberg` symbols are left in `<defs>` but nothing uses them now.

## 3. Rollout cutouts (`assets/landform_cutout.py`, extended)

Each landform gets one alpha cutout: alpha = 1 − t, with white RGB. It is applied as `<mask mask-type="alpha">` on a `<rect id="{shape}-art-{px}">`, and each site points its `<use>` at that rect. Because the art is only a mask, every site keeps its own `fill`/`currentColor`.

| Shape | Crop box (in the 4096×2304 raster) | Aspect | Rasters (px tall) | Rect width ×100 |
|---|---|---|---|---|
| Caprock | 1430,880 → 3258,1520 | 2.857 | 330, 150, 96 | 285.71 |
| Staircase | 320,680 → 2150,1584 | 2.023 | 330, 174 | 202.33 |
| Tree line | 0,696 → 4096,1812 | 3.669 | 150, 96 | 366.86 |
| Iceberg | 580,492 → 1808,1652 | 1.06 | 204 | 106.0 |

The aspect ratios match the old symbols. That is why each site's `use` box matches its old size to within 0.01 px.

## 4. Self-check

**How it was measured:** Chrome via Playwright, at 1440 px wide, DPR 1 and DPR 2. Before and after renders were compared with `/tmp/lf4/shot.js`. The evidence is in `assets/remaining-selfcheck/`:
- crops at 2x: `after-NN-2x.png` and `after-tapeN-2x.png`;
- contact sheets: `cs-*.png`;
- the measurements: `before-measure.json` and `after-measure.json`.

**Page:** the page height is 5959 before and after, at both DPRs. Every host box is identical. Two `use` boxes differ by 0.01 px, which is rounding (sites 0 and 1).

**Strip pixel check:** each strip was sampled in its art area, away from the label.

| Strip | Background measured / expected | Closest to ink measured / expected | White box | Result |
|---|---|---|---|---|
| Clay / Caprock | #B98B6F / #B98B6F | #24201D / #1E1C1A (anti-aliased hairline) | none | PASS |
| Umber / Staircase | #6A5446 / #6A5446 | #B98C6F / #B98B6F | none | PASS, legibility weak (see 5) |
| Sage / Tree line | #A8B09D / #A8B09D | #4E5A4B / #4E5A4B | none | PASS |
| Bay / Iceberg | #4E5A4B / #4E5A4B | #E8E0D4 / #E8E0D4 | none | PASS |

**Rollout sites:** every site uses the same box as before (±0.01 px) and the same computed fill.

| # | Site | New href | Size (CSS px, w×h) | Fill | AI art visible | Pixelated | Result |
|---|---|---|---|---|---|---|---|
| 0 | Hero swatch row, caprock | caprock-art-150 | 142.9×50 | Clay | yes | no | PASS, lighter weight than the solid scarp |
| 1 | Hero swatch row, staircase | staircase-art-174 | 101.2×50 | Clay | yes | no | PASS, reads as a texture |
| 2 | Hero swatch row, tree line | treeline-art-150 | 183.4×50 | Clay | yes | no | PASS, reads as a texture |
| 3 | Hero swatch row, iceberg | iceberg-art-204 | 53×50 | Clay | yes | no | PASS |
| 4 | Clay `.sw` | caprock-art-150 | 117.7×41.2 | Carbon | yes | no | PASS |
| 5 | Umber `.sw` | staircase-art-174 | 117.4×58 | Clay | yes | no | PASS |
| 6 | Sage `.sw` | treeline-art-96 | 117.7×32.1 | Bay | yes | no | PASS, low contrast at 1x |
| 7 | Bay `.sw` | iceberg-art-204 | 61.5×58 | Oat | yes | no | PASS |
| 8 | Bay lock row | iceberg-art-204 | 65.1×61.4 | Oat | yes | no | PASS |
| 9 | Avatar, iceberg | iceberg-art-204 | 57.2×54 | Oat | yes | no | PASS |
| 10 | Avatar square, caprock | caprock-art-96 | 78×27.3 | Carbon | yes | no | PASS, hatching blurs at 1x |
| 11 | Clay tag | caprock-art-96 | 92×32.2 | Carbon | yes | no | PASS, hatching blurs at 1x |
| 12 | Bay tag | iceberg-art-204 | 72×67.9 | Oat | yes | no | PASS |
| 13 | Site band, caprock | caprock-art-330 | 314.3×110 | rgb(220,209,193) | yes | no | PASS |
| 14 | Site band, staircase | staircase-art-330 | 222.6×110 at x=1444 | rgb(220,209,193) | n/a | n/a | PASS, off-screen before and after (`.site` has overflow:hidden) |

## 5. Honest flags

1. **The Umber strip is the weakest.**
   - Clay hairlines on Umber are low contrast.
   - The AI staircase occupies only the left two-thirds of the band; the right third is nearly empty.
   - It reads as faint, not as a bold stepped motif. If it fails review, regenerate with "bold solid black step masses" or a heavier line weight.
2. **Small sizes, 27–32 px tall** (sites 6, 10 and 11):
   - The fine hatching averages to a mid-tone at 1x. Silhouettes stay readable: the mesa outline, and the treeline as a row of spruces. The internal detail does not.
   - The Sage `.sw` (site 6, Bay on Sage) is the faintest.
3. **Weight mismatch in the hero swatch row:** caprock, staircase and tree line are hatched line art. Next to the solid scarp, downs and dune marks they look lighter and paler.
4. **Framing compromises:**
   - **Tree line:** at aspect 3.67, even the full source width clips the 3 tallest tree tips.
   - **Iceberg:** the art came back as a mirrored pair of clusters. At aspect 1.06 the crop holds the main berg plus part of the left berg's underwater mass.
   - **Bay strip:** the faceted berg tips read more like mountains reflected in water than like icebergs.
5. **File size:** the HTML grew from 1.91 MB to 4.27 MB. That is the 4 base64 3x strips plus 8 cutout masks.
