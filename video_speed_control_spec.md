# Spec: Add per-card playback speed setting to video-stories cards

Owner: @taurra-shop for Nadil · 2026-11-15 · Commit only — do NOT push, do NOT run shopify push/admin commands.

## Goal
Two of the video cards (AI-generated clips) play back with motion that looks unnaturally fast/sped-up. There is no native way to slow a video's playback speed without re-encoding the source file. Add a per-block setting that sets `video.playbackRate` via JS so specific cards can be slowed down without touching the video files themselves.

## Required changes
1. Add a new block setting on the `video_card` block type in `sections/taurra-video-stories.liquid`: `playback_speed` — type `select`, options `1.0` (default, label "Normal"), `0.85` (label "Slightly slower"), `0.7` (label "Slower"), `0.6` (label "Much slower"). Default value `1.0`.
2. Render it as a data attribute on the card or video element, e.g. `data-tvid-speed="{{ block.settings.playback_speed }}"`.
3. In the section JS, when initializing each video, read `data-tvid-speed` from the element (default to 1 if blank/missing) and set `video.playbackRate = <value>` once on load (and re-apply on any browser auto-reset of playbackRate, e.g. after a `loadedmetadata` event, to be safe).
4. No visual/UI control is needed — this is a theme-editor-only setting (merchant picks it in Shopify admin), not a customer-facing control.

## Apply the fix
Set `playback_speed` to `0.7` on block `vs_4` (caption "Why she switched") and block `vs_5` (caption "Built for daily use") in `templates/product.json`. Leave `vs_1`, `vs_2`, `vs_3` at default (unset/1.0).

## Hard rules
- Touch ONLY sections/taurra-video-stories.liquid and templates/product.json (settings only, no section/order changes).
- No palette/font changes. Margins in steps of 3 where relevant (not applicable here). Block names ≤ 25 chars (not applicable, no new blocks).
- `shopify theme check`: zero NEW offenses in touched files vs current baseline (both files were at 0).
- Commit with a clear message.

## Report back
New setting added, values applied to vs_4/vs_5, theme check delta, commit hash.
