# TASK: Desert Rose Phase 1 fixes + Phase 2 (homepage restyle + header scroll)

## Part A — Fixes to Phase 1 flags (do first, verify before moving on)
1. **CTA contrast**: primary CTA buttons (accent #D97B5A background) switch label color
   from #FBF1E5 to ink #1F1410 (ratio ≈ 4.9:1, passes AA). Update everywhere the accent
   button appears on PDP (ATC, sticky ATC, sale badge text, nav active pill already
   bone-on-onyx — leave nav pill as-is). Shine sweep stays; check the shine still
   reads over ink text.
2. **Mobile sticky overlap**: while the sticky ATC bar is overlapping the in-page buy
   box ATC (IntersectionObserver), hide the buy-box ATC visually (visibility:hidden,
   keep layout) so only ONE accent button is ever on screen. Restore when scrolled past.
   Verify on 412×915 with scroll positions.

## Part B — Phase 2: Homepage restyle (DESIGN.md + COMPONENTS.md are law)
Scope: templates/index.json sections + their styles only.
1. Apply Desert Rose to every homepage section: sandstone #F5E6D8 / surface #FBF1E5
   alternating bands, hairline borders #9E7B6E @40%, ink #1F1410 text, taupe captions,
   Libre Caslon Display headings, uppercase Inter 0.72rem letter-spaced kickers.
2. Accent discipline: the ONLY accent elements on the homepage are (a) the hero
   "Shop The Polish — $24.99" button and (b) section CTAs (one per viewport).
   Everything else → ink/taupe. Keep: review stars gold, ticker white icons, gold 3D
   icons set (header/trust/timeline — they're artwork), Loved-by pill portraits.
   NO gradients anywhere new.
3. Hero: keep v8 trio photo full-bleed, NO overlay layers, text column 45%, left-align
   desktop / centered mobile, existing stack order untouched. Only restyle text colors
   if needed for contrast on the photo (ink on light band may need the existing light
   scrim top band — keep as-is, do not add layers).
4. Comparison section (taurra-cmp-pro), FAQ, money-back card, testimonials teaser,
   ritual teaser, trust bar, reasons, meet-the-product: restyle surfaces/typography to
   tokens; keep all copy and section order unchanged.
5. **Header scroll behavior** (from Phase 1 not-built list): transparent over hero
   (existing onyx nav) → after scrolling past hero, header gains surface #FBF1E5 bg +
   hairline #9E7B6E border, 250ms ease, transform/opacity only. Both homepage AND PDP.
6. **Motion pass on homepage**: extend taurra-motion.js (already on PDP) to homepage —
   section entrances + staggers per COMPONENTS.md §9; hero text still instant.
   Add the script to index template only after confirming no conflict with ticker
   marquee (ticker is CSS animation — do not wrap it in ScrollTrigger).

## Verification (mandatory)
- shopify theme check: zero NEW offenses.
- Playwright live: homepage + PDP at 1440×804 and 412×915:
  scrollWidth === innerWidth on all four; hero CTA reads; header transition works
  (screenshot before/after scroll); ATC flow works; ticker animating; no console errors.
- Screenshots: /private/tmp/dr2_home_desktop.png, dr2_home_mobile.png,
  dr2_header_scrolled.png. Also re-verify Part A fixes: /private/tmp/dr2_fix_atc.png
  (rose bg + ink text), mobile overlap check.
- Push via live read-modify-write only. Commit:
  "Desert Rose Phase 2: homepage restyle + header scroll + CTA contrast fixes".

## Do NOT touch
settings_data.json/animations_type, cart drawer, product copy, section order on either
page, swatch hexes, derm lockup, face-reviews/UGC content, logo, hero photo.
