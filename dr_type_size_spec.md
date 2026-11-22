# TASK: Typography scale correction — small labels too small (user feedback)

## Problem
The Desert Rose kicker/label treatment (uppercase, letter-spaced) shipped at 0.72rem
(~11.5px), which reads as too small — e.g. the "GOOD TO KNOW" kicker above the FAQ
heading on the contact page. Sub-line texts also lean small.

## Fix (site-wide, all pages)
1. Kickers/labels (uppercase letter-spaced eyebrow texts): 0.72rem → **0.85rem**
   (13.6px), letter-spacing 0.12em (slightly reduced from 0.14-0.18em so they don't
   look stretched). Color stays taupe #9E7B6E.
2. Card sub-text / small supporting lines: ensure nothing below **0.9rem** (14.4px)
   except legal/footer micro text (can stay 0.78rem+).
3. Section subheadings under serif headings: min 1rem.
4. Do NOT change: heading sizes (serif display is correct), body copy (1rem), prices,
   nav sizes, button labels.
5. Implement as CSS overrides in the shared Desert Rose stylesheet pushed in previous
   phases (live read-modify-write), scoped to the kicker/label classes + the small
   text classes identified in live DOM. Verify against live DOM computed styles.

## Verify + commit
- Live check: FAQ kicker on contact page, PDP kickers, homepage kickers at 1440 + 412:
  computed font-size >= 13px for kickers; no overflow (scrollWidth === innerWidth).
- Screenshots: /private/tmp/dr5_type_desktop.png + _mobile.png.
- shopify theme check zero NEW offenses. Commit: "Type scale fix: kickers 0.85rem,
  min readable sizes site-wide".
