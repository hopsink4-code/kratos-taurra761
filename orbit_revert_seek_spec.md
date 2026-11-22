# Task: remove the seek/pause interactivity from the orbit section — video must play continuously

The Polish PDP, theme id 193475608946. Section `sections/taurra-orbit.liquid` was just made
interactive (commit 3f2f8c1): hover/tap on a feature row seeks the video to that feature and
pauses it ~1.5s. Nadil's decision: the video must NEVER stop or seek — it plays continuously
from start to end on loop. Interaction on the text must not affect playback at all.

A fresh valid Shopify access token is in $SHOPIFY_ACCESS_TOKEN (API 2026-01).

## Changes
1. Remove the hover/tap/keyboard seek behavior and the pause-on-seek entirely. No event
   listener on the feature rows may touch the video element (no pause(), no currentTime set).
2. Keep the EXISTING one-way sync: video playback time highlights the current feature row
   (badge fills with #D97B5A as the video reaches each feature). That stays.
3. Keep the row styling (cards, radius, hover hairline, press lift) — hovering a row may
   style the row itself, but must not touch the video.
4. Keep the 2px progress track under the video (driven purely by playback).
5. prefers-reduced-motion handling stays as-is.
6. Do not change copy, video URLs, layout, or any other section. Never touch
   config/settings_data.json. Theme Check: zero new offenses vs 216 baseline.
7. Push via Admin API, commit locally starting "Orbit revert seek:". No remote push.

## Verify & report
- Fetch the live PDP; confirm the seek listener is gone (no data attributes that wire row
  events to video.currentTime — or note how you removed the wiring) and the timeupdate-based
  highlight remains.
- Write orbit_revert_seek_result.md with what was removed and verification.
