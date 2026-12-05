# Spec: Redesign the holiday promo banner (top announcement bar) — desktop + mobile

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront,
isolated under `trp-` prefix / `{{ s }}` or `{{ ps }}` scoping — keep that pattern exactly).

The banner is section "0 · HOLIDAY BANNER" near the top of the file (search for
`<!-- 0 · HOLIDAY BANNER -->`, implementation is `.trp-promo` and its children, CSS block starts
around the comment "0 · holiday banner: real sliding carousel matching Manscaped's Super Banner").
It's a real sliding carousel: fixed badge, flex track of slides that transforms left on a 5s
autoplay timer, re-parented via inline script to the very top of `<body>` so it renders above the
sticky header. Read the current markup/CSS/JS yourself first — don't rebuild blind.

Current content: badge "Holiday sale" (clay background) + 4 rotating slides ("Save 25% sitewide
for the holidays. Shop now" / "Free tracked shipping on every order" / "Canada 10-20 business days
· US 8-15" / "30-day returns, refunded in full") + a pause/play toggle button + two small
decorative "peak" images on the far right (`trp-banner-present-v7.png` / `trp-banner-present2-v2.png`,
amber/gold ribbon-ish close-up photography) sized as thin flex slots (11% and 8% of bar width).

## The owner's complaint (verbatim problems found via live screenshot + vision review)
**Desktop:** Reads as a flat, generic SaaS/e-commerce top-bar. The two decorative "ribbon" thumbnails
on the right feel like an afterthought — small, cropped square thumbnails bolted onto the end of the
bar rather than an integrated design element. Nothing about it signals "premium."

**Mobile (390px) — actively broken, not just mediocre:**
- Text wraps awkwardly mid-phrase ("Canada 10-2 business day 8-15" — the slide text overflows and
  wraps into a cramped, confusing two-line mess, numbers get visually mangled)
- The decorative ribbon image gets abruptly cropped at the viewport edge
- Four elements (badge, scrolling text, pause icon, ribbon image) are all crammed into one row with
  no breathing room — it reads chaotic on a small screen
- Overall: looks like an unfinished component, not a real design decision

## The brief
Rebuild this banner — both the desktop and mobile layouts — so it reads premium and resolves the
mobile breakage completely. This is NOT "shrink the desktop version until it fits" — mobile needs
its own deliberate layout decision, same as desktop needs its own.

Open questions, your design judgment:
- Keep the decorative ribbon/gift imagery at all? If kept, treat it as an actual design element
  (not a cropped afterthought) — could be a single tasteful motif instead of two, could move
  position, could be reworked entirely. If you think dropping it entirely in favor of a cleaner
  typographic-only bar reads more premium, that's a valid call — make the case in your summary.
- Whether the slide text needs shortening/restructuring for mobile specifically (e.g. a shorter
  mobile-only copy variant) rather than just relying on wrapping.
- Whether the carousel/rotation mechanic itself is even worth keeping vs. a simpler static
  multi-item bar, given how cramped rotation + controls got on mobile. Keep if you can make it work
  elegantly at 390px; simplify if that's what actually reads premium at small sizes.
- Exact typography, spacing, icon treatment — anything not locked below.

## What's locked (brand LAW — do not deviate)
```
--trp-chalk:    #F9F7F2
--trp-oat:      #E8E0D4
--trp-obsidian: #201F22
--trp-carbon:   #1E1C1A
--trp-clay:     #B98B6F   (the ONE interactive accent)
--trp-umber:    #6A5446
--trp-ease:     cubic-bezier(.16,1,.3,1)   (the ONE easing)
--trp-serif:    'Newsreader', Georgia, 'Times New Roman', serif
--trp-sans:     'Hanken Grotesk', system-ui, 'Helvetica Neue', Arial, sans-serif
```
Reuse the existing custom properties, don't redeclare. NEVER a gradient anywhere (hard ban). NEVER
a second accent color competing with clay. No raw hex outside these tokens.
Motion durations per MOTION.md: micro 150ms / standard 250ms / scene-entrance 400ms / scene-exit
300ms. Respect `prefers-reduced-motion` — the file already has a reduced-motion block, extend it,
don't duplicate it.

## Technical constraints
- This section re-parents itself to the top of `<body>` via inline script — keep that mechanic
  working (it's why it's scoped with `{{ ps }}` / the id on `.trp-promo` rather than `{{ s }}`).
- Any button-like element needs to beat `.trp-root button{background:transparent}` (1-1-1
  specificity) — verify computed background-color in a real browser check.
- No empty `<div>`s (theme's global `div:empty{display:none}` hides them silently) — any decorative
  element needs real content or must be a background-image on a non-empty element.
- No new external dependencies. Vanilla CSS + vanilla JS only.
- If you keep the two asset images, their filenames are `trp-banner-present-v7.png` and
  `trp-banner-present2-v2.png` (already uploaded to this theme's assets) — reuse via `asset_url`,
  don't re-upload or rename unless you have a good reason, and say so if you do.

## Anti-generic checklist (self-check before finishing)
1. Mobile is not an afterthought scaled-down desktop — it has its own deliberate composition.
2. No cut-off/cropped imagery at any viewport width you test.
3. No awkward mid-word or mid-number text wrapping at 390px — if a slide's copy genuinely can't
   fit on one line at small width, either shorten the copy or change the layout, don't just let the
   browser wrap it badly.
4. Real weight/spacing decisions, not just "make it smaller."

## Verification (do yourself before ending your turn)
1. `shopify theme check --path .` — re-derive baseline fresh (checkout prior commit, run check,
   note total, restore, re-run, diff) — confirm zero new offenses vs that fresh baseline.
2. Local-only commit (never push to a remote) with a clear message.
3. In your final summary: describe exactly what changed for desktop and what changed for mobile
   (they may differ structurally, that's fine and expected), confirm no raw hex/gradients
   introduced (grep-checkable), and flag anything you think still needs another pass.

Do not touch any other section in this file, any other `.liquid` file, any `templates/*.json`
file, or `config/settings_data.json`. Local commit only — @taurra-shop pushes live (to the preview
page only — this banner is NOT on the real storefront) and does the real-browser verification pass
afterward, at both desktop and 390px mobile widths.
