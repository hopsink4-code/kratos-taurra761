# Orbit interactive: result

Only file changed: `sections/taurra-orbit.liquid`. No copy, video URL, section order or settings_data.json changes. No overlay dots.

## What changed
- Feature rows: `data-tor-start` (0, 3, 6, 9 s, computed in Liquid as index * 12 / block count). Rows are now 1px transparent-border cards, 28px radius, min-height 44px. On hover (`hover: hover` only) the border becomes the hairline. `:active` lifts 2px. The number badge fills with #D97B5A (`--dr-accent` fallback) when active, with an accent border. Inter weights unchanged (400/700). No shadows or gradients.
- Progress track: 2px track at the bottom edge of the stage, with an ink fill (scaleX) and 3 ticks at 25/50/75% (rendered from block count). It is aria-hidden, has no thumb, and is only shown once JS adds the `-anim` class.
- Reduced motion: the lift and the row, badge and fill transitions are removed. Highlighting still works. The video does not seek or play (as before, it stays on the poster).

## Two-way sync
- Video to list: unchanged, `timeupdate` picks the item as floor(t / duration * n). It now also sets the fill's scaleX. The fill's transition is switched off on loop wrap.
- List to video: `mouseenter` (hover devices), `click` (tap) and Enter/Space call `seekTo(i)`. That sets the item active, scales the start time to the real `video.duration` (the attribute is in seconds on the 12 s loop), seeks to start + 0.05 s, pauses, and resumes after 1.5 s if the video is still in view. A new interaction cancels the pending resume.
- Without JS: static list as before. The track stays `display: none` until JS runs.
- Lazy/preload behavior is untouched. A seek on an unloaded video triggers `load()` with `preload = 'metadata'`.

## Verification
- `shopify theme check`: 216 offenses (68E/148W), same as baseline, and none reported in taurra-orbit.liquid.
- Pushed via Admin API `themeFilesUpsert` on theme 193475608946 with no userErrors.
- Live PDP (`/products/silicone-body-scrubber-taurra`): `data-tor-start` 0.0/3.0/6.0/9.0, `data-tor-fill` and 3 ticks (25/50/75%) are present.
- Overflow: the section keeps `overflow: hidden`. Rows use `min-width: 0` grid columns and `box-sizing: border-box`, and the border is always present (transparent), so hover causes no layout shift. The track and ticks are absolutely positioned inside the stage.
- Not verified: actual hover/tap seek behavior in a browser. The code was not run interactively.
