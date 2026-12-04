# Build spec: standalone "design preview" page — own URL, not injected into the real PDP

## What went wrong last time (read this first)

The previous pass built `sections/taurra-redesign-preview.liquid` and inserted it at the top of
the LIVE product page's section order — that was WRONG and has already been reverted (the live
PDP is back to its exact original state, verified). Nadil's actual request was a completely
SEPARATE page with its own URL, not a section bolted onto the real product page. This spec fixes
that.

## What you are building

A new, standalone Shopify page (own URL, e.g. `/pages/redesign-preview`) that shows the
`taurra-redesign-preview.liquid` section's content — and ONLY that content, nothing else from the
theme's page chrome beyond the standard header/footer (so it's still navigable, but it is its own
page, completely separate from the real product page template).

Steps:
1. The section file `sections/taurra-redesign-preview.liquid` already exists and was already
   verified clean (zero retired tokens, zero unprefixed CSS, correct palette/fonts, theme-check
   clean). Read it in full. Do not touch its content/styling — it is correct as built.
2. Create a new page template: `templates/page.redesign-preview.json`, a minimal OS 2.0 page
   template whose `order` contains ONLY this one section (plus whatever minimal structure Shopify
   page templates require — check an existing simple page template in this repo, e.g.
   `templates/page.contact.json` or similar if one exists, for the right shape to copy).
3. Report back (do not create the Shopify Page object yourself — you don't have Shopify
   credentials in this run) with the exact filename/path so the orchestrating agent can:
   a. Push the section file (already done, skip re-pushing if unchanged) and the new template file.
   b. Create an actual Shopify Page record (title + handle) via the Admin API, assigned to use
      this new `page.redesign-preview` template — note that creating the Page record itself
      requires the Admin REST/GraphQL `pages` endpoint, which is a separate call from pushing
      theme files; you do not need to do this, just confirm the template file is ready for it.
4. **Do NOT modify `templates/product.json` or any other existing template.** The real PDP must
   stay completely untouched — this is the exact mistake that was just reverted.
5. **Separately, add ONE small, understated link on the real live PDP** pointing to this new
   page — NOT a new design section, NOT any visual change to the real page beyond one link. The
   natural spot is inside the real page's existing utility bar / breadcrumb area, OR as a single
   text link near the footer. Keep this minimal: something like a small text link reading
   "Design preview" linking to `/pages/redesign-preview`. If you're unsure of the least invasive
   place to add a single text link without disturbing any existing section's layout, flag it in
   your report with 2-3 concrete candidate locations (with their exact file/line) rather than
   guessing and editing blind.

## Hard constraints (same as before, repeated because they matter)

- Do NOT touch `config/settings_data.json` → `current.animations_type` (Shrine license).
- Do NOT push anything to Shopify yourself — build and commit locally only. No Admin API calls.
- Do NOT create new git branches.
- Theme check must show zero new offenses for the new template file.
- The one link added to the real PDP must be the ONLY change to any existing live-rendering
  file — no other edits to `sections/*.liquid` that currently render on the real PDP.

## Self-check

1. Confirm `templates/product.json` is NOT modified by your changes (diff against current repo
   state before/after).
2. Confirm the new page template file is valid JSON and references the correct section type
   (`taurra-redesign-preview`).
3. Run `shopify theme check -o json`, confirm zero new offenses.
4. Identify (but don't blindly apply if ambiguous — report candidates) exactly where the single
   "Design preview" link should go on the real PDP, with file path + line number.

## Deliverable

- `templates/page.redesign-preview.json` — new file.
- A short report: the new template's exact structure, confirmation `templates/product.json` is
  untouched, and either the applied single-link edit (file + line, with a diff) or — if genuinely
  ambiguous — 2-3 concrete candidate locations for Nadil/the orchestrating agent to choose from.
