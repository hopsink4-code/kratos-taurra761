# Hero "Water Light" build spec

Origin: deep research by Fable (3 parallel subagents + synthesis), commissioned by taurra-ads, approved by Nadil 2026-11-18. Full research report with citations: `~/Taurra/Research/hero-research/hero-research-report.md` — read it before building, this spec is the condensed brief.

## Decisions locked by Nadil (do not re-litigate)
1. Light moving inside the hero photograph passes the "no gradients, no glow" rule — nothing is added to the UI chrome, no bloom pass, rest-state is the untouched photo.
2. A small pause control in the hero is required and approved (WCAG 2.2.2 — self-starting motion past 5s needs a pause affordance).
3. This hero is for **the terra** (corner caddy trio), not The Polish.

## Pre-build blocker — fix first
Current homepage hero (`slideshow-hero` section, image `taurra-hero-trio-still.png`) is wired to **The Polish's copy and a "NOW ON SALE" badge** ("Stays clean. Never smells. Exfoliates gently." / "Shop The Polish — $24.99"). The photo is the terra caddy trio. This is a copy/product mismatch that predates this build and needs reconciling before or alongside this work — route the actual headline/subhead/CTA copy to taurra-marketing (not taurra-ads, not taurra-shop) for terra-correct copy. Drop the "NOW ON SALE" badge regardless — reads as fake urgency, against brand rules.

## The concept
The existing hero photo stays exactly as-is, as a normal `<img>` with `fetchpriority: high` — untouched, never moved into WebGL, never used as a texture. A transparent canvas is layered on top and draws two things only:
- **Light**: a slow field of water-thrown light drifts across the travertine tile only (never over the product), bending slightly over the wall's relief, caddies holding a soft shadow so they read as objects standing in light.
- **Water**: on a slow cycle, a thin film of water descends the tile, parts around the caddies, darkens the stone, gains sheen where light catches, then dries.

No particles, no cursor-reactive fluid distortion, no bloom/glow passes, no 3D. Product pixels are never altered — Bone/Sand/Clay/Mist/Onyx colors stay exactly as photographed.

## Architecture (why — see report section 5.1 for full reasoning)
- Raw WebGL2, one full-screen triangle, one shader pass, zero dependencies. NOT Three.js (132KB gzip minimum for one quad vs ~3-5KB for this).
- Photo is never touched — it is an `<img>` in the DOM, exactly as today. Canvas is transparent at rest, absolutely positioned over it, `pointer-events: none`, `aria-hidden="true"`.
- This makes the poster/fallback and LCP safety structural, not configured: nothing to swap or re-trigger, because the photo never moves.

## Assets to author offline (once, from the existing hero photo — see report 5.3 for exact tools/licenses)
1. `taurra-hero-geo.png` — normal + depth map, via Depth Anything 3 (`DA3MONO-LARGE`, Apache 2.0). 16-bit export, blur, differentiate to normals, save 8-bit.
2. `taurra-hero-mask.png` — stone mask / luma / product matte, via SAM 2.1 (Apache 2.0) then hand-refined. Matte edge quality is the single biggest craft factor in the whole build.
3. `taurra-hero-tile.png` — 512×512 tileable caustic + water-streak noise, baked by us (do NOT use the well-known Shadertoy caustic — Dave Hoskins' is non-commercial licensed).
4. `taurra-hero-blue.png` — 64×64 blue noise for dithering, Christoph Peters' CC0 textures.

All four ship as theme assets, under 600KB total, loaded after the page is interactive (never blocking first paint).

## Shader sketch (report section 5.4 has the full GLSL + citations — Zucconi caustics, DesLauriers/Wagner normal mapping, Lagarde wet-surface physics)
~8 texture reads, no procedural noise, premultiplied alpha compositing so frame-zero is invisible against the photo. Tuning rule: keep light under ~8% of luminance; animate from elapsed time, never frame count.

## Loading sequence (report 5.5 — full detail)
1. HTML arrives, hero renders as today, LCP recorded here — untouched.
2. Boot script checks degradation gates (see below). Any failure = stop permanently, poster-only.
3. Wait for poster decode + window `load` + idle (`requestIdleCallback`, `setTimeout` fallback for iOS Safari).
4. Import GL module, fetch 4 textures in parallel.
5. Create canvas, request WebGL2 with `failIfMajorPerformanceCaveat: true`. No context = stop.
6. Compile shaders, upload textures, first frame draws transparent, light eases in over ~2s on brand spring curve, pause control appears.
7. Time first 60 frames — if most exceed 40ms, step resolution down once; if still slow, destroy canvas, keep poster.
8. Loop runs only while hero is on-screen, tab visible, and visitor hasn't paused.

## Graceful degradation (report 5.6 — full table, implement all rows)
Poster-only (never load) on: `prefers-reduced-motion: reduce`, `navigator.connection.saveData`, `navigator.deviceMemory <= 2`, no WebGL2/software rendering. Step down then destroy on sustained slow frames. Stop loop (not destroy) on off-screen/hidden-tab/paused. Rebuild canvas on `webglcontextlost`→restore. No special-case for in-app browsers (Instagram/TikTok/Facebook) — test by hand since paid traffic lands here.

## Accessibility (report 5.7)
- Real `<button aria-pressed>` pause control, ink at 78% opacity, appears once canvas is live, choice persisted.
- Canvas `aria-hidden="true"`, no tab stop — existing `<img alt>` remains the accessible image.
- Headline/rating/CTA stay plain HTML, untouched.
- Check contrast of headline against the brightest frame the light produces (8% cap should keep this safe, but verify).
- If headline turns out to be the mobile LCP element, do NOT give it an opacity-0 start — Chrome ignores opacity-0 paints for LCP timing, so `MOTION.md`'s word-by-word reveal would delay it. Confirm mobile LCP element in DevTools before touching headline animation.

## Theme integration rules (report 5.5, cross-check against this repo's CLAUDE.md)
- Vendored `slideshow-hero` section is NOT edited directly for the canvas layer — add `assets/taurra-hero-light.js` (boot, ~1KB) + `assets/taurra-hero-light-gl.js` (module) + 4 textures, one deferred classic `<script>` tag in `layout/theme.liquid` gated to index template, following the existing `taurra-motion.js` pattern (defer, dynamic `import()` inside).
- Kill switch: removing the script tag (or a theme setting toggle) returns the page to today's hero exactly.
- NEVER touch `config/settings_data.json` → `current.animations_type` (Shrine LICENSE token — see this repo's CLAUDE.md).
- Theme Check must add zero new offenses in touched files, per standing rule.
- Shopify theme editor: module must destroy/rebuild canvas on `shopify:section:load`/`unload`, and disable the slow-frame bail inside the editor (Safari throttles the preview iframe).
- Shopify CDN may re-encode PNG assets to AVIF/WebP by `Accept` header — fetch textures with explicit `Accept: image/png` and hash-check once after deploy.

## Build sequence + estimate (report section 6 — total 5-7 working days)
0. Baseline (0.5 day): record current Web Vitals, confirm actual mobile LCP element in DevTools, inspect hero photo's color profile and whether stone is already wet in-shot.
1. Author the 4 textures (0.5-1 day), hand-refine the product matte carefully — this is the top craft risk in the whole build.
2. Standalone prototype OUTSIDE the theme first (0.5 day) — one plain HTML file, photo + overlay. Use this to decide: does "veil toward bone" read correctly, or does the look force moving the photo into the shader (adds ~1.5 days if so)? Also decide here whether the water film earns its place or should be cut (cutting it drops total to ~4 days).
3. GL module: shader, cover-fit math matching the `<img>`'s object-fit/position, resize, context-loss handling, adaptive quality, pause control (1-1.5 days).
4. Theme integration: gates, editor lifecycle, Theme Check clean (0.5-1 day).
5. Art-direction tuning with Nadil looking at it live (1-2 days) — this is where the actual craft risk lives, not the code.
6. Device + in-app-browser QA, Web Vitals comparison before/after via Shopify's real-user dashboard (1 day).

## Measurement after launch
No category conversion evidence exists either way (see report 3.3) — ship behind the kill switch, compare hero CTA click-through and homepage→product rate for two weeks with/without, using Shopify's Web Performance dashboard (75th-percentile real-user data, confirm via DevTools which element is actually LCP on mobile before and after).

## Explicitly rejected (report 4.5 — do not revisit without new reasoning)
Pointer ripples/liquid distortion (pool physics wrong on a vertical wall + distorts product), running-droplets-on-glass look (reads as a window, reference code non-commercial anyway), depth-parallax-on-tilt (least calm motion available, left as a parameter defaulting to zero), geometry-based mesh caustics (needs a 3D refracting surface we don't have), bloom/film-grain/React Postprocessing (glow banned, needs React in a Liquid theme), fluid sim/particles/WebGL text (off-voice, WebGL text fails accessibility).

## Stage 2 — if a 3D scan of the terra ever arrives (report section 8, out of scope for this build)
Check for a manufacturer CAD/STEP file first — cleaner than scanning a smooth single-color object. Unlocks: offline-only improvements (true normals/depth/caustics replacing estimated textures, consistent shade renders replacing AI reference images) with zero runtime cost, and separately, runtime capabilities on the PRODUCT PAGE (not this hero): shade configurator (one mesh, 5 materials), scroll-driven camera showing the no-drill mount, water-through-drain-slots, AR placement. Not part of this spec — flag as a future project only.
