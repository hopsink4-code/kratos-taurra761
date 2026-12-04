# Apply the approved AI-generated landform art everywhere the old shapes are used

Model: claude-opus-5-5 (default per D-012, no opt-in needed).

## Context
Three landform shapes — `#scarp` (Carbon), `#downs` (Chalk), `#cone` (Pumice) — were originally drawn as flat code-generated SVG `<path>` defs (see `<defs>` near line ~110-120 of the target file). Those three have now been replaced with real AI-generated (Higgsfield) woodcut-style artwork, recolored per-strip, ONLY inside the "04 / Sketch B" tape-strip section (the `.tapes` list). That fix is done, verified, and must not be touched or regressed.

**The problem Nadil just flagged:** the SAME three shape IDs (`#scarp`, `#downs`, `#cone`) are referenced via `<use href="#scarp"/>` etc. in several OTHER places on the same page, and those still show the old flat vector shapes — they look inconsistent with the new tape strips now that those have real illustrated texture. Nadil wants the same AI artwork applied everywhere, not just the tape strips.

## Target file
`/Users/nadilperera/Taurra/Website/shrine-work/mockups/identity-reference-v2/the-lull-earth-rebuild.html`

## Every current usage of #scarp / #downs / #cone (grep this yourself to confirm, this list may drift)
1. Line ~147-151: color-swatch row, `<g fill="#B98B6F" ...><use href="#scarp"/></g>` (and downs, cone) — small inline icons, each with an explicit solid fill color per swatch.
2. Line ~223-225: the "Carbon/Chalk/Pumice" swatch cards (`.sw`), each `<svg class="lull"><use href="#X"/></svg>` with `style="color:var(--clay|--carbon|--chalk)"` — these use `currentColor`/fill inheritance, so the shape fills with whatever `color:` is set.
3. Line ~240: inline "lull" punctuation mark next to text — `<use href="#downs"/>` with `style="color:var(--carbon)"`.
4. Line ~281: inside the logo lockup card, small `<use href="#downs"/>` icon.
5. Line ~300: the "seal" circular badge in the 04a mark/lockup section — `<use href="#downs"/>`.
6. Line ~323: another inline punctuation mark usage — `<use href="#downs"/>`.
7. Line ~328-329: two "tag" application mockups — `<use href="#scarp"/>` and `<use href="#downs"/>`.
8. Line ~343: a surfaces/table row showing `#cone`, `#dune`, `#caprock`, `#staircase` side by side — only the `#cone` instance is in scope here (dune/caprock/staircase are different landforms not yet AI-generated, leave those as-is for now).

## Already-built assets to reuse (do NOT regenerate, do NOT re-run Higgsfield)
From the tape-strip fix, in `mockups/identity-reference-v2/assets/`:
- `tape-carbon-recolor.svg` (scarp art, recolored ink→Clay #B98B6F / paper→Carbon #1E1C1A) + `tape-carbon-3x.png` (rasterized, 3x retina)
- `tape-chalk-recolor.svg` (downs art, ink→Carbon #1E1C1A / paper→Chalk #F9F7F2) + `tape-chalk-3x.png`
- `tape-pumice-native.png` (cone/volcano art, ink→Chalk #F9F7F2 / paper→Pumice #9D988F)
- The recolor script `assets/tape_recolor.py` — read it to understand the luminance-preserving remap method (ink colour ↔ paper colour swap), reuse this exact method/script for new color variants.

## What you need to build
Each of the 8 usage sites above needs the SAME artwork (scarp/downs/cone) but recolored for ITS OWN specific context color, because they don't all use the same color pair as the tape strips:
- Where a site sets an explicit solid fill (`fill="#B98B6F"` or `style="color:var(--X)"` used as a single flat color, no two-tone background), you need a SINGLE-COLOR silhouette version of the art (the ink shape only, on transparent background, in that one target color) — not the two-tone ink/paper recolor used for the tape strips, since these contexts render on arbitrary backgrounds (dark tag, light card, etc.) and need to behave like a transparent-background icon, same as the current flat vector `<use>` behaves.
  - Use the SAME source art (the approved Higgsfield images), but produce a one-color (plus alpha) cutout: anything that was "ink" in the original becomes solid in the target color at full/partial opacity matching its original tone (to preserve the hatching/shading read), anything that was "paper" becomes fully transparent. This is different math from the tape fix (which mapped paper→a solid background color) — here paper→alpha 0.
  - Write a new small script (reuse logic from `tape_recolor.py`) for this transparent-silhouette variant, output as PNG with alpha channel (or SVG with fill-opacity if going through the SVG sources for scarp/downs).
- For the two-tone contexts that already exist among the 8 sites (if any truly need a solid background box, e.g. the seal badge sits on a solid chalk circle) — check each site's actual rendering context before deciding single-color-transparent vs two-tone; most of these sites are small icons on top of an already-colored background (card, badge, tag) so transparent single-color is very likely correct for ALL 8. Confirm this visually as you go.
- Swap each `<use href="#scarp|#downs|#cone"/>` for an `<image>` reference to the correct new asset, sized/positioned to match the existing viewBox/transform as closely as possible so layout doesn't shift. Keep every surrounding element, size, position, and the rest of the page exactly as it is — this is strictly an art-swap task, not a redesign.

## What must NOT change
- The Sketch B tape-strip section — already fixed and verified, do not touch.
- Dune/caprock/staircase/treeline/iceberg shapes and the remaining 5 tape strips — still old code-drawn vector, intentionally out of scope (Oat/Dune AI generation is a separate in-flight task, do not collide with it — check git/file timestamps before editing, and if another process is actively mid-edit on this file, STOP and report rather than racing it).
- `animations_type` / license settings (not applicable here, but a hard rule regardless).
- Layout, copy, fonts, any other section.

## Self-check requirement (mandatory)
Render the full page, screenshot each of the 8 (or 7, excluding Sketch B) sites listed above at real size, and confirm per-site:
1. The AI-illustrated art is showing (not the old flat vector shape).
2. The color is correct for that context (matches what the old flat shape's color used to be).
3. No pixelation/blockiness even at small icon sizes — if a site is very small (e.g. 13px icons), downscale the source cleanly rather than showing a blurry/pixelated crop.
4. Layout is unchanged — nothing shifted position or size versus the before-state.
Log all findings (pass/fail per site, with before/after crops saved) in a notes file.

## Deliverables
- Patched `the-lull-earth-rebuild.html` (same file, in place).
- New recolor/cutout script(s) in `assets/` (reusing `tape_recolor.py` logic).
- New per-context asset files in `assets/`.
- `landform-rollout-notes.md` next to the HTML file: list every site touched, the method used, and the self-check table.
