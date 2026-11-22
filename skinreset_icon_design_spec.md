# Design task: 4 custom animated SVG icons, hand-coded (not generated images)

Nadil: "use fable to design high quality icon that are animated" — these replace the 4 identical
placeholder bullseye icons currently live on the "Silicone / Bristles / Grip / Touch" benefit
callouts (`sections/taurra-orbit.liquid`, PDP, `taurra_orbit_skinreset` instance). Design and
hand-code 4 DISTINCT inline SVG icons with subtle CSS micro-loop animation, matching the brand's
motion and color rules exactly. This is a DESIGN + CODE task — write real SVG markup and CSS,
not a request to generate raster images via an image model (an earlier attempt at that failed on
a tool parameter error; Nadil then asked for this coded approach instead).

## Research already done — use it, don't re-derive

`skinreset_sidebenefits_research.md` section 4 (already in this repo) establishes:
- Icon slot: 40×40 CSS px, no container/ring/chip around the icon (a shared container shape would
  homogenize the one thing that differentiates ink-only icons: silhouette).
- Ink #1F1410 passes 14.75:1 contrast on sand, 16.14:1 on surface — contrast is a non-issue.
- Stroke target: viewBox stroke-width 2 on a 24-unit viewBox (renders ~3.3px at 40px). Floor is
  stroke-width 1.5.
- Each icon needs a DIFFERENT outer silhouette (not 4 variations of the same shape) since there
  is no color-coding to tell them apart — the research's own suggested concepts: droplet resting
  on a line (Silicone), row of short upright strokes (Bristles), open hand (Grip), feather
  (Touch). You may refine these shapes for better recognizability, but keep the four CONCEPTS
  (material/surface, bristle texture, hand/grip, gentle/feather) since they tie directly to the
  approved benefit headings — do not invent different concepts without flagging why.

## Brand motion law — MOTION.md (read it, this is not optional)

- Durations: micro 150ms, standard 250ms, scene entrance 400ms. These are for discrete
  transitions; a continuous ambient loop uses its own duration (see below), not these.
- Easing: NEVER linear. Entrances use a spring-like curve; a continuous loop should use a smooth
  ease-in-out curve, never `linear`, never a manual keyframe gallop.
- Loop grammar: first frame == last frame, seamless, 2-4 second micro-loops. Every icon's
  animation must tile with no visible seam or jump when it repeats.
- Palette in motion: sandstone background, ink type, taupe support, accent #C67B5C / #D97B5A
  "reserved for ONE active element per scene." These icons are NOT the one active element on this
  page (the colored word "reset" in the h2 already holds that role) — the icons stay ink-only,
  zero accent color, per DESIGN.md's single-accent rule already enforced everywhere else in this
  section (research 4.4: rose fails contrast here anyway, so this is also a hard constraint, not
  just a style preference).
- No gradients, no glow, ever — this rules out drop-shadow glows, blur-based "pulse" effects, and
  any gradient fill/stroke.
- Respect `prefers-reduced-motion: reduce` — every icon must have a fully static, correctly
  finished-looking end state with zero motion for users who have that preference set. This is a
  hard accessibility requirement already enforced elsewhere in this same section file (the video
  play/pause and reveal-on-scroll both gate on this), not optional for icons either.

## What "high quality, super detailed" means here, concretely

High production value for a tiny 40px ink glyph does NOT mean adding more visual elements,
gradients, or 3D shading — at 40px those read as noise, not quality, and gradients/shading are
banned outright by DESIGN.md regardless of size. Quality here means:
- Confident, consistent stroke weight (the 24-unit-viewBox / stroke-width-2 spec above),
  no inconsistent line thickness within one icon.
- A genuinely recognizable, specific silhouette per concept (not a generic circle/blob) —
  spend real design effort on making "open hand" actually read as a hand, "feather" actually
  read as a feather, at 40px.
- A small, well-chosen motion detail that reinforces the CONCEPT the icon represents (see below)
  rather than a generic bounce/spin applied to all four identically. This is where "high quality"
  shows: the motion should feel specifically authored for what the icon depicts.
- Clean, minimal SVG path data — no redundant points, no sub-pixel artifacts, paths that render
  crisply at exactly 40×40 with no anti-aliasing fuzz at the stroke edges.

## Per-icon animation concept (design these properly, one idea per icon, each tied to its meaning)

Propose and implement ONE small, specific, seamlessly-looping motion idea per icon. Starting
points (refine or replace with something better if you find it, but keep the reasoning
grounded in the icon's actual meaning, not generic "make it move"):
- **Silicone** (droplet on a line): the droplet could very subtly compress and release against
  the line, implying the "non-porous surface, water doesn't soak in" concept — water beads and
  holds its shape rather than absorbing. Tiny, a few percent of scale, nothing bouncy or cartoonish.
- **Bristles** (row of upright strokes): the bristles could flex very slightly left-right in a
  gentle wave, like real silicone bristles flexing under light pressure — this is literally what
  the product does, so the motion is a direct, honest illustration of the mechanism, not a
  decorative flourish.
- **Grip** (open hand): subtle, slow finger-curl-and-release (a few degrees of rotation on the
  finger paths) implying a secure, gentle grip motion.
- **Touch** (feather): a slow, gentle drift/sway, like a feather settling in still air — implies
  lightness without implying the feather is falling away (should feel suspended, not departing,
  since "Touch" describes the product's gentleness, not loss).

Each animation should be SUBTLE — glanceable, ambient, not attention-grabbing. These are static
page furniture next to real body copy, not a hero animation. If in doubt, make it more subtle,
not less; a shopper reading the sentence next to the icon should not be distracted by it.

## Technical implementation

- Inline SVG, `viewBox="0 0 24 24"`, rendered at `width="40" height="40"` via CSS (not SVG
  attributes) so the existing `.{{ tor_p }}-icon` sizing rule keeps working unchanged.
- `fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"`
  — same pattern as the existing placeholder icon already in the file, so `currentColor`
  continues to resolve to ink automatically with zero extra markup.
- Animate via CSS `@keyframes` + `animation` on specific `<path>`/`<g>` elements inside each SVG
  (e.g. `transform: scale()` / `rotate()` on a sub-group, or very small `d` attribute morphs if
  you're confident in the path math) — do NOT use SMIL (`<animate>` tags), which Shopify's CDN/CSP
  handling can be inconsistent with; CSS animations inside an inline SVG are the safe, standard
  approach and match how this theme already handles motion everywhere else (search the repo for
  `@keyframes` usage in other sections for the house pattern before inventing a new one).
- Each icon's animation and keyframes must be uniquely scoped (e.g. a class per icon:
  `.tor-ic-silicone`, `.tor-ic-bristles`, `.tor-ic-grip`, `.tor-ic-touch`) so they don't collide
  with each other or with anything else on the page, following the section's existing
  `.{{ tor_p }}-` scoping convention.
- Gate every animation inside `@media (prefers-reduced-motion: no-preference)`, exactly like the
  existing reveal-on-scroll animation in this same file already does — under reduced motion the
  icon must render in its natural rest pose, fully formed, zero transform applied.
- Icons replace the CURRENT inline placeholder SVG (the solid-circle-and-dot mark) that renders
  when `block.settings.icon` is blank — i.e., these become the new default/placeholder-replacing
  glyphs baked directly into the Liquid file, selected by block position or by matching the
  block's `title` text (Silicone/Bristles/Grip/Touch) — do NOT require a new schema setting for
  this; the research's `image_picker` per-block setting (already shipped) stays available for a
  merchant who wants to override with their own uploaded artwork later. These 4 coded icons are
  simply a much better DEFAULT than the generic solid-dot placeholder, shown whenever the picker
  is empty — exactly the slot the solid-dot mark currently fills.

## Deliverable

Produce ONE file, `skinreset_icon_design.md`, in `/Users/nadilperera/Taurra/Website/shrine-work/`,
containing:
1. The 4 finished inline SVG markup blocks (ready to paste into the Liquid file), each with its
   own scoped CSS animation block.
2. A short rationale per icon: why this silhouette, why this specific motion, how it ties to the
   benefit's meaning.
3. Confirmation each SVG renders cleanly at 40×40 (describe the path construction briefly enough
   to show you reasoned about proportions at that size, not just copy-pasted a generic icon-font
   glyph).
4. Confirmation the reduced-motion rest state looks complete and correct for every icon (describe
   what's visible with zero animation applied).
5. Any open questions for Nadil (e.g. if you think a different silhouette concept would serve a
   benefit better than the starting suggestions above, say so and why, don't just silently swap).

Do NOT edit `sections/taurra-orbit.liquid` or any theme file yourself — this is a design/code
deliverable for @taurra-shop to review and then hand to a build step. Do not run
`shopify theme check`, do not commit anything, do not touch the live store.
