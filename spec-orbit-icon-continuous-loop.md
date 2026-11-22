# Spec: taurra-orbit icons — continuous ambient loop, remove hover-only gating

## Scope
`sections/taurra-orbit.liquid` ONLY. Do not touch any other file.

## The actual bug (owner correction, 2nd time — get this right)
Owner pointed at the ALREADY-LIVE `taurra-benefit-grid` icon set (Anti-Mold, Non-Porous,
Rinses Clean, Gentle Exfoliation, Hangs to Dry, Lasts Years — in `assets/taurra-animated-icons.css`
/ `snippets/taurra-benefit-grid.liquid`) as the reference for what "motion icons" means:
those icons animate CONTINUOUSLY and AUTOMATICALLY once on screen — no hover required, no
one-shot-then-stop. The current taurra-orbit icon motion (added in an earlier pass) only
plays ONCE when scrolled into view, then sits still until the user hovers/taps it — that's
the wrong trigger model, which is why the owner said this looks like a hover-popup effect
rather than a "motion icon."

## Required fix
Convert the 4 orbit icons (Silicone/Bristles/Grip/Touch) from one-shot-on-view to a
CONTINUOUS LOOPING ambient animation — same always-on behavior as the benefit-grid icons,
just applied as whole-icon motion on the raster PNGs (per this repo's established rule:
matte raster PNG + whole-icon motion, never hand-drawn SVG internal-part motion for this
icon family — do not try to animate "parts" of the flat PNG).

- Change the animation from a single `animation-iteration-count: 1` triggered by a JS
  `.is-play` class swap, to a CSS `infinite` loop that just runs continuously once the
  icon is on the page (apply the animation directly via a class present from render, no
  JS class-toggle needed to START it — simplest approach: just set
  `animation: {{ tor_p }}-icon-float <duration> <easing> infinite;` directly on
  `.{{ tor_p }}-icon-anim`, no `.is-play` gate at all).
- You MAY keep playing on scroll-into-view as a nice-to-have (e.g. pause via
  `animation-play-state: paused` until in view, then `running` once visible, so icons
  below the fold aren't burning cycles off-screen) — but once visible, it must loop
  continuously and automatically, NOT require hover/tap to move.
- REMOVE the hover/tap "replay" JS listeners added for this feature in the previous pass
  (the `pointerenter`/`click` listeners that call `playIcon(card)`) — they're no longer
  needed since the animation isn't a one-shot trigger. If removing them breaks nothing else
  in the script (they were added purely for this icon motion feature, not shared with the
  pre-existing reveal-on-scroll logic), delete them cleanly rather than leaving dead code.
- Keep the motion itself as the already-fixed gentle float+scale (approximately -8px to
  -10px translateY, scale ~1.06-1.09 — pull back slightly from the single-shot version's
  1.09 if it looks too aggressive repeated continuously every cycle, use judgment but keep
  it clearly visible) with a SMOOTH loop (first frame must visually match last frame so the
  loop has no visible seam/jump — i.e. ease back down to the exact resting transform before
  looping, not an abrupt cut). Duration for a continuous ambient loop should be LONGER than
  the one-shot version was — something in the 2.5s-4s range per full cycle (matches the
  benefit-grid precedent of 1.8-6.0s cycles) so it reads as a calm, premium ambient motion,
  not a frantic repeating twitch. transform/opacity only, same easing conventions already
  used in this file.
- `prefers-reduced-motion: reduce` must still fully disable this (icons fully static, no
  animation at all) — this is non-negotiable per MOTION.md and must still work after the
  rewrite.
- Do NOT touch the reveal-on-scroll fade-in animation for the benefit cards themselves
  (the `.{{ tor_p }}-reveal` class/logic) — that's separate and unaffected.
- Do NOT touch the Grip icon URL (already correct) or the video autoplay
  IntersectionObserver logic in the script block.

## Verification (must do before reporting done)
1. `shopify theme check` — zero NEW offenses vs baseline, only in this one file.
2. Confirm the previous `.is-play` JS gating/hover-listener code for icon motion is fully
   removed (not just unused but left in place) — clean diff.
3. Confirm `prefers-reduced-motion: reduce` still fully disables the animation (describe
   exactly where/how in your report).
4. Commit locally, clear message. Do NOT push, do NOT branch.
5. Report back: exact diff, theme-check pass confirmation, commit hash.
