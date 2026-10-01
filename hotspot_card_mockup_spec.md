# Mockup: "Explore The Polish" — Product Hotspot Card (BYQ gem clone, Polish edition)

## What the reference gem does (verified by inspection)
BYQ's Product Hotspot Card = interactive feature-by-feature showcase:
- LEFT: product photo with pulsing numbered hotspot DOTS (1..4) at feature points
- RIGHT: numbered feature list (number + title + description)
- INTERACTION: hovering/clicking a dot sets `is-active` on BOTH the dot and its
  matching list row (bidirectional sync). Active row emphasizes (visual lift);
  inactive rows dim slightly. Dots pulse subtly. Likely also works by hovering
  a list row to light up its dot.

## Our version — "Explore The Polish." (replaces the static callouts section)
- Section header: eyebrow "WHY IT'S BETTER" + heading "Explore The Polish." +
  italic serif accent "Feature by feature." (same as current v3 header)
- LEFT: The Polish cutout (polish-cutout-clean.png — in mockup use a neutral
  paddle placeholder) with 4 pulsing numbered dots at:
  1. hanging hook (top)  2. center grip pad  3. chevron texture (lower right)
  4. body surface (upper left)
- RIGHT: numbered rows, same copy as current benefits:
  1 Hanging Hook — "Rinse clean, hang to dry. Never sits in a wet puddle."
  2 Center Grip Pad — "Soft-touch grip stays secure even with soapy hands."
  3 Textured Chevron Pattern — "Raised V-pattern bristles exfoliate without irritation."
  4 Medical-Grade Silicone — "Body-safe, hygienic, and gentle on skin."
- INTERACTION to implement in the mockup (JS):
  - hover OR click dot => dot+row become is-active (dot turns clay #B98B6F,
    grows slightly; row gets bold title + clay number + subtle lift)
  - hover row => its dot activates too
  - auto-cycle every 4s when idle (pauses on hover)
- Style: bone bg #F8F7F5 panel, onyx text #26241F, clay accents #B98B6F,
  dots: white center, clay ring, soft pulse animation; premium minimal.

## Tech
- Single self-contained HTML, zero external assets, Inter/DM Sans system stack
- Desktop 1440: two columns (image ~50% / list ~40%)
- Mobile 412: image on top, list below, dots still tappable, auto-cycle on
- prefers-reduced-motion: disable pulse + auto-cycle
- Screenshot: /private/tmp/hc_desktop.png (1440) + /private/tmp/hc_mobile.png (412)

## Deliverables
- mockups/hotspot-card-v1.html committed locally
- Screenshots above
- NO push to Shopify (mockup only, for Nadil's approval)