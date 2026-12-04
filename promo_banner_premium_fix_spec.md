# Spec: fix oversized badge + replace mountain treatment on holiday promo banner

## Scope lock
- Touch ONLY `sections/taurra-redesign-preview.liquid` (CSS + markup) and ONE new
  asset file you generate (see Mountain treatment below) in
  `/Users/nadilperera/Taurra/Website/shrine-work/`. Do not touch any other section,
  template, snippet, the real PDP, the live site-wide announcement bar, or any
  theme setting. Do not touch `animations_type`/license anywhere.
- This section renders on `/pages/redesign-preview` only.
- All CSS stays scoped to `{{ ps }}` (`#trp-promo-{{ section.id }}`) — this element
  is re-parented to `<body>` by inline JS at render time, OUTSIDE the
  `{{ s }}` (`#shopify-section-{{ section.id }}`) subtree. See bug below.
- New class names prefixed `trp-`, under 25 chars, matching file convention.

## Root cause #1 (confirmed by live DOM measurement) — fix this exactly
The "Holiday sale" badge measures 117×34.8px when it should read as a small
uppercase mono tag like Manscaped's "CYBER OFFER" chip. Live computed style on
`.trp-promo-badge`: `font-size:16px; line-height:28.8px` (page default), NOT the
intended `.trp-mono` rule (`font:400 11px/1.5 var(--trp-mono); letter-spacing:.06em;
text-transform:uppercase`).

Why: `.trp-promo-badge` has class `trp-promo-badge trp-mono`. `.trp-mono` is defined
as `{{ s }} .trp-mono{...}` — scoped to `#shopify-section-{{ section.id }}`. The
promo banner's own inline script moves `#trp-promo-{{ section.id }}` to be the
first child of `<body>`, OUTSIDE that `{{ s }}` subtree, at render time (see the
IIFE below the markup — this is intentional, it's how the bar sits above the
sticky header). The instant it moves, every `{{ s }}`-scoped rule touching it goes
dead silently (no console error, no visual error — just: badge inherits page
default serif/sans sizing instead of the 11px mono treatment). This exact failure
mode is documented in this repo's `shrine-theme-ops` skill reference
`dom-reparent-and-overflow-gotchas.md` — read it first, it's the known pattern.

**Fix:** do NOT rely on `.trp-mono` for this element. Write the full mono-badge
rule directly under `{{ ps }}` so it carries its own styling regardless of DOM
position:
```
{{ ps }} .trp-promo-badge{font:500 11px/1.4 var(--trp-mono);letter-spacing:.08em;
text-transform:uppercase;...}
```
Keep the existing padding/background/color/border-radius already on that rule;
only fix the typography. After the fix, live-measure again
(`getBoundingClientRect()` + `getComputedStyle()`): badge height should land
around 20-24px, not 34.8px, and the bar should read tight/compact like the
Manscaped reference, not bloated.

## Root cause #2 — mountain background looks "odd," not premium
`assets/trp-banner-mountains.png` is 2140×138px, a continuous tiled-style mountain
range with NO clean seam/valley anywhere near zero height across its width (verified
by column-content analysis — it was built to tile seamlessly end to end, not to be
cropped into a clean standalone 2-3 peak motif; every crop attempt tested put a peak
silhouette hard against the frame edge, which reads as an accidental slice, not a
deliberate icon). It is currently forced through `background:...url(...) no-repeat
center/cover` across the FULL 1265px+ bar width at only 42px tall — a 15.5:1 aspect
image squeezed/cropped into roughly a 30:1 strip, which is why peaks look truncated
and the treatment feels generic/stretched rather than premium.

Research (Manscaped reference + general premium DTC announcement-bar patterns):
their decorative art is a SMALL, deliberately bounded graphic occupying a minority
of the bar (roughly the badge + a small accompanying visual, not a full-bleed
textured background), with the majority of the bar being clean solid color +
typography. Full-bleed busy background art competes with the text message and
reads cheaper, not more premium — the premium cue is restraint: one quiet motif,
confined to its own space, not a stretched texture behind everything.

**Fix — build a NEW small mountain motif, don't crop the old tiled asset:**
1. Generate a compact, self-contained mountain icon (NOT a crop of
   `trp-banner-mountains.png`) — 2-3 clean peaks, same woodcut/hatched-line style
   and Clay-on-Obsidian two-tone palette (`--trp-clay` #B98B6F peaks with fine
   diagonal hatch linework, `--trp-obsidian` #201F22 background/valleys), fully
   contained in its own canvas with margin on every side so no peak touches an
   edge. Roughly a 1:1 to 1.4:1 aspect ratio (e.g. ~160×120px source, scaled down
   in CSS), NOT a wide banner-strip aspect — this is a bounded icon, not a
   background texture.
   - Use SVG if practical (sharper at any size, matches "premium/crafted" over a
     raster crop); PNG with transparency is the fallback if SVG hatching is too
     slow to hand-author — either way it must be a clean standalone asset you
     render fresh, not a pixel-crop of the existing seamless tile.
2. Placement: confine the motif to roughly ONE QUARTER of the bar's width, on the
   side AWAY from the badge/text (i.e. badge+message occupy the left ~75%, the
   mountain icon sits in its own fixed-width slot on the right, vertically
   centered, sized to NOT touch the bar's top/bottom edges — leave a few px of
   Obsidian margin above and below it so it reads as a placed icon, not a bleed).
   Bar background itself becomes solid `var(--trp-obsidian)` (remove the
   full-bleed `url(...)` background-image declaration entirely); the mountain
   motif is a small `<img>`/`<svg>` or a `background-image` on its OWN small
   flex child, sized via `width`/`height` in CSS, not `cover`.
3. Keep the existing gradient/fade `:before` overlay only if it still makes sense
   against a solid background — simplify/remove it if it was only compensating
   for the old busy texture.

## Verification (must complete before reporting done)
1. `shopify theme check` on the touched file — zero NEW offenses vs baseline.
2. Live-measure in a headless render (or report exact CSS values you set) that:
   - `.trp-promo-badge` computed font-size is ~11px, line-height ~1.4, NOT 16px/28.8px.
   - The mountain motif's bounding box width is roughly 20-28% of the bar's total
     width, with visible Obsidian margin on all four sides (top/bottom especially —
     it must NOT touch the bar's top/bottom edges).
   - No peak in the new motif touches its own canvas edge (take a screenshot/crop
     of just the motif and confirm all peaks have a margin, left/right/top).
   - No horizontal overflow/clipping of badge+message+CTA at ~1440px and ~390px
     widths (same check as the original marquee build).
3. Report: before/after measurements for the badge (confirms root cause #1 fixed),
   the new motif's filename + final CSS sizing + screenshot path, and confirmation
   that ONLY the scoped file(s) above were touched. Do NOT commit to git, do NOT
   push to the Shopify Admin API — stop after local file edits + local verification
   render. A human (taurra-shop) will review the diff, push it live, and verify on
   the live page before calling this done.
