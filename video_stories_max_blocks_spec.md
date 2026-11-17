# Spec: Raise max_blocks on taurra-video-stories section

Owner: @taurra-shop for Nadil · 2026-11-16 · Commit only — do NOT push, do NOT run shopify push/admin commands.

## Context
sections/taurra-video-stories.liquid schema currently has `"max_blocks": 8`. The carousel is now full at 8 video_card blocks (vs_1 through vs_8) and more UGC clips are coming in from @taurra-ads on an ongoing basis. Need headroom.

## Required change
In the `{% schema %}` block of sections/taurra-video-stories.liquid, change:
`"max_blocks": 8`
to
`"max_blocks": 16`

That is the ONLY change. Do not touch anything else in this file or any other file.

## Hard rules
- Touch ONLY sections/taurra-video-stories.liquid, and ONLY the max_blocks value.
- `shopify theme check`: zero NEW offenses vs baseline in this file.
- Commit with a clear message.

## Report back
Confirm the single-line change, theme check delta, commit hash.
