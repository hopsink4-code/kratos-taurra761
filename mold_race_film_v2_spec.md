# TASK: "The Mold Race" film v2 — CONTINUOUS 3D SCENE (Three.js), Opus-grade quality

## What was wrong with v1 (user verdict: "horrible")
- Flat 2D panels with slide-in transitions = layout cuts. BANNED now.
- The scrubber was a flat PNG cutout. BANNED now.
- The loofah was a generic blob. BANNED now.

## v2 requirements — read every line
### 1. ONE CONTINUOUS 3D SCENE
A single Three.js scene, one camera, NO cuts, NO layout transitions, NO slide-ins.
The camera may move (slow dolly/orbit), objects animate within the scene, but the
composition is continuous for the full 10 seconds. Think product-film, not slideshow.

### 2. 3D OBJECTS BUILT IN CODE
- THE SCRUBBER: modeled in Three.js from geometry — an oval paddle body (extruded/
  lathe geometry, slightly domed), rows of soft chevron bristle ridges on the front
  face (instanced geometry following the chevron pattern of the real product), a
  small hanging hole at top. Material: soft-matte pink (#ECA3B5-ish plastic: Mesh-
  StandardMaterial, roughness ~0.55, no metalness), subtle ambient occlusion feel via
  lighting. Must read instantly as the real product silhouette.
- THE LOOFAH: modeled to look like a real mesh shower pouf (reference images at
  /private/tmp/loofah_ref1.webp and loofah_ref2.webp — open them with the Read tool /
  image viewing is not available, so model from this description: a spherical puff of
  fine looped mesh strands, slightly flattened sphere, cream/beige color #EAD9C4,
  visible fibrous texture). Build with a cluster of overlapping curved tube/torus-
  knot loops or a particle-fur shell to fake the looped mesh — it must read FLUFFY,
  not smooth.
- Environment: soft studio — warm sandstone backdrop plane, gentle key light +
  fill + soft shadow under both objects. NO bloom/glow. Palette: sandstone #F5E6D8
  backdrop, surface #FBF1E5, taupe #9E7B6E, ink #1F1410, one accent #D97B5A.
  Typography overlays in HTML layer (Libre Caslon Display + Inter via Google Fonts).

### 3. The film (10s, 30fps, 1920x1080, deterministic)
- Same render contract as before: window.setTime(t) drives EVERYTHING; no RAF drift;
  Playwright headless frame-by-frame → ffmpeg → /private/tmp/mold_race_v2.mp4.
- Beat sheet (continuous camera):
  - 0-2s: wide shot, both objects on the sandstone "shelf", title overlay bottom-left
    "Two scrubbers. Same shower." (types in, fades by 2s)
  - 2-4s: camera dollies in slightly; droplets begin falling on BOTH objects
  - 4-7.5s: the race — loofah ABSORBS droplets (droplets shrink into the mesh, the
    pouf visibly darkens/dampens patch spreading, caption "Day 1"→"Day 3" ticks);
    the SCRUBBER sheds (droplets bead and slide off the curved chevron surface along
    the fall line and drop away; surface stays pristine; caption "Every time")
  - 7.5-10s: camera pulls back to the opening wide; end overlay bottom-left:
    "Water rolls off. Nothing stays." + "taurra — $24.99 · Free shipping"
- Droplets: small transparent spheres (MeshPhysicalMaterial, transmission or high-
  gloss clearcoat — droplets MAY be glossy, everything else matte), spawn top frame,
  ease-in fall, squash slightly on contact, then absorb (loofah) or roll/slide off
  (scrubber). ~2 droplets per second per object, deterministic spawn times.
- Text overlays: HTML absolutely-positioned over the canvas, opacity/translate driven
  by t. Kickers uppercase Inter letter-spaced taupe; statements Caslon ink.

### 4. Model / quality directives
- Write clean modular JS; keep GPU load light (instancing, ≤3 lights, no post-
  processing shaders beyond antialias).
- If Three.js must load from CDN at render time, fine (network available).
- Frame-perfect: render loop must produce IDENTICAL frames for identical t.

### 5. Critique loop (mandatory, 2+ rounds)
After first render: extract 8 frames, self-critique (3D credibility: do the objects
read as real physical things with weight? lighting consistency? droplet physics?
text legibility? composition premium?). Fix and re-render. Report per-round changes.

### 6. Deliverables
- /private/tmp/mold_race_v2.mp4 (H.264, yuv420p, crf 18)
- mockups/mold-race-v2/ committed: scene code + render script
- NO theme/store file changes.
- Commit: "Mold Race film v2: continuous 3D Three.js scene".

## Report
Model used (report it), rounds + fixes per round, MP4 size/duration, frame count.
