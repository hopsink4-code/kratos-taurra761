# TASK: Web-native animated icons — Desert Rose matte set, transparent bg (after orbit completes)

## Goal
Replace the four static benefit-card icons (droplet / stopwatch / infinity / truck)
with looping code-built animations — inline SVG + CSS keyframes (transform/opacity
only), transparent background, matte Desert Rose palette preserved.

## The four animations (each ~2.5-3s seamless loop)
1. **Droplet (Anti-Mold)**: a small droplet slides down into the main droplet shape,
   creates one subtle ripple ring (scale+fade, opacity ≤ .5), then the rose
   checkmark draws itself (stroke-dashoffset) and holds ~0.8s before the loop.
2. **Stopwatch (30 Sec)**: the hand sweeps a full revolution (ease-in-out, 2s);
   the dashed motion marks pulse outward once per revolution (scale+fade); small
   rose button detail blinks once.
3. **Infinity (Years)**: the rose stripe continuously flows along the loop — two
   short rose dashes traveling the infinity path in opposite-phase (offset paths,
   stroke-dashoffset animation); body static.
4. **Truck (1-3 Days)**: wheels rotate (rotate transform on hub groups); the truck
   bobs 2px forward-and-back; a dashed ground line scrolls left beneath it.

## Rules
- TRANSPARENT background everywhere (no cream box — the PNG had cream baked in;
  these are SVG so transparency is native). Icons sit on the card surface.
- Palette: sandstone #EAD9C4 fills, ink #1F1410 outlines, rose #D97B5A accents
  (matching the existing icon set exactly — these are ANIMATIONS OF THE SAME ICONS,
  redrawn as SVG paths tracing the existing PNG shapes closely; keep silhouette
  recognizability the priority).
- transform/opacity/stroke-dashoffset ONLY — no layout properties, 60fps.
- @media (prefers-reduced-motion: reduce) → animations off, static final-state icon.
- Implementation: build a reusable snippet `snippets/taurra-animated-icon.liquid`
  (params: name) OR scoped CSS classes in the Desert Rose stylesheet + inline SVG in
  the benefit cards section — pick whichever is cleaner for Shrine section blocks and
  report the choice. The four benefit cards are in the PDP benefit/stat cards section
  (Anti-Mold / 30 Sec / Years / 1-3 Days).
- Icons must stay small and readable: animations SUBTLE, no bouncing or scaling over
  1.05. Loops seamless (first frame == last frame).

## Push + verify (mandatory)
- Live read-modify-write push; theme check zero NEW offenses.
- Live PDP 1440×804 + 412×915: cards render with animated icons, transparent bg
  (no cream square), captions unchanged; scrollWidth === innerWidth; no console errors.
- Screenshot 4 frames of each icon mid-animation to /private/tmp/anim_icon_*.png.
- Commit: "Animated benefit icons: web-native SVG loops, transparent bg".

## Report
Implementation choice (snippet vs CSS), files pushed, verification results.
