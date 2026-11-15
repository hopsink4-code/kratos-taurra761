# Spec: PDP video stories carousel ("5K+ happy customers")

Owner: Nadil (via @taurra-shop). Date: 2026-11-14. Work only on the current branch.
Reference inspiration: Blue Bebe's "30K+ happy customers" UGC video carousel — horizontal row of vertical video cards with play controls and an overlay Shop Now. We are building a BETTER version for The Polish PDP.

## Deliverables

1. New section `sections/taurra-video-stories.liquid`
2. Add it to `templates/product.json` immediately AFTER `taurra_ugc_gallery` (same group/level), with 5 pre-filled placeholder blocks (images below).
3. Commit with a clear message. Do NOT push anywhere.

## Section design

### Header block (centered, mobile + desktop)
- H2, Libre Caslon Display, ink `#1F1410`: `5K+ happy customers.` followed on the same line (wrapping naturally) by ` Watch it in real hands.` rendered in dusty rose `#D97B5A` (this is a text accent, allowed).
- Sub-line, Inter 400, muted ink (solid, ~70% opacity of ink), centered: `Tap play to watch real customers use The Polish.`
- All copy above comes from section settings: `heading_main`, `heading_highlight`, `subheading`. Defaults exactly as above. No exclamation marks anywhere.

### Cards (blocks, type "Video card", block name string must be <= 25 chars)
- Portrait 3:4 cards, `border-radius` 18px, `overflow: hidden`, 1px hairline border in ink at 12% opacity. No drop shadows, no gradients — flat surfaces only.
- Card width: desktop `min(31vw, 360px)` so ~3 cards + a peek of the 4th are visible; mobile ~78vw. Gap 15px (multiple of 3).
- Each block settings:
  - `video` — Shopify video picker (optional)
  - `image` — image picker, used as poster/placeholder (optional)
  - `caption` — single-line text shown as a small Inter 700 uppercase label chip at the top-left of the card, on a solid bone `#F5E6D8` chip (solid, no pill/bubble styling excess, 6px radius)
  - `cta_label` (default `Shop Now`), `cta_link` — optional CTA rendered as a solid dusty-rose `#D97B5A` button (white text, Inter 600, 10px radius, NO outline/border) anchored bottom-center inside the card, visible on the poster state.
- Play state behavior:
  - If `video` is set: render native `<video controls playsinline muted preload="metadata" poster="{image if set}">`. On click of the poster/play button, call `video.play()`. IntersectionObserver: when the card is >=60% in view, `play()` muted automatically; pause when off-screen. On user pause/tap of native controls, respect it (do not fight the user — once the user interacts with native controls, stop auto-controlling that card).
  - If `video` is empty but `image` is set: show the image with a centered circular play button (solid ink `#1F1410` circle, white triangle icon, 56px, subtle scale on hover). Clicking a video-less card does nothing except a gentle no-op; do not show a broken player.
  - If neither is set: solid sandstone `#F5E6D8` card with the caption chip and play glyph (still elegant, never empty/broken).
- Per-card soft reveal: fade + 12px rise on scroll into view, staggered 60ms per card, using the MOTION.md duration/easing tokens. Soft reveals only — nothing springy.

### Track + progress
- Horizontal scroll container: `scroll-snap-type: x mandatory`, cards `scroll-snap-align: start`, `-webkit-overflow-scrolling: touch`, hide the scrollbar (`scrollbar-width: none`, `::-webkit-scrollbar { display: none }`). Also allow native horizontal wheel/drag.
- Below the track, centered: a 3px progress track, 180px wide, bone-darker (ink at 15%), with a dusty-rose `#D97B5A` fill that reflects scroll progress of the track (updated on scroll, `transform: scaleX`, not layout thrash). Multiple of 3 for margins everywhere.
- Desktop: the container is full-bleed edge-to-edge (cards may bleed past content container), section otherwise uses the theme content container.

### Section settings
- `heading_main`, `heading_highlight`, `subheading` (above)
- `padding_top`, `padding_bottom` — range steps of 3, defaults 60 / 60
- `background` — use a scheme token (default scheme_1) unless set to `custom-solid`, in which case a custom hex; do not hardcode background colors outside this pattern.
- Max blocks: 8, presets ship 5.

## Placeholder blocks (5) — use these exact CDN images as `image`, no videos yet

1. https://cdn.shopify.com/s/files/1/0996/9267/5442/files/final-01-hero.png?v=1789322326 — caption `The Polish — Pink`
2. https://cdn.shopify.com/s/files/1/0996/9267/5442/files/final-08-lifestyle.png?v=1789322335 — caption `In real showers`
3. https://cdn.shopify.com/s/files/1/0996/9267/5442/files/hf_s2.png?v=1793133880 — caption `Grip even when wet`
4. https://cdn.shopify.com/s/files/1/0996/9267/5442/files/hf_s4.png?v=1793133882 — caption `Rinses in seconds`
5. https://cdn.shopify.com/s/files/1/0996/9267/5442/files/hf_s5.png?v=1793133884 — caption `Built for daily use`
- `cta_link` on card 1 only: `/products/silicone-body-scrubber-taurra`.
- Captions are feature labels, NOT testimonial quotes — do not add any quoted speech, reviewer names, or "verified buyer" text anywhere in this section.

## Hard rules (from repo CLAUDE.md + owner)
- DESIGN.md / COMPONENTS.md / MOTION.md are LAW — read them first. No gradients, no new palette, no font swaps. Libre Caslon Display + Inter only.
- Never touch `config/settings_data.json` (especially `current.animations_type`).
- Shopify OS 2.0 structure intact; valid JSON.
- Theme Check: run `shopify theme check`; zero NEW offenses in files you touch vs the pre-existing baseline. Do not fix Shrine baseline issues.
- Mobile must not overflow: verify no horizontal page overflow at 390px and 1440px conceptually (wrap-safe CSS, `min-width: 0` on track children).
- If anything conflicts with Shrine quirks, flag it in your response instead of forcing it.

## Verification before you finish
1. `shopify theme check` — no new offenses in `sections/taurra-video-stories.liquid` or `templates/product.json`.
2. `git add` only your files; commit with message `PDP: add video stories carousel section (5K+ happy customers) — placeholder posters, video-ready blocks`.
3. Print a summary: files changed, section settings IDs, block type name, and anything you flagged.
