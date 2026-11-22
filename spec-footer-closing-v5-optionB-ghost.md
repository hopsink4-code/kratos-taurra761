# Build spec: Footer closing-zone v5 — Option B "Ghost Watermark" (approved)

## Context
Nadil approved Option B from two mockups presented (`/tmp/footer_options/option-B-ghost-watermark.png`,
built from research into premium DTC footer patterns — Roll & Hill, Kraum, Nory: a huge
ghosted/outlined wordmark as background texture, with a small solid logo + brand statement
layered on top, legal row below). He said "option be looks really good use that" — build it
for real against the live section.

## Scope
ONLY `sections/footer.liquid`. Do not touch any other file.

## IMPORTANT DEVIATION FROM THE MOCKUP (do this, it's a correction not a suggestion)
The mockup's ghost watermark used the word "taurra" set in Libre Caslon Display (serif) with
`-webkit-text-stroke` for the outline effect. That was a quick mockup shortcut — Taurra's REAL
wordmark is a custom rounded sans-serif GRAPHIC (the masked PNG logo file already used
elsewhere in this file as `.tft__wm`, via `settings.logo`), not literal text in either of our
two brand fonts. Rendering the ghost as fake serif text would show a shape that doesn't match
the real brand mark — a mismatch, not a brand-consistent ghost.

**Correct approach: ghost the REAL logo graphic**, huge, at low opacity, using the exact same
CSS mask technique already in this file (`-webkit-mask: url(...) center / contain no-repeat`)
with the mask SOURCE being `settings.logo` (same asset `.tft__wm` already uses) — just sized
much larger (e.g. clamp(500px, 60vw, 1100px) wide) and set at low opacity (0.08–0.12) with
`var(--tft-sand)` as the mask fill color so it's a pale, barely-there echo of the actual logo
shape, not a different typeface's rendering of the brand name.

## What to build (restructure `.tft__close` + its contents)

1. **Container**: `.tft__close` becomes `position: relative; overflow: hidden;` (to clip the
   oversized ghost mark) and keeps its `background-color: var(--tft-ink)` full-bleed treatment
   from the current build. Increase vertical padding to accommodate the new two-row top layout
   plus the ghost mark's visual weight — use steps of 3px per Shrine's margin rule (e.g.
   `padding: 72px 0 36px;` desktop).

2. **Ghost mark layer** (new): an absolutely-positioned `<span>` using the SAME masking
   technique as `.tft__wm` (reuse `settings.logo` as the mask source, same
   `-webkit-mask: url(...) center / contain no-repeat; mask: url(...) center / contain no-repeat;`
   pattern), but:
   - `position: absolute; bottom: -8%; left: 50%; transform: translateX(-50%);` (or similar —
     bottom-bleeding off the container edge like the mockup, clipped by the parent's
     `overflow: hidden`)
   - Width: `clamp(560px, 62vw, 1100px)` (much larger than the existing 640px solid logo)
   - `background-color: var(--tft-sand); opacity: 0.1;` (the low-opacity "ghost" effect —
     opacity on the whole masked element, not baked into the color, so it stays crisp)
   - `pointer-events: none; z-index: 0;` (decorative only, never intercepts clicks)
   - `aria-hidden="true"` and no `role="img"`/`aria-label` (it's pure decoration — the real
     logo elsewhere on the page already names the brand for screen readers; same pattern the
     researched reference footers use for their giant wordmarks)

3. **Top row** (new, replaces the current single centered small logo): a flex row,
   `justify-content: space-between; align-items: flex-start; gap: 40px; flex-wrap: wrap;`
   containing TWO children, both `position: relative; z-index: 1;` (sit above the ghost layer):
   - **Left**: the EXISTING small solid logo markup (keep the current `.tft__wm` span exactly
     as-is — same mask technique, same `settings.logo` source, same ink-background/sand-fill
     logic) but resize it down from the current 640px to roughly 200–240px wide (this is now a
     small corner mark, not the hero element — the ghost mark behind it carries the "big logo"
     job instead). Add a new class e.g. `.tft__wm--small` for this sizing, don't mutate the
     existing `.tft__wm` rule (other instances of `.tft__wm` may exist elsewhere — check before
     editing the base rule; prefer an additional modifier class).
   - **Right**: a new short brand statement paragraph, right-aligned, max-width ~420px,
     `font: 400 17px/1.6 var(--tft-body); color: var(--tft-sand80 or similar 78-80%-opacity
     sand tone already defined in this file);`. Copy (quiet-premium voice, no exclamation
     marks, matches existing brand tagline tone already live elsewhere in this footer):
     "Premium silicone essentials, built for the modern bathroom. No drills, no damage, no
     lost deposit — designed in Calgary, Alberta."
     (This duplicates some of the existing `.tft__brand p` tagline higher up the footer — that
     is intentional per the approved mockup, it's a closing echo of the brand statement, not a
     content bug. Do not remove or dedupe against the earlier tagline.)

4. **Legal row** (existing `.tft__legal` block — copyright, Privacy Policy, Terms of Service,
   language selector): keep ALL existing Liquid logic untouched (the `{{ 'now' | date: '%Y' }}`
   year, the `{%- form 'localization' -%}` block, everything). Re-style ONLY the layout:
   - Add a hairline top divider above it: `border-top: 1px solid rgba(245,230,216,0.15);`
     (reuse the exact rgba already used for `--tft-sand72`-style tones in this file if an
     equivalent exists, otherwise this exact value — it's a neutral low-opacity sand line, not
     a new color token)
   - Change from the current centered/stacked layout to `justify-content: space-between;
     align-items: center; flex-wrap: wrap;` — copyright + policy links grouped left,
     language selector right (matches the approved mockup's asymmetric legal row)
   - `position: relative; z-index: 1;` (stays above the ghost layer)
   - Give it top margin generous enough to clear the ghost mark visually (e.g.
     `margin-top: 200px;` desktop — adjust based on actual rendered ghost mark height, verify
     live rather than trusting this as exact)

5. **Mobile** (existing `@media screen and (max-width: 749px)` block): the top row's two
   children (small logo + statement) should stack vertically on mobile (statement below logo,
   both left-aligned) rather than staying side-by-side — check this renders without overflow at
   390px. Shrink the ghost mark's clamp minimum accordingly so it doesn't force horizontal
   scroll on narrow viewports (verify `document.body.scrollWidth === window.innerWidth` at
   390px as part of verification, not just visually).

## Hard constraints (do not violate)
- Never touch `config/settings_data.json` or `animations_type` (not in scope, this spec only
  touches `sections/footer.liquid`).
- No new colors, no new fonts. Every color must be one of the existing CSS vars already
  defined in this file's `.tft { ... }` block (`--tft-ink`, `--tft-sand`, `--tft-rose`,
  `--tft-taupe`, `--tft-ink78`, `--tft-sand72`, `--tft-hair`) or a documented low-opacity rgba
  derived from one of those (e.g. for the hairline divider) — do not invent a new hex value.
- Do not change the legal row's underlying Liquid logic (localization form, copyright year,
  policy URLs) — restyle layout only.
- Keep the existing small-logo mask technique and `settings.logo` source — do not swap to a
  different image format or hardcode a URL.
- Run `shopify theme check` after editing. Baseline ~216 pre-existing offenses. Zero NEW
  errors/warnings allowed in `sections/footer.liquid`.
- Commit locally with a clear message (do not push — @taurra-shop pushes via Admin API after
  independently verifying against the live preview).

## Verification steps (confirm before reporting done)
1. `shopify theme check` — confirm no new offenses vs baseline in footer.liquid.
2. Confirm the ghost mark element exists, uses `settings.logo` as its mask source (same
   technique as the existing small logo), has `opacity` in the 0.08–0.12 range, is
   `aria-hidden="true"`, and is clipped by the parent's `overflow: hidden` (does not cause
   horizontal or vertical page overflow).
3. Confirm the top row shows the small logo + brand statement side-by-side at desktop width
   and stacked at mobile width (390px), with zero horizontal scroll at either width
   (`document.body.scrollWidth === window.innerWidth`).
4. Confirm the legal row's Liquid output is unchanged (same copyright year logic, same policy
   links, same language-selector form markup) — only its CSS layout changed.
5. Report exact line numbers changed and a short diff summary.
