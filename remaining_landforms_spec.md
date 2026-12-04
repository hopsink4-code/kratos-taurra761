# Remaining 4 landforms: Higgsfield art, recolor, and full rollout

Model: claude-opus-5-5 (default per D-012, no opt-in needed).

## Context
This is the 3rd pass of a proven pipeline already run twice successfully in this session:
1. Carbon/scarp, Chalk/downs, Pumice/blown-cone, Oat/dune were each: generated via Higgsfield (`ideogram_vector`, operation generate), recolored via `tape_recolor.py`'s luminance-preserving ink/paper remap, wired into their `tape-*` pattern in the "04 / Sketch B" section, AND rolled out to every other place on the page using a transparent-alpha-mask cutout (`landform_cutout.py`) so the art inherits `currentColor`/`fill` per site.

This task does the SAME two steps, combined into one pass, for the remaining 4: **Clay/Caprock, Umber/Staircase, Sage/Tree-line, Bay/Iceberg.**

## Target file
`/Users/nadilperera/Taurra/Website/shrine-work/mockups/identity-reference-v2/the-lull-earth-rebuild.html`

Before touching it, check no other process has it mid-edit (check mtime, check for a live claude/caffeinate process on this file) — if something else is running, STOP and report rather than racing it.

## CSS vars to confirm (do not hardcode blindly — read them from the live file)
`--clay`, `--umber`, `--sage`, `--bay`, `--carbon`, `--chalk`, `--oat` — confirm current hex values in the `<style>` block before using them.

## Step 1: generate + recolor each tape strip (reuse `tape_recolor.py`)
For each of the 4, generate via Higgsfield `ideogram_vector`, quality high, aspect 16:9, strictly black and white, "engraved woodcut print style... tileable edge to edge" (match the established prompt pattern from the 4 already-done landforms — read `oat-dune-notes.md` and `tape-recolor-notes.md` in `mockups/identity-reference-v2/` for the exact pattern that worked). Write a clear, specific prompt per landform:

- **Clay / Caprock**: flat-topped mesa/rock-tower formations, steep vertical sides, varying width/height, rhythmic repeat, rock-strata hatching.
- **Umber / Staircase**: stepped rock terraces, clear angular ascending/descending steps, hatching on risers/treads.
- **Sage / Tree line**: varied conifer/evergreen tree silhouettes forming a horizon line, rhythmic repeat, hatching/texture on canopy and trunks.
- **Bay / Iceberg**: rounded floating iceberg shapes (above-water tip + larger submerged mass suggestion), varying sizes, hatching showing ice texture/facets.

Recolor pairs (confirm against live CSS first):
- Clay/Caprock: ink → `--carbon`, paper → `--clay`
- Umber/Staircase: ink → `--clay`, paper → `--umber`
- Sage/Tree-line: ink → `--bay`, paper → `--sage`
- Bay/Iceberg: ink → `--oat`, paper → `--bay`

Reuse `assets/tape_recolor.py` exactly as done for Oat (add new named pairs the same way Oat/Umber was added, with the same endpoint assert pattern). Rasterize/crop/downsample to 3x the strip's real CSS size (713.4 × 46px at 1440 width), same method as the 4 prior strips. Pick whichever crop band (centre vs. crest/skyline) actually reads correctly as that landform — check visually before finalizing, same judgment call made for Oat (which needed a crest-band crop instead of centre).

Wire each into its `tape-caprock`→`tape-clay`, `tape-staircase`→`tape-umber`, `tape-treeline`→`tape-sage`, `tape-iceberg`→`tape-bay` pattern def (confirm the actual pattern IDs in the file — they may be named `tape-clay`/`tape-umber`/`tape-sage`/`tape-bay` per the established naming convention, verify before editing).

## Step 2: roll out each to every other usage on the page
Grep the file yourself for every `<use href="#caprock"/>`, `<use href="#staircase"/>`, `<use href="#treeline"/>`, `<use href="#iceberg"/>` — there are usages in: the small swatch-row icons (explicit solid fill), the 4 swatch cards (currentColor via `style="color:var(--X)"`), the logo lockup/avatar row, and 3 tag mockups, plus a surfaces/table row near the bottom. Build the same transparent-alpha-mask cutout (`landform_cutout.py`, reuse and extend — add the 4 new source images the same way scarp/downs/cone were added) so each site inherits its own correct color via CSS, exactly like the first rollout. Do NOT regenerate separate per-color PNGs — one alpha cutout per landform, reused everywhere via mask + `<use>`, same architecture as before.

## What must NOT change
- Carbon, Chalk, Pumice, Oat — already done in prior passes, byte-identical, do not touch.
- All CSS, copy, fonts, layout, other sections.
- `animations_type` / license settings (not applicable here, hard rule regardless).

## Self-check requirement (mandatory)
Same rigor as the first two passes:
1. Render the full page, screenshot each of the 4 tape strips + every rollout site.
2. Confirm: real AI art showing (not old flat vector), correct color per context, no pixelation at real size, layout unchanged (measure before/after).
3. Produce a table like the prior two notes files, one row per site, pass/fail.
4. Flag any legibility issues at very small sizes (like the 7.4px punctuation mark caveat from the first rollout) honestly rather than hiding them.

## Deliverables
- Patched `the-lull-earth-rebuild.html` (same file, in place), with a pre-change backup gz'd into `assets/` like the prior passes.
- Updated `assets/tape_recolor.py` and `assets/landform_cutout.py` with the 4 new pairs/sources added (not separate new scripts — extend the existing ones, consistent with how Oat extended the script for the first 3).
- New asset files per landform (recolored tape SVG/PNG + alpha-cutout PNG), named consistently with the existing `tape-X-recolor.svg` / `tape-X-3x.png` / `lull-X-alpha-NNN.png` conventions.
- `remaining-landforms-notes.md` next to the HTML file: exact prompts used, Higgsfield job IDs/result_urls, recolor mappings, and the full self-check table (all sites, all 4 landforms).
