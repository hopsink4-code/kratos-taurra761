# Spec: taurra-video-stories — Blue Bebe-style custom video controls

Owner: Nadil (via @taurra-shop), 2026-11-14. Current branch. Only file to touch: `sections/taurra-video-stories.liquid`.

## Goal
Replace the browser's native video controls with custom overlaid controls matching the Blue Bebe reference: a bottom control strip on each video card with (left to right) play/pause icon, volume/mute icon, and a thin progress line that fills as the video plays.

## Required behavior

### With a video wired (block `video` setting set)
- Render `<video playsinline muted loop preload="metadata" poster="{image if set}">` WITHOUT the `controls` attribute (custom controls replace it).
- Bottom overlay strip: solid ink `#1F1410` at 65% opacity (NO gradients — brand rule), full card width, containing:
  - Play/pause toggle button (white icon, swaps between pause bars and play triangle; reflects true state)
  - Volume/mute toggle button (white speaker icon with sound waves; shows muted state with a slash). Clicking unmutes that card and pauses autoplay behavior for it (same "yield to the viewer" rule as before).
  - A 3px progress line spanning the strip: track ink@25%, fill dusty-rose `#D97B5A`, driven by `timeupdate` via `transform: scaleX` (no layout thrash). Clicking/tapping the line seeks to that position.
- Tapping anywhere on the video surface toggles play/pause (standard social-video UX). The strip buttons stop propagation so they don't double-toggle.
- The existing IntersectionObserver muted in-view autoplay still runs, BUT: if the video is playing via autoplay, the strip shows pause + unmuted-capable volume icon, and the play/pause icon must stay in sync with actual playback state.
- The CTA button and the big centered play glyph hide while a video is wired and playing (as before). CTA stays visible on the poster before first play.
- `prefers-reduced-motion`: no autoplay, show poster state with the strip in paused state.
- Accessibility: buttons are real `<button>`s with `aria-label` ("Pause", "Play", "Unmute", "Mute") and `aria-pressed` where apt; progress line is a `role="slider"` or clickable div with keyboard seek on focus (left/right arrows ±5s).

### Without a video (placeholder poster mode) — unchanged
- Poster + caption chip + big 56px ink play glyph, no control strip, no broken player. Keep exactly as shipped.

## Hard rules
- DESIGN.md / MOTION.md are law: no gradients, no new palette, soft motion only, no exclamation marks.
- Never touch `config/settings_data.json`.
- Scope all CSS/JS under the section (`.tvs-*` classes + `#shopify-section-{{ section.id }}` or data-attr scoping so multiple instances can't collide).
- Zero new Theme Check offenses; do not fix Shrine baseline issues.
- Commit with a clear message; do NOT push.

## Verification before you finish
1. `shopify theme check` — no new offenses in the touched file.
2. Simulate: locally confirm the strip markup renders for a block with `video` set and does not render for poster-only blocks (you may add a temporary test render in a scratch HTML/liquid — do not commit the scratch).
3. Commit and print a summary: class names, JS entry points, anything flagged.
