# Task: replace the PDP product video with the new orbit take

The Polish PDP (product template) currently shows an older product/orbit video.
Replace it with the new video:

NEW VIDEO URL: https://cdn.shopify.com/videos/c/o/v/04693d05588d466d86a25e3ceeb22e93.mp4
(Shopify Video file id gid://shopify/Video/54691904225650, alt "Taurra Polish silicone body
scrubber — rotating product video", 1:1, 9s, 720p source — fine for the display size.)

Steps:
1. Read the LIVE theme (id 193475608946). Find where the current product video is referenced:
   check `templates/product.json` section settings (taurra_orbit and any video-bearing section)
   and the section Liquid files. The old video is likely a cdn.shopify.com/videos/... URL or a
   Shopify-hosted video id in section settings.
2. Replace ONLY the video source with the new URL. Keep the old video in Shopify Files
   (do not delete anything). Keep poster/fallback behavior, autoplay/muted/loop attributes,
   lazy loading exactly as they are.
3. The new video is square (1:1). If the current video element uses a fixed aspect ratio that
   letterboxes 16:9, set the video container to aspect-ratio 1/1 ONLY IF the current video was
   also square-ish; otherwise leave the container alone and just note what you observed.
4. If the video is referenced in more than one place, replace in all places and list them.
5. Push changed files via Admin API (2026-01). Never touch config/settings_data.json
   (animations_type = license token).
6. Commit locally, message starting "Video swap:". No remote push.

Verify & report:
- Fetch https://taurra.store/en-ca/products/silicone-body-scrubber-taurra and confirm the new
  video URL (04693d05588d466d86a25e3ceeb22e93) appears in the HTML and the old video URL does not.
- Confirm no horizontal overflow risk (nothing changed in layout CSS).
- Write video_swap_result.md with: where the old video lived, what you changed, verification.
