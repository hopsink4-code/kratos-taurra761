# Site-wide brand redesign — scope and rules

## Goal
Bring the ENTIRE Taurra Shopify site to the new brand identity defined in
`BRAND.md` (repo root) and the identity reference files under `~/Taurra/Brand/`
and `~/Taurra/Docs/`. Read those files FIRST, in full, before changing anything.

## HARD EXCLUSION — read this twice
`templates/product.json` (the live "Silicone Body Scrubber" / "The Polish" PDP)
is COMPLETELY OFF LIMITS. Do not open it, do not edit it, do not touch any
section file that ONLY that template references if doing so would change how
it renders. Two sections on that template (`main` type `main-product`, and
`related-products`) are already deliberately pinned to their OLD exact colors
via a `taurra_pdp_color_lock` custom-liquid section injected at the top of
that template — do not remove or edit that lock section, and do not add any
other color override to those two section types elsewhere that would fight it.

The header and footer ARE shared and DO render on the product page too — that
is accepted and expected (confirmed with the client). Restyle them normally.

## What "site-wide" means here — concretely
1. `sections/header.liquid` — already uses scheme tokens (`color-background-1`
   etc.), already inherits the new global palette/fonts pushed earlier today.
   Spot-check it renders correctly; fix only if something looks broken.
2. `sections/footer.liquid` — has ~7 HARDCODED hex colors from the OLD palette
   (grep for `#` in the file to find them: includes old `#F5E6D8` sandstone,
   old `#D97B5A` dusty-rose, old `#1F1410` ink, plus an unrelated `#6D388B`
   purple that doesn't belong at all). Rebuild these to use the new BRAND.md
   tokens (Chalk/Oat/Clay/Obsidian/Carbon etc — use the EXACT hex values from
   BRAND.md, do not guess). Keep the existing footer layout/structure/copy —
   this is a recolor + font pass, not a layout redesign, unless something is
   visibly broken.
3. Homepage `templates/index.json` — 11 custom sections:
   taurra_hero_v2, taurra_ticker, taurra_shades, taurra_testi_teaser,
   taurra_ritual_teaser, taurra_trustbar, taurra_meet, taurra_homereasons,
   taurra_homefaq, taurra_versus, taurra_moneyback.
   Audit EACH section file for hardcoded off-brand hex (same pattern as the
   footer) and fix to BRAND.md tokens. Where a section already correctly uses
   scheme tokens, leave it alone — don't rewrite things that already work.
4. `templates/collection.json` — same hardcoded-color audit + fix.
5. `templates/page.contact.json` + `templates/page.faq.json` — same audit + fix.
6. `templates/page.advertorial-1/2/3.json` — check only; these may be ad
   landing pages outside brand scope. If they look like active marketing
   pages still linked from the site nav/footer, flag them in your report
   instead of changing them — don't guess on marketing content.
7. DO NOT touch `templates/page.redesign-preview.json` or
   `sections/taurra-redesign-preview.liquid` — already perfected this session.
8. DO NOT touch `templates/product.json`, `config/settings_data.json`, or
   `config/settings_schema.json` (global colors/fonts were already pushed
   earlier today — foundation is done, you're fixing section-level hardcoded
   overrides on top of it).

## Brand tokens (verify against BRAND.md yourself, this is a cross-check only)
Chalk #F9F7F2 (bg light), Oat #E8E0D4 (bg secondary), Clay #B98B6F (accent/CTA),
Obsidian #201F22 (dark accent), Carbon #1E1C1A (text), plus Basalt #9B9D99.
Fonts: Newsreader (headings, 300/400 only, no bold serif), Hanken Grotesk
(body — self-hosted at `assets/trp-hanken-grotesk-400.woff2` and
`assets/trp-hanken-grotesk-700.woff2`, already uploaded to the theme).

## Technical rules (same as the Design Preview section build)
- Any NEW class/id you introduce must be `trp-` prefixed, no exceptions.
- No new `:root` declarations — use the section's own scheme/custom CSS scope.
- No raw hex outside of comments once you're done — every color must trace to
  a BRAND.md token or stay as an existing scheme-token reference.
- Margin/padding/spacing values in steps of 3 (Shrine Pro convention).
- Badge-type blocks are absolute-positioned only (Shrine Pro quirk).
- Block names max 25 characters.
- NEVER touch `settings.animations_type` — that's the license token, not a
  design setting, even though it lives in theme settings. If you see it,
  leave it completely alone.
- Higgsfield: ONLY for new decorative website elements (textures, backgrounds,
  dividers) if genuinely needed. NEVER for product photography. Check first
  whether existing dune/landform art already covers the need before
  generating anything new — don't spend credits unnecessarily.
- Before any edit, `git diff` is your friend — make sure each commit is
  scoped to color/font tokens only, not accidental logic changes.
- Run `shopify theme check -o json` after your changes. Current baseline is
  68 errors / 149 warnings — introducing ANY new offense is a failure
  condition. Report the before/after count explicitly.
- If you create any `.bak` backup files, put them in `backups/` (already
  gitignored-equivalent location used this session), never loose in
  `sections/` or `templates/` where they could get synced.
- Self-check contrast: every text/background pairing you touch must be
  >= 4.5:1 (WCAG AA). List the ratios you checked in your final report.

## What NOT to decide for yourself (flag instead, don't guess)
- Any copy/wording changes beyond what's needed for color/font consistency.
- Whether the advertorial pages (point 6 above) should be restyled.
- Any layout/structural changes beyond what's needed to fix a visibly broken
  element from the color swap (e.g. if a hardcoded light-text-on-light-bg
  pairing breaks contrast after the swap, you may adjust that ONE pairing,
  but log it explicitly in your report).

## Verification before you finish
- Re-fetch the LIVE theme files via the Admin GraphQL API (not just your local
  repo copy) before editing each one — this repo can drift from production;
  the token is at `/private/tmp/taurra_token_current`, shop is
  `meks3s-ff.myshopify.com`, theme id `193475608946`.
- Push via `themeFilesUpsert` GraphQL mutation (same pattern used earlier this
  session) section by section or in small batches — not one giant batch, so a
  single bad payload doesn't block the whole set.
- After pushing, grep-fetch the live homepage HTML and confirm your new
  classes appear exactly once each (no duplicate injection).
- Confirm again at the end that `templates/product.json` is BYTE-FOR-BYTE
  unchanged from before your run (diff it against a saved-before copy).

## Deliverable
A written report (to stdout, this session reads it) covering:
- Which files you touched, old hex -> new token mapping per file.
- Theme-check before/after counts.
- Contrast ratios checked.
- Anything flagged instead of decided (advertorial pages, edge cases).
- Confirmation the PDP (`templates/product.json`) is untouched (diff empty).
- Confirmation `animations_type` was not touched.
