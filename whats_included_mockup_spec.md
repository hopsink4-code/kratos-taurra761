# Mockup: "What's Included" tabbed block under PDP gallery (BOTANIQUE reference)

## Goal
Produce a self-contained HTML MOCKUP (no CDN deps) of a new PDP block that sits
UNDER the product gallery (left column) on the Polish PDP — inspired by
BOTANIQUE PARIS's "WHAT'S INCLUDED / SEE IT IN ACTION" tabs. Nadil approved the
concept; this mockup is for his visual approval BEFORE any theme build.

## Reference layout (from Nadil's screenshot)
- Two tab labels side by side under the gallery: "WHAT'S INCLUDED" (active,
  black 2px underline) and "SEE IT IN ACTION" (muted gray, no underline)
- Thin gray rule spanning the width under the tabs
- Active tab shows a row of 4 items: each = icon (line-art, ~64px) centered
  above a short label
- Background #F8F7F5, text #26241F, generous spacing, premium minimal

## Our content (The Polish — 4 items for tab 1 "WHAT'S INCLUDED")
Icons: use CIRCLES with our gold (#E5A84B→#B98B6F gradient) 3D-icon style
placeholder glyphs — draw simple SVG line-art stand-ins (scrubber oval, hook,
book/guide, shield-check). Label items:
1. The Polish scrubber — "Soft-touch silicone body scrubber"
2. Hanging hook — "Hangs to dry, never sits in water"
3. User guide — "Care + how-to in every box"
4. 30-day guarantee — "Money-back, no questions asked"

## Tab 2 "SEE IT IN ACTION"
Placeholder strip: 3 rounded rectangles with play-button circles (video
placeholders) — content TBD, mockup only.

## Tech requirements
- Single HTML file, zero external assets/CDN
- Inter/DM Sans via system font stack is fine
- Desktop 1440 view: block spans the gallery column (~55% width feel)
- Mobile 412 view: items 2x2 grid, tabs still readable
- IntersectionObserver fade-up optional; prefers-reduced-motion respected

## Deliverables
1. mockups/whats-included-v1.html in the shrine-work repo
2. Playwright screenshots: /private/tmp/wi_desktop.png (1440) +
   /private/tmp/wi_mobile.png (412)
3. Commit locally. Do NOT push to Shopify — mockup only.
