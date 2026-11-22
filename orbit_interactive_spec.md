# Task: make the orbit "Four details" section interactive (video-synced feature list)

Section: `sections/taurra-orbit.liquid` on the Polish PDP (theme id 193475608946, live).
Current state: 1:1 video stage left (just rebuilt: aspect-ratio 1/1, object-fit cover),
static numbered feature list (1-4) right. The four callouts already highlight in sync with
playback time. Audit verdict: well built, keep the structure — this is an UPGRADE, not a
redesign of the section's purpose or copy.

A fresh valid Shopify access token is in $SHOPIFY_ACCESS_TOKEN (API 2026-01).

## Interactive upgrades (all optional-graceful: if JS fails, the section still works as today)
1. **Two-way sync**: currently video time highlights the matching feature. Add the reverse —
   hovering (desktop) or tapping (mobile) a feature item seeks the video to that feature's
   start time and pauses briefly there, and highlights that item. Use existing timestamps;
   if they are not exposed in the Liquid, add data attributes from the current highlight
   schedule in the section code.
2. **Feature item affordance**: each feature row becomes a subtle interactive card — hairline
   border-radius pill on hover (desktop), 2px lift on active, number badge fills with the
   dusty-rose accent (#D97B5A) when its feature is the "current" one. Respect DESIGN.md:
   flat, no gradients, no glow/shadows; Inter 400/700 only for these rows.
3. **Progress affordance**: thin 2px progress track under the video (inside the card, bottom
   edge) showing playback progress with 4 subtle segment ticks at feature boundaries — gives
   a sense of "4 moments". Pure CSS driven by the existing timeupdate JS. No visible
   seekbar/thumb (keep it minimal; not a video player chrome).
4. **Mobile**: taps seek + highlight (no hover). Feature rows stay tap-friendly height
   (min 44px). Everything must work without JS (static list as today).
5. **prefers-reduced-motion**: disable the lift/transition effects; sync highlighting remains
   (it's informative, not decorative motion) but without animated transitions.
6. **Performance**: no new libraries, no new network requests, CSS + vanilla JS inline or in
   the section as currently structured. Keep the existing lazy/preload behavior untouched.

## Hard rules
- Do NOT change copy, heading, video URLs, or section order. No overlay dots on the video
  (deliberately absent — keep it that way).
- Shrine quirks: margins steps of 3; scheme tokens unless *_scheme=custom-solid; never touch
  config/settings_data.json (animations_type = license token).
- Theme Check: zero new offenses vs 216 baseline (68E/148W).
- Push via Admin API, commit locally starting "Orbit interactive:". No remote push.

## Verify & report
- Fetch the live PDP; confirm new classes/attributes present and the four data-timestamp
  attributes render.
- Confirm no horizontal overflow risk from CSS changes (max-width handling on the pill rows).
- Write orbit_interactive_result.md: what changed, how the two-way sync works, verification.
