# Spec: Add the taurra-versus comparison section to the homepage

## Goal
Put the same interactive comparison chart that lives on the PDP (`sections/taurra-versus.liquid`) onto the homepage (index template) as well.

## Implementation
- Read the LIVE `templates/index.json` via Admin API (SHOPIFY_TOKEN env var).
- Insert the existing `taurra-versus` section into the homepage template, reusing the same section type and the same settings/blocks as it has on the PDP's `templates/product.json` (copy the section's settings and blocks verbatim so the content matches exactly).
- Position: near the bottom of the homepage, after the main content sections and before the footer/newsletter area (use judgment based on the current index.json section order; it should read as a closing conversion section).
- The section is self-contained (hardcoded claims + image URLs), so no product-context dependency is expected. If the section references anything product-template-specific, adapt it to work standalone and note what changed.
- Keep preset/schema settings identical so both pages render the same chart.

## Rules
- Only `templates/index.json` may change (plus, if strictly necessary, a small standalone-compatibility tweak inside `sections/taurra-versus.liquid` — document it if so).
- Read LIVE via Admin API, push complete JSON. Never push blind local copies.
- Never touch `config/settings_data.json` (animations_type = license).
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live at 1440 and 390 on the homepage: section renders identically to the PDP version, pills switch, no overflow (scrollWidth == viewport), no double-render of assets (check the section's CSS/JS loads once).
- Commit locally. Never push remote.

## Deliverables
- Versus chart live on the homepage, commit + verification notes appended to this file.

## Result (2026-11-04)
- templates/index.json: added `taurra_versus` (copied verbatim from live product.json), positioned after `taurra_homefaq`, before `taurra_moneyback`. Built from LIVE index.json, pushed via Admin API. Local file previously had a comment header and differed in formatting; now matches live.
- sections/taurra-versus.liquid: CTA href is `#MainContent` on product template, else the product URL (`silicone-body-scrubber-taurra`); the buy-box glide JS no-ops without a product form. No schema change.
- Theme check: 68E/148W, equal to baseline.
- Live verify (preview theme): 1440 and 390 scrollWidth == viewport; tabs switch; section CSS and JS each load once; CTA -> /en-ca/products/silicone-body-scrubber-taurra.
