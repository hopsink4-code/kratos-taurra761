# Video swap result

**Old video location:** `templates/product.json` → section `taurra_orbit` (type `taurra-orbit`), settings `video_1080` (e0ee95f2…mp4) and `video_720` (4cecd69b…mp4, used for max-width 749px). Rendered by `sections/taurra-orbit.liquid` (not edited). No other reference in templates/sections/snippets (the hero uses a different theme-asset video, untouched).

**Changed:** both `video_1080` and `video_720` now = `https://cdn.shopify.com/videos/c/o/v/04693d05588d466d86a25e3ceeb22e93.mp4` (single 720p square source). Poster, muted/loop/playsinline, preload="none" untouched. Old videos remain in Shopify Files. Pushed via Admin API 2026-01 (HTTP 200). settings_data.json untouched.

**Aspect ratio:** old video container is 1920/1072 (~16:9), not square, so container left alone per spec. The 1:1 video will be cropped/letterboxed by the existing 16:9 stage (object-fit as per existing CSS); consider a follow-up spec to make the stage 1/1.

**Verification:** live PDP (/en-ca/products/silicone-body-scrubber-taurra) contains new ID (2 hits), old IDs 0 hits. No layout CSS changed, so no new overflow risk.
