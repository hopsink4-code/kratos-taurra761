# Skin-reset benefit icons: 4 hand-coded animated SVGs

Design + code deliverable for the `taurra_orbit_skinreset` callouts (Silicone / Bristles / Grip /
Touch) in `sections/taurra-orbit.liquid`. Nothing in the theme was edited. No theme check, no
commit, no store contact.

Every block below was rendered in Chrome at a true 40×40 CSS px slot (DPR 1 and DPR 4) on sand
#F5E6D8 in ink #1F1410, and the code blocks in this file were re-extracted and re-tested after
writing (section 6).

**Read section 5 first.** Item 1 there is a conflict with COMPONENTS.md that needs Nadil's call
before any build.

---

## 0. Shared rules (all four)

- `viewBox="0 0 24 24"`, `fill="none" stroke="currentColor" stroke-width="2"`, round caps and
  joins. Same attributes as the current placeholder, so ink resolves through `currentColor`.
- No `width`/`height` attributes. The existing `.{{ tor_p }}-icon svg { width:100%; height:100% }`
  rule sizes them to the 40px slot.
- One stroke weight throughout. No fill, no gradient, no shadow, no filter, no accent colour.
- Motion is CSS `transform` only (no SMIL, no `d` morphing, which Safari does not animate).
- Every loop is `from` rest pose `to` one displaced pose, played `infinite alternate` with
  `cubic-bezier(0.45, 0, 0.55, 1)`. That gives three guarantees by construction:
  frame 0 is the rest pose, first frame equals last frame, and velocity is zero at both turns,
  so there is no seam and no overshoot. Nothing is `linear`.
- Full loop periods are 3.2s / 2.8s / 3.6s / 4.0s, all inside MOTION.md's 2 to 4s. They differ on
  purpose so the four never pulse in unison.
- All motion sits inside `@media (prefers-reduced-motion: no-preference)`. Outside it there is no
  animation and no transform at all.
- Class names are static (`tor-ic-*`), like the file's existing `.tor-hl`. The CSS has no Liquid
  in it and can go straight into the section's `<style>` block. Nothing else in `sections/`,
  `snippets/` or `assets/` uses the `tor-ic` prefix.

---

## 1. Silicone: a bead resting above a surface

```html
<svg class="tor-ic-silicone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path class="tor-ic-silicone-drop" d="M12 2.5c2.2 2.7 5.5 5.7 5.5 9a5.5 5.5 0 0 1-11 0c0-3.3 3.3-6.3 5.5-9z"/><path d="M4.5 20.5h15"/></svg>
```

```css
@media (prefers-reduced-motion: no-preference) {
  .tor-ic-silicone-drop { transform-origin: 12px 17px; animation: tor-ic-silicone 1.6s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate; }
  @keyframes tor-ic-silicone { to { transform: scale(1.05, 0.92); } }
}
```

**Why this silhouette.** Teardrop over a flat line is the only one of the four with a pointed top
and a detached base, so it cannot be confused with the others. The drop never touches the line:
the gap is the message, water sitting on the material instead of going into it.

**Why this motion.** The drop settles 8% shorter and 5% wider, then recovers. It is pinned at its
lowest point (`transform-origin: 12px 17px`), so it presses toward the surface and the surface
does not move. Height lost is about equal to width gained, so it reads as one volume holding its
shape, which is what "non-porous, nothing soaks in" means. 3.2s loop.

**Construction at 40px.** Bulb is a true semicircle, radius 5.5, centred on (12, 11.5). The two
shoulders are mirrored cubics that leave the bulb vertically and meet at the tip (12, 2.5), so
there is no flat spot where curve meets arc. Outer size 13 × 16.5 units, 21.7 × 27.5px. Clear
interior 9 units, 15px. Drop-to-line gap is 1.5 units, 2.5px, edge to edge. Line is 17 units
across including caps, 28px, wider than the drop so it reads as a surface, not an underline.

**Reduced motion.** The full teardrop above the full line, exactly as drawn. Nothing is hidden or
half-drawn at rest.

---

## 2. Bristles: upright bristles on a pad

```html
<svg class="tor-ic-bristles" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path class="tor-ic-bristle" d="M6 15.5v-11"/><path class="tor-ic-bristle" d="M10 15.5v-11"/><path class="tor-ic-bristle" d="M14 15.5v-11"/><path class="tor-ic-bristle" d="M18 15.5v-11"/><rect x="3" y="15.5" width="18" height="5" rx="2.5"/></svg>
```

```css
@media (prefers-reduced-motion: no-preference) {
  .tor-ic-bristle { animation: tor-ic-bristles 1.4s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate; }
  .tor-ic-bristle:nth-child(1) { transform-origin: 6px 15.5px; }
  .tor-ic-bristle:nth-child(2) { transform-origin: 10px 15.5px; animation-delay: 0.25s; }
  .tor-ic-bristle:nth-child(3) { transform-origin: 14px 15.5px; animation-delay: 0.5s; }
  .tor-ic-bristle:nth-child(4) { transform-origin: 18px 15.5px; animation-delay: 0.75s; }
  @keyframes tor-ic-bristles { to { transform: rotate(7deg); } }
}
```

**Why this silhouette.** A refinement of the research's "row of short upright strokes", flagged
in 5.2. A bare row on a baseline rendered as a comb or a bar chart at 40px. Seating the strokes
on a capsule-shaped pad makes it a brush head in cross-section, which is the product, and gives
the only flat-bottomed, square-shouldered outline in the set.

**Why this motion.** Each bristle leans 7° from its root and stands back up, and the lean passes
left to right across the row, 0.25s apart. That is what silicone bristles do when something
glides across them: they bend from the base and recover, in sequence. The pad never moves. Tip
travel is 1.3 units, 2.2px. 2.8s loop.

**Construction at 40px.** Four bristles at x = 6, 10, 14, 18. Pitch 4 units leaves 2 units,
3.3px, of clear band between neighbours, which is why there are four and not five (five drops the
gap to 2.5px and the row starts to grey out on a 1x display). Bristles are 11 units long with
round tips. Pad is 18 × 5 with `rx` 2.5, a full capsule, 3 units (5px) clear inside. Each
bristle's pivot is its own root on the pad's top edge, so the root stays buried in the pad stroke
through the whole lean and no joint opens. Tightest gap between neighbouring bristle tips at any
point in the loop is given in section 6.

**Reduced motion.** Four straight upright bristles on the pad.

---

## 3. Grip: open hand, palm forward

```html
<svg class="tor-ic-grip" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path class="tor-ic-grip-finger" d="M3 11.5V9a1.75 1.75 0 0 1 3.5 0v2.5"/><path class="tor-ic-grip-finger" d="M6.5 11.5V6A1.75 1.75 0 0 1 10 6v5.5"/><path class="tor-ic-grip-finger" d="M10 11.5v-7a1.75 1.75 0 0 1 3.5 0v7"/><path class="tor-ic-grip-finger" d="M13.5 11.5V6A1.75 1.75 0 0 1 17 6v5.5"/><path d="M17 11.5V15l3.1-1.8a1.6 1.6 0 0 1 1.6 2.77C19.6 17.2 17.5 21.5 12.5 21.5H10a7 7 0 0 1-7-7v-3"/></svg>
```

```css
@media (prefers-reduced-motion: no-preference) {
  .tor-ic-grip-finger { transform-origin: 12px 11.5px; animation: tor-ic-grip 1.8s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate; }
  .tor-ic-grip-finger:nth-child(2) { animation-delay: 0.07s; }
  .tor-ic-grip-finger:nth-child(3) { animation-delay: 0.14s; }
  .tor-ic-grip-finger:nth-child(4) { animation-delay: 0.21s; }
  @keyframes tor-ic-grip { to { transform: scaleY(0.88); } }
}
```

**Why this silhouette.** Four fingers of different heights plus an angled thumb is the broadest,
most irregular outline of the four, and a hand is the most literal picture of "grip" there is.

**Why this motion.** The fingers shorten 12% toward the knuckle line and release, little finger
first, each 70ms after the last (MOTION.md's 60 to 80ms web stagger). Seen palm-on, a finger
curling toward you gets shorter, so foreshortening is what a gentle close looks like from this
angle. The palm and thumb hold still: the hand tightens, it does not wave. 3.6s loop. This
replaces the spec's suggested rotation, see 5.3.

**Construction at 40px.** Each finger is an open-bottomed arch 3.5 units wide with a radius-1.75
tip. Neighbours share a wall, so four fingers take 14 units and each keeps 1.5 units, 2.5px, of
clear interior. That is the tightest counter in the set and it held up in the DPR 1 render. Tip
heights are 7.25 / 4.25 / 2.75 / 4.25 (little, ring, middle, index), so the fingertips make an
arc, not a fence. All four arches end exactly on the knuckle line y = 11.5, which is also the
scale origin, so their feet do not move and stay joined to the palm. The palm is one path: index
wall, web, thumb, heel (radius 7), little-finger wall. The thumb is a 3.2-wide capsule leaving
the web at 60° from vertical. The angle is that wide so the two strokes at the web do not fuse
into a blob.

**Reduced motion.** The complete open hand, all four fingers at full length.

---

## 4. Touch: a feather, held in the air

```html
<svg class="tor-ic-touch" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><g class="tor-ic-touch-sway"><g transform="rotate(45 12 12)"><path d="M12 17.5l5.5-6v-3c0-4-2-8-5.5-10C8.5.5 6.5 4.5 6.5 8l3.1 2.6L7 12.4z"/><path d="M12 5v19"/></g></g></svg>
```

```css
@media (prefers-reduced-motion: no-preference) {
  .tor-ic-touch-sway { transform-origin: 12px -6px; animation: tor-ic-touch 2s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate; }
  @keyframes tor-ic-touch { to { transform: rotate(4deg); } }
}
```

**Why this silhouette.** The only diagonal in the set. Three things keep it a feather and not a
leaf: the quill runs well past the vane, the base of the vane is cut straight along the barb
direction instead of tapering, and one edge has a split.

**Why this motion.** The feather swings 4° about a point 18 units above its centre, outside the
icon. A pivot above the object makes it a hanging sway: it drifts sideways about 1.3 units (2px)
along a shallow arc and comes back to the same spot. It never travels downward and never leaves,
so it reads as suspended, not falling. It is the slowest loop of the four, 4.0s.

**Construction at 40px.** Drawn upright on whole and half units, then turned 45° by a plain
`rotate(45 12 12)` on an inner group. The CSS sway is on the outer group so the two transforms do
not overwrite each other. Vane is 11 wide and 19 long, the shaft sits 3.5 units (5.8px) clear of
each wall, and 6.5 units of quill show below the vane. The split is 3.1 units deep and opens at
about 65°, wide enough that the stroke does not fill it in. Nothing is drawn inside the vane:
barb lines there would be 1 to 2px apart at this size and would read as leaf veins.

**Reduced motion.** The whole feather at its drawn 45° angle, quill at lower left.

---

## 5. Open questions for Nadil

1. **COMPONENTS.md says these icons are static.** Section 5, Cards: "Benefit/hotspot cards:
   line-art icon 40px ink; hover: icon strokes draw? NO — keep static icons (bold thick line-art
   per Nadil), hover only card lift". CLAUDE.md makes COMPONENTS.md law. This spec asks for
   looping icons on benefit callouts. The line-art and weight rules are met; only the motion
   conflicts. Is this section an approved exception, and should COMPONENTS.md be amended to say
   so? I have not touched COMPONENTS.md. If the answer is "keep them static", the four SVGs still
   work as-is: drop the CSS blocks.
2. **Bristles is a brush head, not a bare row of strokes.** Same concept, different outline, for
   the reason given in section 2. If the plain row is preferred, replace the `<rect>` with
   `<path d="M3.5 15.5h17"/>`; the animation is unchanged.
3. **Grip curls by shortening, not by rotating.** The spec suggested a few degrees of rotation on
   the finger paths. The fingers share walls, so rotating any one of them opens a gap at the
   knuckle. Shortening keeps every joint closed. Side effect: at full curl the fingertip stroke
   thins from 2 to 1.76 units, above the 1.5 floor.
4. **Four loops at once, beside body copy.** Amplitudes are deliberately small (2px or less of
   travel each). If it still feels busy on the live page, the dials are the four `to { }` values:
   `scale(1.03, 0.95)`, `rotate(4deg)`, `scaleY(0.93)`, `rotate(2.5deg)` roughly halve everything.
5. **How the build picks an icon.** I recommend matching the block title and falling back to the
   current bullseye, not matching by position. A block that is renamed, reordered or added then
   shows a neutral mark instead of the wrong picture. Sketch, to go in both column loops where
   `{{ tor_ph }}` is printed today, with each SVG in its own `capture`:

   ```liquid
   {%- assign tor_key = block.settings.title | strip | downcase -%}
   {%- case tor_key -%}
     {%- when 'silicone' -%}{{ tor_ic_silicone }}
     {%- when 'bristles', 'picots' -%}{{ tor_ic_bristles }}
     {%- when 'grip', 'prise' -%}{{ tor_ic_grip }}
     {%- when 'touch', 'toucher' -%}{{ tor_ic_touch }}
     {%- else -%}{{ tor_ph }}
   {%- endcase -%}
   ```

   The French words are the research's unreviewed drafts (5.6). If the live fr-CA titles differ,
   French shoppers get the bullseye. What are the final French headings? I also assumed, without
   checking the store, that `block.settings.title` returns the translated string on `/fr`.
6. **The loops never pause.** They run for the life of the page, including off-screen, like the
   existing hotspot ping. Four 40px repaints are cheap, so I left it. If it should stop off-screen,
   the section's existing IntersectionObserver can toggle `animation-play-state`; that is a JS
   change for the build step, not included here.
7. **Schema help text.** The icon picker's info line says "Leave blank to show the placeholder
   mark". After the build that is only true for titles outside the four. Reword or leave?

---

## 6. What was checked, and what was not

Checked, in Chrome via Playwright, from the code blocks in this file:

- Rest pose and animated poses rendered and inspected at 40px (DPR 1 and 4) and at 240px.
- `prefers-reduced-motion: reduce`: zero running animations, computed `transform: none` on all
  ten animated elements.
- `no-preference`: ten animations per icon set, and every element's frame 0 equals its rest pose.
- Stroke geometry stays inside the 0 to 24 viewBox at every sampled point of the loop, so nothing
  clips against the 40px slot. Smallest margins: silicone 1.5, bristles 3.5, grip 0.54 (thumb
  tip, static), touch 0.69 units (quill end at full sway).
- Tightest clear gap between neighbouring bristle tips across the loop: 1.58 units, 2.6px
  (2 units at rest).

Honest limit on "crisp": a 24-unit grid at 40px is a 1.667 scale, so a 2-unit stroke is 3.33px
and no coordinate choice puts both of its edges on whole pixels. On a 1x display every stroke has
a full-ink core with a one-pixel soft edge; on 2x and up it is clean. That comes from the 24/40
spec itself, not from these paths.

Not checked:

- Safari and Firefox. The CSS uses `transform-origin` in user units on SVG elements, which is
  standard, but only Chrome was run.
- The icons inside the real section on the PDP (reveal transition, mobile row layout, sand band).
- `shopify theme check`, per the spec.
