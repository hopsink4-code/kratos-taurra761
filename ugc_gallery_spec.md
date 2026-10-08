# Task: Build a UGC video/photo gallery section for the PDP (Shrine Pro, custom Liquid)

## Purpose
A dedicated "See it in action" UGC-style gallery section on the PDP where we can
drop AI-generated lifestyle videos (and photos) later as UGC. For now it renders
with elegant placeholder slots (branded, obviously intentional, not lorem filler)
so the section is live and can be filled by uploading media to theme settings.

## Design (matches Taurra conventions)
- Section name: "UGC Gallery", file `sections/taurra-ugc-gallery.liquid`
- Scoped classes: `.tug--{{ section.id }}`
- Header: "See it in action" with small sub-line "Real routines. Real results."
- Layout: horizontal scroll-snap carousel (mobile) / 3-up grid (desktop) of media tiles
- Tiles: 9:16 portrait aspect (UGC video feel), rounded 18px, subtle onyx border
- Each tile supports: VIDEO (mp4 from Shopify Files, muted loop autoplay on hover or
  always-muted autoplay like Shrine media) OR IMAGE — configurable per-block
- Empty/placeholder state per tile: bone background, centered play-button circle icon
  (clay), small caption "Coming soon" — replaced by media when a block setting has one
- Caption row under each tile (optional per block): short label e.g. "Morning routine"
- Blocks: up to 6 `ugc-item` blocks, each with: media type select (video/image),
  video picker, image picker, optional caption
- Section settings: heading text, sub-heading, background (default bone #FAF7F2),
  padding steps of 3

## Placement
Insert into `templates/product.json` (LIVE read-modify-write) right after the
testimonials section (`taurra_testi_pro`) — before the benefits diagram. Leave
`taurra-protips` where it is.

## Rules
- No external scripts/apps. Pure Liquid/CSS/JS (scroll-snap + tiny JS for arrows optional).
- Video handling: `<video muted loop playsinline preload="metadata" poster>`
  using Shopify-hosted mp4 (we'll upload via Files later). If no video set → placeholder state.
- Performance: lazy-load videos (preload="none" + play on intersection or hover).
- No horizontal overflow anywhere (scrollWidth === innerWidth at 1440 and 412).
- Reduced-motion: no autoplay animation; hover-to-play instead.
- Theme check: zero NEW offenses vs baseline (~222).

## Verification (mandatory)
- LIVE read-modify-write push of templates/product.json (fetch live → insert section
  block entry → push full JSON). base.css additions pushed to live base.css the same way.
- Live PDP at 1440×804 and 412×915: section renders with placeholders, drawer of
  screenshots saved to /private/tmp/ugc_desktop.png + ugc_mobile.png, no overflow,
  neighboring sections intact (money-back, benefits diagram, pro tips all still present).
- Commit locally: "UGC gallery section (video-ready placeholders) — PDP placement after testimonials".
- Report: section schema, placement index, verification results.