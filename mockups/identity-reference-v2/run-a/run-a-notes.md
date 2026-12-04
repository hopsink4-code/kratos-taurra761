# Run A: The Lull, Refined

> **Superseded by `BRAND.md`** for the Sage/Bay colors specifically: as of 2026-11-29 those two
> are Basalt `#9B9D99` and Obsidian `#201F22` (volcanic-rock recolor, colors only — see `BRAND.md`
> section 2 and its changelog). Everything else in this file is unchanged.

Deliverable: `taurra-brand-guide-a.html` (self-contained, about 1.8 MB, 1440 px wide; fonts and the real wordmark are embedded and there are no external requests).
Builder: `src/build.py` (`python3 build.py` regenerates the guide from exact geometry).

## What changed and why

Nadil's verdict on the lull: the colour waves, the palette and the type pairing work, but the cast mark looked basic. A flat, filled gap reads as an anonymous block.

Two things were wrong with it. Its silhouette was a plain rectangle with one notch. And the idea (cast negative space) only works if someone explains it. A stranger needs to see something deliberate without the explanation.

## The mark: the Lull Tile

**Construction.** Every edge is measured from `logo-real.png`. Nothing is drawn by hand.

1. **Source.** Take the last pause in the name: the gap between the second **r** and the **a**. The x-height is 149 units and the stem is 48 units.
2. **Cast.** Slide the two letters one stem apart and cast the space between them solid. That gives one quarter-piece.
3. **Mirror.** Mirror that piece four ways about the corner where the r's arm meets its stem. The result is a closed tile, 280 × 298 units (about 1.88 : 2).
4. **Outer bites.** The four outer bites are the bowl of the a (r 82.31).
5. **Window cusps.** The four cusps around the inner window are the shoulder of the r (r 31.62).
6. **Check.** The build script asserts that the hand-written SVG path equals the shapely union of the four casts. If the geometry drifts, the build fails.

**Why it no longer reads as basic.**

- **Silhouette.** It is a scalloped hourglass with a cusped window, a shape you can name after one look. The old flat block had no recognisable outline.
- **It tessellates.** Laid edge to edge, the bites meet as round beads and the windows line up, so the mark becomes a wall. For a bath and body brand, the logo is literally a bathroom tile. This is the ownable idea.
- **It holds at small sizes.** The window survives down to 16 px and is the last detail to go, so it still works as a favicon and app icon.

**The eight finishes** (section 02):

| | Finish | What it is | Use |
|---|---|---|---|
| A | Solid | The default | Everywhere |
| B | Inlay | The four casts separated by a grout line | Print, emboss |
| C | Two-tone | Umber and Clay halves | Packaging |
| D | Lit window | Clay shows through the window | Seals, stickers |
| E | Line | One hairline | Foil, stitch |
| F | **Tide** | The approved colour waves poured into the tile as four inset bands | Campaign |
| G | **Fossil** | Tile in the ground colour, debossed (shadow top-left, light bottom-right) | Box lids, tissue |
| H | **The Turn** | The same four casts rotated rather than mirrored, a pinwheel | Motion only |

Tide and Fossil are new in this run:

- **Tide** puts Nadil's favourite part, the colour waves, inside the mark itself.
- **Fossil** is the quiet-premium finish: the mark pressed into the box, not printed on it.

**What was kept from the approved candidate:**

- The five-lull "name row" (t·a, a·u, u·r, r·r, r·a) survives as a secondary pattern on tapes, so the original candidate's DNA stays in the system.
- The colour waves are still the centrepiece of section 04. Their scallop edge is the a's bowl arc, scaled.

## Palette

| Name | Hex | Role | Meaning |
|---|---|---|---|
| Chalk | #F9F7F2 | Ground | The white: paper, card stock, the page behind long copy |
| Oat | #E8E0D4 | Ground | The everyday ground: wrap, boxes, web sections; latte warmth |
| Pumice | #9D988F | Support | The grey that pairs with Chalk: hairlines, captions, quiet type |
| Basalt | #9B9D99 | Accent | The cool note, a calm counterweight to Clay |
| Obsidian | #201F22 | Signature | Volcanic rock, the tile's home colour: seals, lids, dark grounds |
| Carbon | #1E1C1A | Ink | Warm near-black for text and the deepest ground; never pure black |
| Umber | #6A5446 | Support | Depth for Clay: tonal tiles, small labels, the darker tape |
| Clay | #B98B6F | Wordmark | The wordmark colour, fixed; everything else is arranged around it |

- **Proportion.** Chalk 34, Oat 22, Obsidian 12, Clay 10, Carbon 9, Basalt 6, Umber 4, Pumice 3.
- **Product colours.** No product colours (pink, grey or black scrubbers) appear as photos, swatches or hex values. Pumice and Carbon are warm brand neutrals, not product shades.

## Type

All three families are embedded as woff2 in the HTML.

| Family | Role | Used for |
|---|---|---|
| **Newsreader** (300/400 + italics) | The voice | Headlines and the sentences on packaging. The light italic carries the quiet-premium tone. |
| **Hanken Grotesk** (400/500/600) | The hand | Body, interface, labels and prices. A plain, warm grotesk that never competes with the wordmark's geometric letters. |
| **DM Mono** (400/500) | The measure | Notation: batch numbers, colour codes, construction labels. |

## Rejected directions

| Direction | Why rejected |
|---|---|
| **The flat r·r block** (the approved candidate's cast mark) | The verdict this run answers: an anonymous rectangle. |
| **Pause pair** (r·r and r·a side by side) | Still two blocks; it doubled the plainness instead of fixing it. |
| **180° interlock** of two r·a casts | It closed into a near-square and lost both the bites and the window. |
| **Circle crop of the reversed wordmark** | It reads as a generic monogram badge and relies on the letters rather than the lull. |
| **Rings only** (concentric bands, no tile) | Pretty, but it is a pattern, not a mark. It became the Tide *finish* instead. |

**From the other three candidates:**

- **twin-axis:** its doubled-letter axis thinking informed the four-way mirror. Borrowed.
- **the-index:** its 4/3 waterline ribs informed the Tide finish's inset bands. Borrowed.
- **the-hold:** its top-edge holds were not borrowed. They point toward hardware, and the tile should stand on its own without a product reference.

**Prior art, stated plainly:** four-way mirrored, scalloped tiles exist in Moroccan zellige and in cement-tile catalogues. What makes this one Taurra's is that every curve is measured from the Taurra wordmark. Any other brand that drew a similar tile would end up with different radii and proportions.

## Open questions for Nadil

1. **Does the cusped window read too ornamental or Moroccan for a quiet-premium bath brand?**
   - Fallback if yes: a square window (drop the r-shoulder cusps). The outer bites alone still carry recognition.
   - I kept the cusps because they are the r, and the derivation is the point.
2. **Bay or Clay as the tile's home colour?**
   - The guide makes Bay (deep green) the signature, so the tile never competes with the Clay wordmark (see the "Don't: Clay tile beside the Clay wordmark" rule in 08).
   - If you want a warmer brand, Umber is the alternative.
3. **Tile only, or tile plus the five-lull name row?**
   - The guide keeps the name row as tape and secondary pattern.
   - If the system feels like it has two ideas, the name row can retire and the tile carries everything.

## Verification done

- Rendered the full page in headless Chrome at 1440 px wide and reviewed every section: cover, 01 to 08 and footer. These rendering defects were fixed:
  - stop-marks not rendering;
  - the type specimen overflowing its panel;
  - the favicon panel layout;
  - construction label clipping and contrast;
  - the muddy cover accent;
  - sliver artefacts in the Tide bands.
- The real wordmark is used unchanged: Clay #B98B6F on light grounds and Chalk on dark. A recoloured version appears only as the crossed-out "Don't" example.
- No product imagery anywhere. No exclamation marks in copy.
