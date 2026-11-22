# Spec: Fix Grip icon anatomy + add whole-icon motion to all 4 taurra-orbit icons

## Scope (ONLY this)
`sections/taurra-orbit.liquid` ONLY. Do not touch any other section/file. Do not touch
`config/settings_data.json` / `animations_type` under any circumstances.

## Part 1 — Swap the Grip icon URL (anatomy fix, already generated + uploaded)
The live Grip icon (hand holding the scrubber) had reversed hand anatomy (thumb and
fingers on the wrong sides vs. the intended design). A corrected version has been
generated, QC'd, and uploaded to Shopify Files already. Just swap the URL:

Find this line (around line 100):
```
assign tor_ic_grip = 'https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr3-grip.png?v=1794981127'
```
Replace with:
```
assign tor_ic_grip = 'https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr3-grip-v2.png?v=1795012213'
```
That's the ONLY change needed for Part 1. Do not regenerate or touch the other 3 icon URLs
(silicone, bristles, touch) — they are correct as-is.

## Part 2 — Add whole-icon motion to all 4 icons (Silicone, Bristles, Grip, Touch)
Owner wants these 4 matte raster PNG icons animated. Per this repo's established pattern for
raster icons (taurra-icons-matte skill's "Quality bar" section): animate the WHOLE icon
(float/scale-pulse/sway) via a wrapping element, never try to animate parts inside the flat
PNG. Do NOT attempt a hand-drawn SVG replacement — these stay the matte raster PNGs,
just gently animated as a unit.

### Required behavior
- Each icon plays a gentle, subtle loop ONCE when it scrolls into view (not an infinite
  loop — matches the house pattern already used on snippets/taurra-benefit-grid.liquid:
  play-once-on-view via IntersectionObserver, replay on hover for fine pointers OR tap for
  touch, then rests). Reuse that exact interaction pattern here (play on view, replay on
  hover/tap), do not invent a different one.
- Motion: pick ONE of gentle float (slight translateY bob), scale pulse (subtle scale up
  then settle), or soft sway (slight rotate) per icon — can be the same motion for all 4
  for consistency, or vary slightly per icon if it reads better (your call, keep it subtle
  and premium, nothing bouncy/cartoonish). transform/opacity ONLY, no filter/color
  animation, matches MOTION.md's transform-only rule.
- Duration: short and tasteful, 500-900ms range for the one-shot play, easing from the
  existing --dr-ease token already used elsewhere in this file
  (`cubic-bezier(0.165, 0.84, 0.44, 1)` — there's already a local var pattern for this, check
  `.{{ tor_p }}-reveal` transitions above and reuse the same cubic-bezier for consistency).
- Implementation: wrap the existing `<img>` tags (both occurrences, left column ~line 146
  and right column ~line 180) in a motion wrapper span with a class like
  `{{ tor_p }}-icon-anim` (keep it scoped to this section's prefix, same pattern as every
  other class in this file). Add a `.is-play` class toggle via a small IntersectionObserver
  script appended near the existing `<script>` block at the bottom of the file (there is
  already a reveal-animation IntersectionObserver pattern in that script — follow the same
  style/structure, do not introduce a second unrelated animation library).
- `prefers-reduced-motion: reduce`: icons stay fully static, no animation class ever
  applied (the file already has a reduced-motion media query — extend the same convention,
  do not duplicate logic).
- This motion applies ONLY to the 4 named benefit icons in this section (silicone, bristles,
  grip, touch) — do not touch the placeholder bullseye glyph (`tor_ph`) animation state,
  and do not touch any custom `block.settings.icon` (image_picker) icons differently than
  the named-match icons — actually, simplest and most consistent: apply the SAME motion
  wrapper to ALL icons rendered in both `<span class="{{ tor_p }}-icon">` blocks regardless
  of source (named match, custom image_picker, or placeholder SVG) so behavior is uniform
  across every icon in this section's benefit list, not icon-by-icon special-cased.

## Verification (must do before reporting done)
1. `shopify theme check` — zero NEW offenses in `sections/taurra-orbit.liquid` vs baseline.
2. Confirm the Grip URL swap is the ONLY change to the `assign tor_ic_grip` line (diff it).
3. Confirm the motion wrapper/script change is additive — does not break the existing
   reveal-on-scroll animation, does not break the existing video autoplay IntersectionObserver
   logic already in the script block.
4. Commit locally with a clear message (grip anatomy fix + whole-icon motion added, scoped
   to taurra-orbit only). Do NOT push to any remote, do NOT create a new branch.
5. Report back: exact diff, confirmation of theme-check pass, and the commit hash.
