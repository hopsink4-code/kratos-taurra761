# TASK: Desert Rose design-loop build — restyle the Taurra store (Phase 1: PDP)

## Context
You are restyling taurra.store (Shrine Pro theme, working copy in this repo) to the
"highest-converting ecommerce" standard. Two governing files sit in the repo root:
- `DESIGN.md` — Desert Rose design system. THIS IS LAW: sandstone #F5E6D8 page base,
  surface #FBF1E5, borders/captions #9E7B6E, single accent #D97B5A (dusty rose) reserved
  for ONE primary action per viewport, ink #1F1410 text, Libre Caslon Display for
  display/headlines, Inter for body (already loaded 400/700 — use 700 for bold),
  radii 4/10/20px, spacing 8/16/32, NO gradients (system is flat on purpose).
- `COMPONENTS.md` — the interaction spec (button state machines, sliders, steppers,
  accordions, drawer, GSAP rules). Build to it exactly.

Skills available to you: frontend-design, ui-ux-pro-max, impeccable (run its critique),
gsap-core/gsap-scrolltrigger/gsap-performance. Use /design-loop: build → screenshot →
critique → refine, minimum 3 iterations on the hero + buy box before considering them done.

## Scope of THIS task (Phase 1 — do not exceed)
1. Load Libre Caslon Display (400) as display font — Google Fonts snippet or Shopify
   font hosting; keep Inter for body. Update heading styles site-wide on PDP first.
2. Restyle PDP (templates/product.json section order unchanged):
   - Buy box: Desert Rose tokens (accent CTA, surface cards, taupe borders/captions,
     ink text). Keep ALL existing functionality: Duo block, sticky ATC (thumb+price+qty),
     swatches, derm lockup, reviews header. Button states per COMPONENTS.md section 1
     (including loading/success on ATC).
   - Section rhythm: alternate sandstone #F5E6D8 and surface #FBF1E5 section bands
     (currently all same bg); hairline borders #9E7B6E at 40% opacity between bands.
   - All headings → Libre Caslon Display, ink; kickers/labels → Inter 0.72rem,
     letter-spacing 0.1em, uppercase, #9E7B6E.
   - Accent discipline: find every non-CTA colored element on the PDP and demote it to
     ink/taupe EXCEPT: review stars (gold), sale badge (accent bg), derm lockup image.
3. Motion pass (GSAP, per COMPONENTS.md section 9):
   - Add assets/taurra-motion.js: ScrollTrigger registered once; section entrances
     (fade + 12px rise, start 'top 88%', once); stagger 70ms on card grids;
     respects prefers-reduced-motion (no animations); transform/opacity only.
   - Include as defer script on the PDP template only (not site-wide yet).
   - Hero section text: NO entrance animation.
4. Do NOT touch: settings_data.json/animations_type, homepage (index.json), cart drawer,
   face-reviews content, UGC gallery content, Duo block logic, swatch hexes.

## Push + verify (mandatory, every iteration)
- Push via live read-modify-write (themeFilesUpsert GraphQL): merge into LIVE files,
  never push local copies wholesale. Files: assets/base.css (or a new
  assets/taurra-desert.css loaded on PDP), assets/taurra-motion.js,
  sections/*.liquid you restyle, templates/product.json.
- shopify theme check: ZERO new offenses.
- Playwright live verification at 1440×804 and 412×915 on
  /products/silicone-body-scrubber-taurra: scrollWidth === innerWidth both viewports;
  screenshots /private/tmp/dr_pdp_desktop.png + /tmp/dr_pdp_mobile.png;
  ATC flow still works (add to cart succeeds); sticky ATC present; Duo block present.
- LCP sanity: hero text renders without animation delay.

## Commit
"Desert Rose Phase 1: PDP restyle + motion pass (design-loop iterated)".

## Report
- Loop iterations performed + what each critique caught
- Files pushed (live RMW), verification results, screenshot paths
- Any conflicts with Shrine quirks (flag, don't force)
