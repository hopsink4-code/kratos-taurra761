# TASK: "The Mold Race" — motion-graphics VIDEO (Claude Motion harness, NOT a CSS loop)

## What this is
Produce a 10-second motion graphics video as an MP4, using the proven pipeline:
self-contained HTML animation timeline → headless Playwright frame-by-frame render →
FFmpeg → MP4. This is a MOVIE, not a webpage: fixed 1920x1080 canvas, deterministic
timeline (every element's position/opacity is a pure function of t in [0,10]), zero
randomness, zero user interaction.

## The harness (follow ALL of it — this is the 90%)
### 1. Brief
A premium bath brand (taurra) sells a silicone body scrubber. Its core advantage over
a loofah: non-porous silicone sheds water instantly; loofahs absorb water and stay
damp. Show this as a split-screen race: SAME water droplets fall on both; the loofah
absorbs and darkens over the film (Day 1 → Day 3), the Polish beads and sheds every
drop. End card: brand + product + "Water rolls off. Nothing stays."

### 2. Render contract
- 1920x1080, 30fps, 10s, 300 frames. One `render.html` where ALL motion is driven by
  a single `t` variable set via `window.setTime(t)` (seconds). No CSS animations, no
  requestAnimationFrame, no Date.now — deterministic per-frame rendering.
- Render script: Playwright headless, `page.evaluate(setTime, i/30)`, screenshot each
  frame to PNG, then ffmpeg -framerate 30 -i frame_%04d.png → mold_race.mp4 (H.264,
  yuv420p, crf 18). Save MP4 to /private/tmp/mold_race.mp4.
- Provide the render script + run it. Report actual frame count + MP4 size/duration.

### 3. Look (bans)
- Palette ONLY: sandstone #F5E6D8, surface #FBF1E5, taupe #9E7B6E, ink #1F1410,
  single accent #D97B5A. NO gradients. NO glow. NO centered generic hero text.
  NO default system fonts — Google Fonts: Libre Caslon Display (display) + Inter.
- Composition: asymmetric editorial split (45/55), generous negative space, elements
  ENTER and EXIT (nothing sits static for 10s), motion choreographed in one continuous
  scene (one container never cuts to another layout).
- Typography moments: big Caslon statements, uppercase Inter kickers with wide
  tracking, numbers that COUNT (Day 1 → Day 3 ticks up).
- Real asset: use the product cutout
  https://cdn.shopify.com/s/files/1/0996/9267/5442/files/polish-cutout-clean.png
  for the right panel (embed as <image> in SVG or <img> with mask). Loofah: elegant
  custom SVG illustration, ink outline + sandstone fill, matte.

### 4. Choreography (beat sheet)
- 0.0-1.5s: title moment — "Two scrubbers. Same shower." (Caslon, letters slide in
  with 20ms stagger, then exits upward)
- 1.5-3.0s: split builds — left panel slides from left, right from right, divider
  draws in; product image scales in 0.96→1
- 3.0-7.5s: the race — droplets fall on both (ease-in, squash on impact);
  LEFT: absorbed, loofah darkens progressively, "Day 1"→"Day 2"→"Day 3" counter ticks
  with a small damp patch spreading; RIGHT: droplets bead and roll off along the
  chevron angle and exit frame; caption "Every time."
- 7.5-10.0s: end card — panels recede, brand wordmark "taurra" + "Water rolls off.
  Nothing stays." + price line "$24.99 · Free shipping"
- Sound: NONE (store embeds autoplay muted).

### 5. Critique loop (mandatory, min 2 rounds)
After first render: screenshot 6 evenly-spaced frames and self-critique against the
Look rules + beat sheet (timing feel, easing quality, composition balance, typography
hierarchy, droplet physics credibility). Fix and re-render. Report what each round
changed.

### 6. Deliverables
- /private/tmp/mold_race.mp4 (final), /private/tmp/mold_race_frames/ (frames),
  render.html + render script committed to mockups/ in this repo.
- Commit: "Mold Race motion film v1 (Claude Motion pipeline)".
- NO theme/store changes.

## Report
Rounds performed, changes per round, MP4 path/size/duration, frame count.
