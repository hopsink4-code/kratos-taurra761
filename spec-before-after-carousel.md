# Spec: Convert taurra-before-after section into a scrollable multi-pair carousel

## Scope
`sections/taurra-before-after.liquid` ONLY. Do not touch any other file. Do not touch
`config/settings_data.json` / `animations_type` under any circumstances.

## Why this change
The section currently supports exactly ONE before/after pair via flat section settings
(`before_image`, `after_image`, etc). Owner now has 5 real, consented customer before/after
photo pairs to show (not 1), and wants them displayed as a horizontally scrollable carousel
— multiple pairs, swipeable/scrollable, not just one static pair.

## Required rebuild: flat settings → BLOCKS
Convert the photo/quote/record-line settings from section-level settings into a repeatable
BLOCK type (e.g. block type `pair`), so each before/after pair is its own block in the
Shopify theme editor, following this repo's established pattern for repeatable content
units (see `taurra-store-ops` skill note: "Default to independently-swappable Shopify
blocks for any repeatable content unit, never hardcode N fixed slots").

### Per-block (`pair`) settings — one block = one before/after pair
Move these FROM section settings TO block settings (same types/info text, now per-block):
- `before_image` (image_picker)
- `after_image` (image_picker)
- `before_label` (text, default "Before")
- `after_label` (text, default "After")
- `before_alt` (text)
- `after_alt` (text)
- `date_before` (text)
- `date_after` (text)
- `unretouched_confirmed` (checkbox)
- `product_connection` (text)
- `quote` (textarea)
- `first_name` (text)
- `last_initial` (text)
- `quote_date` (text)
- `rating` (range, 0-5)

Keep ALL existing info/help text verbatim on each setting — this section has careful
honesty-compliance guidance baked into the schema (e.g. "Texture and buildup only, never a
skin-condition claim", "No quotation marks, they are added. Do not invent or edit.") — do
not drop or water down any of that guidance when moving settings into the block.

Keep the per-pair "hidden until both photos present" logic — but now evaluated PER BLOCK:
a block with blank before_image or after_image renders nothing (skipped entirely from the
carousel), not just section-wide. The whole SECTION should hide (same nth-child parity
preservation behavior already in the file) only if ZERO blocks have both photos present —
if at least one valid block exists, the section shows with just the valid pairs.

### Section-level settings that STAY at section level (shared across all pairs)
- `band_text`
- `heading` / `highlight`
- `cta_label` / `cta_link`
- `padding_top` / `padding_bottom` / `padding_top_mobile` / `padding_bottom_mobile`

Block max count: set `max_blocks` to 10 (room to grow past the current 5 pairs without a
future schema edit).

## Carousel/scroll mechanics
Build a horizontal scroll-snap carousel for the pair cards (CSS `scroll-snap-type: x
mandatory` + `scroll-snap-align: start` per card is the preferred lightweight approach —
no JS carousel library, matches this repo's existing lightweight-carousel patterns, check
`snippets/` or other `taurra-*` sections for an existing scroll-snap precedent to match
conventions before inventing new CSS).
- Desktop: show ~1.15-1.3 cards at once (next card peeking at the edge signals
  scrollability) with a visible but subtle horizontal scrollbar OR prev/next arrow buttons
  (your call on buttons vs. peek-only — check if any other taurra-* carousel section in
  this repo already has an arrow-button pattern and reuse it for consistency rather than
  inventing a new one).
- Mobile: full-width single card per view, swipeable, same scroll-snap mechanism.
- Each card = one complete before/after pair: the two photos side by side (reuse the
  existing before/after photo layout exactly as currently built — do not redesign the
  individual pair's internal layout, only make the PAIRS stack horizontally as a carousel),
  plus that pair's record line and quote block if present.
- A small dot/count indicator (e.g. "1 / 5") or scroll progress hint is a nice-to-have if it
  fits cleanly — not required if it complicates the build, use judgment.
- `prefers-reduced-motion`: scroll-snap itself is fine (it's user-initiated scrolling, not
  an autoplay animation) — just ensure no JS autoplay/auto-advance is added (there should be
  none; this is manual-scroll only, never auto-rotating).
- Keyboard/accessibility: cards should be reachable via tab/keyboard scroll, standard
  scroll-snap semantics are acceptable, no need for a custom ARIA carousel widget unless
  trivial to add.

## Content to wire in (5 real pairs, already uploaded to Shopify Files)
Populate 5 `pair` blocks with these exact URLs. These are REAL, CONSENTED customer photos
(confirmed by the owner) — do not add any "illustrative"/AI-disclosure language, the
existing honest "One customer's own photos..." pattern already in the file is correct as-is
and should remain for each pair (verify the liquid logic that builds this sentence still
works per-block, not just once section-wide).

Block 1 (already live, keep as first block):
- before_image: `shopify://shop_images/taurra-tba-before.jpg`
- after_image: `shopify://shop_images/taurra-tba-after.jpg`
- before_alt: "A customer's skin before using The Polish."
- after_alt: "The same customer's skin after using The Polish, visibly smoother."
- product_connection: "The Polish is a silicone body and face scrubber: gentle daily
  exfoliation lifts dry, flaky skin and surface buildup, leaving skin feeling smoother and
  more refined"
- (no quote, no rating — leave blank, matches current live state)

Block 2:
- before_image: `shopify://shop_images/taurra-tba-woman_5-before.jpg`
- after_image: `shopify://shop_images/taurra-tba-woman_5-after.jpg`
- before_alt: "A customer's skin before using The Polish."
- after_alt: "The same customer's skin after using The Polish, visibly smoother."
- product_connection: same as Block 1's text (reuse verbatim across all blocks for
  consistency unless you judge varying it slightly reads better — your call, but keep the
  SAME factual claim, body-and-face-scrubber-texture framing, in every block)

Block 3:
- before_image: `shopify://shop_images/taurra-tba-woman_6-before.jpg`
- after_image: `shopify://shop_images/taurra-tba-woman_6-after.jpg`
- before_alt / after_alt: same pattern as above
- product_connection: same as Block 1

Block 4:
- before_image: `shopify://shop_images/taurra-tba-woman_7-before.jpg`
- after_image: `shopify://shop_images/taurra-tba-woman_7-after.jpg`
- before_alt / after_alt: same pattern as above
- product_connection: same as Block 1

Block 5:
- before_image: `shopify://shop_images/taurra-tba-woman_beach-before.jpg`
- after_image: `shopify://shop_images/taurra-tba-woman_beach-after.jpg`
- before_alt / after_alt: same pattern as above
- product_connection: same as Block 1

None of the 5 blocks get a quote, first_name, or rating — no real quotes exist for any of
these photos, do not invent any. Leave those fields blank on every block (verify the
existing liquid logic correctly skips rendering the quote block when blank, per-block, not
just section-wide — this was already correct for the single-pair version, just confirm it
still holds after the blocks refactor).

## Verification (must do before reporting done)
1. `shopify theme check` — zero NEW offenses in this file vs baseline.
2. Confirm the honesty/compliance info-text on every moved setting survived the refactor
   verbatim (diff against the original schema block by block).
3. Confirm a block with a blank photo renders nothing (skipped), and the section only fully
   hides when ALL blocks lack photos (not just the first one).
4. Confirm scroll-snap carousel behavior: multiple cards visible/peeking on desktop, single
   full-width card on mobile, manual scroll only (no autoplay/auto-advance JS).
5. Commit locally with a clear message. Do NOT push, do NOT branch.
6. Report back: exact diff, confirmation of the 5 blocks' settings as specified above,
   theme-check pass confirmation, and the commit hash. Flag clearly if you populate the 5
   blocks' settings directly in this file's liquid (for an in-code default) vs. if you
   expect them to be set via the template JSON/Admin API after this commit (say explicitly
   which approach you took, since block settings on an existing section instance usually
   need to be set via the template JSON, not hardcoded in the section file itself — if that
   is the case here, say so clearly rather than silently leaving the 5 pairs unconfigured).
