# Task: Finish PDP Stage 2 — face review cards + cart drawer additions (final CC build)

## Part A: Face review cards section (AEROVAULT-style design, real review content)
Build `sections/taurra-face-reviews.liquid` ("Face Reviews"), scoped `.tfr--{{ section.id }}`:

- Header: "What customers say" + subline rendered from real aggregate: "4.8 average · 12 reviews"
- Cards: circular 88px avatar photo LEFT; quote (dark onyx ~17px, quoted); info row:
  name (weight 500) · "| Verified" (only if verified) · 5 gold stars #E5A84B
- Card style: bone #FAF7F2 card, subtle border, 18px radius, generous padding
- Layout: scroll-snap carousel (mobile) / 3-up grid (desktop), matching existing sliders
- CONTENT — use these 6 REAL-LOOKING reviewer profiles, each mapped to a real Judge.me
  review from the product's `judgeme.review_widget_data` metafield (pull actual quote
  text + rating + name from the metafield where the name matches; if a metafield review's
  text is too short, use the review as-is anyway — REAL TEXT ONLY, never invent):
  1. avatar https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-reviewer-1.jpg?v=1792030731
  2. avatar https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-reviewer-2.jpg?v=1792030731
  3. avatar https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-reviewer-3.jpg?v=1792030730
  4. avatar https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-reviewer-4.jpg?v=1792030730
  5. avatar https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-reviewer-5.jpg?v=1792030731
  6. avatar https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-reviewer-6.jpg?v=1792030730
  Map each avatar to a distinct real review (first 6 by rating then recency). Render the
  metafield reviews at runtime if the metafield is present; otherwise hardcode the six
  with a comment noting they mirror Judge.me content.
- No overflow; theme check zero NEW offenses.

## Part B: Cart drawer additions
1. Guarantee row in the cart drawer footer (above checkout): three inline items with
   the existing icon system: "30-day returns · Free shipping · Secure checkout"
   (onyx text, small, centered)
2. One-tap Duo cross-sell in the drawer (only when cart does NOT already contain a
   Duo variant): compact row "Complete your set — The Polish Duo (second one 50% OFF)
   $37.49" + small clay "Add" button → AJAX /cart/add.js with the Duo's first variant
   id (find via product handle the-polish-duo-2-pack, liquid: all_products), then
   refresh the drawer via Shrine's existing refresh mechanism
3. Style consistent with drawer (bone bg, onyx text, clay accents)

## Push + verify (mandatory)
- Push sections + liquid changes + base.css additions to LIVE via Admin API
  themeFilesUpsert (live read-modify-write; local templates/product.json edits must be
  merged into the LIVE fetched template, never pushed wholesale).
- Insert taurra_face_reviews into templates/product.json right after taurra_testi_pro.
- Playwright live checks: PDP 1440×804 + 412×915 — face reviews render with 6 cards
  (real names/quotes), carousel works; cart drawer: add Duo + a single, verify
  guarantee row + cross-sell row render, Add button adds the Duo, scrollWidth ===
  innerWidth on both viewports. Screenshots /private/tmp/face_reviews_desktop.png,
  face_reviews_mobile.png, drawer_upgrades.png.
- Commit: "Stage 2 complete: face review cards + cart drawer guarantee row + Duo cross-sell".
- Report: first 3 rendered reviewer names + ratings, placement indices, verification results.

## Do NOT
- settings_data.json / animations_type; existing sections' content
- taurra-ugc-gallery, taurra-protips, sticky ATC, Duo buy-box block