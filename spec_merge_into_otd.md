# Spec: Merge "Specification" (Table 2) into "Order to door" (Fig. 3) — one section

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront,
served at /pages/redesign-preview). Isolated file: every selector/id/class is prefixed `trp-`,
every CSS rule scoped under `{{ s }}` (= `#shopify-section-{{ section.id }}`). A prior pass
already merged the old "Lead time + returns" and "Questions" (FAQ) sections into one section,
`<!-- 8 · ORDER TO DOOR + QUESTIONS -->` (~line 775-798, class `.trp-otd`, id
`trp-lead-{{ section.id }}` — kept on purpose, the hero's "Shipping and returns" link
(`href="#trp-lead-{{ section.id }}"`, ~line 626) targets it, do not rename without also updating
that link).

## The problem (owner's own words, repeated: "these sections are similar and could just be one")
Immediately BEFORE that already-merged section sits `<!-- 7 · SPECIFICATION -->` (~line 746-773,
class `.trp-spec`, id `trp-spec-{{ section.id }}`): a product spec `<table>` (Name, Material,
Height × width, Face, Back, Finishes, Care, Works with, In the box, Returns, Lead time) plus a
sticky product-photo plate on the right.

The owner is right that these two adjacent sections restate the SAME facts in two different
formats, one section apart:
- Spec table's `Returns` row: "30 days. Full refund on return, free return shipping, no
  restocking fee." — this is the exact same fact as the Order-to-door Returns timeline step.
- Spec table's `Lead time` row: "Dispatch 1–3 business days. Canada 10–20, US 8–15 business days
  in transit." — this is the exact same fact as the Order-to-door Dispatch + Delivery timeline
  steps, just compressed into one table row.

That is real content duplication across two adjacent sections, not just a visual-layout
coincidence (same complaint pattern as the previous merge).

## The task
Merge section 7 (Specification) and section 8 (Order to door) into ONE section that:
- Covers every real fact from both: product identity/material/dimensions/face/back/finishes/care/
  works-with/in-the-box (from the spec table) AND the order→dispatch→delivery→returns timeline
  AND the four in-use FAQ questions (firm / lather / clean / lifespan) that are already part of
  section 8.
- States the Returns fact ONCE and the Dispatch/Delivery/lead-time facts ONCE — not once in a
  table row and again in a timeline step. Decide which format (table row vs. timeline step) is
  the better home for each and drop the other. Your call, state your reasoning.
- Keeps the sticky product-photo plate (the `.trp-spec-plate` image + caption) somewhere
  sensible in the new combined section — it's a real asset, don't drop it.
- Is a genuine redesign of the information architecture, not a mechanical stack of "table on top,
  timeline below." If you catch yourself just copy-pasting both blocks under one shared heading
  and only deleting the two duplicate table rows, stop and actually redesign the hierarchy (see
  "What's open").

## What's open (your call — use real design judgment)
- One single section head (one Fig/Table number, one kicker, one headline) instead of two
  ("Table 2 / Specification" + "Fig. 3 / Order to door"). Pick whichever numbering style (Table N
  or Fig. N) fits better, or keep both if you have a reason (e.g. "Table 2" for the spec rows,
  used as a sub-label within one section) — your call, just don't leave two conflicting headlines.
- Where the timeline (Order/Dispatch/Delivery/Returns) and the FAQ accordion sit relative to the
  product spec table and photo — could be: spec table + photo as the top half, timeline as a
  connecting strip, FAQ below; or the timeline becomes a few extra rows IN the same table/list
  format as the spec rows so there's only ONE visual system instead of three (table + timeline +
  accordion) — this is probably the strongest option since it directly removes the exact
  grid-mismatch problem already flagged (spec table is a 2-col key/value list, old timeline was a
  4-col grid, FAQ was a 2-col accordion — three different grid systems in adjacent sections). If
  you go this route, the timeline's 4 steps could become 4 more table rows (or a nested small list
  within one row) in the SAME key/value table design as the spec facts, and the FAQ could become
  either more table rows (Q as `<th>`, A as `<td>`) or stay an accordion appended below the table
  — try to keep it to the fewest number of distinct visual systems (ideally one: the table).
  State which you chose and why.
- Kicker/label text, exact headline wording — your call.
- Whether the photo plate moves to float beside the table (as now) or relocates — your call, as
  long as it's still present and not orphaned/empty-looking.

## What's locked (brand LAW — do not deviate)
Reuse the EXACT existing CSS custom properties already declared in this file's `{% style %}`
block — do not redeclare or invent new ones:
```
--trp-chalk, --trp-oat, --trp-obsidian, --trp-carbon, --trp-clay, --trp-umber, --trp-basalt,
--trp-pumice, --trp-line / --trp-line-oat, --trp-ease, --trp-serif ('Newsreader'...),
--trp-sans ('Hanken Grotesk'...), --trp-mono ('DM Mono'...), --trp-wrap / --trp-gut
```
Read `DESIGN.md`, `MOTION.md`, `COMPONENTS.md` in this same directory before writing any CSS —
LAW for palette/type/radii/motion, not advisory. NEVER a gradient (note: the EXISTING
`.trp-spec-plate` rule at line 207 already has a `radial-gradient` on the photo plate background
— that one is pre-existing and out of scope for this task, leave it as-is unless your new layout
removes that element entirely; just don't introduce any NEW gradient). NEVER a second accent
color alongside clay for interactive elements. Durations: micro 150ms / standard 250ms / scene
400ms, `--trp-ease`, never linear.

Reuse existing conventions already in this file rather than inventing new ones:
- `.trp-sec` wrapper + `.trp-wrap` inner container.
- `.trp-sec-head` grid pattern (200px label column + content) for the section's own head.
- The existing `table`/`th`/`td` CSS already defined for `.trp-root table`/`th`/`td` (~lines
  196-199) if you keep or extend the table — reuse those rules, don't redeclare table styling.
- The `trp-mono` kicker style, the `+`/`-` details-marker CSS trick already used in `.trp-otd-qs`
  if you keep an accordion.
- `{{ trp_title }}`, `{{ trp_finishes }}`, `{{ trp_name }}`, `{{ trp_two_cents }}`,
  `{{ trp_each_cents }}`, `{{ img_cut }}` Liquid variables are already assigned near the top of
  this file in the big `{%- liquid ... -%}` block — reuse them, don't recompute/hardcode.

## Shrine Pro theme quirks (apply if relevant)
- margin/padding values in steps of 3.
- grep `@media (max-width:980px)` (~line 288-300) for this file's existing responsive collapse
  pattern for multi-column `trp-*` grids — add your new section's grid class(es) to that SAME
  shared selector list rather than writing a new breakpoint block.
- New CSS class names stay `trp-` prefixed, short (~25 chars), consistent with the rest of the
  file.

## Anti-generic checklist (self-check before finishing)
1. Real type-weight hierarchy — serif headline gets display weight, body/labels stay 400.
2. No stock vocabulary ("Learn more →", generic pill eyebrows, arrow-in-circle buttons unless
   already this file's formula elsewhere).
3. If an accordion survives, its open/close treatment should be considered, not default-browser.
4. The result must read as ONE designed section, not "table block directly above timeline block
   directly above FAQ block" — if you're just trimming 2 duplicate rows and stacking the rest,
   stop and actually unify the grid system per "What's open" above.

## Technical constraints
- Replace BOTH old sections' markup AND their scoped CSS (inside `{% style %}...{% endstyle %}`)
  with the new combined section. Remove now-dead CSS rules entirely (don't leave orphaned rules
  behind) — but see the note above about `.trp-spec-plate`'s pre-existing gradient: only remove
  that rule if you actually remove the element it styles, otherwise leave it untouched.
- Occupies the SAME document position: starts where section 7 (Specification) currently starts
  (right after whatever precedes it — check what's directly above line 746 — "Compared", Table 1),
  ends where section 8 (Order to door) currently ends, right before `<!-- 9a · REVIEWS -->`
  (~line 800). Section 9a and everything before section 7 / after section 8 is untouched.
- **CRITICAL:** the id `trp-lead-{{ section.id }}` is the target of an existing on-page link
  (`href="#trp-lead-{{ section.id }}"` in the hero, ~line 626, text "Shipping and returns"). Your
  new combined section's outer wrapper MUST keep an element with this exact id (or you must also
  update that hero link to point at wherever the id moves to — your call, but do one or the
  other, don't silently break that jump-link).
- Update/remove the stale `<!-- 7 · SPECIFICATION -->` and `<!-- 8 · ORDER TO DOOR + QUESTIONS...
  -->` comments with one clear comment for the new combined section.
- If your new structure needs a nested small sub-list inside a table cell (e.g. for the 4
  timeline steps as one "Lead time" row's content), valid HTML only — no `<table>` inside `<td>`
  is required, a `<ul>`/definition list inside the cell is fine.
- Any `<div>` you introduce must not render fully empty (global `div:empty{display:none}` rule in
  this theme) — only matters if you add a placeholder-style empty container.
- Preserve keyboard accessibility for the FAQ (same standard as before).
- No new external dependencies. Vanilla CSS + vanilla JS only, and only if genuinely needed.

## Verification (do this yourself before ending your turn)
1. `shopify theme check --path .` from the repo root — confirm your change adds ZERO new
   offenses vs. the pre-existing baseline. Re-derive the baseline fresh (`git stash`, run, note
   totals, `git stash pop`, re-run, diff) — don't trust a hardcoded number.
2. Grep the hero's "Shipping and returns" link target and confirm the id it points to still
   exists somewhere in the file after your edit — state the exact grep result in your summary.
3. Local-only commit (do NOT push, do NOT run any Shopify CLI push/deploy command) with a clear
   message referencing this spec file by name.
4. In your final summary, state plainly:
   - The exact new structure you chose (which "What's open" option, or your own) and why.
   - Confirmation every real fact from both old sections survived somewhere in the new one
     (list them and where each landed), and what was deliberately dropped as true duplication
     (Returns said once, Dispatch/Delivery/lead-time said once) and in which format you kept it.
   - Confirmation the `trp-lead-{{ section.id }}` id (or its replacement, if you moved it and
     updated the hero link) still resolves — exact grep output.
   - Which anti-generic checklist items you specifically addressed.
   - Exact CSS variable names used for every color (grep-verifiable, no raw hex/gradient
     introduced — except the pre-existing `.trp-spec-plate` gradient if you kept that element).
   - New CSS class name(s), and confirmation the old `.trp-spec`/`.trp-otd`-specific rules that no
     longer apply were removed (grep counts for any truly dead selector, stated explicitly).

Do not touch any other section in this file. Do not touch `templates/*.json`, any other
`.liquid` file, or `config/settings_data.json`. Local commit only — the orchestrating agent
(@taurra-shop) will push to the live theme and do the real-browser verification pass afterward.
