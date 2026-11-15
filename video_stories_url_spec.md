# Spec: taurra-video-stories — video source via text URL setting

Owner: Nadil (via @taurra-shop), 2026-11-14. Only file: `sections/taurra-video-stories.liquid`.

## Context
The `type: "video"` schema setting cannot be wired reliably via API on this store (the ref format is undiscoverable; our other video section, `taurra-orbit`, stores videos as raw CDN URL text settings). Switch to that proven pattern.

## Change
1. In the block schema, replace the `type: "video"` setting with `{ "type": "text", "id": "video_url", "label": "Video URL (mp4)", "info": "Paste a Shopify Files CDN mp4 URL, e.g. https://cdn.shopify.com/videos/....mp4" }`. Keep id ordering sensible; keep all other settings.
2. In the Liquid, wherever `block.settings.video` is used:
   - Treat `block.settings.video_url != blank` as the "has video" condition (replace `block.settings.video != blank`).
   - Render a single `<source src="{{ block.settings.video_url | escape }}">` instead of iterating `block.settings.video.sources`.
   - Poster: keep `block.settings.image`; drop any `block.settings.video.preview_image` fallback (no video object anymore).
   - Everything else (custom controls, IntersectionObserver autoplay, states, 9:16 ratio) stays exactly as committed in 67ea5fa + 6e35159.
3. Zero new Theme Check offenses; keep `tvid` prefix and section scoping. Commit, do NOT push. Short summary.

## Hard rules
- Never touch config/settings_data.json. DESIGN.md/MOTION.md law. Do not push.
