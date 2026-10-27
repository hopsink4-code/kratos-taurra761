# Orbit revert seek: result

## Removed (sections/taurra-orbit.liquid)
- `seekTo()` (currentTime set + pause + 1.5s hold timer) and the click / keydown / mouseenter listeners on feature rows
- `data-tor-start` attribute and `tabindex="0"` on rows
- Unused `LOOP`, `inView`, `holdTimer` variables; header comment updated

## Kept
- timeupdate-driven one-way highlight (badge fill) and 2px progress track
- Row styling (cards, radius, hover hairline, press lift), reduced-motion handling, copy, video URLs, layout
- IntersectionObserver play/pause on enter/leave view (viewport-driven, not row-driven)

## Verification
- Diff reviewed against orbit_revert_seek_spec.md: matches.
- `shopify theme check`: 216 offenses (68 errors, 148 warnings), equal to baseline; 0 in taurra-orbit.liquid.
- Pushed via Admin API 2026-01 to theme 193475608946; fetched asset is byte-identical to local file.
- Live PDP (taurra.store/products/silicone-body-scrubber-taurra): data-tor-start 0, mouseenter 0, seekTo 0, holdTimer 0; timeupdate 1 (highlight remains).
- Note: the-polish-duo-2-pack returns 404 on the storefront; the orbit section is on the scrubber PDP.
- config/settings_data.json untouched.
