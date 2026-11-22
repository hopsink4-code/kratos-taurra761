# TASK: Desert Rose restyle — Contact page (template--28608252182898)

DESIGN.md + COMPONENTS.md are law. Apply the same treatment as PDP/homepage phases:
1. Alternating sandstone #F5E6D8 / surface #FBF1E5 bands, hairline borders #9E7B6E @40%,
   ink #1F1410 text, taupe #9E7B6E captions/kickers, Libre Caslon Display headings,
   uppercase Inter 0.72rem letter-spaced labels. NO gradients.
2. Single-accent discipline: ONE primary action per viewport (the contact form submit).
   Search bar, quick cards, track-order, FAQ, email capture → surface/ink/taupe.
3. Form inputs per COMPONENTS.md §2: borderless with bottom border → accent on focus,
   floating labels; button state machine per §1 (loading spinner on submit).
4. Extend taurra-motion.js to this template: section entrances + staggers,
   reduced-motion respected, transform/opacity only.
5. Keep ALL copy, section order, links, form logic unchanged.

## Verify + commit
- shopify theme check: zero NEW offenses.
- Live template--28608252182898 at 1440×804 + 412×915: scrollWidth === innerWidth;
  form renders; screenshots /private/tmp/dr3_contact_desktop.png + _mobile.png.
- Push via live read-modify-write only. Commit: "Desert Rose: contact page restyle".
