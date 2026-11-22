# Task: move the UGC marquee section up on the product template

Single change, templates/product.json only.

Current live section order (templates/product.json):
main, taurra_problem, taurra_statsbar, taurra_hotspot (disabled), taurra_orbit,
taurra_face_reviews, taurra_ugc_gallery, taurra_ritual, taurra_cmp_pro,
taurra_moneyback, ugc_marquee, judgeme_reviews, related-products (disabled).

The "shipping and delivery details" row is part of the `main` (main-product) section.
Nadil wants the UGC marquee (section key `ugc_marquee`) to be the FIRST section after it.

Change: move `ugc_marquee` to be the entry immediately after `main` in the `order` array:
  main, ugc_marquee, taurra_problem, taurra_statsbar, taurra_hotspot (disabled),
  taurra_orbit, taurra_face_reviews, taurra_ugc_gallery, taurra_ritual,
  taurra_cmp_pro, taurra_moneyback, judgeme_reviews, related-products (disabled)

Rules:
- Read the LIVE templates/product.json via Admin API first (the local copy may be stale).
  The live theme is id 193475608946. Only change the order array; touch nothing else.
- Push the complete JSON back via Admin API themeFilesUpdate (2026-01 endpoint per
  settings.json SHOPIFY_API_VERSION).
- Never touch config/settings_data.json (animations_type = license token).
- Commit locally, message starting "UGC marquee reorder:". No remote push.

Verify & report:
- Fetch https://taurra.store/en-ca/products/silicone-body-scrubber-taurra and confirm the
  marquee markup appears BEFORE the taurra-problem section markup in the HTML.
- Write ugc_marquee_reorder_result.md with what changed + verification.
