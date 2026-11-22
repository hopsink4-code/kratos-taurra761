# Mobile PDP revert — result

**Commit:** `61e0880` on `main` (local only, not pushed): "Revert mobile PDP ATC-above-fold overrides (gallery cap, shrink, reorder) — Nadil prefers original layout"

## Diff stat
- `assets/taurra-desert.css`: **35 deletions, 0 insertions** — the entire mobile ATC-above-fold block appended by commit e63ca9b (same content as `381e32e` in history).
- `taurra-desert.css` is now **byte-identical** to its pre-e63ca9b state (`git diff 381e32e^ -- assets/taurra-desert.css` is empty). Final rule of the file is the pre-existing `@media (max-width: 380px) { .sticky-atc__image { display: none; } }`.

## Theme check
- `shopify theme check`: **68 errors, 148 warnings** (216 total) — below the ~222 documented baseline; zero offenses attributable to `taurra-desert.css` (verified: 0 matching lines in check output).
- No new offenses introduced.

## Untouched, as specified
- `assets/taurra-buybox.css`, `snippets/taurra-buybox.liquid` (block removals + Two-set 46% discount content stays)
- `config/settings_data.json` (Shrine license token)
- All other rules in `taurra-desert.css`

## Note
The spec referenced commit `e63ca9b`; that exact content is in history as `381e32e` (same message, same 35-line append, nothing else changed in the file between them). The revert removes precisely that block.
