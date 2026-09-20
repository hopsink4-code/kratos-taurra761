# Task: Verify the variant-to-media linking on the Taurra Shopify product page

The product "Silicone Body Scrubber | Gentle Exfoliating | Taurra" (product id 15189587984754, handle /products/silicone-body-scrubber-taurra) has 3 color variants (Black, Gray, Pink) and 11 product images.

## What was already done (verify, don't redo)
- 2 tinted variant images were uploaded to Shopify Files: polish-variant-black.png, polish-variant-grey.png
- They were attached to the product's media (positions 10 and 11 in the gallery)
- Each variant was linked to its media via productVariantsBulkUpdate (mediaId per variant):
  - Pink -> hero packshot (final-01-hero)
  - Black -> polish-variant-black
  - Gray -> polish-variant-grey

## What to verify (use curl or python3, Admin API 2026-07)
Credentials are in ~/Taurra/Docs/shopify-token.sh (export lines: SHOPIFY_SHOP, SHOPIFY_CLIENT_ID, SHOPIFY_CLIENT_SECRET). Token flow: POST client_credentials grant to /admin/oauth/access_token.

1. Query the product: each variant should have a `media` attachment matching its color (Black variant -> the polish-variant-black image, Gray -> grey, Pink -> final-01-hero)
2. Live page check: fetch https://taurra.store/products/silicone-body-scrubber-taurra and confirm the variant-picker script data includes the media bindings (the theme JS uses variant.featured_media or similar to swap the gallery image on color select)
3. Report: which variant maps to which image URL, and whether the live page's JS has what it needs to auto-swap the main image when a color pill is clicked

## Constraints
- Never print the token
- Do NOT modify anything — read-only verification
- Report exact findings
