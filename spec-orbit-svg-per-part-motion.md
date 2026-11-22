# Spec: Rebuild the 4 orbit icons as matte multi-color SVG with PER-PART motion (whole icon fixed)

## Scope
`sections/taurra-orbit.liquid` ONLY. Do not touch any other file. Do not touch
`config/settings_data.json` / `animations_type` under any circumstances.

## Background — read this before starting, it explains why the approach changed twice
1. Oct/early-Nov: these 4 benefit icons (Silicone/Bristles/Grip/Touch) were thin, ink-only
   outline SVGs with per-PART animation (e.g. bristles swaying one after another with a
   stagger delay, grip fingers flexing, feather swaying, droplet beading) — commit
   `d079246`. The icon's outer bounding box never moved; only specific strokes/paths inside
   it animated continuously.
2. Nov 17: owner rejected that ink-only SVG set as low quality ("looked so bad... make them
   high quality... more colors") and it was replaced with matte raster PNG illustrations
   (richer palette: sandstone/rose/terracotta/clay/blush/ink) — commit `b2fb35b`. Raster
   PNGs are flat images; the only motion possible on a flat PNG is moving/scaling the WHOLE
   image, which was tried next.
3. Just now: owner rejected whole-icon motion (float/bob) outright — explicitly said the
   icon container should NOT move at all (no up/down, no scale, no hover-trigger), and that
   the actual PARTS inside the icon should be what moves, pointing at the original
   style-1 SVG behavior as the reference, and separately at the ALREADY-LIVE "Non-Porous" /
   "Anti-Mold" benefit-grid icon set (`assets/taurra-animated-icons.css`,
   `snippets/taurra-benefit-grid.liquid`) as the example of the correct look: multi-color
   matte SVG icons where only an internal element (e.g. two droplet/bead shapes) moves,
   continuously, automatically, while the icon's outer shape stays still.

## What this spec actually requires
Rebuild Silicone, Bristles, Grip, Touch as SVG (not raster PNG) in the SAME matte Desert
Rose multi-color style as the current approved raster set (so quality does not regress vs
the Nov 17 rejection) — thick rounded ink #1F1410 outlines, flat two-tone cel-shading, using
ONLY these six tones: sandstone #EAD9C4, desert rose #D97B5A, terracotta #C86848, clay taupe
#9E7B6E, blush #F2BFA6, cream #FBF1E5 — matching the style sheet already used for the raster
generation (reusable description, also in `kit/icon_pipeline/style.txt` in this repo).

**Reference images are in this repo at `kit/icon_svg_rebuild_refs/`** — look at
`ref-silicone.png`, `ref-bristles.png`, `ref-grip.png` (note: ref-grip.png shows the OLD
mirrored-anatomy version, use the corrected anatomy already live instead — thumb near wrist,
fingers wrapping the opposite side, matching the current `taurra-dr3-grip-v2.png` file
referenced in this section already), `ref-touch.png`. Match these EXACTLY in silhouette,
proportions and color placement when converting to SVG — trace the shapes faithfully, do
not redesign them. The goal is the same look, just as SVG paths/shapes instead of a flat
raster, so individual pieces can be separately targeted by CSS animation.

For each icon, identify 1-2 self-contained sub-elements that can move independently without
breaking the overall silhouette, and animate ONLY those, continuously and automatically
(no hover, no scroll trigger, no one-shot) — the icon's outer/main shape is NEVER part of
the animated transform:

- **Silicone** (droplet resting on a slab): animate the droplet and/or the small blush
  water beads — e.g. a gentle squash/stretch "bead" pulse on the droplet (like the
  Non-Porous reference beading motion), OR the small beads subtly bobbing on the slab
  surface. The slab itself stays perfectly still.
- **Bristles** (brush head, soft bristles standing on a pad): animate the individual
  bristles swaying left-right with a slight stagger between them (closest to the original
  d079246 bristle-sway behavior, adapted to the current multi-color bristle shapes) — the
  base pad stays perfectly still.
- **Grip** (hand holding the scrubber, corrected anatomy): animate the small soap bubbles
  floating/drifting gently (rise + fade + reset loop, like the existing `tai-hw-rise` /
  `tbg-np-roll` bubble patterns already in `assets/taurra-animated-icons.css` for reference
  on how this repo already animates bubbles) — the hand and scrubber shape stay perfectly
  still (do not animate the fingers/hand itself this time, that reads as literal
  hand-twitching and is worse than stillness; the bubbles are the natural moving element).
- **Touch** (feather + circular swirl motion mark + sparkles): animate the small sparkle
  shapes (twinkle: opacity/scale pulse, staggered) and/or the swirl stroke (a subtle
  dash-offset travel along the loop, like the existing `tai-flow`/`tor-ic-touch` swirl
  precedent) — the feather itself stays perfectly still (do NOT bring back the old
  whole-feather sway/rotate — that was whole-icon motion, exactly what's banned now).

## Technical requirements
- Pure SVG with inline `<path>`/`<circle>`/etc elements using the 6 palette hex colors
  directly as `fill` attributes (not raster images, not `currentColor` single-tone this
  time — this is a multi-color icon, different from the old ink-only SVG approach).
- Only moving sub-elements get a CSS class + animation; everything else is static markup
  with no animation applied.
- Motion is `transform` (translate/scale/rotate) and `opacity` only, plus `stroke-dashoffset`
  if used for the swirl — same rule as every other animated element in this theme.
- Animation applies via plain CSS class present at render (like the just-fixed
  continuous-loop pattern) — runs automatically, infinite, no JS trigger needed to start it.
  You MAY pause via `animation-play-state` while off-screen using the existing
  `.{{ tor_p }}-reveal:not(.in)` pattern already in this file, same as before.
- Durations: look continuous/ambient, not frantic — 1.4s-2.2s per cycle range (matches the
  staggered-bristle/beading precedent in commit d079246 and the current benefit-grid file),
  `infinite alternate` or a seamless `infinite` loop depending on which reads smoother for
  that specific motion (judgement call per icon, document which you picked and why).
- `prefers-reduced-motion: reduce` must fully disable ALL of this (every sub-element static,
  icon looks like a plain still illustration) — non-negotiable, same as every other motion
  in this file.
- Replace the `tor_ic_silicone` / `tor_ic_bristles` / `tor_ic_grip` / `tor_ic_touch` capture
  blocks (currently rendering `<img>` tags pointing at the raster PNG Shopify Files URLs)
  with the new inline multi-color SVG markup. Keep the same variable names / case-statement
  title-matching logic (`silicone`/`bristles`/`picots`/`grip`/`prise`/`touch`/`toucher`) —
  only the content of what each variable renders changes.
- Remove the now-unused raster icon URL `assign` lines (`tor_ic_silicone`,
  `tor_ic_bristles`, `tor_ic_grip`, `tor_ic_touch` Shopify Files URLs) since they're being
  replaced by inline SVG — but leave the `block.settings.icon` (image_picker custom icon
  override) and placeholder (`tor_ph`) logic exactly as-is, those are unrelated.
- Remove the leftover whole-icon-motion CSS from the previous (now-wrong) attempt
  (`.{{ tor_p }}-icon-anim`, the `{{ tor_p }}-icon-float` keyframes, the wrapping
  `<span class="{{ tor_p }}-icon-anim">` tags around the icon renders) — clean removal, this
  approach is fully superseded, don't leave dead code or an unused wrapper span.
- Icon container size/slot stays 64px as currently configured — only what renders INSIDE
  that 64px box changes from `<img>` to inline `<svg>`.

## Explicitly out of scope
- Do not touch any file other than `sections/taurra-orbit.liquid`.
- Do not touch `config/settings_data.json` / `animations_type`.
- Do not change anything about the video stage, the reveal-on-scroll fade-in for benefit
  cards, or the heading/kicker logic in this file.
- Do not reintroduce whole-icon transform (translate/scale/rotate applied to the icon's
  outer wrapper or root `<svg>` element) for any reason.
- Do not make this a hover/tap/scroll-triggered one-shot — must be continuous/automatic.

## Verification (must do before reporting done)
1. `shopify theme check` — zero NEW offenses in `sections/taurra-orbit.liquid` vs baseline.
2. Confirm via the diff that `.{{ tor_p }}-icon-anim` / `-icon-float` and its wrapper spans
   are fully removed, not left as dead code.
3. Confirm each icon's OUTER shape/silhouette has zero applied animation/transform — only
   the specifically named sub-element(s) per icon above have motion.
4. Confirm `prefers-reduced-motion: reduce` disables every one of the new animations.
5. Commit locally with a clear message. Do NOT push, do NOT branch.
6. Report back: exact diff, which sub-element you chose to animate per icon and why, theme-
   check pass confirmation, and the commit hash.
