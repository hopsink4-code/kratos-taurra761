# Spec: Remove pause + volume buttons from video-stories card strip

Owner: @taurra-shop for Nadil · 2026-11-15 · Commit only — do NOT push, do NOT run shopify push/admin commands.

## Goal
On `sections/taurra-video-stories.liquid`, the two video cards (card 1 scrubbing clip, card 2 bathtub clip) each show a control strip at the bottom with a play/pause toggle button and a mute/unmute button next to the progress bar. Nadil wants BOTH buttons gone from the cards — the videos are silent and autoplay, so they serve nothing. KEEP the progress/seek bar.

## Required changes
1. In the card markup: remove the `<button ... data-tvid-toggle>` (with its i-play/i-pause svgs) and the `<button ... data-tvid-mute>` (with its i-mute/i-vol svgs) from the `.tvid__strip`. Keep `<div class="tvid__seek" ... data-tvid-seek>` exactly as is.
2. In the section JS: remove every reference to the removed buttons — the `toggle` and `mute` lookups, `syncPlay`/`syncMute` state sync that only served the buttons' icon/aria state, the `volumechange` listener, and the mute click handler. KEEP: the video `click` → togglePlay behavior (tap the video itself still pauses/resumes — without visible controls this is the only way back if a user pauses), seek bar logic, autoplay/observer logic, everything else.
3. CSS: remove the now-dead icon rules (.tvid__i-play / .tvid__i-pause / .tvid__i-mute / .tvid__i-vol display rules tied to the strip buttons — but keep the `.tvid__play` CENTER poster-button styles untouched). Adjust the strip's padding/first-child rules so the seek bar sits correctly without the buttons (no floaty dead space), spacing in steps of 3.
4. Do not change behavior of the center `.tvid__play` poster button, captions, CTA, or the carousel-level progress bar.

## Hard rules
- Touch ONLY sections/taurra-video-stories.liquid. No palette/font changes. No exclamation marks in any new copy.
- `shopify theme check`: zero NEW offenses in the touched file vs current baseline.
- Commit with a clear message.

## Report back
What was removed, JS cleanup summary, CSS adjustments, theme check delta, commit hash.
