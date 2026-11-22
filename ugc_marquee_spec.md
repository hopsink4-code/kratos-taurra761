# Task: UGC marquee section for The Polish PDP (auto-drift, Option A)

Build a new auto-drifting image marquee section on the Shrine Pro theme (MAIN, id 193475608946)
for the product page of "The Polish" (product handle `silicone-body-scrubber-taurra`).
Nadil approved Option A: continuous slow auto-drift sideways, pause on hover/touch.

## Images (already on disk — upload them yourself)
Local files, 8 web-optimized JPEGs (~1100px, ~190KB each):
`/Users/nadilperera/Taurra/Products/the-polish/marquee-ugc/web/ugc-01-bralette-arm.jpg` … `ugc-08-marble-vanity.jpg`
(sorted: ugc-01 through ugc-08, all .jpg).

1. Upload all 8 to Shopify Files via Admin GraphQL API:
   - `stagedUploadsCreate` (note: `fileSize` must be encoded as a STRING, e.g. "168940")
   - multipart POST to the staged target (honor all returned `parameters`)
   - `fileCreate(files: [...])` — in API 2025-04 the mutation signature is
     `fileCreate(files: [FileSetInput!]!)` (NOT `input:`), and `File.image.url` is the URL field
   - alt text: "Taurra Polish silicone body scrubber in use — lifestyle photo"
2. Collect the final CDN URLs (cdn.shopify.com/...) and use them in the section.

## Section requirements
- Section file: `sections/ugc-marquee.liquid` (+ its own CSS file `assets/taurra-marquee.css`).
- Horizontal strip of rounded-corner cards (aspect ratio 3:4), images object-fit cover.
- Continuous slow horizontal drift (CSS animation, duplicated track for seamless loop,
  translateX from 0 to -50%, ~60-80s per loop). Pause on hover / touch.
- Edge fade masks on left/right (gradient to page background).
- Desert Rose styling (per DESIGN.md): section background sandstone #F5E6D8, cards with
  hairline border, border-radius consistent with theme, heading in Libre Caslon Display,
  body/UI in Inter (400/700 only). Flat/matte — NO gradients except the edge-fade masks,
  no drop shadows, no glow.
- Section heading copy (exact): "In the shower, every day" — subheading: none.
  Honesty rule: neutral copy only. Never claim these are customer photos or add review-style labels.
- Card size: desktop ~300px wide cards; mobile ~220px. Gap ~16px (multiple of 4 ok; margins
  in steps of 3 where theme margins are used).
- Accessibility: prefers-reduced-motion → no auto-drift (static row, horizontally scrollable).
  All images lazy-loaded except the first two.

## Placement
- Product template: insert the section BELOW the buy box area and BEFORE the reviews
  (Judge.me) section on the product template JSON (`templates/product.json`).
- Make it a real section (addable/removable in the theme editor), settings for heading,
  and an image-list setting pre-populated with the 8 uploaded CDN URLs so Nadil can swap
  images later from the editor.

## Shrine Pro quirks (hard rules)
- NEVER touch `config/settings_data.json` → `current.animations_type` (license token).
- Badge blocks are absolute-positioned only (not relevant here, but don't break any).
- Use scheme tokens unless *_scheme=custom-solid; margin values in steps of 3.
- Block names max 25 characters.

## Rules
- Read LIVE theme files via Admin API before editing; push complete JSON, never diff-blinds.
- Do NOT edit any other sections/templates. Do not touch the buy box snippets.
- Theme Check must show ZERO new offenses vs current baseline 216 (68E/148W).
- Commit locally with git (repo = this directory), message starting "UGC marquee:".
  Do NOT push to any remote.
- Push BOTH new files live via Admin API assets endpoint when done.

## Verify & report
- Fetch the live PDP HTML (https://taurra.store/en-ca/products/silicone-body-scrubber-taurra)
  and confirm: marquee markup present, all 8 image URLs resolve (HTTP 200), heading present.
- Write a result file `ugc_marquee_result.md` in this directory: files changed, CDN URLs,
  verification output, Theme Check count, tokens used.
