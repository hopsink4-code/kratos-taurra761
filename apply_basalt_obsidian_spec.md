
# Apply Basalt + Obsidian colors ONLY — keep Tree line / Iceberg landform names and art unchanged

Model: claude-opus-5-5 (default per D-012, no opt-in needed).

## CORRECTION TO AN EARLIER VERSION OF THIS SPEC
An earlier version of this task told the device's landform names to be renamed (Tree line,
Iceberg replaced with new volcanic-rock landforms). Nadil explicitly overrode that: **"keep the
trees and iceberg though."** That earlier version was killed before it ran — nothing was renamed.
This is the correct, final instruction: **swap ONLY the two hex color values. Keep the landform
shapes, the landform names ("Tree line", "Iceberg"), and all existing artwork exactly as they
are.** Do not touch the device's naming or art in any way.

## Decision, confirmed by Nadil
Replace the two green palette slots with real volcanic-rock colors, exact values already
researched and approved — do not re-derive or adjust these hex values:

- **Sage `#A8B09D` → Basalt `#9B9D99`** (accent role: "cool counterweight to Clay")
- **Bay `#4E5A4B` → Obsidian `#201F22`** (signature role: "the one bolder colour, premium dark
  ground for seals/lids")

Source of the research and exact values: `mockups/color-research/sage-bay-round2.html`, pair 2
("Basalt & Obsidian"). This is a CONFIRMED decision on the COLOR only. Do not propose
alternatives, do not revert to the old Sage/Bay hex values anywhere.

## What stays EXACTLY as-is (do not touch)
- The landform name "Tree line" (currently paired with Sage) — keep this name, unchanged, now
  just recolored to use Basalt's hex instead of Sage's.
- The landform name "Iceberg" (currently paired with Bay) — keep this name, unchanged, now just
  recolored to use Obsidian's hex instead of Bay's.
- The actual SVG/artwork shapes for both landforms — the trees illustration and the
  iceberg/mountain illustration stay pixel-for-pixel the same shape. Only the fill/stroke color
  values change (old hex → new hex), nothing about the geometry.
- The six other palette colors: Carbon #1E1C1A, Chalk #F9F7F2, Pumice #9D988F, Oat #E8E0D4,
  Clay #B98B6F, Umber #6A5446 — completely unchanged.
- Every other landform (Scarp, Downs, Blown cone, Dune, Caprock, Badlands) — unchanged, not in
  scope for this task at all.

## What needs updating — three things, color values ONLY

### 1. `BRAND.md` (repo root) — the canonical identity file
Section 2 (WEBSITE COLORS table): replace the Sage and Bay rows with Basalt and Obsidian — new
name, new hex, same role/proportion columns, update "Meaning" to the real volcanic-rock sourcing
(cite `mockups/color-research/sage-bay-round2.html`). Section 5 (the landform device table): the
Sage/Tree-line and Bay/Iceberg rows keep "Tree line" and "Iceberg" as the landform names exactly
as-is — only update the "Ground" column's color name/hex from Sage/Bay to Basalt/Obsidian. Add
one line to the changelog noting this color swap, dated today, "approved by Nadil — colors only,
landform names and art explicitly kept unchanged per Nadil's instruction." Do not touch any
other section.

### 2. The landform device artwork — recolor only, in
`mockups/identity-reference-v2/the-lull-earth-rebuild.html`
Every location where Sage's hex (#A8B09D) or Bay's hex (#4E5A4B) currently appears as a fill,
stroke, background, or any other color value — in the hero figure, swatch cards, lockups,
avatars, tags, tape strips, site band, punctuation stops, wherever — replace that hex value with
Basalt (#9B9D99) or Obsidian (#201F22) respectively. The landform SHAPES (the tree-line
silhouette, the iceberg silhouette) must render identically to before; only the color underneath
changes. Any visible text that says "Sage" or "Bay" as a color-name label should update to
"Basalt" / "Obsidian", but any text that says "Tree line" or "Iceberg" as the landform name
should NOT change — leave that wording exactly as it is. Follow the same precedent as the
Umber/Badlands recolor already done this session (see `umber-badlands-notes.md` for the SVG
fill/stop-color recolor process) but WITHOUT the renaming step — this is recolor-only, the
opposite of a full identity swap.

### 3. `mockups/identity-reference-v2/run-a/run-a-notes.md`
Update the "Palette" table: replace the Sage and Bay rows with Basalt and Obsidian (hex, role,
meaning), landform column stays "Tree line" / "Iceberg" unchanged. Add a one-line note at the top
flagging this file is now superseded by `BRAND.md` for these two colors specifically.

## What must NOT happen
- Do not rename "Tree line" or "Iceberg" anywhere, in any file, as copy or as an internal id —
  Nadil explicitly said keep them.
- Do not change the landform artwork's geometry/shape — recolor only.
- Do not change any of the 6 unchanged colors' hex values anywhere.
- Do not touch `animations_type` / any live Shopify theme file — this is mockup/doc work only.
- Do not invent new hex values for Basalt/Obsidian — use exactly `#9B9D99` and `#201F22`.

## Self-check requirement
Before reporting done: grep the live `the-lull-earth-rebuild.html` yourself and confirm "Tree
line" and "Iceberg" still appear as visible copy exactly as before (same count as before this
task ran); confirm zero visible "Sage" or "Bay" remain as color-name labels; confirm `#9B9D99`
and `#201F22` now appear in both `BRAND.md` and the HTML file in place of the old hex values;
confirm the landform SVG path/shape data is byte-identical to before (only fill/stroke/background
color attributes changed) — diff the file against the pre-existing backup
(`the-lull-earth-rebuild.pre-umber-badlands.html.gz` or the current live file before your edit,
whichever is the right baseline) to prove no shapes moved; take a screenshot of the Tree-line and
Iceberg swatch cards and confirm they show the same tree/iceberg shapes, just in the new colors.
