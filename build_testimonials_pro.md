# Task: Build "Taurra Testimonials Pro" section (Testimonial #42 style)

Build a NEW Shopify OS 2.0 section at `sections/taurra-testimonials-pro.liquid` for the Shrine Pro theme. Reverse-engineers Section Store's "Testimonial #42": a carousel of photo testimonial cards. Do NOT copy their code — write natively, Shrine-styled. Files `sections/taurra-hero-pro.liquid` and `sections/taurra-comparison-pro.liquid` exist from prior builds — leave them untouched.

## Layout (from the reference)
- Header band: small pill badge "VERIFIED REVIEWS" (uppercase, letter-spaced) + serif heading with two-tone: first part DM Sans bold onyx, second part italic DM Serif Display clay. Default copy: heading "What Our Customers Say", clay-italic part "About Their Experience". Both via settings.
- Card carousel: horizontally scrollable row (CSS scroll-snap, NO external JS libs). Native scrollbar hidden, optional prev/next arrow buttons (pure JS scrollBy, inline <script> in the section, ~10 lines) + pagination dots optional (skip dots if it adds complexity — arrows + native scroll are enough).
- Each testimonial = a BLOCK (type `testimonial`, max 12). Card contents top-to-bottom:
  1. Photo (image_picker per block), 4:3 rounded 14px, object-fit cover
  2. "Verified customer" line with a small inline check icon (clay)
  3. Review text (setting, ~2-3 lines)
  4. Star rating: 5 inline SVG stars, count from block setting `stars` range 1-5 default 5, clay-gold #E5A84B fill, empty stars #E5E5E5
  5. Author row: name (setting) + circular initial avatar (first letter of name, clay bg, bone letter)
- Card style: white bg, border-radius 18px, 1px border rgba(185,139,111,0.20), soft shadow 0 8px 24px -14px rgba(38,36,31,0.15)

## Carousel mechanics
- Slides shown: desktop 3, tablet 2, mobile 1 (CSS: flex with width calc based on settings `desktop_slides` range 1-4, `gap` range 8-40)
- Scroll-snap-type x mandatory on the track; each card scroll-snap-align start
- Arrows: 40px circles, 1px clay border, white bg, onyx chevron SVG; positioned top-right beside the header row (like modern DTC sections); disabled state at scroll ends (JS toggles opacity)
- Mobile: full-width cards, swipe natively

## Section settings
- badge_text (default "VERIFIED REVIEWS"), heading_main, heading_accent
- stars_color (color, default #E5A84B), card_bg (color default #FFFFFF)
- section_bg (color, default transparent), padding_top/padding_bottom (range step 4)
- desktop_slides (1-4 default 3), gap (8-40 default 20)
- Blocks: `testimonial` — photo, review_text (textarea), author_name, stars (range 1-5), verified_badge (checkbox default true)

## Rules
- Scoped styles `.ttp--{{ section.id }}`; <style> + tiny <script> INSIDE the section file (self-contained). No external assets.
- Mobile: heading centered? NO — keep left-aligned per brand, cards full-width.
- Accessibility: carousel track as role="region" aria-label, cards as figure/blockquote, stars aria-hidden + a visually-hidden "Rated X out of 5".
- Do NOT touch config/settings_data.json or other files. NEW file only.
- Run `shopify theme check`; ZERO new offenses in the new file.
- Do NOT push to Shopify.

## Report back
Schema/block list, theme check result, carousel approach notes.
