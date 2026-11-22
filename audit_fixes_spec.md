# TASK: Apply the approved UX audit fixes to the LIVE theme (Shrine Pro, id 193475608946)

Source of truth: UX_AUDIT_REPORT.md in this folder (read it fully first). DESIGN.md / COMPONENTS.md / MOTION.md are law.
Rules: read the LIVE asset via Admin API, mutate, push the complete file (never push stale local copies; local base.css has drift,
so NEVER run a wholesale `shopify theme push`; push specific files only). Token: /private/tmp/taurra_token (refresh with
/Users/nadilperera/Taurra/Docs/shopify-token.sh if 401). Never touch config/settings_data.json animations_type. Never print credentials.
After EVERY push: scrollWidth must equal viewport (1440=1440, 412=412) on / and the PDP.
Playwright: NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules node <script>.js

## APPROVED fixes (do all; one commit per logical group)

1. Black variant image (audit #1). Find the black product shot among the Polish product media (Admin GraphQL). If a black shot exists,
   assign it as the Black variant image so the default (Black selected) matches the main image. If NO black shot exists, DO NOT generate
   one: report it and skip. Verify live: with Black checked, first gallery image is the black product.
2. Caption contrast (audit #2): in assets/taurra-desert.css add ONE rule block setting TEXT color to rgba(31,20,16,.78) for
   .rating-stars__label, .price-item--regular.main-comapre-price, s.price-item--regular, .quantity__label, .tsd__badge, .ttt__badge,
   .tsd__price-note, .tpr__label, .tfr__verified. Keep #9E7B6E for borders / --dr-hair. Also: Duo compare price s.taurra-duo__compare
   -> ink 72%; .tug__soon "COMING SOON" -> ink 72%; Judge.me review dates -> #5A4A42 (>=4.5:1 on its surface). Also amend DESIGN.md:
   Secondary taupe is for borders and >=24px text only; button text token on-primary is ink #1F1410 (the live value), NOT #FBF1E5.
3. Mobile fold (audit #3): at <=749px the PDP buy box must show price + Add to Cart inside a 915px-tall viewport at 412px wide.
   Move the 6-icon benefit grid block below the buy buttons on mobile only (CSS `order` on .product__info-container children or a mobile/desktop
   block pair; block names <=25 chars; margins in steps of 3). Desktop layout unchanged. Verify: ATC top < 915 at 412x915, price fully visible.
4. Gallery dots (audit #4): templates/product.json "mobile_pagination": "numeric"; fix snippets/product-media-gallery.liquid ~line 220
   aria-label to "{{ 'sections.slideshow.load_slide' | t }} {{ i }} {{ 'general.slider.of' | t }} {{ media_count }}" (check actual line / translation keys exist).
   Verify the mobile gallery shows a numeric counter and labels read "slide N of M".
5. Hero rating (audit #5): make the homepage hero rating match Judge.me exactly (currently 4.9 on home vs 4.8 / 12 reviews on PDP).
   Prefer binding to the product metafield `reviews.rating`; if that is fragile, change the hero text to the Judge.me figure. Truth only.
6. Focus + skip link (audit #7): in taurra-desert.css:
   .header__menu-item:focus-visible,.header__icon:focus-visible,.header__heading-link:focus-visible{outline:2px solid var(--dr-ink)!important;outline-offset:3px!important;box-shadow:none!important}
   .skip-to-content-link:focus{background:var(--dr-ink)!important}
7. Sticky stepper (audit #8): @media (max-width:749px){.sticky-atc quantity-input button{min-width:40px;min-height:40px}}; if the sticky row overflows at 412px,
   hide the sticky thumbnail <=420px. Verify no overflow and the bar still fits.
8. SAVE badge (audit #9): .price__badge-sale / SAVE badge -> background var(--dr-ink), color var(--dr-surface). Rose stays reserved for the ATC.
9. Ticker images: the 12 ticker-*-bold4.png <img> get alt="" and the duplicated marquee copies aria-hidden="true". Logo alt -> "Taurra".
10. Motion hygiene (report section 4, low risk only): gate the ATC/sticky shine :hover::before and card-lift hover rules in
    @media (hover:hover) and (pointer:fine). Do NOT change icon animations (audit #10 is the owner's decision; leave untouched).

## DO NOT change
Everything in report section 6 ("Do NOT change"). Especially: ink-on-rose CTA, single rose accent, hero heading face, GSAP reveal values,
sticky ATC overlap hiding, borderless inputs, truth-only copy, and the animated icons.

## Verify (real checks, not claims)
Screenshots at 1440x804 and 412x915 of / and the PDP (fold + full page) saved under /private/tmp/audit_fix_*.png; run a contrast re-check on
the changed selectors (computed color vs background, report ratios); confirm each fix by live DOM query. Commit with clear messages.
Report: per-item PASS/SKIP with the measured evidence, commit hashes, and anything you could not do.
