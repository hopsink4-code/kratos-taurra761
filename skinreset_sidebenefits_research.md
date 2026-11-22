# Skin-reset "How It Works" redesign — video center, benefits flanking — research report

Research only. No theme files touched, no `shopify theme check` run, nothing committed.
Spec: `skinreset_sidebenefits_research_spec.md`. Date: 2026-11-17.
Four parallel research tracks ran to completion and reported back before this file was written.

Provenance marks used throughout:

- **(V)** verified by the orchestrator directly in this repo, or recomputed by the orchestrator.
- **(T1) (T2) (T3) (T4)** reported by that track and not independently re-checked, except where a (V) sits beside it.
- **(A)** an assumption, usually an average glyph width. Every pixel figure that depends on text wrapping is arithmetic, not a render.

---

## 0. Executive summary

**Proposal.** Rewrite the internals of `sections/taurra-orbit.liquid` so the square skin-reset
video sits in the middle of a three-column grid with benefit callouts on both sides. Each callout
is one Shopify block: a 40px ink icon, then a one-word heading set as a real `<h3>`, then one
short sentence. The numbered list, the number badges, the video-synced highlight and the progress
track all go.

**Count.** Four benefits, split two and two. This is the count the reference uses, the count six
of nine other real examples use, and the only count where the layout is symmetric whichever way a
theme fills it. Three works (two left, one right, the single one centred); five and six work with
a caveat on narrower desktops (section 3.4).

**Content.** Silicone / Bristles / Grip / Touch (section 5, Set C). Every heading names something
visible in the video, all four are tool-mechanism claims inside the compliance lane, and the set
keeps the spirit of "Material / Skin / Gentle": Silicone is Material, Touch is Gentle, and
Bristles replaces "Skin", which was the one heading that drifted toward an outcome claim.

**Icons.** One `image_picker` per block, with a built-in ink placeholder glyph in a fixed 40 x 40
slot when the picker is empty. Ink contrast is 14.75:1 on sand and 16.14:1 on surface (V), so
contrast is not a constraint at any proposed stroke width.

**File decision.** Yes, it fits in the existing section file. Rewrite `taurra-orbit.liquid` in
place and extend the existing `feature` block, no new section file (section 7.6).

**Confidence.**

| Area | Confidence | Why |
|---|---|---|
| Count and split (4, 2-and-2) | High | Measured on ten live pages (T1), two captures re-checked by eye (V) |
| Grid arithmetic | High | Recomputed (V): 324 / 480 / 324 at a 1200px container |
| Text wrapping and section heights | Medium | Assumed glyph widths, no browser render |
| Contrast | High | Recomputed (V), matches DESIGN.md's own published ratios |
| Icon mechanism | Medium | SVG upload through the theme-editor picker is untested on this store |
| Copy | Medium-high | Facts traced to file lines (T4); the grip claim is thinly sourced; fr-CA needs a native reader |

**Three things Nadil should know before reading further.**

1. The benefit heading cannot be bold on this site without fighting the stylesheet.
   `assets/taurra-desert.css:48-65` forces every `h3` inside `#MainContent` to Libre Caslon
   Display, weight 400, ink, with `!important` (V). The reference's "Energy" is 24px at weight
   900. Ours gets its prominence from size and typeface instead: 24px display serif over 15px
   sans. See section 3.6 and open question 1.
2. The section directly above this one is the stats bar, which is also four icon + heading + text
   units, because `taurra_hotspot` is disabled (V). Two icon rows back to back is a real design
   risk that this research can flag but not settle. See section 4.2 and open question 3.
3. The live copy in this section is partly outside the compliance lane already ("Reveals what's
   underneath / Smoother, fresher skin under every pass", "cleared in seconds"). The redesign
   removes it.

---

## 1. Current state audit

All (V) unless marked.

### 1.1 The instance

`templates/product.json`, key `taurra_orbit_skinreset`, type `taurra-orbit`. It is the only
consumer of that section type anywhere in `templates/` (V; T2 also searched `sections/*.json` and
`config/*.json`).

| Setting | Value |
|---|---|
| kicker | How it works |
| heading | A reset for your skin, every time |
| highlight | reset (coloured #C86848 via the phrase-gated `.tor-hl` span) |
| poster | `polish-skinreset-poster.jpg` |
| video_1080 / video_720 | Shopify CDN mp4, 1080p and 720p |
| padding_top / padding_bottom | 60 / 60 |

Four `feature` blocks, in order:

| Block | Title | Text | Lane status (T4) |
|---|---|---|---|
| sr1 | Lifts away the old | Surface buildup and dead skin, cleared in seconds. | Out: "the old" implies renewal, "cleared in seconds" is a timed result |
| sr2 | Reveals what's underneath | Smoother, fresher skin under every pass. | Out: below-surface wording plus a comparative outcome |
| sr3 | Gentle, not abrasive | Soft silicone bristles do the work, not pressure. | OK |
| sr4 | Every shower, reset | Part of the daily routine, not a once-a-week treatment. | Mild caution on "treatment" |

### 1.2 The page around it

PDP order, with disabled sections marked:

`main` · `taurra_video_stories` · `ugc_marquee` · `taurra_problem` · `taurra_statsbar` ·
`taurra_hotspot` **(disabled)** · **`taurra_orbit_skinreset`** · `taurra_before_after` ·
`taurra_ritual` · `taurra_versus` · `taurra_moneyback` · `related-products` **(disabled)** ·
`taurra_face_reviews`

So the rendered neighbour above is `taurra_statsbar` (Shrine `icon-bar`, four cards: Anti-Mold /
30 Sec / Years / 1-3 Days), and below is `taurra_before_after`. The other instance, `taurra_orbit`,
is gone from both `sections` and `order` and is not resurrected anywhere in this report.

### 1.3 The section file as built today

`sections/taurra-orbit.liquid`, 225 lines.

| Aspect | Today | Line |
|---|---|---|
| Container | max-width 1200, side padding 20px, 40px at 990 and up | 29, 30, 63 |
| Layout | one column, gap 28; at 990 and up `minmax(0,504px) minmax(0,1fr)`, gap 56 | 39, 65 |
| Stage | 1:1, hairline border, radius 20, `--dr-card` fill | 40 |
| Video | 1080 x 1080, `muted loop playsinline preload="none"`, 720p source under 750px | 86-91 |
| List | `<ol>` of blocks, 36px number badge, title is an Inter 700 17px `<span>`, text 15px / 1.55 | 47-58, 104-114 |
| Sync | `timeupdate` sets `is-active` on the item for the current quarter of the loop | 131-148 |
| Progress track | 2px bar with a tick per block, `linear` transition | 42-46, 95-102 |
| Playback | metadata preloaded within 600px, plays in view at 0.35 threshold, pauses out of view, poster only under reduced motion | 137, 149-166 |
| Reveal | 12px rise and fade, 400ms, once | 67-70, 170-184 |
| Schema | `max_blocks: 4`, one block type `feature` (title, text) | 191, 202-211 |

### 1.4 Defects found in the live section (T2, confirmed by reading the file)

- **False affordance.** Items have `cursor: pointer`, a hover border, an `:active` nudge and a
  `:focus-visible` outline (lines 48-51), but nothing handles a click and the `<li>`s are not
  focusable. They look tappable and do nothing.
- **Wrong accessible name.** The video `aria-label` (line 88) reads "The Polish silicone body
  scrubber turning slowly on a pedestal" and the fallback `alt` (line 93) is similar. That
  describes the removed orbit clip, not the skin-reset clip. It is hardcoded, not a setting.
- **`linear` easing** on the progress fill (line 44). MOTION.md says never linear.
- **No pause control.** The clip autoplays, loops for 12 seconds and has no controls. That is a
  WCAG 2.2.2 gap today and stays one unless the redesign adds a control (open question 7).
- **Out-of-lane schema default.** The preset still carries "Non-porous silicone, so nothing gets
  in and nothing grows" (line 219).

---

## 2. Competitor and premium-site findings (track 1)

Track 1 rendered pages in real Chrome through Playwright and read computed styles. It scanned 628
pages across 237 hosts. All numbers are `getComputedStyle` / `getBoundingClientRect` at a
1440 x 900 viewport, mobile at 390 x 844 with an iPhone user agent, unless marked eyeballed (T1).
I opened two of the captures myself to confirm the layouts are what the report says: the Electro
3-count and the Wonder 3-and-3 (V).

### 2.1 The examples

| # | Site, section | Count, split | Center at 1440 | Flank / gap | Alignment, icon | Heading | Body | H:B | Mobile at 390 |
|---|---|---|---|---|---|---|---|---|---|
| ref | grovoplus.com | 4: 2+2 | still 330 x 442 | 300 / 175 left, 74 right | centred, 34px icon above | 24 / 900 | 16 / 400 | 1.50 | not re-measured |
| 1 | Electro theme demo, "Text hotspots" | **3: 2L+1R** | still 604 x 403 | card 302 / 16, leader lines | left-aligned in cards, 36px icon above | 16 / 700 | 16 / 400 | 1.00 | image, then 1-col cards |
| 2 | Launch theme demo, "Product focus" | 4: 2+2 | still 380 x 380 | 288 / 69 | mirrored toward product, 48px icon above at inner edge | 22 / 300 | 16 / 300 | 1.38 | image, then 1-col centred |
| 3 | Vitals Theme Sections, "Value Icons & Image" | 4: 2+2 | still 421 x 421 | 218 / 55 | centred, 48px icon above | 20 / 600 | 14 / 400 | 1.43 | image, then 2-col grid (167px cells), head 15, body 10.5 |
| 4 | Omni Themes, "Features #1" | 4: 2+2 | still 496 x 496 | card 377 / 40 | centred, 24px icon in 64px circle | 20 / 700 | 16 / 400 | 1.25 | image, then 1-col cards |
| 5 | Solawave PDP, "Inside the innovative tech" | 4: 2+2 (some PDPs 2: 1+1) | still 560 x 560 | 263 / 57 | mirrored, no icon, 1px line and dot | 20 / 400 | 16 / 200 | 1.25 | image, then 1-col list |
| 6 | Wonder theme (beauty), "Ingredients" | 4: 2+2 | **video** 640 x 695, autoplay loop | 326 / 42 | centred, 70px icon above | 22.1 / 400 serif | 17 / 400 sans | 1.30 | video, then 1-col, icon moves inline-left, text left-aligned |
| 7 | Wonder theme (wellness) | 6: 3+3 | **video** 688 x 664 | 326 / 18 | centred, 70px line icon in circle | 17.6 / 700 caps | 16 / 400 | 1.10 | same as 6 |
| 8 | Shapes theme (Pantry), "The Secret Sauce" | 6: 3+3 | still 380 x 1051 | card 310 / 180 | centred, no icon, boxed | 24 / 900 caps | 16 / 500 | 1.50 | image, then horizontal carousel |
| 9 | Create home, "How we're raising the bar" | 4: 2+2 | still 444 x 450 | 333 / 0 | mirrored, 40px icon inline at inner edge | 16 / 700 caps | none | n/a | keeps the flanks at 84px |
| 10 | Javy home | 6: 3+3 | **video** 343 x 610 | absolute sticker badges | centred | 26 / 700 | none | n/a | keeps the flanks |

URLs (T1):

- `https://electro-audio-demo.myshopify.com/`
- `https://launch-theme-cool.myshopify.com/products/nest-cam`
- `https://theme-sections-ai-pages-demostore.myshopify.com/pages/value-icons-image`
- `https://ot-theme-sections-demo.myshopify.com/products/features-1`
- `https://solawave.co/products/red-light-therapy-eye-mask`
- `https://wonder-theme-beauty.myshopify.com/products/glow-up-set`
- `https://wonder-theme-wellness.myshopify.com/`
- `https://shapes-preset-pantry.myshopify.com/`
- `https://trycreate.co/`
- `https://javycoffee.com/`

### 2.2 DOM structure, three closest matches (T1)

Wonder (rows 6 and 7), the closest match to our brief: video in the center, ink line icons, one
serif-over-sans pairing, icon above heading above sentence.

```
div.wt-benefits-product__icon-list
  div.wt-benefits-product__icon-item > …__icon-item-wrapper (326px)
    div.…__icon > img (70px)
    h3.…__icon-item-heading
    div.…__icon-item-text.rte
```

Omni Themes (row 4), the cleanest column-split implementation:

```
div.otsb-features__col--left | --image | --right      (flex, gap 40)
  div.otsb-feature__item > div.otsb-feature__card
    div.otsb-feature__icon (64px circle) > svg (24px)
    div.otsb-feature__card-content > h6 + text
```

Electro (row 1), the only real three-count:

```
ecx-text-hotspots > div.tt-htspt-left | div.tt-htspt-right     (side is a per-item class)
  span.tt-htspt__line + button.btn-icon (44px marker on the image)
  div.tt-htspt__content > div.tt-htspt__item > svg (36px) + h3.card__heading + div.rte
```

### 2.3 What the sample shows

**Counts.**

- **Four, two and two, is the default.** Six of the nine new examples plus the reference.
- **Six, three and three, is the other shipped count.** It needs a center roughly 660px tall or
  taller, otherwise the flanks outgrow it.
- **Three exists exactly once, as two left and one right** (Electro). It works there because the
  single card is vertically centred against the pair and leader lines tie each card to the
  product.
- **Five was not found anywhere in 628 pages.**
- **Premium brands avoid odd flanks.** Where Cymbiotika, Nood, Our Place and the Create PDP have
  three benefits they use a three-up row under or beside the image, not flanks (T1; shallow
  coverage per brand, see 2.4).

**How odd counts behave.** Sections that fill row by row (Launch, Vitals, Wonder) push the odd
item to the left and leave an empty lower-right cell, top-aligned. Track 1 produced that by
deleting items in the live DOM, so it is a simulation, not a real example. Sections that split by
column (Omni, Solawave, Shapes, Electro) decide the split in Liquid, which is what lets Electro
centre its lone card.

**Typography.**

- Heading to body size ratio runs 1.0 to 1.5, median about 1.3.
- Body is 16px in six of eight (range 14 to 17). Heading is 16 to 24px.
- Bold over regular is the norm (600 to 900 over 400). The quieter examples hold the same weight
  and differentiate by typeface, colour or case: Wonder beauty is 22.1px serif 400 over 17px sans
  400, Launch is 22 / 300 over 16 / 300.
- Independent confirmation of the reference's hierarchy: grovoplus measures 24 / 900 over
  16 / 400, a 1.5 ratio.

**Layout.**

- Flank column 218 to 333px wide, text measure 254 to 290px.
- Center 380 to 690px wide. Gap 16 to 70px (outliers 0 and 180).
- Icons 36 to 48px bare, or 24px inside a 64 to 70px circle. **Always above the heading whenever
  a sentence is present.** The only inline icons are on the two heading-only designs.
- Alignment: four centred, three mirrored toward the product, one left-aligned in cards.
- Headings are mostly two or three words. Sentences mostly 60 to 100 characters.

**Mobile.** Eight of ten put the media first and the benefits below. Of those, six use a
one-column stack, one a two-column grid, one a carousel. Only the two heading-only designs keep
the flanks at 390px. Wonder is the only one that changes the callout's internal layout on mobile,
moving the icon inline-left with left-aligned text.

### 2.4 Not verified by track 1

- No real five-count example. The three-and-two result is simulation only.
- Pages that failed to load: leafshave.com, myobvi.com, drinkcure.com, foreo.com/luna-4, the
  Manscaped Lawn Mower PDP, drinkag1.com, the Harry's Truman PDP, kiala.com, weddell.co,
  act-acre.com, wearelolavie.com.
- The scanner only catches an `img` / `video` / `picture` / `canvas` centred in the viewport with
  at least two text nodes on each side. Background-image centers would be missed.
- Brand-store coverage is the home page plus up to three PDPs, so "brand X does not use this" is
  not a site-wide claim.
- GemPages, PageFly and Replo template galleries were not rendered.
- Captures and scripts are in `/tmp/skinreset_track1/` (not in the repo, and not durable).

---

## 3. Layout math and responsive behaviour (track 2)

### 3.1 Breakpoints: the repo uses two, and this layout needs both

The spec assumed 750px is the project breakpoint. The file being redesigned does not use it for
layout: `taurra-orbit.liquid` switches at 989 / 990 (lines 59, 62) and uses 749 only in the
video `<source media>` (line 89) (V).

Counts in `@media` rules across the 21 `sections/taurra-*.liquid` files (T2):

| Breakpoint | Occurrences | Used for |
|---|---|---|
| `min-width: 750` / `max-width: 749` | 24 / 13, in 17 of 21 files | general mobile to desktop: padding swaps, one column to two or three equal cards |
| `min-width: 990` / `max-width: 989` | 9 / 4, in 6 of 21 files | layouts that need real width (orbit, benefits-pro, face-reviews, contact) |
| one-offs | 900 / 901, 999, 1200 | hotspot, diagram, contact |

**Verdict.** 990 for the three-column flank, 750 for the tablet split and the callout style
switch. Three columns at 750 are not possible: 710px of content would leave 188px flanks (T2).

### 3.2 "Steps of 3" in practice

Schema range settings are step 3 in both files read (V). Internal CSS is mixed (T2):
`taurra-orbit.liquid` already uses 36 / 48 / 12 / 6 / 15 / 9 alongside 20 / 40 side padding,
28 and 56 gaps and a 640 max-width; `taurra-before-after.liquid` follows DESIGN.md's 8 / 16 / 32
tokens almost throughout. DESIGN.md's spacing scale (8 / 16 / 32) and the steps-of-3 rule
contradict each other.

Every **new** value in this report is a multiple of 3. The inherited 20 / 40 side padding is not;
it is left as is so the section's edges keep lining up with what is live, and flagged (open
question 8).

### 3.3 Desktop mechanisms compared

Container width W = min(1200, viewport - 80) at 990 and up (V from lines 30 and 63).

| Mechanism | Verdict |
|---|---|
| **a. Three-column grid, two flank lists split in Liquid** | Works for any count. Odd splits are handled inside each flank. `block.shopify_attributes` stays on each item. Costs two `for` loops. **Chosen, with the refinements in 3.5.** |
| b. Single grid, every block a direct child placed by `nth-child` | Same widths. But the video needs a Liquid-emitted row span, odd counts leave an empty cell, and a `<ul>` cannot contain the video without `display: contents`. Reject. |
| c. Absolute / overlay callouts | Precedent `taurra-diagram.liquid`: fixed canvas, four hardcoded positions, separate mobile layout. Absolute boxes do not push each other, so a fifth block or a wrapped sentence overlaps. Reject. |

There is a flanking precedent already in the repo, `sections/taurra-benefits-pro.liquid:266-345`
(`minmax(0,1fr) auto minmax(0,1fr)` at 990 and up) (T2). It hardcodes four positions and is not
used in any template, so it is a reference, not something to reuse.

### 3.4 Track sizes and how the copy wraps

Tracks `27fr 40fr 27fr`, column gap 36px. Recomputed (V): at W = 1200 the grid resolves to
exactly 324 + 36 + 480 + 36 + 324.

Assumptions (A): sentence 15px Inter at 7.5px per character, line-height 1.55 (23.25px).

| Viewport | W | Flank | Video | Characters per line in the flank | Lines for a 60-character / 90-character sentence |
|---|---|---|---|---|---|
| 1440, 1280 | 1200 | 324 | 480 | 43 | 2 / 3 |
| 1200 | 1120 | 301 | 446 | 40 | 2 / 3 |
| 1100 | 1020 | 272 | 403 | 36 | 2 / 3 |
| 990 | 910 | 241 | 357 | 32 | 2 / 3 |

Flank and video widths recomputed (V). Rejected track sets (T2): a fixed 480px video with 48px
gaps collapses the flanks to 167px at 990; `1fr minmax(300px,480px) 1fr` behaves the same,
because grid maximises the middle track first; equal thirds shrinks the video to 376px at 1440.

**Callout height, icon above** (orchestrator arithmetic on the section 7 values: icon 40, gap 12,
heading 24px x 1.2 = 28.8, gap 6, sentence lines at 23.25): 133px with a two-line sentence, 157px
with three.

| Per side | Flank height, 2-line / 3-line sentences | vs video 480 (1280 and up) | vs video 446 (1200) | vs video 357 (990) |
|---|---|---|---|---|
| 1 | 133 / 157 | fits | fits | fits |
| 2 | 303 / 349 | fits | fits | fits (8px to spare at three lines) |
| 3 | 472 / 542 | fits / over by 62 | over by 26 / 96 | over by 115 / 185 |

**This is the block-count constraint, stated plainly.** Up to four blocks (two per side) fit
beside the video at every desktop width. Five or six blocks put three on a side, which fits only
at 1280 and wider with sentences that stay on two lines. Below that the flank is taller than the
video. Nothing breaks, because the video is vertically centred in the row and the row simply
grows, but the composition stops being "callouts beside a video" and becomes "a video floating
beside a tall column". Dropping the row gap from 36 to 24 when a flank holds three saves 24px and
does not change the picture.

### 3.5 Distribution for any block count

Split in Liquid, no JavaScript. `section.blocks.size | plus: 1 | divided_by: 2` gives the left
count (integer division floors, so this is the ceiling of half). One loop with `limit:` fills the
left list, one with `offset:` fills the right. `offset:` on `section.blocks` is already used
live at `taurra-orbit.liquid:98` (V).

| Blocks | Left | Right | Desktop result |
|---|---|---|---|
| 0 | none | none | Video alone, centred |
| 1 | 1 | none | **No flank layout.** The callout sits centred under a 480px video. One callout beside an empty column reads as broken. |
| 2 | 1 | 2 | One each side, both at mid-height |
| 3 | 1, 2 | 3 | Left at one quarter and three quarters, right at one half: a deliberate triangle (the Electro arrangement) |
| **4** | 1, 2 | 3, 4 | **Symmetric. The default.** |
| 5 | 1, 2, 3 | 4, 5 | Interleaved heights; left flank overflows per 3.4 |
| 6 | 1, 2, 3 | 4, 5, 6 | Symmetric; overflows per 3.4 |

**Vertical distribution.** Each flank is a grid with equal `1fr` rows and items centred in their
row. That puts callout centres at fixed fractions of the video height regardless of copy length:
one half for one, one quarter and three quarters for two, sixths for three. A lone callout
centres itself with no special case. The alternatives are worse (T2): plain centring bunches two
callouts in the middle of a 480px video, `space-between` pins a lone callout to the top, and
`space-evenly` moves with copy length.

**Reading order.** Left column top to bottom, then right column. That equals the theme-editor
block order and the mobile order.

**Editor behaviour to know about.** The boundary block changes side when the count crosses from
even to odd: block 3 is right-top at three and four blocks, and left-bottom at five. Reordering
within a count is predictable.

**The extra one goes left** for odd counts, because left is where reading starts and where the
DOM starts. This matches every row-filling theme measured and the one real three-count.

### 3.6 Heading element, size and the weight problem

- `assets/taurra-desert.css:48-65` forces `#MainContent h3` to `var(--dr-display)`, weight 400,
  normal style, ink, all `!important`, plus `letter-spacing: -0.01em` (V). Line 264 locks any
  `span` / `em` / `strong` inside an h1-h3 the same way (T2, T3).
- Font size and line height are **not** forced on the PDP, so a class sets them. Scope the rule
  as `#shopify-section-{{ section.id }} .x`, the pattern already used at
  `taurra-before-after.liquid:153` and `taurra-orbit.liquid:36` (T2, V for the latter).
- So an `<h3>` benefit heading is Libre Caslon Display 400 whether we like it or not. The current
  title escapes the lock only because it is a `<span>`.

**Recommendation: use a real `<h3>`, 24px / 1.2 on desktop, 22px below 750.** 22px is the repo's
own floor for a Caslon h3 (`taurra-desert-pages.css:28`, T2). 24 over 15 is a 1.6 ratio, slightly
above the 1.0 to 1.5 range measured in section 2. That is deliberate: every other example that
holds heading and body at the same weight compensates with typeface and size (Wonder beauty,
Launch), and ours cannot use weight at all. It is also the same display face every other item
title on this PDP uses (ritual step titles, hotspot row titles), so it is the house pattern, not
an exception.

The alternative, Inter 700 at about 18px, is closer to the reference's weight but needs either an
id-scoped `!important` override of brand law or a non-heading element. Not recommended. Open
question 1.

### 3.7 Alignment inside the callout

| Option | For | Against |
|---|---|---|
| **Centred, icon above** (recommended on desktop) | The reference's structure and the majority pattern (section 2.3). Side-agnostic, so a two-and-one split needs no mirrored rules. Widest measure, 32 to 43 characters per line. | Tallest callout, which is what limits three per side (3.4). Centred text is weak beyond three lines, so sentences need a length cap. |
| Mirrored, icon beside the text on the video side | Shortest callout, so six fit at 1200 and up. Icons form two columns hugging the video. | The left flank is right-aligned, ragged-left text. The icon is no longer above the heading, which is the structure Nadil described and the only one found in the wild when a sentence is present. |
| All left-aligned | Best raw readability. | The left flank's ragged edge faces the video, so the two gaps look unequal. |

Track 2 recommended the mirrored option on density grounds. I am overriding that for the default
because the default count is four, where density is not the constraint, and fidelity to the
reference's icon-above stack is. The mirrored option is ranked second in section 6 as the answer
if five or six blocks become the norm.

### 3.8 Tablet and mobile

**Below 750px.** One column in DOM order: video full width (350px at a 390px viewport), 36px,
then the callouts as rows with the icon on the left (40px icon, 15px gap, text left-aligned),
24px between rows. The left list followed by the right list reads as one list. This is the
Wonder collapse, the only measured example that restyles the callout for mobile.

**750 to 989px.** Video capped at `min(100%, 480px)` and centred; below it the two lists sit side
by side with a 36px gap, callouts centred with the icon above. Columns are 337 to 456px wide,
38 to 54 characters per line (T2).

**Video first.** Putting callouts first would place two icon + heading + text groups back to back
with the stats bar above.

Section height at 390px (T2; computed on assumed wrapping, 22px heading, padding 60 + 60, header
137px; ranges are 60-character to 90-character sentences):

| Option | Measure | 3 blocks | 4 blocks | 5 blocks |
|---|---|---|---|---|
| Live section today | 44 cpl | 1087-1156 | **1216 with the live copy** | 1392-1508 |
| **Icon-left rows, one column (recommended)** | 39 cpl, 2-3 lines | 928-997 | **1030-1123** | 1133-1250 |
| Icon above, centred, one column | 47 cpl | 1096 | 1256 | 1417 |
| Two-column grid, 167px columns | 22 cpl, 3-5 lines | 981-1074 | 981-1074 | 1165-1305 |
| Scroll-snap row | 35 cpl | 774-797 | 774-797 | 774-797 |

- **Two-column grid: reject.** 22 characters per line turns a 60-character sentence into three
  to five lines, and at 360px it drops to 20.
- **Scroll-snap row: reject.** Shortest, but it hides all but one benefit behind a swipe.
- The recommended option is 93 to 186px **shorter** than the live section at four blocks.
- At 360px the recommended rows give 265px of text and stay within the same line counts (T2).

### 3.9 What happens to the existing JavaScript

**Remove**, because it only makes sense for numbered steps (T2):

- `setActive` and the `timeupdate` handler (lines 131-148), with the `is-active` dimming CSS.
  A highlight hopping left-top, left-bottom, right-top would imply a sequence the benefits do not
  have.
- The progress track and ticks (lines 42-46, 95-102).
- The number badge (lines 52-53).
- The pointer, hover and active styles on items (lines 48-51).

**Keep:**

- Lazy metadata load within 600px (lines 150-156).
- Play in view, pause out of view (lines 157-165).
- The reduced-motion gate that leaves the poster (line 137).
- The reveal observer (lines 170-184), with the 70ms child stagger COMPONENTS.md section 9 asks
  for.

---

## 4. Icon placeholder, icon setting and contrast (track 3)

### 4.1 The band this section sits on

Confirmed by reading `assets/taurra-desert.css` (V):

- Lines 17-21: every `#MainContent > .shopify-section` defaults to `--dr-band: var(--dr-sand)`
  (#F5E6D8) and `--dr-card: var(--dr-surface)` (#FBF1E5).
- Lines 23-30: an allowlist of exactly five ids flips to surface band and sand card:
  `__taurra_problem`, `__taurra_hotspot`, `__taurra_ugc_gallery`, `__taurra_cmp_pro`,
  `__judgeme_reviews`.
- `taurra_orbit_skinreset` is **not** in the allowlist. It sits on **sand**, and its video stage,
  which uses `--dr-card`, is **surface**.
- The product template gets `taurra-desert.css` from `sections/main-product.liquid:2`.
  `layout/theme.liquid:458-470` loads the desert files for index, contact and other pages, and
  `taurra-desert-pages.css` only in that last branch (V for the load lines; T3 confirmed against
  live HTML that the PDP loads `taurra-desert.css` once and never the pages file).
- The comment at `taurra-before-after.liquid:31-33` cites an nth-child alternation in
  `taurra-desert-pages.css`. That file does not load on the PDP, so the comment is inaccurate for
  this template (T3). Not in scope, noted so nobody builds on it.

### 4.2 What surrounds it (T3, with the order and disabled flags V)

| # | Rendered section | Painted ground |
|---|---|---|
| 4 | taurra_problem | **surface** (allowlist) |
| 5 | taurra_statsbar | sand, surface cards |
| 6 | **taurra_orbit_skinreset** | **sand** |
| 7 | taurra_before_after | sand |
| 8 | taurra_ritual | sand |
| 9 | taurra_versus | sand |
| 10 | taurra_moneyback | sand |

Six sand bands run in a row, with this section second. Only one allowlisted id currently renders
on the PDP at all.

**Flagged option, not a recommendation to edit anything now:** adding
`#MainContent > [id$="__taurra_orbit_skinreset"]` to the allowlist would give sand / surface /
sand around this section, and the video stage would flip to sand automatically. It is a one-line
change to a shared stylesheet. It is also the cheapest way to separate this section from the
stats bar above, which matters because the two would otherwise be consecutive rows of four
icon + heading + text units on the same ground. Open question 3.

**A second consequence of that neighbour.** The stats bar uses 56px animated icons with tan fills
and rose accents (`taurra-animated-icons.css`, T3). Ink-only 40px line icons directly below will
read as a different icon family. This research does not propose changing either; it is a visual
judgement for Nadil once there is a mockup.

### 4.3 Other stylesheet rules that will touch new markup (T3)

- The `h3` lock (3.6).
- Body font: this section's id is not in the Inter list at `taurra-desert.css:72-78` and the
  section sets no `font-family`, so the sentence inherits the theme body font. The build should
  confirm that resolves to Inter or set it explicitly.
- `[class*="icon"]` rules apply only under `.icon-bar`. No hit.
- `base.css` has a global `img, video { max-width: 100%; height: auto }`. This matters for the
  icon slot (4.7).
- `taurra-animated-icons.css` loads on the PDP. Avoid the class names `.tai` and
  `.taurra-icon-anim`.

### 4.4 Contrast, computed

Recomputed by the orchestrator with the WCAG 2.x relative-luminance formula, alpha composited to
8-bit sRGB (V). Track 3's independent script produced the same values, and both reproduce
DESIGN.md's published 3.12 and 7.93.

| Foreground | On sand #F5E6D8 | On surface #FBF1E5 | Use |
|---|---|---|---|
| ink #1F1410 | **14.75** | **16.14** | icons, headings |
| ink at 78% | **7.93** | **8.34** | the sentence (house caption value) |
| ink at 66% | 5.35 | 5.55 | lowest acceptable dimming |
| ink at 60% | 4.40, fails AA text | 4.57 | do not use |
| taupe #9E7B6E | 3.12 | 3.41 | not for text under 24px |
| hairline, taupe at 40% | 1.50 | 1.54 | decorative only |
| rose #D97B5A | 2.48 | 2.71 | fails as text and as a graphic |
| rose #C86848 | 3.11 | 3.40 | fails 4.5:1 for text |
| sand against surface | 1.09 | | a chip fill would be invisible |

Two things follow beyond "ink passes". First, colouring the icons or the benefit headings in
either rose would fail AA for text on both bands, so the single-accent rule and the accessibility
maths agree. Second, a filled chip behind each icon is not available as a device: band against
card is 1.09:1.

**Thin strokes** (T3; analytic model, an axis-aligned stroke whose darkest pixel has coverage
min(1, w) at best phase and min(1, w/2) at worst phase, ink blended over the band):

| Stroke at a 40px render | Worst case on a 1x display, sand / surface | 2x display |
|---|---|---|
| 1px | 3.26 / 3.36 | full |
| 1.5px | 7.22 / 7.56 | full |
| 2px and up | 14.75 / 16.14 | full |

A 24-unit viewBox scaled to 40px multiplies stroke width by 1.667. Minimum viewBox stroke for
3:1 worst case is 0.56; for 4.5:1, 0.73; for a full-ink core at any pixel phase, 1.2.

**Verdict.** Contrast is not the constraint. Use viewBox stroke 2 (3.33px rendered) as the
target and 1.5 (2.5px) as the floor. Stroke 2 also matches "bold thick line-art per Nadil"
(COMPONENTS.md section 5) and the 2.5 to 3 weight already used in `taurra-versus.liquid` (T3).
WCAG 1.4.11 arguably does not apply, since each icon has an adjacent text label, and it passes
anyway.

### 4.5 Is an all-ink icon set hard to parse

The spec asked for this to be flagged honestly if so. It is **not** a parse problem at three to
five callouts, for a specific reason: the heading sits directly under each icon and does the
identifying. The reference's colour coding is redundant with its headings too.

What does matter with a single colour is silhouette. Four icons that share an outer shape (four
things in circles, four droplet variants) would blur together. So:

- Each icon should have a different outer shape, built from two or three strokes.
- **No ring or chip around every icon.** An identical container homogenises the silhouettes,
  which is the one thing ink-only icons have to tell them apart. It also collides with this PDP's
  existing meaning for rings (step numbers in the hotspot and the old orbit list).

The proposed concepts in section 5 were chosen for this: teardrop, comb row, open hand, diagonal
leaf.

### 4.6 The per-block icon setting: which Shopify mechanism

What exists in the repo (T3):

- `snippets/taurra-icon.liquid` and `snippets/material-icon.liquid` map known names to animated
  SVGs or PNGs and fall back to a Material Symbols glyph.
- `snippets/taurra-animated-icon.liquid` has nine inline SVGs with hardcoded tan fills and rose
  accents. Not ink-only.
- The Material Symbols subset in `layout/theme.liquid` has 57 names at fixed weight 400.
- Shrine's own `icon-bar` uses a `text` Material name plus an `image_picker` override.
- `taurra-benefits-pro` and `taurra-hotspot` use `image_picker` only.
- No theme file uses `inline_asset_content`, and `assets/` has no `.svg` files.

Shopify facts checked against the docs by track 3: there is no icon, file or SVG setting type;
`image_picker` returns an image object and takes no default; `select` has no documented option
cap; `inline_asset_content` takes a theme asset filename, with nothing documented for merchant
files.

| Option | Swap with no code | Ink guaranteed | Zero layout shift | Verdict |
|---|---|---|---|---|
| **1. `image_picker` per block** | Yes | No, the colour is baked into the file | Yes, with a fixed box | **Recommended** |
| 2. `select` of built-in SVGs | No, a new icon needs a code change | Yes, `currentColor` | Yes | No ink-only set exists to fill it |
| 3. `text` Material Symbols name | Only within the 57 baked names | Yes | Yes | Known names get remapped to the tan and rose animated icons; unknown names render as clipped text; weight fixed at 400, not "bold thick" |
| 4. Pasted SVG in an `html` or `liquid` setting | It is code | No | No | Unsanitised markup on the PDP. Reject. |
| 5. `select` plus `image_picker` override | Yes | Mixed | Yes | The right shape later; today the select would be empty |

**Recommendation: option 1.** It is the only one that satisfies "swap any slot's icon in the
theme editor with no code change", it is the pattern Shrine's own icon bar already uses for
overrides, and it adds exactly one setting per block. A `select` of presets can be added later
without breaking stored data, if an ink icon set ever exists.

**The trade-off to accept knowingly:** an uploaded icon renders as an `<img>`, which cannot take
`currentColor`. Ink #1F1410 has to be drawn into each file. A CSS mask could force ink onto any
transparent upload, but an opaque upload would then render as a solid square, so it is not
proposed.

**File spec for uploaded icons:** square, transparent background, ink #1F1410 line art, visual
stroke equivalent to 2 on a 24 grid. PNG at 240 x 240 is the safe format. SVG is preferable if
the theme-editor picker accepts it on this store, which is untested (section 9).

### 4.7 Placeholder spec

- **Slot.** 40 x 40 CSS px at every width (COMPONENTS.md section 5), `flex: 0 0 40px`,
  `aspect-ratio: 1`. Always rendered, never omitted when the picker is empty.
- **Placeholder glyph.** Inline SVG, `viewBox="0 0 24 24"`, `width="40" height="40"`,
  `fill="none"`, `stroke="currentColor"`, `stroke-width="2"`, round caps and joins, with the
  parent's colour set to ink. A solid circle of radius 9 with a filled centre dot of radius 1.5.
- **Why a solid circle and not a dashed one.** The section may go live with placeholders showing.
  A solid mark reads as intentional to a shopper; a dashed outline reads as broken.
- **Container.** None (4.5).
- **Zero layout shift on swap.** `<img width="40" height="40" alt="" loading="lazy">` from
  `image_url: width: 120`, with explicit CSS `width: 100%; height: 100%; object-fit: contain;
  display: block`. The CSS is required: the global `img { height: auto }` in `base.css` would
  otherwise let a non-square upload change the slot height.
- **Assistive tech.** `aria-hidden="true"` on the slot, `alt=""` on the image,
  `focusable="false"` on the SVG. The heading carries the meaning. Do not copy `icon-bar`'s use
  of the image alt text, which would announce the heading twice.

---

## 5. Benefit content development and legibility (track 4)

### 5.1 Facts the copy may rely on

Line numbers are raw lines in `templates/product.json` (T4). The grip sources at 1033 and 1357
were confirmed by grep (V).

| Fact | Where | Verbatim | In lane |
|---|---|---|---|
| Soft silicone scrubber, lifts dry skin | `acc_details` L544 | "a soft silicone body scrubber that lifts away dry skin" | Yes |
| Polishes without scratching | L544; buy bullets; versus L846 | "soft silicone bristles polish without scratching" | Yes |
| Non-porous, nothing soaks in | `taurra_problem` L992-994; versus L807 | "non-porous silicone, so nothing soaks in" | Yes |
| One material | versus L885; video caption L1377 | "One material, nothing to hide" | Yes |
| Gentle circles | ritual L931 | "Scrub in gentle circular motions. The bristles do the work." | Yes |
| Light pressure | ritual tip L955-956 | "light circles beat hard scrubbing" | Yes |
| Rinses clean in seconds | L940 | "Rinse clean in seconds and hang it by the hook." | Yes, without a number |
| Built-in hook | L544 and five other places | "Built-in hanging hook for shower storage" | Yes |
| Surface buildup and dead skin | sr1 L1249 | "Surface buildup and dead skin" | The noun phrase, yes |
| Center grip pad | `taurra_hotspot` L1033 (**disabled**); orbit schema preset; video caption L1357 | "Soft-touch grip stays secure even with soapy hands." / "Fully soaped up, still doesn't slip" | Yes, thinly sourced |
| Chevron pattern | `taurra_hotspot` L1041-1042 (**disabled**); orbit schema preset | "Raised V-pattern bristles exfoliate without irritation." | The pattern yes; "without irritation" no |

Not used because the repo does not substantiate them: BPA-free, "lasts for years", any rinse
time as a number. The site now gives three different rinse times (5 seconds, 30 seconds, 60
seconds); "in seconds" is the only wording true under all three.

**The video shows more than the brief assumed.** Track 4 worked from a 20-frame contact sheet of
the clip left by the earlier run: the hand holds the scrubber by its raised center pad in every
frame, and the hook hole and the V-ridge pattern are visible throughout. The hook is visible but
never used. (Seen as stills, not played. Not re-checked by the orchestrator.)

### 5.2 What the neighbours already say

| Section | Headline-level claims | Overlap |
|---|---|---|
| Buy bullets | Gentle, no scratching; silicone does not trap moisture; rinse, hang | gentleness, material, hook |
| taurra_problem | Non-porous; 0 pores / 100% silicone / 60S | material |
| taurra_statsbar | Anti-Mold, non-porous; 30 Sec rinse; Years; ships free | material, rinse |
| taurra_hotspot (disabled) | Hook; grip pad; chevron; medical-grade silicone | none live |
| taurra_ritual | Wet / Glide / Rinse; pressure optional; rinse and hang | light pressure, hook |
| taurra_versus | Rinses clean; hook; gentle; years; any wash | material, hook, gentleness |

The hook is mentioned in six places and non-porous silicone in five. "The bristles do the work"
appears four times, so it is kept out of the new default sentences. **The grip pad and the
chevron pattern appear nowhere live** now that `taurra_orbit` is removed and `taurra_hotspot` is
disabled. This section is the only place they can live.

### 5.3 Candidate sets

Character counts are heading, then sentence.

**Set A. The owner's set, done properly (three).**

| Heading | Sentence | Lane | Icon concept |
|---|---|---|---|
| Material (8) | Soft-touch, non-porous silicone, so nothing soaks in. (53) | OK | droplet resting on a line |
| Skin (4) | Lifts loose, dry skin and buildup from the surface as it glides. (64) | Caution: this heading with a lift verb is the nearest to an outcome claim | wavy surface line with flakes |
| Gentle (6) | Soft bristles polish without scratching, with light pressure. (61) | OK | feather |

**Set B. The mechanism the video shows (three).**

| Heading | Sentence | Lane | Icon concept |
|---|---|---|---|
| Surface (7) | Works at the surface, lifting loose, dry skin as it glides. (59) | OK | wavy line with flakes |
| Bristles (8) | Soft silicone bristles polish without scratching. (49) | OK | row of short upright strokes |
| Touch (5) | Made for light, gentle circles rather than hard scrubbing. (58) | OK | feather |

**Set C. What you can see in the video (four, two and two). Recommended.**

| Heading | Sentence | Facts | Lane | Icon concept |
|---|---|---|---|---|
| Silicone (8) | One non-porous material throughout, so nothing soaks in. (56) | L992, L885, L1377 | OK | droplet resting on a line |
| Bristles (8) | Soft silicone bristles lift loose, dry skin from the surface. (61) | L544, L1249 | OK | row of short upright strokes |
| Grip (4) | A center grip pad stays secure, even in soapy hands. (52) | L1033, L1357 | OK, thinly sourced | open hand |
| Touch (5) | Made for light, gentle circles rather than hard scrubbing. (58) | L931, L956 | OK | feather |

**Set D. Verbs (three).**

| Heading | Sentence | Lane | Icon concept |
|---|---|---|---|
| Lifts (5) | Loose, dry skin and surface buildup lift away as it passes. (59) | Caution: "Lifts" alone reads as a firming claim | upward flakes |
| Glides (6) | Soft silicone moves across the skin with light pressure. (56) | OK | curved motion line |
| Rinses (6) | Rinses clean in seconds, then hangs by its hook to dry. (55) | OK | droplets |

**Set E. Mechanism plus routine (five).** Set B's three, plus Routine (7), "Made for the daily
shower, with the wash you already use." (57), and Rinse (5), the Set D sentence. All in lane.
The droplet and circular-arrow motifs start to crowd the others at five.

### 5.4 Legibility pass

Heading width estimated at characters x 12px for a 24px display serif (A; track 4 judges the
0.5em figure conservative for Caslon Display).

| Set | Parallel grammar | Length range | Wrap risk in a 241px flank | Mutually distinct | Stands alone without the sentence | Reads as a claim alone |
|---|---|---|---|---|---|---|
| A | No: two nouns and an adjective | 4-8 | none | "Skin" is not distinct; all three are about skin | "Skin" means nothing alone | "Gentle", mildly |
| B | Yes, nouns | 5-8 | none | yes | "Surface" is vague alone | no |
| **C** | **Yes, nouns** | **4-8** | **none (96px max)** | **yes** | **yes; "Touch" is the weakest** | **no** |
| D | Verbs, but the subject switches from skin to tool at "Rinses" | 5-6 | none | yes | fragments | "Lifts", yes |
| E | Nouns; "Rinse" is ambiguous | 5-8 | none | weaker at five | mostly | no |

On part of speech: the reference's headings are benefit-area nouns (Energy, Immunity, Brain).
"Skin" is the only literal equivalent here, and it fails for a structural reason: a supplement
has several benefit areas, a single body tool has one. Feature nouns are the honest equivalent
for this product, and sets B, C and E use them.

All sentences in the recommended set are 52 to 61 characters, which is two lines at every desktop
flank width and two to three lines in the mobile rows (3.4, 3.8).

### 5.5 Ranking and recommendation

1. **Set C, recommended.** Every heading names something visible in every frame, so the callouts
   read as labels for the video. All four are tool-mechanism claims. Two and two is symmetric.
   Each slot stands alone with no "first, then" dependency, so any one can be swapped by the
   merchant without the others needing a rewrite. It gives the grip pad its only live home.
2. **Set B, runner-up.** The best three-set and the tightest fit to the scrub action and to "A
   reset for your skin". It forces a two-and-one split and leaves the grip pad and chevron with
   no home on the page.
3. **Set E.** "Routine" answers "every time" in the heading, but five is the one count nobody
   ships, and it repeats the ritual section.
4. **Set A.** Not parallel, and "Skin" is both empty on its own and the closest to an outcome
   claim.
5. **Set D.** "Lifts" carries a claim by itself, and verbs imply a sequence, which works against
   independent swapping.

**Set C's honest weakness.** Under the heading "A reset for your skin, every time", only Bristles
and Touch speak to the skin. Silicone and Grip are about the object. If fit with the heading
matters more than symmetry and coverage, take Set B.

**How Set C relates to "Material / Skin / Gentle".** Silicone is Material with the specific word.
Touch is Gentle as a noun. Bristles takes the job "Skin" was doing, described as the tool's
mechanism instead of the skin's result. Grip is the addition.

### 5.6 Recommended set: order, swap options, fr-CA

**Order** (which is also the block order):

| Position | Block | Why here |
|---|---|---|
| Left, top | Silicone | The left column is the object |
| Left, bottom | Bristles | Sits beside the flakes, which drift down and left in the clip |
| Right, top | Grip | The right column is the hand, which enters from the top right |
| Right, bottom | Touch | |

On mobile the same order reads material, mechanism, hold, use.

**Swap options per slot:**

| Slot | Alternate headings | Alternate sentence |
|---|---|---|
| Silicone | Material; One material | One material throughout, soft-touch silicone. (45) |
| Bristles | Texture; Chevron | Raised V-pattern bristles polish without scratching. (52) Confirm which face carries the V pattern first. |
| Grip | Hold; Grip pad | The center pad gives wet, soapy hands a secure hold. (52) |
| Touch | Gentle; Pressure; Light touch | Light pressure is enough, because the bristles do the work. (59) Repeats a line used four times on the page. |

"Texture" alone can be read as skin texture, which is why it is an alternate and not the default.
"Gentle" keeps Nadil's own word and is the most immediately understood, at the cost of the set's
all-nouns parallelism. Open question 2.

A pure-anatomy variant swaps Touch for **Hook**, "A built-in hook lets it hang to dry between
showers." (52). True and visible in frame, but never shown in use, off-topic under this heading,
and already said six times elsewhere.

**fr-CA drafts. Need native review before use.**

| Heading | Sentence |
|---|---|
| Silicone (8) | Un seul matériau non poreux, qui ne retient pas l'eau. (54) |
| Picots (6) | Des picots de silicone souples soulèvent la peau sèche en surface. (66) |
| Prise (5) | Le coussinet central assure une prise sûre, même les mains savonneuses. (71) |
| Toucher (7) | Conçu pour de légers mouvements circulaires, sans frotter fort. (63) |

All four French headings are one word and eight characters or fewer. Sentences run up to 19
characters longer than the English and all stay under 90, so some will take a third line.
"Picots" against "poils" or "soies" is the main term for a native reviewer to settle.

### 5.7 Kicker

"How it works" still holds for Set C once the numbers are gone, because the callouts explain the
tool. It is weaker for a benefits layout in general, and it sits two sections above
`taurra_ritual` ("Three steps. Every shower."), which is the real how-to. Alternatives that leave
the heading untouched: "Up close", "The details", "By design". Flag only.

---

## 6. Ranked alternative layouts for four benefits around a centred video

All three share: square video in the hairline 20px card, centred head block above, video first on
mobile, one column of icon-left rows below 750px, ink icons and headings, no per-benefit colour.

### 6.1 Rank 1. Centred stacks

```
            HOW IT WORKS
   A reset for your skin, every time

    (icon)        +-----------+        (icon)
   Silicone       |           |         Grip
  One non-porous  |           |   A center grip pad
  material ...    |   video   |   stays secure ...
                  |   1 : 1   |
    (icon)        |           |        (icon)
   Bristles       |           |        Touch
  Soft silicone   +-----------+   Made for light,
  bristles ...                    gentle circles ...
```

Icon above heading above sentence, text centred in each flank, callouts at one quarter and three
quarters of the video height.

- **Split stance:** two and two. With three blocks, two left and one right with the single one
  at mid-height. With five or six, three on a side, subject to the overflow in 3.4.
- **For:** the reference's structure exactly, and the structure Nadil described. Majority pattern
  in the sample, including the closest precedent (Wonder: video center, ink line icons, serif
  over sans). Side-agnostic, so odd counts need no extra rules. The heading is unmistakably the
  primary unit.
- **Against:** the tallest callout, so it is the least tolerant of three per side. Needs a
  sentence length cap (about 70 characters) to keep centred text at two lines.

### 6.2 Rank 2. Mirrored rows

```
       Silicone (icon)  +-----------+  (icon) Grip
   One non-porous       |           |  A center grip pad
   material ...         |   video   |  stays secure ...
                        |           |
       Bristles (icon)  |           |  (icon) Touch
   Soft silicone ...    +-----------+  Made for light ...
```

Icon beside the text on the video side; the left flank is right-aligned.

- **Split stance:** two and two; the densest option, so three and three fits at 1200 and wider.
- **For:** shortest callout (79 to 102px against 133 to 157). Icons form two tidy columns hugging
  the video. Has repo precedent in `taurra-benefits-pro.liquid` and two measured precedents
  (Solawave, Launch). The same row component serves mobile with one mirrored rule.
- **Against:** right-aligned, ragged-left body text on the left flank. The icon is beside the
  heading, not above it, which departs from the reference and from every measured example that
  has a sentence. Text measure beside the icon drops to 25 characters per line at 990, so a
  60-character sentence takes three lines there.
- **When to pick it instead:** if Nadil expects five or six benefits to be the norm.

### 6.3 Rank 3. Cards with leader lines

Each callout in a surface card, with a hairline leader line to a marker on the video (the Electro
pattern).

- **Split stance:** the only pattern proven for three (two and one) in the wild.
- **For:** ties each benefit to a spot on the product; makes an odd split look most intentional.
- **Against:** the center is a moving video, so a fixed marker drifts off the feature it points
  at. Needs per-block coordinates, which is more schema and more to break. Card padding costs
  48px of measure, leaving 14 to 18 characters per line at 990 (T2). Markers and rings on this
  PDP already mean "hotspot step". Card fill against the band is 1.09:1, so cards would be drawn
  by hairline only. **Not recommended.**

### 6.4 Considered and outside the brief

Where premium brands have exactly three benefits, they mostly do not flank at all; they put a
three-up row under the media (section 2.3). That contradicts the fixed requirement that benefits
split both sides, so it is not ranked. It is noted because it is what the evidence says about
three, and it is one more reason to default to four.

---

## 7. Final recommendation

Layout 6.1, four blocks, Set C copy, in the existing section file.

### 7.1 Grid

**990px and up, when there are two or more blocks:**

| Property | Value |
|---|---|
| Columns | `minmax(0, 27fr) minmax(0, 40fr) minmax(0, 27fr)` |
| Column gap | 36px |
| Resolved at a 1200px container | 324 / 480 / 324 |
| Resolved at a 990px viewport | 241 / 357 / 241 |
| DOM order | video stage, left list, right list |
| Placement | stage in column 2, left list in column 1, right list in column 3, all in row 1 |
| Stage | `align-self: center`; keeps 1:1, hairline border, radius 20, `--dr-card` fill |
| Each flank | grid, `grid-auto-rows: 1fr`, `align-items: center`, `justify-items: center`, row gap 36px |
| Callout | text centred, `max-width: 288px` |

**750 to 989px:** video `max-width: 480px`, centred, spanning both columns; the two lists side by
side below it, 36px between video and lists, 36px column gap; callouts unchanged (centred, icon
above).

**Below 750px:** one column. Video full width, 36px, then the callouts as rows: 40px icon at the
left, 15px gap, text left-aligned, 24px between rows, left list then right list with the same
24px between them.

**Fewer than two blocks:** no flank grid. Video centred at a 480px cap, with the single callout
centred beneath it.

### 7.2 Callout

| Element | Spec |
|---|---|
| Icon slot | 40 x 40px, no container, ink; placeholder glyph when the picker is empty (4.7) |
| Icon to heading | 12px (desktop and tablet; on mobile the icon sits beside the text) |
| Heading | `<h3>`, Libre Caslon Display 400 (forced by `taurra-desert.css:48-65`), 24px / 1.2, 22px below 750; ink |
| Heading to sentence | 6px |
| Sentence | 15px / 1.55, ink at 78% (7.93:1 on sand, 8.34:1 on surface), `text-wrap: pretty` |
| Hover, active, pointer | none; callouts are not interactive |

Section-level values carried over unchanged: container max-width 1200, side padding 20px and
40px at 990 and up, head block bottom margin 36px and 48px at 990 and up, padding settings 60 / 60.

### 7.3 Motion

Per COMPONENTS.md section 9 and MOTION.md: the existing 12px rise and fade, 400ms, once; callouts
staggered 70ms; all off under reduced motion. Static icons. No video-synced highlighting.

### 7.4 Per-block schema design

Keep the block type `feature` and the setting ids `title` and `text`, so the four stored blocks
(`sr1` to `sr4`) keep rendering through the change. Add one setting.

| Field | Type | Id | Label | Notes |
|---|---|---|---|---|
| Icon | `image_picker` | `icon` | Icon | Info text: square, transparent, ink #1F1410 line art, PNG 240 x 240 or SVG; blank shows the placeholder |
| Heading | `text` | `title` | Heading | Default "Benefit". Info text: one or two words |
| Sentence | `textarea` | `text` | Sentence | Default "One sentence about this benefit." Info text: under about 70 characters |

- **Block name:** "Benefit" (7 characters, under the 25-character rule).
- **Section name:** "Taurra Video Benefits" (21 characters).
- **Icon fallback order:** uploaded image, then placeholder.
- **One section-level addition:** a text setting for the video's accessible description, to
  replace the hardcoded "turning slowly on a pedestal" label (1.4).
- **Preset defaults:** rewritten to the Set C copy, which also removes the out-of-lane "nothing
  grows" default.

### 7.5 `max_blocks` decision

**`max_blocks: 6`, designed for 4.**

- Three is not a hard cap and neither is four. The spec requires the layout to tolerate at least
  one more and one fewer than the recommended count, so the cap has to be at least five.
- Six is chosen over five because six gives a symmetric three and three, which is a shipped
  pattern, while five gives the three-and-two that nobody ships. Capping at five would permit the
  worst count and forbid a good one.
- The cost is the overflow in 3.4: with five or six blocks, the flanks are taller than the video
  below a 1280px viewport. It degrades, it does not break. If Nadil would prefer that to be
  impossible, the cap is four and the "one more" tolerance is given up. Open question 4.

### 7.6 Same file or new file: same file

**Yes, it fits inside `sections/taurra-orbit.liquid`. Rewrite the file's internals in place and
extend the existing `feature` block. No new section file, no second block type, no layout
toggle.**

- **One consumer.** `taurra_orbit_skinreset` is the only use of type `taurra-orbit` in the repo
  (V). There is no other instance to protect.
- **Data carries over.** Same block type, same setting ids, so the template keeps rendering
  between the section push and the copy update.
- **No template type change and no orphan file** left in the editor's "Add section" list.
- **The old design stays in git history.**
- **Cost:** the filename becomes a misnomer for a section that no longer orbits anything.

Rejected: a layout `select` plus a second block type keeps all the dead CSS and JavaScript and
nothing stops the two block types being mixed. A new section file is only worth it if the old
numbered design should stay addable, and nobody has asked for that.

### 7.7 Things the build must do in the same change

1. **Update the four blocks' copy in `templates/product.json` together with the section.** The
   live titles are three or four words. Rendered as 24px headings in a 241px flank, "Reveals
   what's underneath" wraps.
2. Remove the dead sync, track, badge and pointer code (3.9).
3. Confirm the sentence font resolves to Inter (4.3).
4. Render at 990px and 390px before sign-off. Every wrap and height figure here is arithmetic.

---

## 8. Open questions for Nadil

1. **Heading weight.** Brand law makes the benefit heading Libre Caslon Display at weight 400.
   The reference's "Energy" is heavy sans. Recommended: keep the serif at 24px. Do you want that,
   or an explicit exception for a bold Inter heading in this one section?
2. **"Touch" or "Gentle".** Touch keeps all four headings as nouns. Gentle is your own word and
   reads faster. Which?
3. **Band.** This section sits on sand directly under the stats bar, which is also four icon +
   heading + text units, and it is the second of six sand bands in a row. Should its id be added
   to the surface allowlist in `taurra-desert.css` to separate the two? I lean yes. It is a
   one-line change to a shared stylesheet, so it is your call.
4. **Block cap.** Six with a known overflow on narrower desktops at five or six, or a hard cap
   of four?
5. **Three or four.** If you want exactly three, the recommendation becomes Set B (Surface /
   Bristles / Touch) in a two-and-one split, and the grip pad and chevron pattern have no home
   anywhere on the PDP. Is that acceptable?
6. **Icons.** Who draws the four ink icons (droplet on a line, bristle row, open hand, feather),
   and should the section go live with placeholder glyphs in the meantime? Also: the stats bar
   directly above already uses a droplet for non-porous silicone. Keep the echo, or pick a
   different motif for Silicone?
7. **Pause control.** The video autoplays and loops with no way to pause it. That is an existing
   accessibility gap. Add a small pause button in the redesign, or leave as is?
8. **Side padding.** The inherited 20 / 40px side padding is not a multiple of 3. Leave it so
   edges match the rest of the page, or move to 21 / 39?
9. **Kicker.** Keep "How it works", or change to "Up close" / "The details" / "By design" now
   that the items are no longer steps?
10. **Grip claim.** "Stays secure, even in soapy hands" is sourced only from a disabled section
    and one video caption. Are you comfortable standing behind it as a headline benefit?
11. **Stats bar icon family.** The 56px animated tan and rose icons above and the 40px ink line
    icons here will sit one after the other. Acceptable, or should one family change later?

---

## 9. What was not checked

- **No browser render of the proposal.** No mockup was built. All wrapping, line counts and
  section heights are arithmetic on assumed glyph widths; real Inter runs a little wider than
  0.5em, so a line near a boundary may gain one.
- **No live-theme pull.** Everything is from the local repo, which has been stale against live
  before. Track 3 fetched the live PDP once to confirm section ids and loaded stylesheets only.
- **SVG through the image picker.** Whether this store's theme-editor picker accepts `.svg`, and
  what `image_url` returns for one, is untested. Spec icons as 240px transparent PNG until
  someone confirms it in admin.
- **The video itself.** Read as a 20-frame contact sheet from an earlier run, not played, and
  not re-opened by the orchestrator.
- **Competitor captures.** I opened two of track 1's screenshots (Electro three-count, Wonder
  three-and-three) and they match the report. The other measurements are track 1's and were not
  re-run. The captures live in `/tmp` and will not persist.
- **Thin-stroke contrast** is an analytic model for axis-aligned strokes; curves and diagonals
  were not rasterised.
- **fr-CA wording** is a draft with no native review.
- **Compliance sources** were not re-read for this report; the lane is inherited from
  `skinreset_explainer_research.md` section 3.2 and `before_after_research.md` section 4.
- **`shopify theme check`** was not run, as instructed. No theme file was changed.
