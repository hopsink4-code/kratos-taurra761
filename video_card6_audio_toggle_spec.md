# Spec: Add 6th video card + opt-in per-card tap-to-unmute icon

Owner: @taurra-shop for Nadil · 2026-11-15 · Commit only — do NOT push, do NOT run shopify push/admin commands.

## Context
All 5 existing video cards (vs_1-vs_5) are silent clips, autoplay muted, no visible controls (strip/buttons were removed per prior specs). A new clip (vs_6) has real lip-synced audio — the model is talking to camera. It must still autoplay MUTED like every other card (never autoplay with sound), but needs a way for an interested viewer to opt into sound. No other card should grow this control (their clips are silent, nothing to unmute).

## Required changes to sections/taurra-video-stories.liquid

1. Add a new block setting on `video_card`: `has_audio` (checkbox, default false). This flags which cards get the unmute affordance.
2. In the card markup, when `block.settings.has_audio` is true AND the card has a video, render a small unmute toggle button, e.g.:
   `<button type="button" class="tvid__sound" aria-label="Unmute" aria-pressed="false" data-tvid-sound><svg class="tvid__i-mute">...muted speaker icon...</svg><svg class="tvid__i-vol">...speaker icon...</svg></button>`
   Position: small circular button, bottom-right corner of the card (inset ~12px), ink@65% translucent fill (match the Desert Rose flat-surface style, no gradients/shadows beyond the existing card hover lift), visible at all times on that card only — not tied to hover/strip state since there is no strip anymore.
3. JS: for any video with a visible `[data-tvid-sound]` button in its card, wire a click handler that toggles `video.muted` and updates the icon + aria-pressed + aria-label (Mute/Unmute). Must `stopPropagation` so it doesn't also trigger the card's tap-to-pause handler on the video element. When a video becomes unmuted, keep the existing autoplay/pause-on-scroll-out behavior working normally (muted state doesn't need to reset on scroll-out, only playback pauses as today).
4. CSS: style `.tvid__sound`, `.tvid__i-mute`, `.tvid__i-vol` consistent with Desert Rose tokens (ink/sandstone, flat, no gradient). Use `display:none`/`display:block` pairing between the two icon svgs based on muted state via a class toggle (e.g. `.is-unmuted .tvid__i-mute{display:none}` etc. scoped under the button or card class), margins in steps of 3.
5. Do not touch vs_1-vs_5 behavior — only cards with `has_audio: true` render the button; everything else is identical to today.

## Apply to content
Add a 6th block `vs_6` to the `taurra_video_stories` section in `templates/product.json`:
- type: `video_card`
- settings: `image` (reuse an existing placeholder image path already used elsewhere in this section, e.g. `shopify://shop_images/hf_s5.png`, as a poster fallback), `caption`: `"Fully soaped up, still doesn't slip"`, `cta_label`: `"Shop Now"`, `has_audio`: true. Leave `video_url` blank for now — @taurra-shop wires the real CDN URL in after uploading the file separately.
Add `vs_6` to the block_order array for this section, after `vs_5`.

## Hard rules
- Touch ONLY sections/taurra-video-stories.liquid and templates/product.json (block/setting addition only).
- Block name "video_card" unchanged; new setting name `has_audio` is fine (well under 25 chars — that limit is for block NAMES not setting ids, confirm no block display name exceeds 25 chars).
- No palette/font changes. Margins/paddings in steps of 3. No exclamation marks in any new copy.
- `shopify theme check`: zero NEW offenses in touched files vs current baseline (both were at 0 before this change, note the file currently also has the playback_speed feature from a prior commit — don't regress it).
- Commit with a clear message.

## Report back
New setting + button behavior, vs_6 block added correctly, theme check delta, commit hash.
