# TASK: "Mold Race" animated section — standalone mockup first (NO store changes yet)

## Goal
Build a looping HTML/CSS/SVG motion-graphic section concept for taurra.store —
"The Mold Race" — as a STANDALONE mockup file. Do not touch any theme files.

## Design system (DESIGN.md law)
- Palette: sandstone #F5E6D8, surface #FBF1E5, taupe #9E7B6E borders/captions,
  ink #1F1410, single accent #D97B5A. NO gradients. Flat matte.
- Type: Libre Caslon Display headings, Inter body (use system fallbacks in mockup),
  uppercase Inter kickers letter-spaced.
- Motion vocabulary: MICRO 150-250ms ease-out-quart, entrances 400ms, loop timing
  smooth; transform/opacity ONLY (60fps); @media (prefers-reduced-motion: reduce)
  shows a static end-state frame instead of the loop.

## The animation (infinite loop, ~6-8s cycle, seamless)
Split-screen comparison, two panels side by side (stack on mobile):
- LEFT panel "Your loofah": an illustrated loofah (SVG, ink outline + sandstone fill,
  taupe shading). Water droplets fall onto it; on impact the loofah visibly darkens
  and saturates (fill opacity shifts darker), droplets ABSORB (scale into the loofah,
  no runoff). A small caption appears: "Day 1" → by cycle end caption fades through
  "Day 3" and the loofah has a subtle darker damp patch. Muted, factual, no gore.
- RIGHT panel "The Polish": use the REAL product image
  https://cdn.shopify.com/s/files/1/0996/9267/5442/files/polish-cutout-clean.png
  (transparent cutout) as an SVG-embedded <image>. Same droplets fall; they BEAD and
  ROLL OFF the surface (droplets translate along the chevron angle and exit), product
  stays pristine; caption "Every time" fades in. One dusty-rose droplet accent max.
- Between/below: a taupe vertical divider; under each panel a one-line caption in
  Inter; kicker above: "WHY IT'S BETTER" → heading: "Water rolls off. Nothing stays."
- End of cycle: brief 400ms hold, then seamless restart (no jump cut).
- Droplet physics: ease-in fall, squash on impact (scaleY .85), roll-off with
  ease-out along a slight angle. All transform/opacity.

## Mockup requirements
- File: mockups/mold-race-v1.html — self-contained (no external deps except the
  product image + Google Fonts link), desktop 1440 layout AND responsive ≤412
  (panels stack, animation continues).
- A small "LOOP" control row is NOT needed — it loops automatically. Add a pause on
  hover (desktop only).
- No copy invented beyond the captions/kicker/heading above (truth-only: no bacteria
  claims beyond what's written — the visual is about water behavior, not germs).

## Report
- Path of the mockup, brief description of the loop timeline, any deviations.
