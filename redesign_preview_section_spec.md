# Build spec: new PDP preview section — brand-aligned redesign, top of page, fully additive

## Context (read first, in this order)

1. `BRAND.md` (repo root) — canonical identity file. You already know this system from the
   earlier pass; read it again to confirm hex/font values.
2. `mockups/redesign_concept_a_r2.html` — the SOURCE content for this new section. This file was
   just brand-aligned in the previous task (Chalk/Oat/Obsidian/Clay/Carbon/Basalt/Umber/Pumice,
   Newsreader/Hanken Grotesk/DM Mono, Pink/Gray/Black, "The Polish" naming). Read it in full.
3. `CLAUDE.md` (repo root) — Shrine Pro theme working rules. Read the "CRITICAL: never touch" and
   "Shrine Pro theme quirks" sections again before touching any template file.

## What Nadil asked for (exact scope — read carefully)

He attached a screenshot of the LIVE PDP's top navigation (Home / The Polish / Catalog / About /
Contact) and said: "add another section here at the top and push the new design only in the new
section." Confirmed via follow-up: this means the live product page (The Polish), and "the new
design" is the `redesign_concept_a_r2.html` content.

**This is a NEW, ADDITIVE section inserted above everything else on the live PDP. The existing
page — the current hero, buy box, every section below it — stays EXACTLY as it is today, byte
for byte. Nothing existing gets edited, removed, or restyled. The new design lives ONLY inside
this one new section at the top.** This is explicitly NOT a replacement, NOT a redesign of the
real page, and NOT touching any existing section file.

## What you are building

A new section file: `sections/taurra-redesign-preview.liquid`. It renders the full
`redesign_concept_a_r2.html` content (hero, statement band, anatomy drawing, proof rows,
expectations, comparison table, spec table, lead time, Q&A, reviews, newsletter join — the whole
page) as ONE new Shopify section, to be inserted as the very FIRST entry in the live PDP's
section order (above the existing header-adjacent content, i.e. the first thing a visitor sees
after the theme's own header/nav).

### Hard isolation requirements (this is the part that must not be skipped)

This section will sit on a LIVE page next to real, working theme code. It must be impossible for
it to break anything below it or around it.

1. **Every CSS class gets a unique prefix**, e.g. `.trp-` (short for "taurra redesign preview").
   Rename every class from the mockup (`.hero`, `.buy`, `.cta`, `.plate`, etc.) to `.trp-hero`,
   `.trp-buy`, `.trp-cta`, `.trp-plate`, etc. — a generic class name like `.cta` or `.plate` WILL
   collide with existing theme CSS/JS elsewhere on this page and cause visual or functional bugs
   you won't discover until you check the rest of the page.
2. **No `:root` custom properties.** The mockup defines CSS variables on `:root` — that leaks
   into the GLOBAL scope and can override theme variables used by every other section on the
   page. Instead scope all custom properties to the section's own wrapper:
   `#shopify-section-{{ section.id }} { --trp-chalk:#F9F7F2; --trp-oat:#E8E0D4; ... }` and
   reference them as `var(--trp-chalk)` etc. only within selectors that are themselves scoped
   under `#shopify-section-{{ section.id }}`.
3. **Every `id` attribute gets prefixed** (`id="cta"` → `id="trp-cta"`, `id="plate"` →
   `id="trp-plate"`) — a duplicate `id` on a live page is invalid HTML and can break any theme
   JS that does `document.getElementById(...)` expecting its own element.
4. **All JS is scoped and defensive.** Wrap any inline `<script>` in an IIFE, query elements only
   within this section's own DOM subtree (`document.querySelector('#shopify-section-{{
   section.id }} .trp-whatever')`, never a bare global selector), and do not attach anything to
   `window` or add global event listeners that could fire for clicks outside this section.
5. **Fonts:** the mockup loads Newsreader / Hanken Grotesk / DM Mono from local files that only
   exist on this machine's disk — they are NOT available on the live Shopify CDN. Load them from
   Google Fonts instead (all three are real open-source Google Fonts): add a `<link>` to
   `fonts.googleapis.com` for the three families/weights needed, scoped inside this section's
   markup (it's fine for a `<link>` tag to sit inside the section's rendered HTML). Do not assume
   any theme asset path works — Shopify theme assets live under `/cdn/shop/t/<n>/assets/`, not
   under any path resembling the local mockup's `redesign-assets/` folder.
6. **Images:** the mockup references local file paths (`redesign-assets/polish-back.png`, etc.)
   that do not exist on Shopify. For the real product photos (the pink/grey/black scrubber
   shots), fetch the LIVE PDP's existing product gallery and reuse the REAL, already-uploaded
   product image URLs from Shopify Files/the product's media — do not invent placeholder images
   or leave broken `<img>` tags. The inline SVG anatomy drawing and any inline/data-URI art can
   be ported directly since it has no external path dependency. If a specific photo (e.g. the
   AI-placeholder in-hand shot) has no live equivalent on Shopify, it's fine to omit that one
   image/row rather than leave it broken — note what you dropped in your report.
7. **No duplicate cart/checkout logic.** This section's buy-box-shaped area should NOT create a
   second, parallel "Add to cart" flow for the same product — that risks confusing customers or
   creating two disconnected cart mutations on one page. Instead, make the CTA button a smooth-
   scroll anchor link down to the REAL, EXISTING buy box further down the live page (e.g.
   `href="#MainContent"` or whatever the real buy-box section's actual id is on the live page —
   check it, don't guess) with copy like "See it below" or similar, rather than "Add to cart."
   State this choice plainly in your report so Nadil can override it if he wants real cart
   wiring here instead.
8. **Section schema:** give it a minimal valid schema (`name`, one `preset`) so it shows up
   sensibly in the theme editor if anyone opens it there. It does not need editable settings/
   blocks beyond the obvious — this is explicitly a static design preview, not a reusable
   component, so keep the schema minimal rather than over-engineering configurability.
9. **Label it honestly in a Liquid comment** at the top of the file: this is a design preview
   section, added above the existing live PDP content, not a replacement for it.

## Governance constraints (do not violate these)

- **Never touch `config/settings_data.json` → `current.animations_type`** (Shrine license).
- No exclamation marks in visible copy. No fake review counts, no artificial urgency, no
  strike-through pricing, no countdown timer, no stock-percentage claims.
- Keep the `.tag-ai` placeholder-disclosure convention for any non-real/non-sourced imagery.
- Theme check is mandatory: run `shopify theme check -o json` after your edit, confirm the new
  file shows zero errors/warnings, and confirm the grand total offense count vs. a freshly
  re-derived baseline (checkout the immediately-prior commit, run theme check, restore) shows no
  new offenses introduced by your change.
- **Do NOT push anything to the live Shopify theme yourself.** Your job is local: build the
  section file, commit it to the local repo on the current branch. The orchestrating agent
  (not you) will fetch the live `templates/product.json`, insert this new section at the top of
  its `order` array, and push both files to the live theme via the Admin API afterward — you do
  not have Shopify credentials in this run and should not attempt to use any.
- Do not create new git branches.

## What to actually read from the LIVE site before building

You don't have Shopify Admin API credentials in this run, so you can't fetch the live site
yourself. Instead:
- Use the real product image filenames/paths already referenced elsewhere in this repo's
  `sections/*.liquid` files that render on the PDP (e.g. grep for how the existing main product
  gallery section references `product.featured_media` or similar Liquid objects) to write
  Liquid that will correctly pull real images once rendered on the live page — write it using
  proper Liquid product-object syntax (`{{ product.featured_image | image_url: width: 800 }}`
  or similar, matching whatever pattern this repo's existing gallery section already uses) rather
  than a hardcoded CDN URL you can't verify. The orchestrating agent will verify this renders
  correctly against the real live product after pushing.
- For the real buy-box section's id to scroll-link to, search this repo's `templates/product.json`
  and the relevant section file for its section id/selector pattern and use the standard Shopify
  section id convention (`shopify-section-{{ section.id }}` syntax, or follow whatever anchor
  convention this repo already uses elsewhere on the page) — note in your report what you used
  so the orchestrating agent can confirm it actually scrolls to the right place after push.

## Self-check before you finish (do all of these, report the results)

1. Grep your new file for the retired tokens (should be zero, same as before): `1C3FD1`,
   `TR-01`, `Archivo`, `Geist Mono`, `Signal`, `grey`.
2. Grep for a bare (unprefixed) `:root` declaration in your new file — must be zero.
3. Grep every class name and id in your file — confirm every single one carries the `trp-`
   prefix, no exceptions.
4. Confirm the new palette hexes and font families are present and actually wired up.
5. Render the section standalone (wrap just its markup/CSS in a bare HTML file for a quick local
   check) and screenshot it to confirm it looks like the brand-aligned mockup it's based on.
6. Run `shopify theme check -o json`, confirm your new file has zero errors/warnings.
7. Confirm no exclamation marks in visible copy.

## Deliverable

- `sections/taurra-redesign-preview.liquid` — new file, committed locally.
- Do NOT edit `templates/product.json` or any other template/section file.
- Do NOT push to Shopify.
- End with a written report: what you built, the isolation measures you took (prefix convention
  used, confirm it's 100% consistent), which real product images you wired in and how, what the
  CTA scroll-target is, what (if anything) you had to drop for lack of a live equivalent, your
  self-check results with actual counts, and any open question for Nadil.
