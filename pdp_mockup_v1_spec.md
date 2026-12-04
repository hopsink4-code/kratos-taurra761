# Build spec: PDP mockup v1 — "The Polish" on the confirmed brand system

## Context (read first, in this order)

1. `BRAND.md` (repo root) — this is the canonical, CONFIRMED identity file. Read it in full.
2. `mockups/redesign_concept_a_r2.html` — the approved STRUCTURAL reference ("Concept A, Bench,
   revision 2"). Read it in full. This file was built and approved for its composition,
   information architecture and honesty discipline BEFORE `BRAND.md` existed, so it is currently
   skinned in a palette/type system (`BRAND.md` calls this the "Bench" proposal) that `BRAND.md`
   has since explicitly RETIRED. Your job is a re-skin + targeted structural adaptation, not a
   clone and not a from-scratch redesign.
3. `full_brand_and_pdp_redesign_research.md` — the research behind Concept A. Read section 1
   (executive summary) and section 4 onward (the three concepts) for the reasoning you are
   carrying forward. You do not need to re-read the full cross-category table in depth.

## What this is

A new, standalone mockup file: `mockups/product_page_mockup_v1.html`. A local HTML/CSS/vanilla-JS
file, same pattern as `redesign_concept_a_r2.html` — opens via `file://` in Chrome, no build step,
no backend. Do NOT edit `redesign_concept_a_r2.html` in place — it stays as the historical
reviewed artifact. Do NOT touch the live Shopify theme, any `.liquid` file, or anything under
`templates/`/`sections/`/`snippets/` — this is a design mockup only.

## KEEP from Concept A r2 (the approved structure, philosophy and content logic)

- Overall information architecture and section order: utility bar → header → hero (image plate +
  sticky buy column) → statement band → anatomy/drawing section → proof rows (one claim, one
  image, per material fact) → use/expectations section → spec table → lead-time/shipping section
  → Q&A accordion → reviews (the honest "all reviews, including the 3-star" wall pattern, rating
  distribution bars, filter chips) → newsletter join band → footer → sticky mobile add-to-cart bar.
- The buy-box discipline Nadil already approved: price shown once, no strike-through, one
  sentence under the CTA with a real delivery date range and the real return terms, no icon trust
  row, no star row, no countdown, no stock-percentage bar, no "selling fast" language. Quantity
  picker: "One" / "Two" with the real saving stated once in plain words.
  CA$24.99 single, CA$37.49 for two (CA$18.75 each, saves CA$12.49 vs. two singles).
- The anatomy/drawing section (exploded line drawing with lettered callouts to a parts list) —
  this is a strong, ownable device from the research and should survive, redrawn in the new ink
  color, not Signal blue.
- The "proof rows" pattern: one real material fact + one image per row, not a benefit-icon grid.
- The honest reviews wall: rating distribution bars, filter chips, 3-star included and not hidden,
  no fabricated "Verified buyer" labels on reviews that didn't originate from a real taurra.store
  order (see `BRAND.md` section 7 honesty rules — no fake review counts, no unproven superlatives).
- The real copy voice already written for this concept (plain, confident, slightly technical,
  no exclamation marks — matches `BRAND.md`'s quiet-premium voice rule exactly, keep it almost
  verbatim where it does not reference retired identity elements).
- The AI-generated-placeholder image tagging convention (`.tag-ai` badge on the one placeholder
  lifestyle shot) — keep this, it is honest disclosure practice already proven in this file.

## REPLACE — the retired identity system → the confirmed one

`BRAND.md` section 2 explicitly retires the "Bench" palette (Bench/Plate/Scribe/Graphite/Carbon/
**Signal `#1C3FD1`**/Mist) and the Archivo + Geist Mono type pairing that `redesign_concept_a_r2.html`
currently uses. Replace every trace of these with the CONFIRMED system from `BRAND.md`:

**Palette** (BRAND.md section 2 — read the full table, use the exact roles/proportions given):
- Chalk `#F9F7F2` — ground/paper (replaces Bench/Plate's white-ish role)
- Oat `#E8E0D4` — everyday warm ground (replaces nothing directly; use for warmer sections,
  e.g. the statement band or a secondary ground, instead of flat white — this is new warmth
  Concept A was criticized for lacking)
- Obsidian `#201F22` — the one bolder signature color, premium dark ground. THIS replaces
  Signal blue's role as "the one color that gets a full surface" (the statement band, the CTA
  button background, the sticky-bar accent) — but used as a dark near-black ground, not a
  saturated blue. Do not reach for blue anywhere.
- Clay `#B98B6F` — fixed wordmark color, used sparingly as an accent/underline color, never as
  a large surface
- Carbon `#1E1C1A` — warm near-black ink for body text and the deepest ground (replaces Carbon's
  role in Concept A almost 1:1, just a warmer value — do not use pure black anywhere, matches
  Concept A's own existing "no pure black" instinct)
- Basalt `#9B9D99` — cool support/accent
- Umber `#6A5446` — depth support tone for Clay
- Pumice `#9D988F` — grey pairing with Chalk, for hairlines/captions/quiet type (replaces
  Scribe's role)

**Type** (BRAND.md section 4): Newsreader (300/400 + italic) for names/display/headlines —
replaces Archivo's display role, and specifically use the light italic somewhere for the quiet-
premium tone Concept A currently lacks (e.g. the tagline under the product name, or the statement
band headline). Hanken Grotesk (400/500/600) for body/interface/labels/prices — replaces
Archivo's body role. DM Mono (400/500) for notation only — part labels, construction notes, color
codes — replaces Geist Mono's role almost 1:1, this swap is closest to drop-in.

**Naming / numbering**: `BRAND.md` section 6 explicitly says "The Polish | Body Scrubber" is the
correct live naming pattern and explicitly rejects "TR-01 part numbers (the retired Bench
proposal)". REMOVE every "TR-01" reference, every "Part TR-01" label, every "Plate 01" /
engineering-catalog-number affectation tied to that retired numbering scheme. Keep the plain
product name "The Polish" and the subtitle "Silicone body scrubber" / "Body Scrubber" — that part
is already correct and confirmed live.

**Product finish/color registry**: `BRAND.md` section 3 flags an OPEN, unresolved conflict
between two finish-naming registries. Use Registry A (Pink, Gray, Black) — these are the real,
currently live, currently photographed finishes; do not invent or guess at Sand/Clay/Sienna or
Bone/Mist/Onyx variant names, those are placeholders/unreleased per BRAND.md. Finish swatches
should be labeled plainly: Pink, Gray, Black.

**The landform signature device** (BRAND.md section 5): work the device in as a quiet, genuine
brand signature touch — NOT a redesign of the whole page around it, Concept A's object-led
structure stays dominant. Concrete, scoped places to use it:
- The dune (the confirmed brand mark, on Oat ground) as a small static mark near the header
  wordmark or in the footer, the way a understated brand mark would sit on a premium catalog page
  — small, quiet, not a hero element.
  If you cannot source or redraw the actual dune artwork in this pass, it is fine to note that in
  your final report and leave a clearly-labeled placeholder rather than inventing new landform art
  from scratch — do NOT hand-draw a new landform silhouette (that violates the house rule that
  illustrative shapes get AI-generated first, never hand-coded).
- Optionally, one section divider or the spec-table header could use a single landform/ink pairing
  (e.g. Obsidian ground + Iceberg landform, or Basalt ground + Tree line) as a quiet textural
  band — only if it reads as premium restraint, not decoration for its own sake. If it does not
  look right, leave it out and say so rather than forcing it in.

## Governance constraints (do not violate these)

- No exclamation marks in copy (BRAND.md section 7).
- No fake review counts, no artificial urgency, no stock-percentage claims, no unproven
  superlatives (BRAND.md section 7 / section 8 "Voice").
- No strike-through pricing, no countdown timer, no "selling fast" language — Concept A already
  avoids these, keep it that way.
- Do not touch `config/settings_data.json` or any live theme file — this is a standalone mockup
  HTML file only, nothing to do with the live Shopify theme in this pass.
- Keep the AI-placeholder tagging convention for any non-real/non-sourced imagery.

## Self-check before you finish (do all of these, report the results)

1. Grep the finished file, case-insensitive, for every one of: `1C3FD1` (Signal blue), `TR-01`,
   `TR01`, `Archivo`, `Geist Mono`, `Bench`, `Signal`, `Scribe`, `Plate 01`. Expected: zero matches
   for all of them (a CSS class literally named `.plate` for the product image stage is fine to
   keep as a class name — that's about the Signal/Bench COLOR TOKEN and TR-01 NUMBERING SYSTEM
   specifically, not every word that happens to overlap).
2. Grep for the new palette hexes (`F9F7F2`, `E8E0D4`, `201F22`, `B98B6F`, `1E1C1A`, `9B9D99`,
   `6A5446`, `9D988F`) and the new font families (`Newsreader`, `Hanken Grotesk`, `DM Mono`) —
   expected: all present and used as the actual `:root` custom properties / font-family values,
   not just mentioned in a comment.
3. Confirm the finish swatches say Pink / Gray / Black, not any other names.
4. Confirm no exclamation marks anywhere in visible copy.
5. Open the file in headless Chrome (or however you can render it), screenshot the hero section
   and the statement band, and visually confirm: no blue anywhere, warm paper/stone tones
   (Chalk/Oat) instead of Concept A's cool grey "Bench" ground, Obsidian used as the one bold dark
   surface instead of blue.
6. Report the actual rendered font names via `getComputedStyle` (not just CSS source) for the h1,
   a body paragraph, and a mono label, confirming Newsreader / Hanken Grotesk / DM Mono are
   genuinely loaded and applied, not silently falling back to a system font (check if
   `redesign-assets/fonts-a.css` needs a new companion stylesheet with @font-face / Google Fonts
   links for the three new families — Concept A r2 loaded Archivo/Geist Mono via
   `redesign-assets/fonts-a.css`; write an equivalent `redesign-assets/fonts-v1.css` sourcing
   Newsreader + Hanken Grotesk + DM Mono, e.g. via Google Fonts @import, and link it instead).

## Deliverable

- `mockups/product_page_mockup_v1.html`
- `mockups/redesign-assets/fonts-v1.css` (or reuse the existing assets folder's naming convention
  if a better fit already exists there — check first)
- Do NOT write a new research doc — this is a build pass on already-approved research and an
  already-approved structure. Do not re-litigate Concept A vs B vs C; A was already picked.
- End your run with a short written report (plain text in your final message, no new file needed
  unless you prefer one) covering: what you kept, what you swapped, the self-check grep results
  (list the actual counts, not just "zero" — show your work), the landform device decision you
  made (included it / left a placeholder / left it out and why), and any open question you hit
  that needs Nadil's judgment before this is shown to him.
