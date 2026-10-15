# Task: Face-style review cards section on the PDP (real Judge.me data, AEROVAULT-style design)

## Goal
Add a review-cards section to the PDP that looks like AEROVAULT's: circular reviewer
photo left, quote right, name + "| Verified" + star rating row. Cards in a
scroll-snap carousel (mobile) / 3-up grid (desktop).

## CRITICAL: content must be REAL
- Data source: the product's REAL Judge.me reviews (12 reviews, 4.8★) — Judge.me
  metafields on the product: `judgeme.review_widget_data`, `judgeme.badge`,
  `judgeme.widget` (namespaced under the product id). Parse review JSON: reviewer
  name/title, body, rating, verified flag where available.
- NO fabricated people. NO AI faces. NO invented quotes. If a review has a photo
  from the customer, use it as the circular avatar; otherwise render an
  initial-letter avatar (clay #B98B6F circle, bone initial letter, serif).
- "Verified" badge ONLY for reviews Judge.me marks verified.
- Show 6 reviews max (first 6), sorted by rating then recency.

## Design (match the reference, Taurra brand)
- Section name "Face Reviews", file `sections/taurra-face-reviews.liquid`
- Scoped classes `.tfr--{{ section.id }}`
- Card: light bone card (#FAF7F2) on bone page bg with subtle border, 18px radius,
  generous padding; circular avatar 88px left; quote (dark onyx, 17-18px, quoted);
  info row: name (500 weight) · "| Verified" (only if verified, onyx) · 5 gold stars
  (#E5A84B) sized to text
- Header: "Glowing skin, glowing reviews" style — keep consistent with existing
  Taurra headers: heading "What customers say" + subline using real aggregate
  "4.8 average from 12 reviews" (render from the badge metafield if available,
  else hardcode via section settings defaults and note it).
- Layout: horizontal scroll-snap carousel with arrow buttons (desktop) matching
  existing slider-button styling; mobile: snap scroll, no arrows.
- Reduced-motion: no auto-advance (we're not auto-advancing anyway).
- No horizontal overflow: scrollWidth === innerWidth at 1440 and 412.
- Theme check: zero NEW offenses vs baseline (~222).

## Placement
Insert into LIVE `templates/product.json` (read-modify-write) right after
`taurra_testi_pro` (replacing/complementing it — do NOT delete taurra_testi_pro,
just place taurra_face_reviews after it; report both positions).

## Verification (mandatory)
- Parse live Judge.me metafield first and confirm 6 real reviews render with real
  names (no placeholder names).
- Live PDP 1440×804 + 412×915: cards render, carousel scrolls, no overflow,
  screenshots to /private/tmp/face_reviews_desktop.png + face_reviews_mobile.png.
- Push section liquid + template via Admin API themeFilesUpsert (live
  read-modify-write). Sync local copies DOWN.
- Commit: "Face review cards — real Judge.me reviews, AEROVAULT-style design".
- Report: sample of rendered review names/ratings (first 3), placement index.