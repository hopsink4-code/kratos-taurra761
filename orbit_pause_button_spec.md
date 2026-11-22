# Taurra Orbit: add a pause/play button to the video

## Context
File: `sections/taurra-orbit.liquid` (Taurra Orbit — PDP product film section, "Taurra Orbit"
schema name). Live on the PDP as the `taurra_orbit_skinreset` instance (heading "A reset for
your skin, every time"). The `.tor--{{ section.id }}-stage` video element currently autoplays
muted/loop when scrolled into view (IntersectionObserver, threshold 0.35) and pauses when
scrolled out of view — but there is NO user-facing control at all. A customer cannot pause it
manually. This is a flagged open UX gap: add a pause/play button.

## Scope
Edit ONLY `sections/taurra-orbit.liquid`. No other files, no template JSON changes (this is a
pure markup/CSS/JS addition inside the existing section, no new schema settings needed).

## Requirements

1. **Button markup**: inside `.{{ tor_p }}-stage` (the video card), after the `<video>`/`<img>`
   element, add one `<button>` element — NOT rendered at all when there is no
   `section.settings.video_1080` (i.e. only show the control when a real video exists, never on
   the poster-only fallback). Example gating: wrap the button in the same
   `{%- if section.settings.video_1080 != blank -%}` branch that renders the `<video>`.

2. **Placement/style — Desert Rose tokens only, match the section's existing visual language**:
   - Circular button, ~40px diameter, positioned absolute inside the stage, bottom-right corner
     with ~14px inset from both edges (`position: absolute; bottom: 14px; right: 14px;`).
   - Background: a translucent card tone consistent with the section's own card/hairline tokens
     already used in this file (`var(--dr-card, #FBF1E5)` at reduced opacity e.g. `rgba(251,
     241, 229, 0.88)`) with a `backdrop-filter: blur(6px)` fallback-safe (don't block rendering
     if unsupported).
   - 1px border using the same hairline token already in this file
     (`var(--dr-hair, rgba(158, 123, 110, 0.4))`).
   - Icon color: `var(--dr-ink, #1F1410)` — plain ink, no colored fill, no shadow/glow (brand
     rule: no shadow/glow treatments like a logo).
   - No pill/bubble chrome beyond this one circular control — nothing else added to the stage.
   - On hover/focus (pointer devices), a subtle lift: background opacity to ~1, no scale/bounce
     (keep consistent with the section's existing calm motion language — compare the
     `-reveal`/`-ani` keyframes already in this file for the house style: soft, no bounce).
   - Respect `(prefers-reduced-motion: reduce)` — the hover transition itself should be instant,
     no transform.

3. **Icon**: inline SVG, two states (pause glyph / play glyph), swapped via a CSS class or by
   toggling which inline SVG is visible — whichever is simpler in this codebase's existing
   pattern (look at how `tor_ph`/`tor_ic_*` SVGs are captured and reused elsewhere in this file
   for the house convention, but you do not need to match their multi-color illustration style —
   this is a plain functional UI icon, single ink color only, matching e.g. a standard 24x24
   outline pause/play icon: two vertical bars for pause, a triangle for play). `aria-hidden="true"`
   on the SVG(s); the semantics live on the button itself.

4. **Accessibility**: `<button type="button">` with `aria-label` that reflects current state
   ("Pause video" / "Play video" — update via JS on toggle), not just a static label. Button must
   be keyboard-focusable and operable with Enter/Space (native `<button>` behavior — don't use a
   `<div>` or `<span>`). Must have visible, non-outlined custom focus styling consistent with
   brand rule (no default browser outline creating a double-border look — Nadil's standing
   preference) — use a `box-shadow`-based focus ring in the ink or hairline tone instead of
   `outline: none` with nothing replacing it (never remove focus indication entirely).

5. **JS behavior** (extend the existing `<script>` IIFE at the bottom of this file — do not add a
   second script block):
   - On click: toggle `video.paused` — call `video.pause()` if playing, `video.play()` if paused.
   - Keep the icon and `aria-label` in sync with the video's REAL state by listening to the
     video's own `play` and `pause` events (not just the click handler) — this way the icon stays
     correct even when the IntersectionObserver pauses it automatically when scrolled out of
     view.
   - Button is `display: none` (or simply absent from the DOM, your call) and inert until the
     video element exists — already covered by the Liquid gating in point 1.
   - **Respect manual user intent**: once the user has clicked this button at least once, the
     existing IntersectionObserver auto-play/auto-pause-on-scroll logic in this file must STOP
     forcing playback state changes for this instance of the section — same established pattern
     already used in `taurra-video-stories` on this store ("autoplay stops managing a card once
     you touch it"). Concretely: add a boolean flag (e.g. `userControlled`) set to `true` inside
     the button's click handler; inside the existing IntersectionObserver callback that currently
     calls `video.play()`/`video.pause()` on enter/exit, early-return (skip both calls) once that
     flag is true. Do not remove or restructure the existing IntersectionObserver — only gate its
     two calls.
   - No new global state, no new IntersectionObserver, no polling/interval loop.

6. **What NOT to change**: do not touch `video_1080`/`video_720`/`poster` settings, the benefit
   callout columns, the heading/kicker markup, the reveal-animation IO, the matte SVG icon
   captures, or the schema block at the bottom of the file. Do not add any new schema setting —
   this ships unconditionally wherever the section already has a video.

## Verification (do all of this before reporting back; include a short RESULT doc)
1. `shopify theme check -o json` — confirm `sections/taurra-orbit.liquid` shows
   `errorCount: 0, warningCount: 0` in the JSON output, and the grand total offense count did not
   grow from the immediately-prior commit's baseline (re-derive the baseline fresh via
   `git stash`/checkout, don't trust a cached number).
2. Commit locally with a clear message. Do NOT push to any remote.
3. Write a short `orbit_pause_button_result.md` next to this spec: what was added, the exact
   button selector/class names used, the theme-check numbers (before/after), and the commit hash.
   This file is read by the orchestrating agent afterward to push the change live and verify the
   control actually works by clicking it in a real browser — you do not need to push to Shopify
   or do browser verification yourself, just the local build + theme check + commit + result doc.
