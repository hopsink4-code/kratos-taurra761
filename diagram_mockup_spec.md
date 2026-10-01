# Task: Mockup — "Everything in one scrubber" Sud-Scrub-style diagram (Polish edition)

## Approved reference (Nadil)
Sud Scrub diagram: TWO product views (side + front) side by side, FOUR benefit
callouts arranged around them (circular in-use image + bold title + text),
straight black connector LINES with dot terminators running from exact product
points to each callout. Header: bold title with a color-highlighted underline
on one word.

## Our version — content (all real assets now uploaded to Shopify Files)
- Header: "Everything in one scrubber." — with "scrubber" underlined in pink
  (#ECA3B5 highlight sweep). Eyebrow not needed; match v3 header style.
- CENTER STAGE: two product cutouts side by side:
  - SIDE view: shopify://shop_images/polish-side-view.png (thickness + hook)
  - FRONT view: shopify://shop_images/polish-cutout-clean.png (existing)
  In the MOCKUP use neutral gray paddle placeholders of the right proportions
  (real cutouts get wired at build).
- FOUR callouts (circular image 120px + bold uppercase title + 1-line text):
  1. HANGING HOOK — "Easy to hang for fast drying and convenient storage."
     img: polish-callout-hang.png — line from FRONT view hook (top ~8%) to callout
  2. CENTER GRIP PAD — "Soft-touch grip stays secure even with soapy hands."
     img: polish-callout-grip.png — line from FRONT view grip (center 37,50)
  3. SCRUBBING CHEVRONS — "Gently exfoliates to unclog pores and remove impurities."
     img: polish-callout-texture.png — line from SIDE view bristle edge to callout
  4. NON-POROUS SILICONE — "Water beads off. Nothing gets in, nothing grows."
     img: polish-callout-material.png — line from SIDE view body surface to callout
- LINES: straight 2px black (#26241F) lines with 8px dot terminator AT the
  product point; run to nearest callout edge; absolutely positioned in the
  mockup (desktop), hidden on mobile.
- Placement rules: 2 callouts left column, 2 right column (Sud Scrub pattern),
  stage centered between. Bone bg #F8F7F5, onyx text #26241F, clay accents.

## Tech
- Single self-contained HTML, zero external assets, system font stack
- Desktop 1440: header centered, stage + callouts grid (~65% content width)
- Mobile 412: callouts 2x2 grid BELOW the two product views, lines hidden,
  callout images 100px
- Fade-up on scroll optional; prefers-reduced-motion respected
- Screenshot: /private/tmp/diag_desktop.png (1440) + /private/tmp/diag_mobile.png (412)

## Deliverables
- mockups/diagram-sudscrub-v1.html committed locally
- Screenshots above. NO push to Shopify.