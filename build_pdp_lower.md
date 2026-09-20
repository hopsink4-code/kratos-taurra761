# Task: Rebuild the Polish product page lower sections — declutter + new conversion sections

You are editing the Shrine Pro theme working copy (this repo). The live theme has
extra custom CSS blocks not present in the local assets/base.css — do NOT touch
assets/base.css in this task (nothing below needs it; scope everything inside the
new/edited section files).

## Context
Product: The Polish (silicone body scrubber), PDP = templates/product.json.
Current lower-page sections (in order after main): related-products,
taurra_results, taurra_5reasons, taurra_comparison (OLD duplicate), 
taurra_testimonials (OLD duplicate), taurra_guarantee, taurra_statsbar.
New sections taurra_cmp_pro + taurra_testi_pro sit right after main.

## Phase 1 — Declutter (templates/product.json)
Remove `taurra_comparison` and `taurra_testimonials` sections from
templates/product.json (sections + order). These duplicate taurra_cmp_pro /
taurra_testi_pro.

## Phase 2 — New sections (2 new files)

### A. sections/taurra-ritual.liquid — "The Ritual" 3-step how-to
- Header: pill badge "THE RITUAL" (clay-tinted) + two-tone heading: "Three steps." (DM Sans bold onyx) + "Every shower." (italic DM Serif Display clay) — same header pattern as taurra-testimonials-pro (reuse its class/CSS approach, but scoped to this section's own id).
- 3 step cards in a row (desktop), stacked (mobile): each = image + step number ("01"/"02"/"03", clay, large, DM Serif Display) + title + 1-2 line text:
  01 Wet — "Get the Polish wet and add your favorite body wash."
  02 Glide — "Scrub in gentle circular motions. The bristles do the work."
  03 Rinse — "Rinse clean in seconds and hang it by the hook."
- Images: use existing Shopify Files assets by reference (shopify://shop_images/):
  step 1 & 2: final-04-ritual (it shows the ritual) — actually check: use
  final-01-hero.png for step 2 (glide, product beauty), final-05-gunkfree.png for
  step 3 (clean), and for step 1 use final-08-lifestyle.png. If those choices
  feel wrong at render time, note it — Nadil can swap in the editor since images
  are schema-driven.
- Schema: section settings heading_main, heading_accent, badge_text,
  section background color (default #FAF7F2), padding_top/bottom (step 4).
  Blocks: 3x `step` (max 3): image_picker, step_number text, title, text.
  Preset with the 3 steps above filled in.
- Styling: card or clean columns — your call, match the premium look of the
  comparison/testimonials sections (rounded 18-20px, soft shadow, clay accents).
  Scoped styles under .trt--{{ section.id }}, <style> inside the file.
- Accessibility: ordered list semantics, alt text from image_picker alt.
- theme check: zero new offenses.

### B. sections/taurra-problem.liquid — "The Problem" emotional section
- Dark onyx #26241F full-width band, bone text — the moody contrast section.
- Content: small clay uppercase label "THE PROBLEM", heading in bone:
  "Your loofah is alive." + supporting paragraph:
  "Loofahs trap moisture, dead skin, and bacteria in their fibers. In 24 hours a
  damp loofah can start growing mold. The Polish is non-porous silicone —
  nothing gets in, nothing grows. Rinse it, hang it, done."
- Optional: 2-3 stat chips (schema text settings, default: "72H — first mold
  growth on a damp loofah", "30X — bacteria vs fresh silicone", "60S — to rinse
  The Polish clean"). Render as 3 rounded chips on a slightly lighter onyx
  (#33302A), clay numbers.
- Schema: label, heading, text, stat_1_value/stat_1_text (x3), padding settings.
  No blocks needed. Style consistent with the brand (bone text, clay accents,
  DM Serif for the heading). Scope styles .tpr--{{ section.id }}.
- theme check: zero new offenses.

## Phase 3 — Rewire + guarantee banner + polish (templates/product.json + edited section)
1. Delete the OLD taurra_guarantee section block and REPLACE with a new
   sections/taurra-guarantee-banner.liquid: bone card with clay border, big
   shield/check icon (inline SVG), heading "30-Day Money-Back Guarantee", text
   "If you don't love how The Polish feels or how clean it stays, email us —
   we'll refund every penny. No restocking fee, no questions.", optional CTA
   button (label + link settings, default empty = hidden). Scope .tgu--.
2. New templates/product.json order after main:
   main → taurra_cmp_pro → taurra_testi_pro → taurra_ritual → taurra_problems
   (section id naming: use taurra_ritual + taurra_problem in the template) →
   taurra_guarantee_new → taurra_5reasons → taurra_statsbar → related-products
   (KEEP taurra_results? NO — delete taurra_results; its stat rows are covered
   by comparison + reasons. Also delete taurra_statsbar? KEEP statsbar as a
   compact closer. DELETE taurra_results and old taurra_comparison and old
   taurra_testimonials.)
   Final order: main, taurra_cmp_pro, taurra_testi_pro, taurra_ritual,
   taurra_problem, taurra_guarantee_new, taurra_5reasons, taurra_statsbar,
   related-products
3. Populate the new sections' block settings in the template with the copy above
   (same pattern as taurra_cmp_pro/taurra_testi_pro are wired).
4. Ensure taurra_5reasons heading style matches the new sections (it uses Shrine
   icons-with-content; leave as-is unless headings clash badly — note any clash).

## Rules
- NEVER touch config/settings_data.json → current.animations_type (license).
- New section files self-contained (<style> scoped per-section id).
- Brand: bone #FAF7F2, sand #EDE6DA, clay #B98B6F, onyx #26241F. Serif =
  'DM Serif Display' for accents (import via the section's own <style> like
  taurra-testimonials-pro does). Body = theme vars.
- Mobile: everything stacks, content never overflows (remember the sr-only
  abs-position containment bug — position:relative on scroll/relative wrappers),
  scrollWidth must stay 412.
- theme check after each file: zero new offenses.
- Commit locally, do NOT push to Shopify.

## Report
Files created/edited, final templates/product.json order, theme check result,
any copy that needs Nadil's review.
