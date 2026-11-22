# TASK: "The Orbit" — horizontal 3D product film v3 (Opus, continuous, feature-synced)

## Goal
A 12s continuous 3D motion film, 1920x1080 (16:9), showing the scrubber rotating
slowly with water falling, with numbered feature callouts synced to the rotation.
This becomes a standalone PDP section (wiring comes LATER in a separate task — not now).

## Build on v2 (do NOT start from scratch)
The v2 scene code is committed in mockups/ (commit c4701f9): the code-built scrubber
(rounded paddle, ~500 instanced chevron ridges, hanging slot, "taurra" grip knob,
matte #ECA3B5, roughness 0.55), sandstone studio, lights, contact shadows, the
deterministic window.setTime(t) render contract, and the Playwright+ffmpeg pipeline.
REUSE all of it. Delete: the loofah, the split-screen, the two-panel composition.

## The scene (ONE continuous shot, one camera, no cuts ever)
- Composition: the scrubber floats/stands center-left (~55% of frame), slightly right
  of vertical, rotating slowly about its vertical axis (one full revolution per ~12s,
  so exactly ONE revolution across the film).
- Water: a sparse, gentle sheet of small droplets falls across the scrubber (mist-like,
  NOT a rainstorm — sparse and slow reads expensive). Droplets bead on the surface and
  slide off along the chevron angle; occasional droplet drips from the bottom edge.
  Droplets may be glossy (MeshPhysicalMaterial); everything else stays matte.
- Backdrop: sandstone #F5E6D8 seamless studio, soft key+fill+rim, contact shadow.
- Palette: sandstone/surface/taupe/ink + accent #D97B5A only. No gradients, no glow.

## Feature sync (the core of v3)
Four features, each pinned to the 3D model with a thin callout line + numbered circle
(1-4) that tracks its 3D anchor point as the object rotates (project 3D anchor to 2D
each frame; line is SVG overlay in the HTML layer):
1. Hanging slot (top) — "Hanging Hook — Rinse clean, hang to dry. Never sits in a
   wet puddle."
2. Grip knob (center) — "Center Grip Pad — Soft-touch grip stays secure even with
   soapy hands."
3. Chevron field (front face) — "Textured Chevron Pattern — Raised V-pattern
   bristles exfoliate without irritation."
4. Body material (edge/side) — "Medical-Grade Silicone — Body-safe, hygienic, and
   gentle on skin."
Timing: each feature OWNS one quarter of the rotation. As its anchor rotates to the
front-facing hemisphere, its circle fades/scales in (200ms feel), its callout line
draws (stroke-dashoffset), and its caption block (HTML, right side or lower-third)
highlights: number circle fills accent #D97B5A, row lifts 4px. Previous feature
recedes (circle dims to taupe outline). Only ONE feature is active at a time.
Camera: very slow dolly-in during the film (5%), returns in the last second.

## Typography layer (HTML over canvas)
- 0-2s: kicker "WHY IT'S BETTER" (uppercase Inter, taupe, letter-spaced) + heading
  "Every angle. One promise." (Libre Caslon Display, ink) — enters, then drifts up
  and out by 2.5s.
- Feature captions positioned RIGHT side (right 40% of frame), stacked like a list,
  each row: numbered circle + bold Inter title + one line. Active row highlighted.
- Last 2s: end state holds the full list + small "taurra — $24.99 · Free shipping"
  bottom-left.
- Caslon/Inter via Google Fonts at render time (network available).

## Render contract (same as v2 — reuse the pipeline)
1920x1080, 30fps, 12s = 360 frames, deterministic setTime(t), byte-identical frames
for same t. Playwright headless → ffmpeg (find it at
/Users/nadilperera/.hermes/hermes-agent/venv/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1
if not on PATH). Output /private/tmp/mold_race_v3.mp4. Commit scene+script as
mockups/orbit-v3/. NO theme/store changes.

## Critique loop (mandatory, 2+ rounds, 3D-specific)
Extract 8 frames; critique: does the object read as a real physical product (weight,
materials)? Callout tracking accuracy (lines must stay glued to anchors through the
rotation)? Water subtlety (if it reads as rain, fix)? Text legibility over motion?
Timing of feature handoffs? Fix and re-render; report per-round changes.

## Report
Model used, rounds + changes, MP4 path/size, frame count, hotspot tracking method.
