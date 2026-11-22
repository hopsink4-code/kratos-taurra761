# Build spec: Footer top-zone v2 — Option B "Weighted Newsletter" (approved, minus promise-row redesign)

## Context
Nadil approved Option B from two mockups presented for the footer's TOP zone (newsletter +
nav columns, the part above the dark ghost-watermark closing band already shipped). He said
"option b is good but get rid of the bottom part with the check amkrs we don't need that
aprt here" — meaning: build Option B's newsletter+nav redesign, but do NOT apply Option B's
reimagined promise-row treatment (icon + stacked bordered-pill cells). Leave the EXISTING
`.tft__promise` 4-cell guarantee row completely untouched — same markup, same styling, same
position. This spec only touches the zone above it.

## Scope
ONLY `sections/footer.liquid`. Do not touch any other file. Do not touch `.tft__promise` or
anything in `.tft__close` (the already-shipped ghost-watermark band) — those are out of scope
and already correct.

## What's live now (lines ~202-298, `.tft__top`)
Two-zone grid: `.tft__left` (newsletter block + brand tagline/address/social icons) on the
left, `.tft__cols` (two `.tft__colwrap` divs: Shop+Company, then Help) on the right, via
`.tft__top { display: grid; grid-template-columns: 2fr 3fr; column-gap: 72px; }`.

## What to build (restructure `.tft__top` layout + its contents, keep ALL Liquid logic)

1. **Grid ratio**: change `.tft__top` from `grid-template-columns: 2fr 3fr` to a wider
   newsletter lane, e.g. `grid-template-columns: 2.1fr 1fr` (matches the approved mockup's
   proportions more closely than the current 2:3 split — newsletter gets noticeably more
   width relative to the nav columns).

2. **Vertical divider**: add a hairline vertical divider between the newsletter zone and the
   nav columns zone — e.g. on `.tft__left`, add `position: relative;` and an `::after`
   pseudo-element: `position: absolute; right: -36px (half of column-gap); top: 4px; bottom:
   4px; width: 1px; background: rgba(31, 20, 16, 0.12);` (a neutral low-opacity ink line
   already consistent with other hairlines in this file — do not invent a new color. Check if
   this file already defines an ink-based low-opacity rgba token; if so reuse it instead of
   this literal value).

3. **Eyebrow label** (new): add a small uppercase label ABOVE the "Join the list" `<h2>`,
   e.g. `<p class="tft__eyebrow">Stay in the loop</p>` with
   `font: 700 11px/1.2 var(--tft-body); letter-spacing: 0.12em; text-transform: uppercase;
   color: var(--tft-rose);` (reuses the existing rose accent token, no new color). Insert it
   as the first child inside `.tft__nl`, before the existing `<h2 class="tft__disp tft__nlh">`.

4. **Bottom-row restructure inside the newsletter block**: currently `.tft__brand` (tagline +
   address + social icons) sits as one block below the form/consent text, full width. Restyle
   it as a flex row at the BOTTOM of the newsletter column: tagline+address on the left,
   social icons on the right, same row — `display: flex; justify-content: space-between;
   align-items: flex-end; flex-wrap: wrap; gap: 24px;`. Keep the exact same Liquid markup
   inside `.tft__brand` (the `<p>` tagline, `<p class="tft__addr">`, and the
   `{%- if has_social_icons -%}` block with its `.tft__follow` icons) — only change the
   CSS layout, not the structure. If `has_social_icons` is false (currently blank per live
   settings, both Instagram and Facebook ARE now set so icons should render — verify this
   works correctly with real icons, not just the empty-state fallback).

5. **Nav columns tightening**: currently two `.tft__colwrap` divs (Shop+Company together in
   one column, Help alone in the second). Per the approved mockup, restructure to a tighter
   2×2-feeling grid: Shop and Company as two separate columns side by side, Help spanning or
   sitting as a third — but since we only have 3 link groups (Shop, Company, Help) and not 4,
   use `.tft__cols { display: grid; grid-template-columns: 1fr 1fr; column-gap: 32px; row-gap:
   40px; }` with each `.tft__grp` (Shop, Company, Help) as its own direct grid item (remove
   the current `.tft__colwrap` wrapper divs grouping Shop+Company together — un-nest them so
   there are three `.tft__grp` divs sitting directly in the `.tft__cols` grid: Shop top-left,
   Company top-right, Help below spanning or in whichever cell reads cleanest — use your
   judgment on exact placement within this 2-col grid, verify it looks balanced, not
   lopsided, live).
   - Update `.tft__label` to add a bottom border matching the approved mockup's underlined
     header look: `padding-bottom: 10px; border-bottom: 1px solid var(--tft-hair);` (reuse
     the EXISTING `--tft-hair` var already defined in this file — check it exists before
     assuming, grep the `:root`-equivalent `.tft {...}` block at the top of the file).

6. **Do NOT touch `.tft__promise`** — it stays exactly as currently coded (plain 4-cell
   bordered row with text-only guarantee statements, no icons). This was explicitly excluded
   by Nadil ("get rid of the bottom part with the check marks we don't need that part here").

7. **Mobile** (existing `@media screen and (max-width: 989px)` and `749px` blocks): verify the
   new vertical divider (`.tft__left::after`) is hidden/removed at the breakpoint where
   `.tft__top` collapses to `grid-template-columns: 1fr` (currently the 989px breakpoint) —
   a divider with no second column to divide from would look like a stray line. Also verify
   the new eyebrow label and restructured bottom-row-with-social-icons still read cleanly
   stacked on mobile widths (390px) with no overflow.

## Hard constraints (do not violate)
- Never touch `config/settings_data.json` or `animations_type` (not in scope).
- No new colors, no new fonts. Reuse only existing CSS vars already defined in this file's
  `.tft { ... }` block (`--tft-ink`, `--tft-sand`, `--tft-rose`, `--tft-taupe`, `--tft-ink78`,
  `--tft-sand72`, `--tft-hair`) — grep for them before writing any new rgba/hex value.
- Do not change ANY Liquid logic — the newsletter form's `{%- form 'customer' -%}` block, the
  social-icon `{%- if has_social_icons -%}` conditional, the nav link URLs, and all existing
  `assign` statements stay functionally identical. This is a CSS/structural restyle only.
- Do not touch `.tft__promise` (explicitly excluded) or `.tft__close`/`.tft__ghost` (already
  shipped, out of scope).
- Run `shopify theme check` after editing. Baseline ~216 pre-existing offenses. Zero NEW
  errors/warnings allowed in `sections/footer.liquid`.
- Commit locally with a clear message (do not push — @taurra-shop pushes via Admin API after
  independently verifying against the live preview).

## Verification steps (confirm before reporting done)
1. `shopify theme check` — confirm no new offenses vs baseline in footer.liquid.
2. Confirm `.tft__promise`'s markup is byte-for-byte unchanged in the diff (grep it in the
   before/after, confirm zero lines changed in that block).
3. Confirm the newsletter form's Liquid logic (`{%- form 'customer' -%}`, email input,
   consent text, error/success message blocks) is functionally unchanged — same diff check.
4. Confirm the social icons `{%- if has_social_icons -%}` block renders (both Instagram and
   Facebook URLs are set live, so icons should actually show, not just the empty-state path).
5. Confirm zero horizontal overflow at 1440px and 390px (`document.body.scrollWidth ===
   window.innerWidth`).
6. Report exact line numbers changed and a short diff summary.
