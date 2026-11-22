# TASK: Sud-Scrub-style gallery infographic slides (6) — pink scrubber, Desert Rose

## Goal
6 infographic slides for the TOP GALLERY of the PDP, in the style of sudscrub.com's
gallery infographics (structure only — our brand, our copy, truth-only claims).
The user's words: "instead of just showcasing the product they have a very good design
infographic" — the information layer is MANDATORY on every slide: annotation lines with
anchor dots, numbered callouts, icon chips, mini stat blocks. No slide may be a plain
product photo with one headline.

## Pipeline (two layers — AI must NOT render the text)
LAYER 1 (Higgsfield): bash "$(eval echo ~)/higgsfield-bridge/generate.sh" "<prompt>" image <name>
  (~2 credits each). Use the PINK scrubber as the visual reference — include in the
  prompt: "pink silicone body scrubber paddle with chevron texture ridges and center
  oval grip, matte finish". If the result drifts from the real product, retry once with
  stronger reference wording; then pick the best of the takes.
  Real photos for reference/cropping: /Users/nadilperera/Taurra/Products/polish/
  (final-01-hero.png pink paddle, final-05-gunkfree.png hook shot, lifestyle finals).
LAYER 2 (code — crisp): compose the infographic layer with PIL or HTML->screenshot:
  Caslon/Inter typography (DESERT ROSE: sandstone #F5E6D8, surface #FBF1E5, taupe
  #9E7B6E, ink #1F1410, accent #D97B5A; no gradients), thin ink callout lines ending
  in solid 8px dots anchored to real product points, numbered clay circles, icon chips
  reusing the animated-icon SVG style (static frames), uppercase Inter kickers.
  Slides 1920x1080 (desktop) AND 1080x1350-ish crop for mobile gallery.

## The 6 slides (truth-only copy, use EXACTLY this text)
S1 "GENTLE ON SKIN. TOUGH ON GRIME." — in-use lather scene base; 2 callouts: chevron
   bristles ("Deep clean, no scratch"), grip ("Stays put, soapy hands").
S2 "ONE SCRUBBER. NONE OF THE USUAL PROBLEMS." — pink paddle hero left; right panel
   chips: "No mold hideouts — one-piece silicone", "No replace-every-month cycle",
   "No rough scratchy texture". No competitor imagery, no red X symbols.
S3 "TURN YOUR SHOWER INTO A RESET" — second in-use angle; 3 stacked blocks w/ icons:
   Exfoliate / Stimulate circulation / Rinse in seconds.
S4 "BUILT TO LAST. NOT TO BE REPLACED." — hanging-on-hook shot; chips: "Hangs to dry",
   "One scrubber, years of use", "Dishwasher-safe deep clean".
S5 "MADE OF ONE THING. DONE WITH COMPROMISE." — macro chevron texture base; chips:
   "One-piece silicone", "Nothing gets in, nothing grows", "Rinse it, hang it, done".
S6 "WORKS WITH ANY WASH" — lather/soap base; chips: "Body wash", "Bar soap",
   "Exfoliating scrubs".

## Assembly + push
- Compose all 6 (desktop + mobile variants), save to kit/gallery_infographics/.
- Upload to Shopify Files (stagedUploadsCreate + fileCreate), swap into the PDP gallery
  slots AFTER the first real-lifestyle hero slide (positions 2-7) via live
  read-modify-write of templates/product.json. Keep hero packshot at position 1.
- theme check zero NEW offenses; live verify 1440x804 + 412x915: gallery renders the
  slides, no overflow; screenshots /private/tmp/gi_slide1..6_desktop.png.
- Commit: "Gallery infographic slides: 6 composed slides (HF base + code info layer)".
- Report: per-slide base image credits spent, fidelity notes, upload URLs, positions.
