# Skin-reset benefit icons v2: pipeline and results

Four new raster icons for the `taurra_orbit_skinreset` callouts (Silicone / Bristles / Grip /
Touch), replacing the thin-line SVGs. Design and asset generation only: no theme file was edited,
nothing was uploaded to Shopify, nothing was committed, `shopify theme check` was not run.

## 1. Result

| Icon | File | Size (RGBA, trimmed) | Generation attempts | Accepted |
|---|---|---|---|---|
| Silicone | `icons_v2/silicone.png` | 771 × 593 | 1 | attempt 1 |
| Bristles | `icons_v2/bristles.png` | 739 × 679 | 2 | attempt 2 |
| Grip | `icons_v2/grip.png` | 759 × 902 | 2 | attempt 2 |
| Touch | `icons_v2/touch.png` | 645 × 726 | 1 | attempt 1 |

- **Generation calls: 6 in total** (GPT Image 2.6, medium quality, 1k, 0.5 credits each = 3.0
  credits). Balance went from 4.61 to 1.61 credits.
- Review sheets, all on the real sand band #F5E6D8:
  - `icons_v2/_work/family_sheet.png` (the set, large)
  - `icons_v2/_work/family_sheet_64px.png` (the set at about icon size)
  - `icons_v2/_work/old_vs_new.png` (three live `taurra-dr*` icons next to three new ones)
- `icons_v2/_work/` also holds every raw generation, every assembled prompt, the generation logs,
  and the two rejected attempts (`bristles.a1.png`, `grip.a1.png`) as fallbacks.

## 2. What "better looking" meant (calibration)

I downloaded and looked at the seven live icons (`taurra-dr2-droplet`, `-stopwatch`, `-scrubber`,
`-hook`, `-infinity`, `taurra-dr-handwash`, `-soapbar`) and measured them with the new QC tool.

- They are bold: a thick even ink outline, about 18 to 22 px on a 1024 px canvas, with round ends.
- They are filled: a solid sandstone body, not an empty outline.
- The best one, handwash, is a small scene (a hand plus three rose bubbles with highlights), not a
  single shape. That is the bar the new set was built to beat.
- The old set is not fully consistent with itself: the "sandstone" fill drifts toward blush on
  soapbar and infinity, and rose covers anywhere from 2% to 21% of the icon.

The thin-line SVGs lose on all three counts: 2 px strokes at 40 px, no fill, one object each.

## 3. Decisions

**Raster, not vector.** GPT Image 2.6 through the Higgsfield CLI, one icon per call. It is the
same family of model the old set came from, it follows hex palettes and style references well, and
at medium quality it costs 0.5 credits, which is the only tier where four icons plus retries fit
in 4.61 credits (high quality is 1.5 per call, Recraft vector 2.5, Nano Banana Pro 2.0).

**Size and background.** 1:1, 1024 px, on flat cream #FBF1E5, then cut out to transparent RGBA
with the skill's procedure. I did not use the model's native transparent background: the spec
asked for the skill's procedure, and an untested mode would have cost a call to try.

**Colour treatment: six flat tones, one hue family.**

| Tone | Hex | Source | Role in every icon |
|---|---|---|---|
| Ink | #1F1410 | DESIGN.md primary | outline |
| Sandstone | #EAD9C4 | old icon set | main fill A |
| Desert Rose | #D97B5A | DESIGN.md tertiary | main fill B, now a large solid area instead of a hairline accent |
| Terracotta | #C86848 | the darker brand rose named in the spec | flat shade shape on rose |
| Clay taupe | #9E7B6E | DESIGN.md secondary | flat shade shape on sandstone |
| Blush | #F2BFA6 | **new**: a tint of Desert Rose | small secondary details (beads, bubbles, flakes, sparkles) |
| Cream | #FBF1E5 | DESIGN.md surface | small highlight shapes |

Why it stays cohesive: every tone sits in the same red-orange hue band as the existing palette,
and the QC tool measured 0.0% off-family hue on all four finals. Depth comes from two-tone cel
shading (flat, hard-edged shade shapes), so the "no gradients" rule in DESIGN.md is kept. Rose
plus terracotta now covers 20% to 48% of each icon, against 2% to 21% in the old set.

**How the colour is used per icon**

| Icon | Meaning from the PDP copy | Subject | Rose / terracotta | Sandstone / clay | Blush and cream |
|---|---|---|---|---|---|
| Silicone | "One non-porous material throughout, so nothing soaks in." | a droplet standing on a smooth slab, two beads beside it | the slab | the droplet | beads, highlights |
| Bristles | "Soft silicone bristles lift loose, dry skin from the surface." | brush head in side view, five upright bristles, flakes lifting off | the bristles | the pad | flakes, highlight |
| Grip | "A center grip pad stays secure, even in soapy hands." | a hand holding the scrubber (hang slot, chevrons, oval grip pad), soap bubbles | the scrubber and grip pad | the hand | bubbles |
| Touch | "Made for light, gentle circles rather than hard scrubbing." | a feather over one loose circular motion stroke, two sparkles | lower half of the feather | upper half, quill | sparkles, highlight |

The four subjects are the same four concepts approved in `skinreset_icon_design.md` (bead on a
surface, bristles on a pad, hand, feather), drawn as fuller scenes. The Grip scrubber was checked
against the product photo `Products/polish/final-01-hero.png`.

## 4. The pipeline

Files: `kit/icon_pipeline/` (`style.txt`, `subjects/<name>.txt`, `refs/`, `gen.sh`, `trim.py`).

1. **Calibrate.** Download the live icons, measure outline weight and colour shares.
2. **Style sheet, written once.** `style.txt` holds outline, palette, shading, bans and
   composition. Every call gets it verbatim.
3. **Style references on every call.** Three live icons (handwash, soapbar, stopwatch), flattened
   onto cream at 65% of a 1024 square, are attached to every generation.
4. **Anchor, then fan out.** One agent generates Silicone first. Once accepted, its raw image is
   attached to the other three calls as "an approved icon from this exact family", and those three
   agents run in parallel.
5. **One agent per icon.** Each runs `gen.sh` (one call), looks at the raw image, runs `trim.py`,
   looks at the cutout on the sand band, and scores it against a written hard-fail list.
6. **Budget is enforced by the script.** `gen.sh` refuses a third call for any icon and counts
   attempts by log file, so a failed download still counts as spent.
7. **Deterministic cutout and numbers.** `trim.py` follows the skill's procedure and prints
   metrics: edge cut, outline weight, share of each palette tone, off-family hue, see-through area.
8. **Director family review.** All four on one sheet at large and icon size, plus the numbers.
   Only icons that fail here get their brief rewritten and one more call.

**Why this beats the old one-shot matte prompt**

| Old pipeline | v2 |
|---|---|
| Style carried by one text paragraph | Text plus three live icons plus the set's own first icon as references |
| One accent "detail", no shading rule | Six named tones with a role each, cel-shading rule |
| QC by eye only | Eye plus measured outline weight, tone shares, hue check, edge check |
| Assumes the background is exactly #FBF1E5 | Measures the real background from the image border (it came back #FCF0E4, #FBEFE3, #FBEFE2, #FBEFE3) |
| Hard mask: cream fringe on edges | Soft alpha edge with the cream removed from edge pixels |
| Cream highlights inside a shape are punched out as holes | Highlights stay opaque; only areas ringed by an ink outline are treated as holes |
| No spend guard | Two-call cap per icon in the script |
| Icons judged one at a time | A set-level review that can reject icons that each passed alone |

The cutout fix matters on this page: the section sits on sand #F5E6D8, not cream, so punched-out
highlights and cream fringes would have shown.

## 5. Exact prompts

Every call used: model `gpt_image_2_6`, `--aspect_ratio 1:1 --resolution 1k --quality medium`,
three `--image-references` (`kit/icon_pipeline/refs/*.png`), plus the anchor image for Bristles,
Grip and Touch. The assembled prompt for each accepted icon is saved verbatim in
`icons_v2/_work/silicone.prompt1.txt`, `bristles.prompt2.txt`, `grip.prompt2.txt`,
`touch.prompt1.txt`. Each one is: style sheet, then (three icons only) the anchor sentence, then
` SUBJECT: ` and the subject text.

**Style sheet (all four)**

```
One single icon, centered, on a plain flat cream #FBF1E5 background, square 1:1 composition. It is one of a matching family of four icons for a premium bath brand, so follow this style sheet exactly.
STYLE: MATTE flat illustration, clean and bold like a sticker. The attached reference icons show the house style: match their thick outline, rounded line ends, rounded corners, matte finish and simplicity exactly. They are STYLE references only. Never copy their subjects.
OUTLINE: every shape has a thick, even, rounded ink #1F1410 outline of one single weight everywhere, about 2 percent of the image width (roughly 20 pixels on a 1024 pixel canvas), with round caps and round joins.
COLOUR: flat solid fills only, using exactly this warm earthy palette and nothing else. Two main fill colours, each covering a large area: sandstone #EAD9C4 and desert rose #D97B5A. Supporting tones: deeper terracotta #C86848 as a flat hard-edged shade shape on the rose areas; warm clay taupe #9E7B6E as a flat hard-edged shade shape on the sandstone areas; soft blush #F2BFA6 for small secondary details; cream #FBF1E5 for a few small crisp highlight shapes. Use all six tones. Shading is two-tone cel shading made of crisp flat shapes, never blended. The sandstone fill must be clearly darker than the cream background.
STRICTLY NO: gradients, soft shading, airbrush, gloss, 3D, drop shadow, ground shadow, texture, grain, gold, blue, green, grey, pure white, text, letters, logos, border, frame, background shapes or extra objects.
COMPOSITION: the complete icon sits in the middle and spans about 65 percent of the canvas, with generous empty cream margin on all four sides. Nothing touches or is cut by the image edge. Bold enough to read at 48 pixels: a few large shapes, no fine detail.
```

**Anchor sentence (Bristles, Grip, Touch)**

```
The LAST reference image is an approved finished icon from this exact family of four: match its colour balance, two-tone flat shading, outline weight and level of detail precisely, but draw only the subject described below.
```

**Silicone (accepted, attempt 1)**

```
SILICONE, meaning one non-porous material, so water beads on top and nothing soaks in. Draw a thick, smooth, pill-shaped horizontal slab of silicone with fully rounded ends. A single plump water droplet with a pointed top stands upright on the middle of the slab, resting on its surface, not sinking in. Slab: desert rose fill, with a terracotta shade band along its bottom edge and one short cream highlight streak near its top left. Droplet: sandstone fill, with a clay taupe shade crescent along its lower right and one small cream highlight on its upper left. Two small round blush water beads of different sizes, each with a tiny cream highlight dot, sit on the slab, one on each side of the droplet. The slab is wider than everything above it.
```

**Bristles (accepted, attempt 2)**

```
BRISTLES, meaning soft silicone bristles that lift loose, dry skin from the surface. Draw a brush head in side view. The base is a thin, flat, horizontal pad with rounded ends, only about one fifth of the icon's height. Standing upright on it in an evenly spaced row are five tall, thick, soft bristles with fully rounded dome tips, all the same height, each about three times taller than the pad is thick, with clear gaps between them. Bristles: desert rose fill, each with a narrow terracotta shade strip down its right side. Pad: sandstone fill with a clay taupe shade band along its bottom edge and one short cream highlight streak near its left end. Above the bristles float three small simple rounded flakes of different sizes being lifted away, drifting up and to the right: solid blush fill with ink outlines. Every outline, including the bristle outlines, has exactly the same thick weight as the pad outline. The colour layout is the opposite of the approved family reference icon: here the rose is on top, in the bristles, and the base is sandstone. No handle. No water droplets. Do not repeat the thick rose slab from the reference.
```

**Grip (accepted, attempt 2)**

```
GRIP, meaning a center grip pad that stays secure even in soapy hands. Draw one hand firmly holding a silicone body scrubber. The scrubber is an upright rounded-rectangle pad with very soft corners. It must read as a shower scrubber, not a bar of soap: near its top edge it has a small horizontal slot-shaped hanging hole that shows the background through it, and across its upper face it has two bold V-shaped chevron ridges drawn as thick terracotta lines. The hand comes in from the lower right: the thumb lies across the middle of the front of the pad, pressing on a raised oval grip pad whose rounded left end is clearly visible beyond the thumb tip, and the four fingers wrap around the right edge of the scrubber. A simple, friendly hand with correct anatomy, exactly one thumb and four fingers, the wrist ending in a clean rounded end inside the image. Scrubber: desert rose fill with a terracotta shade band along its bottom edge. Grip pad: terracotta. Hand: sandstone fill with clay taupe shade shapes on the underside of the fingers and wrist. Three round soap bubbles of different sizes float at the upper left: blush fill, each with a small cream highlight dot. No water droplets, no feathers, no text.
```

**Touch (accepted, attempt 1)**

```
TOUCH, meaning light, gentle circles rather than hard scrubbing. Draw one large soft feather held in the air, tilted diagonally with its tip toward the upper right and its quill toward the lower left. The feather vane is split lengthwise along the central quill into two colours: the upper half is sandstone fill, the lower half is desert rose fill with a narrow terracotta shade strip beside the quill. Two or three small notches in the vane edge. The quill is clay taupe and extends past the vane at the lower left. Below the feather, one open circular swirl stroke in ink, a single loose loop like a gentle circular motion mark, the same weight as the outline. Two small four-point sparkles in blush with cream centers sit near the swirl. No hand, no water droplets, no bubbles.
```

The rejected first-attempt wording for Bristles and Grip is in `icons_v2/_work/bristles.prompt1.txt`
and `grip.prompt1.txt`.

## 6. QC results

Final files, measured by `trim.py --qc`:

| Icon | Outline (px at source) | Outline / longest side | Rose + terracotta | Sandstone + clay | Off-family hue | See-through inside |
|---|---|---|---|---|---|---|
| Silicone | 24.5 | 3.2% | 48% | 20% | 0.0% | 0.0% |
| Bristles | 19.9 | 2.7% | 34% | 26% | 0.0% | 0.0% |
| Grip | 21.2 | 2.4% | 39% | 28% | 0.0% | 0.9% (the hang slot, intended) |
| Touch | 22.0 | 3.0% | 20% | 36% | 0.0% | 0.1% |

None is cut at the edge. All were checked on the sand band and on ink #1F1410 (no cream fringe,
highlights opaque, slot see-through).

**Regenerations, and why**

All four first attempts passed their own agent's QC. Two were rejected at the family review, which
is the step the old pipeline did not have.

- **Bristles, attempt 1 rejected.** My first brief gave it the same thick rose capsule base as
  Silicone, so the two icons had near-identical bottom halves. Its bristle outlines were also
  thinner (17 to 18 px) than its pad outline (21 to 25 px), and one flake was an outlined cream
  shape that cut out as a hole. The rewrite inverted the colour layout (rose bristles on a thin
  sandstone pad) and made all flakes blush. Attempt 2 fixed all three.
- **Grip, attempt 1 rejected.** The hand and bubbles were good, but the object was a plain rose
  block and the grip pad was a crescent hidden under the thumb. It read as a hand holding a bar of
  soap. The rewrite added the hang slot, two chevron ridges and a visible oval grip pad. Attempt 2
  reads as the scrubber.

**Known imperfections in the accepted set**

- **Grip shows a thumb and three fingers**, not four. Attempt 1 had four fingers but read as soap.
  I judged product truth more important. `icons_v2/_work/grip.a1.png` is the fallback.
- **Grip's chevrons are low contrast** (terracotta on rose). At about 48 px they are two faint
  bands; the slot and the oval grip pad carry the read at that size.
- **Grip has no cream highlight on the scrubber body**; the other three have one.
- **Bristles outline is 19.9 px**, 0.1 under the 20 px floor I set for the agents, and its
  bristles are closer together than briefed. I accepted it: it is even within the icon and reads
  correctly.
- **Outline weight is not identical across the set.** When each icon is fitted to the same square
  box, Grip's outline is about 25% lighter than Silicone's because Grip is the tallest icon. It
  is not obvious on the sheets, but it is measurable.
- **Touch is the lightest in colour** (20% rose family against 34% to 48% for the others).
- **Silicone's droplet overlaps the slab slightly** rather than resting exactly on its top edge.

## 7. Open questions for Nadil

1. **Blush #F2BFA6 is the one tone not already in DESIGN.md or the spec.** It is a tint of Desert
   Rose, the same hue, used only for small details. Say if you want it out.
2. **Grip: three-finger version (accepted) or the four-finger soap-like version (`grip.a1.png`)?**
   A third try costs 0.5 credits; 1.61 remain.
3. **The wiring step changes two written rules.** COMPONENTS.md section 5 says benefit icons are
   "line-art icon 40px ink", and the 2026-11-17 exception there covers animated SVG sub-parts,
   which a PNG cannot do. These icons also want more than 40 px to show their detail; 64 to 96 px
   suits them. Both need your sign-off before the build.
4. **Outline weight** landed at 20 to 24 px, slightly bolder than the live `taurra-dr*` set (18 to
   22 px). If these ever sit beside the old icons in one row, the old ones will look a touch finer.

## 8. Reusing and improving the pipeline

To make a new set with the same look: write one `subjects/<name>.txt` per icon (meaning, shapes,
which tone goes where, what must not appear), then from `kit/icon_pipeline/`:

```
./gen.sh <first-icon>                                   # anchor, 0.5 credits
cd /tmp && python3 -I <repo>/kit/icon_pipeline/trim.py <raw.png> <out.png>
./gen.sh <other-icon> <repo>/icons_v2/_work/<first-icon>.raw1.png
```

`trim.py --selftest` checks the cutout logic; `trim.py --qc <png>` measures any existing icon.

What I would change next time:

- **Give sibling icons different silhouettes and colour layouts in the first briefs.** The
  Bristles retry was caused by my brief, not by the model. A one-line "shape and colour map" for
  the whole set before writing any subject would have saved a call.
- **Name the product's identifying features in the first brief** whenever the product appears
  (hang slot, chevrons, grip pad). That would have saved the Grip retry.
- **Make the paths arguments.** `gen.sh` writes to `icons_v2/_work` and `trim.py` has the sand
  band and the palette hard-coded; a second set needs an output folder argument.
- **Equalise outline weight on export.** `trim.py` already measures it, so a final step could
  scale each icon onto a common square canvas so outlines match exactly at equal display size.
  I did not do it here because the spec asked for files trimmed to content.
- **Try the model's native transparent background** on a set with spare credits. It would remove
  the colour keying entirely.
- **Higher quality tier when credits allow.** High quality is 1.5 credits per call; medium was the
  ceiling for this budget.

## 9. What was not checked

- The icons in the live section at their real rendered size. Small-size judgement comes from
  downscaled sheets on the sand band colour.
- The French titles (Picots / Prise / Toucher): the icons carry no text, so nothing should change.
- Whether attempt-2 Grip or attempt-1 Grip converts better; that is a taste call, see question 2.
