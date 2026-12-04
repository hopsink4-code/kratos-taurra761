# Run B: The New Source

**Winner: The Draft.** One fixed warp and a new weft for every collection.

Date: 2026-11-28. Fable ran this with full creative control, independently of Run A (the lull).

## Deliverables

| File | What it is |
|---|---|
| `taurra-brand-guide-b.html` | The brand guide: self-contained, visual-first, 0.79 MB, fonts and images embedded, no external requests |
| `candidates/the-draft.html` | Winner sketch |
| `candidates/analemma.html` | Rejected sketch |
| `candidates/two-lights.html` | Rejected sketch |
| `candidates/held-word.html` | Rejected sketch |
| `candidates/the-dip.html` | Rejected sketch |
| `src/weave.py` | Weaving-draft engine. It computes the real drawdown; `python3 weave.py` runs a self-check |
| `src/build.py` | Builds the guide. It asserts no exclamation marks and no external references |
| `src/candidates.py` | Builds the five candidate sketches |
| `src/fonts/` | Bodoni Moda, Instrument Sans and Fragment Mono (woff2, open licence) |
| `src/wm-raw.png` | `logo-real.png` alpha recoloured to Raw, for dark grounds only |
| `src/wm-carbon.png` | The same, but used only in the guide's "don't recolour" tile |

Rebuild with `cd src && python3 build.py && python3 candidates.py`.

## Phase 1: candidates

Each candidate came from a different domain. None of them derives from the word "taurra" or from any product.

### 1. The Draft (textile notation): WINNER

**Law.** Every Taurra surface carries a square of cloth, shown with the recipe that wove it. A weaving draft has four parts:

- **threading:** which shaft each warp end is on;
- **tie-up:** which shafts each treadle lifts;
- **treadling:** which treadle each pick uses;
- **drawdown:** the cloth those three produce.

The mark is a real working draft. Thread it on a 4-shaft loom and it weaves.

**Why it wins:**
- **No branding prior art.** Weaving drafts appear in weaving instruction (Handwoven, Joy of Weaving) and nowhere as a brand identity. Cloth with notation along two edges gives an L-of-dots silhouette that no logo family has.
- **It is a system, not a picture.** The 16-end Taurra warp never changes. Each collection gets its own treadling, so towels, candles and shelving each get their own cloth, and all of them are visibly kin. A new category is just another weft, with nothing to redraw.
- **It signals a women's brand structurally, not literally.** Weaving is a craft long kept and handed down by women. The guide never says so with pink or an icon.
- **It has a built-in living detail.** A weft number and batch line ("T-16 / 1 2 3 4 3 2 / Batch 11.26") can appear on every surface. That replaces the analemma's moving-date idea.

**Risks:**
- At small sizes the 8-end draft clogs.
- Too much notation can feel technical.

**Mitigations:**
- Size tiers: the full draft above 48px, a 4-end small draft from 24 to 48px, and a cloth-only swatch below 24px.
- The notation is always dots in one colour.
- Never set text on full-volume cloth.

### 2. The Same Hour / Analemma (astronomy): rejected, done before

**Law.** The figure-eight the sun traces at one fixed hour across a year, with a dot that moves with the month.

**Why rejected.** The shape is already in use as a mark:
- [Analemma Wines](https://www.onegirloneglassoneworld.com/the-figure-8-analemma-wines/) uses a figure-eight logo.
- [Analemma8](https://analemma8.com/pages/our-story) is a jewellery brand, close to our audience.
- [Analemma Design](https://www.analemmadesign.com/copy-of-about) also uses it.

**What I kept.** The living-date idea survives in the Draft as the weft and batch number.

### 3. Two Lights (painting, domestic light): rejected, not ownable

**Law.** Every form casts two shadows, one cool from the window and one warm from the lamp.

**Why rejected:**
- Shadow logos are a stock template category ([BrandCrowd shadow logos](https://www.brandcrowd.com/maker/tag/shadow)).
- Offset colour doubles are TikTok's territory.
- As flat graphics, the two shadows read as a drop-shadow effect.
- Doing it at a premium level would need photography or 3D, which this brief excludes.

**What I kept.** The warm/cool balance lives on in the palette: Indigo and Woad against Madder and Weld.

### 4. The Held Word (music notation, fermata): rejected, too close to Run A

**Law.** One word in every line is held, marked with the arc a musician reads as "linger here".

**Why rejected:**
- As a typographic rule it is ownable, but "a pause" is the same idea as Run A's lull, so the two runs would not be different.
- On its own, the glyph reads as an eye or a dome, which would earn the "basic" verdict again.
- The fermata is public notation, so it could not be protected as a mark.

### 5. The Dip (studio ceramics): rejected, a trend

**Law.** Every surface is half-dipped, with glaze above and raw below, and one bead where it ran.

**Why rejected:**
- Dip-dye and dipped objects are a widespread craft aesthetic. A stranger would read "dipped", not "Taurra".
- The bead reads as a drip: messy, and it suggests a paint brand.

### Prior-art check against the named references

| Reference | How it differs |
|---|---|
| Nothing | Dot-matrix type is its signature. The Draft's dots are notation around cloth, not letterforms, and they are never used as type. The family resemblance stays at "dots", which the brief allows. |
| TE (teenage engineering) | Shares the technical-diagram honesty, but TE is product-engineering. The Draft is textile. |
| So Matcha, Noova, Taste MOD, Midnight Book Club, Jolly Lush, Rhode, Konsilee | No woven or notation systems. |
| Aesop | Aesop's craft cue is pharmacy typography. Ours is the loom. |

Weaving references used:
- [Handwoven: reading a multi-shaft draft](https://handwovenmagazine.com/learn-to-read-a-simple-multi-shaft-draft/)
- [Joy of Weaving: how to read a weaving draft](https://joyofweaving.com/articles/how-to-read-a-weaving-draft/)

## The system

| Part | Spec |
|---|---|
| Warp T-16 | `1 2 3 4 3 2 1 4 1 4 3 2 3 4 1 2` on 4 shafts. A rosepath-like point with one broken turn (ends 9 to 12), so it is not a stock draft. It never changes. |
| Tie-up | 2/2 twill on treadles 1 to 4 ({1,2} {2,3} {3,4} {4,1}), plus tabby on treadles 5 and 6 ({1,3} {2,4}) |
| Weft 01 Morning | Treadled as drawn in: diamonds. The signature cloth and the mark's cloth. |
| Weft 02 Sunday | `1 2 3 4`, a straight twill: a steady diagonal |
| Weft 03 Linen | `5 5 6 6`, a doubled tabby: a quiet rep rib, the plainest |
| Weft 04 Evening | `1 2 3 4 3 2`, a point twill: chevrons |
| Mark | The first 8 ends woven to Morning: threading above, tie-up top right, treadling down the right, cloth bottom left |
| Size tiers | Full draft at 48px and above. Small draft (4 ends) from 24 to 48px. Swatch (cloth only) below 24px. |
| Finishes | Raw (primary), Indigo (signature), Carbon, Madder, one-colour Carbon (print and emboss), Woad, Weld, tonal Indigo |
| Pattern volumes | Full volume: one surface per pack, never more. Tonal volume (Indigo on Indigo, Raw on Raw) is the default. |
| Wordmark | `logo-real.png` unchanged: #B98B6F Clay on light grounds, Raw on dark grounds. The mark never touches it; a hairline separates them in the lockup. |

## Palette: "Eight dyes"

| Name | Hex | Role | Share | Meaning |
|---|---|---|---|---|
| Raw | #F3F0EA | Ground | 34% | Undyed thread: the white of paper, card, tissue and long copy |
| Ash | #A7A49E | Support | 12% | Wool grey, the partner to Raw: hairlines, captions, quiet type |
| Woad | #93A6B8 | Accent | 8% | The first, palest dip of the indigo vat: soft, cool grounds |
| Weld | #CFAE5E | Light | 4% | Weld yellow, used like lamplight: small, warm and rare |
| Clay | #B98B6F | Wordmark | 9% | The wordmark colour, fixed. The other seven are dyed around it. |
| Madder | #9A4535 | Warm accent | 7% | Madder-root red: the confident warm note, never pink, never loud |
| Indigo | #26324A | Signature | 16% | The deep vat, twelve dips: Taurra's own dark ground |
| Carbon | #1F1D1B | Ink | 10% | Iron black: text and the deepest ground, never pure black |

- **Grey/white pair:** Ash and Raw.
- **Near-black:** Carbon.
- **No pink anywhere.** The feminine signal comes from the Didone voice, the craft lineage and the warmth of Madder and Clay.

## Type: "Three voices"

| Voice | Face | Designer, licence | Job |
|---|---|---|---|
| The voice | Bodoni Moda | Owen Earl, OFL | Headlines, covers, pull quotes, one held italic phrase per sentence. High-contrast Didone with optical sizes, so it stays fine at 96px and sturdy at 14px. |
| The hand | Instrument Sans | Instrument, OFL | Body, UI, navigation, buttons. It has a width axis: 100 for reading, 75 for tight labels. |
| The notation | Fragment Mono | Wei Huang, OFL | Weft numbers, hex codes, batch lines, captions. Capitals, tracked +8%. |

**Why this is not a lazy pairing.** Each face is chosen for a specific job in the system, not for "serif plus sans":
- The Didone carries the editorial, fashion-adjacent women's register with no literal cue.
- The mono is the draft's own handwriting, because a weaving draft is notation.
- None of the three is a default Google pairing like Playfair with Lato or Inter. Times New Roman is not used.

## Verification (2026-11-28)

- **Render.** The guide renders cleanly in headless Chrome at 1440px; the page is 14,391px tall.
- **Visual review.** Every section was checked slice by slice.
- **Fixes made during review:**
  - The social-profile label had escaped to the page bottom (missing `position:relative`).
  - The tissue label was hidden under the paper.
  - The Raw segment of the proportion bar had no edge.
- **Copy.** No exclamation marks, which is asserted in `build.py` and checked in all five candidate pages.
- **External requests.** None: no external `src`, `href`, `url()` or `@import` in the guide or the candidates.
- **Wordmark.** `logo-real.png` is embedded byte-for-byte unchanged (8 uses on light grounds). The Raw recolour appears only on dark grounds.
- **Forbidden content.** No product photography, no product geometry, no "The Polish", no scrubber or caddy. Pink appears only inside the "don't add pink" rule tile.
- **Not checked.** Mobile widths. The guide is a 1440px desktop document, like Run A's.

## Open questions for Nadil

1. **Indigo or Carbon as the signature dark ground?** I chose Indigo. It is warmer, more ownable and reads as dyed cloth. Carbon is safer and closer to the current site. The guide shows both finishes, so either can be promoted.
2. **Is the notation too technical for the customer?** Every surface carries a weft number and dot strip, such as "T-16 / 1 2 3 4 3 2". I think that is the charm, a quiet "made by hand, in rows" proof. If it reads as engineering, the fallback is cloth-only marks, with notation kept for packaging edges and the about page.
3. **Natural-dye names and open-licence Bodoni Moda: keep or upgrade?** The palette is named for real dyes (Woad, Weld, Madder, Indigo). That fits the loom story but drops the current Bone/Sand/Clay/Mist/Onyx names. Separately, a paid Didone such as Canela or GT Super would give more refinement and exclusivity than Bodoni Moda. Your call on budget.
