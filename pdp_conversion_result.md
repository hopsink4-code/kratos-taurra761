# PDP Conversion Result — pdp_conversion_spec.md

**Date:** 2026-10-22 · **Branch:** main · **Not committed/pushed** (per task instruction; spec's suggested commit message is "PDP conversion: guarantee badge + price framing + mobile bullets" — ready to use when @taurra-shop commits).

## Files changed (git diff --stat)

```
 assets/taurra-buybox.css      | 61 +++++++++++++++++++++++++++++++++++++++++--
 snippets/taurra-buybox.liquid | 22 ++++++++++++++--
 2 files changed, 79 insertions(+), 4 deletions(-)
```

All changes live in the unified buy box (`taurra_buybox` custom-liquid block → `snippets/taurra-buybox.liquid` + `assets/taurra-buybox.css`). `config/settings_data.json` untouched; `animations_type` untouched.

## Change 1 — Risk-reversal badge

- Added `.tbb__guarantee` line inside the buy section, under Add to Cart / Buy it now, above the "Free shipping" line: **"30-Day Money-Back Guarantee — Try It, Love It or Return It."**
- Monochrome inline shield-with-check SVG (stroke = `currentColor`), 16px, muted ink. **Not** implemented as a Shrine badge block, so the absolute-position badge quirk doesn't apply.
- Colors inherit `--tbb-ink78` (scheme-token chain: `--dr-ink`), no hardcoded hex, no `custom-solid`.

## Change 2 — Price framing

- `.tbb__frame` directly under the live price row:
  - Serif subheadline (`--dr-display` = Libre Caslon Display, 21px): **"The last body scrubber you'll buy"**
  - Muted support line (14.4px, ink78): **"Replaces ~12 loofahs a year ($48+) — pays for itself in months."**
- Copy is static (no liquid price interpolation), so it renders identically for all 3 variants — no variant-price mismatch risk. The JS-driven live price row above it already updates per variant and the Two-set total.

## Change 3 — Mobile above-the-fold + message match

- Added at the top of the buy box (before the benefit icons): message-match line **"Gentle on skin. Tough on grime."** (serif, 18px mobile) + 4 compact check bullets in a 2-column grid: Doesn't hold odor · Dries in seconds · No bacteria build-up · Gentle exfoliation. Inline SVG checks, no emoji.
- Mobile (≤749px) vertical rhythm tightened to lift ATC toward the fold — all steps of 3: box bottom margin 24→21, set-row gaps 15→12, section/price paddings 18→12, bullets gap 3px.

## Theme Check

`shopify theme check`: **216 offenses (68 errors / 148 warnings)** across 425 files — *below* the pre-existing ~222 baseline (73 / 149), so **zero new offenses**. The only hit on a touched file is a pre-existing file-level `OrphanedSnippet` warning on `taurra-buybox.liquid` (Theme Check can't see `{% render %}` inside `templates/product.json`'s custom-liquid block; it rendered before these edits and renders after).

## Honest caveats for Nadil's phone check

1. **Mobile fold:** on 390×844 the media gallery still sits above the buy box, so the ATC button and the new bullets start below the fold at page load. I tightened everything I could inside the buy box without restyling; full above-the-fold ATC would need a mobile gallery height cap (out of scope per spec). The existing **sticky ATC bar** covers reachability once the visitor scrolls.
2. The spec's "visible without scrolling" for the bullets has the same gallery caveat — they are the first thing after the gallery + title block.
3. Commit/push intentionally skipped per task instruction.
