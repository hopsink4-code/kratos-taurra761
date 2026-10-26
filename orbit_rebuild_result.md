# Orbit rebuild result

File: `sections/taurra-orbit.liquid` (only file touched; pushed to live theme 193475608946 via Admin API 2026-01, HTTP 200).

## Changes
- Stage: `aspect-ratio: 1920 / 1072` -> `1 / 1` (+ `width: 100%`); border, 20px radius, `--dr-hair`/`--dr-card` unchanged.
- Video/poster img: `object-fit: contain` -> `cover` (100% x 100%); width/height attrs 1920x1072 -> 1080x1080.
- Desktop (>=990px) grid columns: `1.25fr 1fr` -> `minmax(0, 504px) minmax(0, 1fr)`, so the card is ~504px square.
- Mobile/tablet: already single column (stack at <990px, covers <=750px); stage is full-width square above the list.
- Copy, video URLs, preload="none", muted/loop/playsinline, poster, lazy/reveal JS, reduced-motion: unchanged.

## Before / after
Before: wide 1920:1072 stage, square video letterboxed with side bars. After: square stage, 1:1 video fills edge-to-edge, no bars, no crop.

## Verification
- `shopify theme check`: 0 offenses in taurra-orbit.liquid (repo total 216, at/under baseline).
- Live PDP /products/silicone-body-scrubber-taurra serves `aspect-ratio: 1 / 1; width: 100%` and `object-fit: cover` for the orbit section.
- Not visually checked in a browser.
