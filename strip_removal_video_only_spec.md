# Spec: Remove the bottom control strip from video-stories cards (video only)

Owner: @taurra-shop for Nadil · 2026-11-15 · Commit only — do NOT push, do NOT run shopify push/admin commands.

## Goal
On `sections/taurra-video-stories.liquid`, video cards currently show a dark semi-transparent strip (`.tvid__strip`, 44px, rgba(31,20,16,0.65)) pinned to the bottom of the video, containing the seek/progress bar. Nadil wants it GONE: the card should show only the video (autoplay, muted, tap-to-pause already exists on the video itself). This replaces the previous controls-in-strip design.

## Required changes
1. Markup: remove the entire `<div class="tvid__strip" data-tvid-strip>...</div>` wrapper (it now only holds the `.tvid__seek` slider) from the video-card branch.
2. JS: remove the seek-bar logic (seek click, keyboard arrow handling, aria-valuenow updates, the `[data-tvid-seek]` lookups) and any strip click-stop wrapper that existed only for the strip. KEEP: video click → togglePlay, syncPlay → `is-started` (hides poster button + CTA after playback begins), autoplay IntersectionObserver, pause-on-out-of-view, carousel progress bar logic.
3. CSS: remove `.tvid__strip`, `.tvid__seek` (and its ::before/::after) rules and any strip-specific focus rules. Remove any bottom padding/reserved space on `.tvid__card--video .tvid__media` or `.tvid__card` that existed to make room for the strip — video should fill the card edge to edge.
4. KEEP untouched: the center poster `.tvid__play` button (still shows before first play), the CTA link, caption chips on placeholder cards, the carousel-level progress bar at the section bottom.
5. A11y note: since the visual progress indicator disappears, keep tap-to-pause as the only control (as today) — no replacement controls to add.

## Hard rules
- Touch ONLY sections/taurra-video-stories.liquid. No palette/font changes, no new copy.
- `shopify theme check`: zero NEW offenses in the touched file vs current baseline (file was at 0).
- Commit with a clear message.

## Report back
Removals, JS/CSS cleanup summary, theme check delta, commit hash.
