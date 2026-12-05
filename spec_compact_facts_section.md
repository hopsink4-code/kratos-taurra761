# Spec: Compress "The facts" section — it merged correctly but is NOT compact

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront,
served at /pages/redesign-preview). A prior pass (commits `6171dc5`, `246589b`) merged three
previously-separate sections (Specification table, Order-to-door timeline, Questions FAQ) into
one section, id `trp-lead-{{ section.id }}`, class `.trp-facts`, headed "Table 2 / The facts"
(~line 727-765). That merge is structurally correct — one `<table>`, three `<tbody>` row groups
(2.1 The object / 2.2 Order to door / 2.3 In use), no duplicate facts, hero jump-link intact.

## The actual problem (owner's own words)
**"The thing you made is not compact and takes up a lot of room."** Measured on the live page:
the merged section is **1700px tall** — essentially the same total footprint as the three old
separate sections stacked, just with shared markup. Merging the CONTENT into one section
accomplished nothing if the RESULT is just as tall as before. The owner's actual goal across this
whole multi-step task has been: fewer, denser, more compact sections — not "technically one
`<section>` tag wrapping the same amount of vertical space."

Root causes of the bloat (diagnose these yourself against the live file, don't just trust this
list — it's a starting point, not exhaustive):
- 19 total table rows, each with `padding:13px 15px` top+bottom on both `<th>` and `<td>`
  (~line 197 shared rule) — that is a LOT of rows for a "compact" section.
- Each of the 3 group headers (`.trp-facts-h th`) has `padding:45px 15px 12px` — 45px top padding
  BEFORE every group header, three times, is 135px of pure whitespace on its own.
- The overall `.trp-facts` wrapper has `padding:30px 0 81px` (~line 210) — 81px bottom padding.
- The "In use" question rows (2.3) now use full question text as the `<th>` plus a full paragraph
  answer as the `<td>` at 17px serif — these were FAQ accordion items in collapsed form before;
  now every answer is permanently expanded and full-height, which is a lot of vertical space for
  content that used to hide behind a click.

## The task
Make this section genuinely compact — meaningfully shorter than 1700px, not just "merged" on
paper. You have real design authority here; don't just shave padding numbers uniformly, actually
rethink what deserves full-row treatment vs. what can be denser. Consider, in no particular order
(pick what's actually best, this is not a checklist to apply all of):

- **Tighter row padding.** The current 13px/15px (~26-30px per row including both borders) is
  generous for a DENSE reference table. A spec/fact table can run tighter — e.g. 9-12px vertical
  padding — and still be legible. Steps of 3 only (theme quirk).
- **Smaller/tighter group-header gaps.** 45px before each header × 3 is 135px of the 1700px by
  itself. Consider a much smaller top gap (e.g. 24-27px) plus a stronger visual marker (rule
  weight, number treatment) to keep groups feeling distinct without the dead space.
- **Re-examine the 2.3 "In use" group specifically** — going from a collapsed accordion (4
  questions, only 1 open by default, each answer maybe 60px tall) to 4 always-expanded full rows
  at 17px serif question + full paragraph answer is probably the single biggest space increase
  versus the pre-merge state. Options: bring back a collapsible disclosure for just this group
  (keyboard-accessible, e.g. native `<details>`/`<summary>` INSIDE a `<td>`, or restyle so the
  row itself is a `<tr>` containing a `<details>`); or keep it as rows but materially shrink
  font-size/line-height/padding so 4 Q+A pairs take meaningfully less room; or reduce the group to
  shorter/trimmed answer copy. Your call — but this group is very likely where most of the actual
  fix needs to happen, not the 2.1/2.2 groups.
- **Column/layout change**, if you think it genuinely compacts the result better — e.g. moving
  some of the shorter object facts (Face, Back, Works with, In the box) into a denser 2-up grid
  INSIDE their own area instead of one-fact-per-row, while keeping the table format for the
  longer/paragraph-style facts (Order/Dispatch/Delivery/Returns, the questions). Only do this if
  it actually reads better AND is more compact — don't add complexity for its own sake.
- **The sticky photo plate column** (`.trp-sheet`/`.trp-spec-plate`, ~380px wide) currently rides
  beside the whole table and is `aspect-ratio:1/1` — if the table itself is now visually shorter,
  check whether the plate's forced square aspect-ratio now awkwardly dominates or leaves dead
  space beside a shorter table; adjust if it does (your call on how, as long as the image isn't
  stretched/distorted and nothing renders empty).

## What NOT to change
- Do not drop any real fact. Everything that survived the previous merge (all 2.1/2.2/2.3
  content) must still be present and readable — "compact" means denser typography/spacing, not
  deleted content. (Trimming genuinely redundant WORDING within an answer, if it shortens without
  losing the fact, is fine — e.g. tightening a sentence — but don't remove whole facts.)
- Do not touch the hero's jump-link target: the outer wrapper must keep
  `id="trp-lead-{{ section.id }}"` exactly as-is (grep `href="#trp-lead-{{ section.id }}"` around
  line 606 to confirm it still resolves after your edit).
- Do not touch any other section in this file — only `.trp-facts` and its specific CSS block
  (currently ~lines 210-219, plus the `.trp-facts`/`.trp-facts-q` additions from the last two
  commits). Do not touch `templates/*.json`, any other `.liquid` file, or
  `config/settings_data.json`.
- Do not revert to three separate sections. The single-section merge itself was correct and is
  not what's being asked to change — only its density/height.

## What's locked (brand LAW — do not deviate)
Reuse the EXACT existing CSS custom properties already declared in this file's `{% style %}`
block — do not redeclare or invent new ones: `--trp-chalk, --trp-oat, --trp-obsidian,
--trp-carbon, --trp-clay, --trp-umber, --trp-basalt, --trp-pumice, --trp-line / --trp-line-oat,
--trp-ease, --trp-serif, --trp-sans, --trp-mono, --trp-wrap / --trp-gut`. Read `DESIGN.md`,
`MOTION.md`, `COMPONENTS.md` in this same directory before writing any CSS — LAW for
palette/type/radii/motion, not advisory. NEVER a gradient (the pre-existing `.trp-spec-plate`
radial-gradient is fine to leave as-is; don't introduce a NEW one). NEVER a second accent color
alongside clay for interactive elements. Margin/padding values in steps of 3 only (Shrine Pro
theme quirk). Motion durations if you add any disclosure interaction: micro 150ms / standard
250ms, using `--trp-ease`, never linear.

## Technical constraints
- Stay inside the same section boundaries (same start/end position in the document, same outer
  `id`, same overall page position between "Compared" and "Reviews").
- Valid HTML — if you nest a `<details>` inside a `<td>` or restructure rows, make sure the table
  stays semantically valid and keyboard-accessible.
- No new external dependencies. Vanilla CSS + vanilla JS only, and only if genuinely needed (a
  `<details>`-based disclosure needs zero JS).
- The global `div:empty{display:none}` rule in this theme — don't introduce an empty-looking
  container.

## Verification (do this yourself before ending your turn)
1. **Measure the actual rendered height change.** You can't load a real browser in this
   environment, so instead: count/estimate the total vertical space from your CSS changes versus
   before (padding-per-row × row-count, header gaps, wrapper padding) and state the delta in your
   summary — e.g. "approximate row padding went from 26px to 18px × 19 rows = ~152px saved; group
   header gaps went from 45px×3 to 27px×3 = ~54px saved; the 2.3 group converted to a collapsed
   disclosure saves an estimated ~180px since only one row's answer shows at a time" — give real
   arithmetic, not just "it's more compact now."
2. `shopify theme check --path .` from the repo root — confirm your change adds ZERO new
   offenses vs. the pre-existing baseline (68 errors / 149 warnings as of the last verified run,
   but re-derive fresh with `git stash`/`git stash pop` rather than trusting that number blindly).
3. Grep `href="#trp-lead-{{ section.id }}"` and the id `trp-lead-{{ section.id }}` on the new
   section's wrapper — confirm both still exist and state the exact grep output.
4. Local-only commit (do NOT push, do NOT run any Shopify CLI push/deploy command) with a clear
   message referencing this spec file by name and a one-line summary of what got denser.
5. In your final summary, state plainly:
   - Exactly what you changed to reduce height, and your real arithmetic estimate of the total
     reduction (see point 1).
   - Whether you touched the 2.3 "In use" group's structure (disclosure vs. just tighter rows)
     and why.
   - Confirmation of the jump-link grep result.
   - Exact CSS variable names used for any new/changed color (no raw hex, no new gradient).
   - Any new or removed CSS class names.

Do not touch any other section in this file. Local commit only — the orchestrating agent
(@taurra-shop) will push to the live theme and do the real-browser height/visual verification
pass afterward (measuring actual rendered height, not just trusting your arithmetic estimate).
