# Taurra identity showcase — notes

Run date: 2026-11-28. Spec: `identity_showcase_spec.md`.

**Open this:** `mockups/identity-showcase/taurra-identity-showcase.html` (one self-contained file, desktop width, fonts and images embedded). A full-page preview image is next to it: `taurra-identity-showcase.png`.

Status: proposal. Nothing here is live, nothing was committed, and no theme file was touched.

---

## 1. The device that was chosen: the cove

**The rule in one line:** Taurra rounds the inside of a joint and never the outside of a shape.

The four rules as they appear on the sheet:

1. **Everything is held.** Every block touches an edge of its surface or another block. No floating cards, pills or badges.
2. **Square outside, coved inside.** Outside corners are square, like tile. Where two things meet, the inside corner is a concave quarter-circle.
3. **One radius.** It is 1u, and u is half the height of the wordmark on that piece (a quarter of the short side where there is no wordmark).
4. **Dry and wet.** One hue per surface in two tones. The ground is the dry tone, what is held is the wet tone. The hue is the finish. Selection is shown by reach, not by an outline.

**Why this one.**

- **It is true to the product.** Every joint in a bathroom is closed with a concave bead of silicone. Taurra works in silicone and its storage holds by contact, not by drilling. The device is that joint, drawn.
- **It passes the fragment test.** A crop with one joint in it and no logo, type or product is still recognisable (section 04 of the sheet shows six).
- **It is the opposite of the common habit.** Most brands round the outside of their boxes. This rounds only where two things touch.
- **It scales to products that do not exist yet.** It does not depend on The Polish's shape or texture.
- **It carries colour as information**, the structural idea from the tier-system mood image: hue is the finish, tone is ground or held, and on the box edge the step height is the object.

**The three that were not chosen** (files in `candidates/`, screenshots in `candidates/shots/`):

| Candidate | What it became | Why it lost |
|---|---|---|
| Mount mark (`mount-mark.html`) | The designer dropped the corner crosshairs as generic and proposed one level line with a peg measured from the wordmark's "t" | A block on a rule reads as a tab indicator or slider handle. It also puts a line in contact with the wordmark. |
| Batch stamp (`batch-stamp.html`) | "The dial": a round mould date stamp, twelve nubs, a chevron on the month | Still the cataloguing habit of Bench, drawn instead of typeset. Reads as a clock or spinner when small. Needs real batch dates from the supplier. |
| Material grain (`material-grain.html`) | "The parting line": chevron ribs that swap ink and ground at a centre spine | The most striking of the four, but it is a diagonal stripe system, which is the territory of one of the brands you named as not to be copied. Depends on one product's texture. |
| Free exploration (`free-cove.html`) | The cove | Chosen. |

No blend. One idea survived from the mount-mark candidate, in spirit only: things attach to an edge and are positioned from it. The final sheet is a single device.

## 2. What was kept and what changed from Bench

**Kept**

- The wordmark file, untouched, in its two states: clay `#B98B6F` on light, light on dark. The light version is the same file with the colour swapped and the shape identical.
- Restraint: flat colour, no gradients, two type families, no icon rows, no badges.
- Your standing taste: one sentence with the Add to bag button and nothing else, no labelled thumbnail rows, no usage instructions, no hanging story.
- Voice rules: no exclamation marks, no urgency, material facts only.

**Changed**

| | Bench | This proposal |
|---|---|---|
| Signature | None of its own (spec-sheet convention: part numbers, "Plate 01") | The cove |
| Grounds | Cool grey `#EEEEEB` | Warm Bone `#EFE9DF`, Chalk `#FAF6EF` |
| Accent | One signal blue `#1C3FD1` | No accent. Colour comes from finish pairs (dry and wet tone of one hue) |
| Finish colours in the interface | Kept out of it | They are the interface: the page takes the pair of the selected finish |
| Type | Archivo + Geist Mono | Newsreader (names, display) + Hanken Grotesk (everything else). No monospace |
| Naming | TR-01 part numbers everywhere | No part numbers as decoration. On packaging the step height on the box edge identifies the object |
| Corners | Square everywhere | Square outside, coved at joints |

Palette (all hex values are on the sheet): Bone, Chalk, Grout, Stone, Umber, Clay (wordmark only), plus pairs for Pink, Gray, Black and placeholder pairs for Sand, Clay, Sienna. Light text on every wet tone was checked at 4.7:1 or better; Umber text on every dry tone at 7:1 or better.

## 3. Open questions for Nadil

1. **Is the cove the device?** The honest risk: concave-shouldered tabs also appear in browser tabs and in a current interface trend. What separates Taurra's version is the full rule (square outside corners, nothing floats, dry and wet tones). If it reads as a trend to you instead of yours, the parting line is the strongest alternative, with the stripe-system caveat above.
2. **Finish colours as the interface.** The page ground turns pink, gray or near-black with the selected finish. That reverses the Bench rule of neutral grounds only. The alternative keeps the cove but runs every page in the house pair (Bone and Umber) with colour only on packaging.
3. **The wordmark colour on finish surfaces.** Clay `#B98B6F` is too weak on every dry finish tone and on Bone it is 2.5:1, fine for a logo but not for text. I ruled that on finish surfaces the wordmark is always light, held on the wet tone. Confirm, or say it must appear in clay on every piece.

## 4. Decisions made without you (no one was available mid-run)

- **Serif for names.** Bench had no serif, and you approved its fonts. I brought in Newsreader because a bracketed serif repeats the device inside the letters. Archivo can replace Hanken Grotesk without touching anything else if you want it back.
- **"The hold"** (one wall, one ledge, two coves) is used as favicon, app icon and avatar where the wordmark cannot fit. It is a new small mark alongside the wordmark, not a replacement for it. Say so if you want no secondary mark at all.
- **"Held, not drilled."** appears once, as a type specimen line. It is not an approved tagline and should not be used as one without your sign-off.
- **Sand, Clay and Sienna hex values and "Object 02 to 04"** are placeholders. I did not name unreleased products on the packaging.
- **Pink, Gray and Black hex values** are estimated from product photographs, not measured from the product.
- **The Gray product image** is the Pink photograph desaturated, for the mockup only.
- **Copy** uses only facts already on the live page: soft-molded silicone, BPA-free, non-porous, 125 × 93 mm, CA$24.99, two for CA$37.49, 30-day returns. No reviews, counts or performance claims.
- **Spec item 8** (one more surface): I chose a care card, a shipping label and packing tape.

## 5. Not done, not checked

- No mobile layout. The sheet is desktop width only, as specified.
- No motion.
- Rendered and checked in Chrome only.
- No trademark or similarity search on the cove or on "the hold" beyond my own judgement.
- `BRAND-IDENTITY-2026.md` in the vault and `DESIGN.md` in the repo were not edited. They still describe Bench and Desert Rose.

## 6. Files

- `taurra-identity-showcase.html` — the deliverable.
- `taurra-identity-showcase.png` — full-page preview.
- `src/showcase.src.html` and `src/build.py` — the editable source. Run `python3 src/build.py` to re-embed fonts and images into the deliverable.
- `assets/` — the light wordmark state and a resized product image, generated from `mockups/redesign-assets/`.
- `candidates/` — the four exploration files and their screenshots.
