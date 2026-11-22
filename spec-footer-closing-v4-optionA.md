# Build spec: Footer closing-zone v4 — Option A (signature band)

## Scope
ONLY `sections/footer.liquid`. Do not touch any other file. This finishes the approved
Option A design from `footer_closing_zone_research.md` (same repo, read it first for
full context/reasoning — do not re-derive the decision, it's made).

## What's currently live (lines ~294-389 today)
Two separate blocks, in this order:
1. `.tft__legal` (line 294-375): copyright + Privacy Policy + Terms of Service links +
   language selector, on the same light sandstone background as the rest of the footer.
2. `.tft__close` (line 377-389): just the big masked "taurra" wordmark logo, centered,
   alone, directly below — currently rendered with `background-color: var(--tft-ink)`
   on the MASK FILL ITSELF (i.e. the logo shape is painted ink-colored, sitting on the
   still-light sandstone page background — this is why it currently reads as "alone on
   light bg", the ink color is only on the logo graphic, not the band).

## What to build
Merge these into ONE dark closing band:

1. Give `.tft__close` an ink band background: `background-color: var(--tft-ink);` and
   generous vertical padding (keep existing `margin-top: 72px` above it, change
   `padding: 36px 0 24px` to something like `padding: 48px 0 40px` — use steps of 3px
   per Shrine margin rule, already compliant). Make it full-bleed width (the band
   itself edge-to-edge, content centered inside at the existing `.tft__wrap` max-width).

2. Move the ENTIRE existing `.tft__legal` content (copyright `<p>`, `.tft__pol` links,
   `.tft__lang` language-selector form — all of it, unchanged in logic/markup) from its
   current position (before `.tft__close`) to INSIDE `.tft__close`, below the wordmark.
   Do not duplicate it elsewhere; it should appear exactly once, now inside the dark band.

3. Re-color the logo mask fill from ink to sandstone: change the `.tft__wm` background
   used as the mask fill from `var(--tft-ink)` to `var(--tft-sand)` (the mask itself,
   `-webkit-mask`/`mask`, stays — only the fill color flips, since the logo now sits on
   a dark bg and needs to read light).

4. Re-color all text/links inside this band from ink to sandstone-based tones so they
   read correctly on the dark bg:
   - Copyright `<p>` and `.tft__pol` links: use `var(--tft-sand)` for primary text,
     `var(--tft-sand72)` (already defined, see line 15 of the style block) for anything
     currently using `var(--tft-ink78)` as a muted/secondary tone.
   - `.tft__lnk` underline-on-hover uses `var(--tft-rose)` already — that's a brand
     accent, keep it as-is, it reads fine on dark.
   - Language-selector button/select text and the caret icon: inherit `currentColor`
     already per `.tft a { color: inherit }` — just make sure the `.tft__close` scope
     sets `color: var(--tft-sand);` so everything inside inherits correctly without
     per-element overrides. Check the `disclosure__list-wrapper` dropdown panel (it
     pops open over the page) still renders readably — if it inherits dark-on-dark,
     give `.tft__close .disclosure__list-wrapper` an explicit light background
     (`var(--tft-sand)`) with ink text so the OPEN dropdown stays legible regardless of
     the closing band's inverted palette.

5. Typography: the copyright/legal text currently uses whatever the theme's default
   body weight is (Inter 400 per `--tft-body`). Bump ONLY the elements inside
   `.tft__close` that are display-ish — i.e. do NOT change the logo (it's a graphic
   mask, no text weight applies) — but DO set the legal-line text inside this band to
   `font-weight: 700` on the copyright `<p>` and the nav-style `.tft__pol`/`.tft__lang`
   text, since Inter has a real bold cut and Nadil specifically asked for bolder type
   in this zone, not Libre Caslon faux-bold. Keep `.tft__disp` (used only in the
   no-logo fallback branch) as-is, untouched.

6. Keep the wordmark width/sizing exactly as today (`640px` desktop / `320px` mobile,
   lines 81 and 153) — Nadil said "still big," do not shrink it.

7. Layout inside the band: wordmark centered on top, legal-line content (copyright +
   policy links + language selector) centered below it, stacked vertically, consistent
   with Option A's reviewed mockup (`mockups/footer-closing-zone-option-a.html`) —
   open that file for the exact visual reference if useful, but do not port its raw
   CSS wholesale; adapt the real section's existing classes/variables as described above.

8. Mobile (`max-width: 749px` block, line 148+): the legal-line content that currently
   has its own mobile layout rules (check the existing `.tft__legal` media-query rules
   elsewhere in the file for stacking/wrapping behavior) needs to keep working once
   moved inside `.tft__close` — carry over any existing mobile flex/wrap rules for the
   legal row, just re-scoped to the new location if the selector path changes.

## Hard constraints (do not violate)
- Never touch `config/settings_data.json` or `animations_type` (not in scope anyway —
  this spec only touches `sections/footer.liquid`).
- No new colors, no new fonts. Every color used above (`--tft-ink`, `--tft-sand`,
  `--tft-sand72`, `--tft-rose`, `--tft-taupe`) is already defined in this same file's
  `:root`-equivalent `.tft { ... }` block at the top — reuse those vars only.
- Keep all existing Liquid logic (the `{%- if settings.logo != blank -%}` branch, the
  localization `{%- form -%}` block, the `{{ 'now' | date: '%Y' }}` copyright year)
  functionally identical — you are re-styling and re-positioning markup, not rewriting
  its logic.
- Block names / schema: untouched, this spec does not add or rename any schema blocks.
- Run `shopify theme check` after editing. Baseline is ~216-222 pre-existing offenses.
  Zero NEW errors/warnings allowed in `sections/footer.liquid` specifically.
- Commit locally with a clear message once done (do not push — @taurra-shop pushes via
  Admin API after independently verifying against the live preview).

## Verification steps (confirm before reporting done)
1. `shopify theme check` — confirm no new offenses vs baseline in footer.liquid.
2. Open the file and confirm `.tft__close` now has `background-color: var(--tft-ink)`
   and contains both the wordmark AND the full legal-line markup (copyright, policy
   links, language selector) — grep for `tft__legal` should show it nested inside
   `tft__close`'s containing div, not as a sibling before it.
3. Confirm the old standalone `.tft__legal` div's ORIGINAL position (directly after the
   promise row) no longer renders its own separate light-background instance — it
   should be gone from that spot, relocated.
4. Report exact line numbers changed and a short diff summary.
