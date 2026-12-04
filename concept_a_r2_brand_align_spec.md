# Build spec: refine redesign_concept_a_r2.html — align tighter with BRAND.md, don't redesign from scratch

## Context (read first, in this order)

1. `BRAND.md` (repo root) — the canonical, CONFIRMED identity file. Read it in full.
2. `mockups/redesign_concept_a_r2.html` — the file you are improving. Read it in full. **This is
   the SAME file as the structural reference used to build `mockups/product_page_mockup_v1.html`
   in an earlier pass** — that pass already proved the re-skin (Chalk/Oat/Obsidian/Clay/Carbon/
   Basalt/Umber/Pumice palette, Newsreader + Hanken Grotesk + DM Mono, Pink/Gray/Black finishes,
   "The Polish | Body Scrubber" naming, no TR-01, no Signal blue) is achievable and good — but
   that pass built a NEW separate file (`product_page_mockup_v1.html`) and never touched this one.
   **This task is different: edit `redesign_concept_a_r2.html` IN PLACE.** Do not create a new
   file. Nadil has looked at this file, thinks it is already good, and wants it refined further
   — not replaced, not redesigned from a blank page, not rebuilt as a new file alongside it.
3. `mockups/product_page_mockup_v1.html` — read this too, as a WORKED EXAMPLE of what a correct
   BRAND.md re-skin of this exact structure looks like. You may reuse ideas, color choices, and
   specific CSS values from it where they genuinely fit, but your job is refinement of the FILE
   AT `redesign_concept_a_r2.html`, in place, not copying that file over it wholesale.
4. `full_brand_and_pdp_redesign_research.md` — background on why this structure (Concept A,
   "Bench") was chosen over the other two concepts. Skim section 1 and 4 if useful context.

## What Nadil actually asked for (read this carefully, it is a specific scope)

Verbatim: "its good but i feel it could be better so don't redesign from scratch but using this
make it better and more aligned with our brand identity."

This means:
- **The file already works. Do not throw it out or rebuild its structure, layout, or information
  architecture.** Section order, buy-box discipline (no fake urgency, price shown once, honest
  delivery sentence), the anatomy drawing, the proof rows, the honest reviews wall — all of this
  stays as the backbone. This is NOT the same task as the earlier full re-skin pass (that already
  happened in a different file); this is a refinement pass on top of what's already good.
- **"More aligned with our brand identity" is the real work item.** Right now this file still
  uses the RETIRED "Bench" system: Signal blue `#1C3FD1`, Archivo + Geist Mono, TR-01 part
  numbering. `BRAND.md` section 2 explicitly retires that palette and section 4 explicitly
  retires that type pairing. Bringing this file onto the CONFIRMED system (BRAND.md sections 2,
  3, 4, 5, 6) IS the alignment work Nadil is asking for — it is not optional polish, it is the
  main point of this task.
- **"Make it better" on top of that alignment** — once it is honestly on-brand, use your own
  design judgment to improve craft: spacing, hierarchy, the quality of the anatomy drawing, photo
  treatment, how the landform device is worked in, contrast, rhythm between sections. You have
  real latitude here; Nadil is explicitly asking you to exercise judgment, not just follow a
  checklist. Where you make a judgment call, say so in your final report so he can weigh in.

## REQUIRED: bring the file onto the confirmed BRAND.md system

**Palette** (BRAND.md section 2 — read the full table): replace every retired "Bench" color
(Bench `#EEEEEB`, Plate `#FAFAF8`, Scribe `#CDCDC8`, Graphite `#5C5C58`, Carbon `#151514`, Signal
`#1C3FD1`, Mist `#C6D2D8`) with the confirmed 8-color system: Chalk `#F9F7F2`, Oat `#E8E0D4`,
Obsidian `#201F22`, Clay `#B98B6F`, Carbon `#1E1C1A`, Basalt `#9B9D99`, Umber `#6A5446`, Pumice
`#9D988F`. Obsidian takes over Signal's role as "the one bold surface" (statement band, CTA
button, sticky-bar accent) — it is a dark near-black, not blue. Do not use blue anywhere.

Known pitfall from the earlier pass, worth checking here too: Pumice `#9D988F` on Chalk
`#F9F7F2` fails WCAG contrast (measured 2.68:1 against a 4.5:1 floor). If you reach for Pumice as
secondary/caption text on a Chalk ground, check contrast and substitute Umber if it fails — this
is a known, already-verified fix, not new research.

**Type** (BRAND.md section 4): Newsreader (300/400 + italic) replaces Archivo for display/
headlines — use the light italic somewhere for the quiet-premium tone (tagline, statement
headline, or a pull-quote). Hanken Grotesk (400/500/600) replaces Archivo for body/interface.
DM Mono (400/500) replaces Geist Mono for notation/labels — closest to a drop-in swap.
Font files for all three are already on disk from the earlier pass — check
`mockups/redesign-assets/fonts/` and `mockups/redesign-assets/fonts-v1.css` before fetching
anything new; reuse them (same relative path adjustment if needed) rather than re-downloading.

**Naming** (BRAND.md section 6): remove every "TR-01" reference and "Plate 01" engineering-
catalog affectation — that numbering scheme is explicitly retired. Keep "The Polish" and "Body
Scrubber" / "Silicone body scrubber" exactly as already written; that part is already correct.

**Finishes** (BRAND.md section 3): Pink / Gray / Black (Registry A, the real live/photographed
finishes). Do not invent Sand/Clay/Sienna or Bone/Mist/Onyx — those are unresolved/placeholder
per BRAND.md, not yours to decide here.

**Landform device** (BRAND.md section 5): work it in as a quiet signature touch, consistent with
how it was used in `product_page_mockup_v1.html` (a small dune mark, not a hero element) — but
use your own judgment on exactly where it sits best in THIS file's specific layout, since this is
a refinement pass, not a copy. If you cannot source real landform art, say so in your report and
leave a labeled placeholder rather than hand-drawing new landform silhouettes (house rule:
illustrative shapes get AI-generated first, never hand-coded from imagination).

## NEW THIS PASS: Higgsfield access for WEBSITE DECORATIVE ELEMENTS ONLY

You have the `higgsfield` CLI available on this machine (`higgsfield generate create <model>
--prompt "..." `, run `higgsfield --help` and `higgsfield model list` yourself to see current
options; account is authenticated, plan has credits available).

**Scope of what you may generate — read this carefully, it is a hard boundary:**
- ALLOWED: non-product decorative/illustrative website elements, IF and ONLY IF you genuinely
  need one and a hand-coded shape would violate the house rule above (e.g. a real landform
  silhouette for the signature device, a textured background pattern, an abstract decorative
  graphic for the statement band). Think of this as filling a real gap, not a default action.
- NOT ALLOWED, under any circumstance: product photography, any image depicting "The Polish"
  itself, any lifestyle/in-hand/UGC-style shot of the product. All existing product photos
  already in `mockups/redesign-assets/` (the pink/grey/black cut-outs, the in-hand placeholder,
  the macro shots) stay exactly as they are — do not regenerate, replace, or create new versions
  of any of them. If you think a product photo needs to change, say so in your report instead of
  generating a replacement.
- Before spending any credits, check whether what you need already exists on disk (the dune/
  landform alpha-mask PNGs from the earlier identity work live under
  `mockups/identity-reference-v2/assets/lull-*-alpha-*.png` — e.g. `lull-dune-alpha-150.png` —
  check there first, these are real, already-approved, already-paid-for art).
- If you do generate something new, tag it clearly as AI-generated in a code comment near where
  it's used, and list exactly what you generated (prompt used, credit cost) in your final report.
  Running `higgsfield account status` before and after lets you report the real credit delta.
- Do not use Higgsfield for anything outside this website-decorative-element scope — no re-doing
  the anatomy drawing as a photo, no generating new "hero" imagery, no touching anything that
  is or depicts the physical product.

## Governance constraints (do not violate these)

- No exclamation marks in visible copy (BRAND.md section 7).
- No fake review counts, no artificial urgency, no stock-percentage claims, no unproven
  superlatives, no strike-through pricing, no countdown timer (already true of this file — keep
  it that way through any edits).
- Do not touch `config/settings_data.json` or any live theme file — this is a standalone mockup
  HTML file edit only, nothing to do with the live Shopify theme.
- Keep the `.tag-ai` placeholder-disclosure convention for any non-real/non-sourced imagery.
- Do not rename the file, do not create a parallel/duplicate file — edit
  `mockups/redesign_concept_a_r2.html` in place. Back it up first
  (`cp mockups/redesign_concept_a_r2.html mockups/redesign-assets/redesign_concept_a_r2.pre-brand-align.html`
  or similar, matching this repo's existing backup convention) so the pre-edit version is
  recoverable.

## Self-check before you finish (do all of these, report the results)

1. Grep the edited file, case-insensitive, for: `1C3FD1`, `TR-01`, `TR01`, `Archivo`, `Geist
   Mono`, `Bench`, `Signal`, `Plate 01`. Expected: zero real matches (a literal `.plate` CSS class
   name is fine — that's about the color token/numbering scheme specifically).
2. Grep for the new palette hexes and font families — confirm they're genuinely used as `:root`
   values / font-family settings, not just mentioned in a comment.
3. Confirm finish swatches say Pink / Gray / Black.
4. Confirm zero exclamation marks in visible copy.
5. Render in headless Chrome, screenshot the hero and statement band, confirm no blue anywhere.
6. Report actual computed font-family values via `getComputedStyle` for h1, a body paragraph,
   and a mono label — confirm real font loading, not a system-font fallback.
7. If you used Higgsfield: report what was generated, the prompt, the credit cost (before/after
   `higgsfield account status`), and confirm zero product imagery was touched or regenerated.

## Deliverable

- `mockups/redesign_concept_a_r2.html` — edited in place.
- A backup of the pre-edit version, path as noted above.
- Do NOT write a new research doc.
- End with a short written report: what you changed for brand alignment, what craft/judgment
  improvements you made and why, the self-check results (actual grep counts, not just "zero" —
  show your work), what you did or didn't use Higgsfield for and why, and any open question that
  needs Nadil's judgment before this is shown to him again.
