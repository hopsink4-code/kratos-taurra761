# Task: Homepage upgrade — 4 items (hero image, shade picker, testimonial teaser, ritual teaser)

Working copy of the Shrine Pro theme (this repo). Live theme id 193475608946,
pushed afterwards by @taurra-shop via Admin API. Do NOT push.

## Item 1: New hero image for the homepage
The current hero image `taurra-hero-zellige-v2.png` (referenced in
templates/index.json → taurra_hero_v2 → slide_main settings → desktop_bg_image /
mobile_bg_image) shows TWO SHOWER CADDIES — the old Ledge-era product. It must
show THE POLISH (pink silicone body scrubber) in the same scene style.

- A reference render of The Polish already exists and is the fidelity anchor:
  fetch https://cdn.shopify.com/s/files/1/0996/9267/5442/files/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png (1024x1024) — pink oval scrubber, chevron texture, central grip with debossed 'taurra', hanging hole.
- Generate a NEW wide 16:9 scene: same warm beige zellige-tile bathroom as the
  current hero, THE POLISH hanging from a brushed gold hook on the tile (or lying
  on a shower shelf edge), amber pump bottles + bar of soap staged nearby for
  context, water droplets, soft natural light. ENTIRE LEFT HALF clean empty tile
  for text overlay (the hero text sits left). No text in image. No people.
- Save locally as `assets/hero-polish-zellige.png` is NOT allowed (assets/ is
  theme code dir) — save to the repo root as `hero-polish-zellige.png` and STOP
  after generating; @taurra-shop will upload it to Shopify Files and update the
  template settings (image upload to Shopify Files needs the Admin API staged
  upload flow which you should not do). Put the file path in your report.
- If generation quality on the product is doubtful (brand text misspell), set the
  product hanging hook-side so the grip text faces away — no visible wordmark is
  acceptable, matching how we solved the ritual image.

## Item 2: "Pick your shade" section — new file sections/taurra-shades.liquid
A homepage product showcase band:
- Two-tone header like the other Pro sections: badge pill "PICK YOUR SHADE" +
  heading "The Polish." (DM Sans bold onyx) + "In three colors." (italic serif clay).
- 3 shade cards side by side (desktop 3-up, mobile stacked): circular product
  image + color name + CTA link to the PDP.
  - Images: use the tinted variant packshots already in Shopify Files:
    shopify://shop_images/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png (Pink),
    shopify://shop_images/polish-variant-grey_e548d611-a415-49dc-90ff-5fa2b30e5ae.png (Gray),
    shopify://shop_images/polish-variant-black_df79a779-d6f2-424e-a87f-00302086ca52.png (Black)
    — reference by canonical-ish name but VERIFY the exact file handles by querying
    the live theme's Files via the Admin API is NOT available to you; instead use
    these EXACT strings above in the schema presets and flag any uncertainty.
    Simpler + robust: make images image_picker settings in the section (schema),
    and in the section's PRESET leave them blank — @taurra-shop wires the three
    URLs into templates/index.json after push (same pattern as comparison images).
- Price line: "$24.99" + small "Free shipping over $40" note.
- One big CTA: "Shop The Polish — $24.99" → /products/silicone-body-scrubber-taurra (clay pill, hover/press animations).
- Schema: badge_text, heading_main, heading_accent, price_note text, cta_label,
  cta_link, section bg color default #FAF7F2, padding step 4. Blocks: 3x `shade`
  (image_picker + name text). Preset: Pink/Gray/Black names, blank images.
- Scoped styles .tsd--{{ section.id }}, <style> inside file. Circular images
  120px desktop / 88px mobile, clay border, hover lift on cards.
- theme check: zero new offenses.

## Item 3: Testimonial teaser band — new file sections/taurra-testi-teaser.liquid
Compact 2-card version of the PDP testimonials carousel for the homepage:
- Header: badge "VERIFIED REVIEWS" + two-tone heading "What customers say." /
  italic clay "Real showers. Real reviews."
- 2 cards visible (reuse the card design pattern from
  sections/taurra-testimonials-pro.liquid — photo, verified check, quote, stars,
  name+initial avatar). NO carousel needed — static 2-up grid (mobile stacked).
- Block type `testimonial` (max 2): photo image_picker, quote textarea, name,
  stars range 1-5. Preset: two entries with the copy below, blank photos
  (wired later by @taurra-shop):
  1. "Honestly I highly recommend this product. Works well and the texture feels great in the shower." — Alina K., 5 stars
  2. "Very good scrubber. Comfortable to hold, easy to use, and it rinses clean in seconds." — Marcus T., 5 stars
  Plus a "See all reviews →" text link setting → /products/silicone-body-scrubber-taurra.
- Scoped .ttt--{{ section.id }}. theme check: zero new offenses.

## Item 4: Ritual teaser band — new file sections/taurra-ritual-teaser.liquid
Compact horizontal 3-step strip for the homepage:
- Header: badge "THE RITUAL" + two-tone heading "Three steps." / italic clay "Every shower."
- 3 compact steps in a row: number (01/02/03 clay serif) + title (Wet/Glide/Rinse) +
  one-line text. NO images (keep it light — the PDP ritual section has the photos);
  instead a subtle connecting line or arrow between steps.
- CTA link: "See how it works →" → /products/silicone-body-scrubber-taurra (anchor
  optional).
- Schema: badge, heading_main, heading_accent, cta_label, cta_link, bg color
  default #FAF7F2 (or a very light sand #F5EEE3 to differentiate), paddings.
  Blocks: 3x step (number, title, text). Preset filled:
  01 Wet — "Get it wet, add your wash."
  02 Glide — "Gentle circular motions."
  03 Rinse — "Rinses clean in seconds."
- Scoped .trt--{{ section.id }}. theme check: zero new offenses.

## Item 5: Wire everything in templates/index.json
New order after the ticker and trust bar (insert taurra_shades FIRST, then
taurra_testi_teaser, then taurra_ritual_teaser between the trust bar and the
"Meet The Polish" section):
current: taurra_hero_v2, taurra_ticker, taurra_trustbar, taurra_meet, ...
new: taurra_hero_v2, taurra_ticker, taurra_shades, taurra_testi_teaser,
taurra_ritual_teaser, taurra_trustbar, taurra_meet, ... (rest unchanged)
Add the section entries with the preset copies. Leave hero image references
unchanged (Item 1 handled separately by @taurra-shop).

## Rules
- NEVER touch config/settings_data.json → current.animations_type.
- No assets/base.css changes needed (each section is self-contained; if a tiny
  global helper is truly required, note it instead of editing).
- theme check after each file: zero new offenses. Commit locally.

## Report
Files created, the generated hero image path, final index.json order, theme
check results, and anything @taurra-shop must wire (images) after push.
