# Dune full rollout + remove 34° slip-face diagram

Model: claude-opus-5-5 (default per D-012, no opt-in needed).

## Context
This is the 5th pass of the landform pipeline already run four times successfully in this
session (Carbon/scarp, Chalk/downs, Pumice/blown-cone done together; Clay/caprock,
Umber/badlands (was staircase), Sage/tree-line, Bay/iceberg done together). **Oat/dune is the
ONE exception**: it got real Higgsfield AI art generated and wired into its `tape-oat` strip
pattern (see `oat-dune-notes.md`), but — unlike every other landform — it was NEVER given the
"rollout cutout" step (`landform_cutout.py`'s alpha-mask method) that the other 7 landforms got.
So right now `#dune` still renders via the OLD crude hand-coded flat bezier `<g id="dune">` path
at every site except the tape strip. Nadil flagged this explicitly, twice, as still broken.

Raw B&W source is already generated and saved — **do not regenerate it**:
`assets/oat-dune-raw.svg` (same Higgsfield job as the tape strip art, job id
`459092b0-1e8e-49a6-9aa9-a010c611768e`, result_url in `oat-dune-notes.md`). Rasterize that at 2x
via headless Chrome (same method as every other cutout pass), same as `badlands_bw_raster_2x.png`
was produced from `badlands_test.svg` in the most recent (Umber) pass — read that pass's method
in `umber-badlands-notes.md` section 3 for the exact recipe (crop box, `landform_cutout.py`
reuse, mask wiring) and follow it precisely for dune.

## Target file
`/Users/nadilperera/Taurra/Website/shrine-work/mockups/identity-reference-v2/the-lull-earth-rebuild.html`

Before touching it, check no other process has it mid-edit (check mtime, check for a live
claude/caffeinate process on this file) — if something else is running, STOP and report.

## Step 1: build the dune alpha-mask cutout
1. Rasterize `assets/oat-dune-raw.svg` at 2x via headless Chrome → `assets/dune_bw_raster_2x.png`.
2. Grep the live HTML yourself for the current `<g id="dune">` definition and work out its
   natural aspect ratio (viewBox is `0 0 423.26 100`, i.e. ~4.2:1 — matches `oat-dune-notes.md`'s
   note that the dune mark is wide). Pick a crop box in the 2x raster whose aspect matches
   ~4.2:1 and shows the dune art clearly (check visually before finalizing — same judgment call
   made for every prior pass). The raw source already has crest-vs-centre framing options; the
   tape strip used a crest-band crop (see `oat-dune-notes.md` section "Resolution and framing")
   — try that same crop for the cutout first.
3. Use `assets/landform_cutout.py` (already has a `cutout()` function used for 7 other
   landforms) to build one alpha-mask PNG, same architecture as the others: alpha = 1 − t, white
   RGB, used as `<mask mask-type="alpha">` on a `<rect id="dune-art-{px}">`.
4. You likely only need ONE raster height tier (unlike caprock/staircase/treeline/iceberg which
   needed 2-3 tiers for different site sizes) — check actual rendered sizes of every `#dune`
   use-site first (listed below) and build however many tiers are actually needed for crisp
   rendering at each size, same rule as prior passes.

## Step 2: wire every use-site
There are 13 `<use href="#dune"/>` sites in the file currently (verified via grep before
writing this spec — re-verify yourself, the count may differ slightly by the time you run):
- The hero tissue-wrap/seal pattern (`<pattern id="wrap">`) — 3 uses, tiled, fill `#D9CCBA` on Oat.
- The Pumice-ground swatch example callout.
- The Oat `.sw` swatch card (`currentColor` via `style="color:var(--umber)"`).
- The construction/lockup panel (class `cons`) with 34° arc and labels — see Step 3, this
  whole panel's fate changes.
- The size ladder (4 `<svg class="lull">` at 160/64/32/16px width).
- A hang tag.
- The site headline's punctuation-stop glyph (class `lull stop`).
- The site band (class `lull on`), at the very end, the "lit" dune among pale forms.

For each: replace `<use href="#dune"/>` with `<use href="#dune-art-{px}"/>` pointing at the new
mask-backed rect, exactly like every other landform's rollout (`<use href="#caprock-art-150"/>`
etc. are the reference pattern — read `remaining-landforms-notes.md` section 3 for the exact
mechanics). Each site must keep inheriting its own `fill`/`currentColor` — do NOT bake in a
fixed color.

**The tissue-wrap pattern (`<pattern id="wrap">`) is a special case**: it currently uses 3
`<use href="#dune" y="30"/>` etc. at a SOLID fill (`#D9CCBA`), not `currentColor`. Confirm
whether the mask-cutout approach still works for a solid non-currentColor fill (it should — the
mask just needs a rect with that fill behind it, same as the Chalk seal's downs-in-Carbon cutout
already does). If it does not cleanly translate, flag it and keep the old flat path for ONLY
this one wrap-pattern site rather than guessing — but attempt the real mask first.

## Step 3: remove the "SLIP 34°" construction diagram
Nadil said this part ("43 degrees" in his shorthand — he means the 34° dune slip-face angle
construction diagram) is "not needed and does not relate anymore." Find the construction panel
(the one with x-height/baseline dashed lines, a wind arrow, and the 34° arc with labels
"Windward, one curve" / "Slip face, one line, at the angle sand stops sliding" — see
`the-lull-earth-rebuild-notes.md` row "R·R construction panel" for its exact description).

Remove the 34° angle annotation specifically (the arc, its degree label, and the related
callout text referencing the exact angle/geometry). Keep the panel's dune illustration itself
and its other labels (e.g. "Windward, one curve") if removing only the angle annotation leaves
a coherent panel — use judgment on whether the whole panel needs removing or just the degree
callout; if ambiguous, remove the full 34°-specific annotation layer and report exactly what you
removed vs kept so Nadil can correct if you read it wrong.

## What must NOT change
- Carbon, Chalk, Pumice, Clay, Umber(now Badlands), Sage, Bay — all already rolled out,
  byte-identical, do not touch their tape patterns or cutout masks.
- The Umber/Badlands fix from the prior pass (tape-umber pattern, m-staircase-330/174 masks,
  and the "Badlands" label text) — already correct, do not revert.
- All CSS, copy, layout, fonts outside what Step 3 explicitly asks you to remove.
- `animations_type` / license settings (not applicable here, hard rule regardless).

## Self-check requirement (mandatory)
Same rigor as every prior pass:
1. Render the full page at 1440px wide, headless Chrome, before and after.
2. Confirm page height is identical before/after EXCEPT for whatever height change Step 3's
   removal causes — measure and report that delta explicitly, don't just assert "unchanged."
3. Screenshot every one of the 8ish `#dune` use-sites post-fix; confirm each shows the real AI
   dune art (not the old flat path), correct color per context, no pixelation at real size.
4. `grep`/innerText check: zero remaining references to the removed 34°-angle copy in rendered
   body text (unless you deliberately kept some of it — then list exactly what and why).
5. Produce a pass/fail table like `remaining-landforms-notes.md` section 4, one row per site.

## Deliverables
- Patched `the-lull-earth-rebuild.html` (same file, in place), pre-change backup gz'd into
  `assets/` like every prior pass (`the-lull-earth-rebuild.pre-dune-rollout.html.gz`).
- Updated `assets/landform_cutout.py` with the dune source/shape added (extend, don't duplicate).
- New asset files: `assets/dune_bw_raster_2x.png`, `assets/lull-dune-alpha-{tiers}.png`.
- `dune-rollout-notes.md` next to the HTML file, same structure as `remaining-landforms-notes.md`:
  crop box/aspect used, every site's before/after, the self-check table, and an honest flags
  section (legibility at small sizes, the wrap-pattern special case outcome, exactly what was
  removed in Step 3).
