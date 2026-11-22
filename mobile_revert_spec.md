# TASK: Revert the mobile PDP layout overrides (store meks3s-ff.myshopify.com, live theme 193475608946)

WHY: Nadil reviewed the mobile PDP and the ATC-above-fold layout overrides look worse than the original ("you make everything wide on mobile"). He wants the original mobile layout back. This is a full revert of the CSS block added in commit e63ca9b.

## What to remove
In `assets/taurra-desert.css`, delete the ENTIRE block that commit e63ca9b appended at the end of the file — from the comment banner
`/* ============================================================`
`   Mobile PDP: keep Add to Cart above the fold (390x844, cold Meta traffic)`
through the closing `}` of its `@media (max-width: 749px) { ... }` block (35 added lines total, the last lines of the file).

That block contains: the media-gallery 210px caps, `.taurra-buy-bullets { display:none }`, the `.tbb { display:flex }` + `order:10` reordering, `.tbb__match`/`.tbb__quick` font rules, benefit-grid icon shrink rules, price/option/label/swatch shrink rules, and the `.tbb__sec`/`.tbb__atc` margin overrides.

## Do NOT touch
- Anything else in `assets/taurra-desert.css` — keep every earlier rule, including the last pre-existing line `@media (max-width: 380px) { .sticky-atc__image { display: none; } }` which must remain the file's final rule.
- `assets/taurra-buybox.css` and `snippets/taurra-buybox.liquid` — the recent content changes there (block removals, Two-set 46% discount) stay as-is.
- `config/settings_data.json` (Shrine license token).

## Note
Some selectors in the deleted block (`.tbb__match`, `.tbb__quick`) no longer exist in the markup anyway — irrelevant; the whole block goes regardless.

## Verify + commit
- `shopify theme check` — zero NEW offenses vs current baseline.
- Commit locally on main: "Revert mobile PDP ATC-above-fold overrides (gallery cap, shrink, reorder) — Nadil prefers original layout". Do NOT push to any remote.
- Write a summary (diff stat, theme check count) to `mobile_revert_result.md`.

## Rules
- This is a pure deletion — do not add replacement rules, do not "improve" anything else. Restore the file to exactly its pre-e63ca9b content for that region.
