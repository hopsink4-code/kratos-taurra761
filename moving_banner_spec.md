# Spec: premium moving holiday-sale banner — Design Preview page ONLY

## Scope lock (read first)
- Touch ONLY `sections/taurra-redesign-preview.liquid` in this repo
  (`/Users/nadilperera/Taurra/Website/shrine-work/`). Do not touch any other
  section, template, snippet, or asset file. Do not touch the real PDP, the
  site-wide announcement bar, or any live theme setting.
- This section renders on the standalone page `/pages/redesign-preview` only.
  All CSS must stay scoped under the existing `{{ s }}` selector pattern
  (= `#shopify-section-{{ section.id }}`) already used throughout this file —
  grep the file for `{{ s }}` to see the convention before writing any CSS.
- All new class names must be prefixed `trp-` (existing convention in this file)
  and kept under 25 characters.
- Do not touch `license`/`animations_type` anywhere in the theme. Do not run
  any Admin API push yourself — stop after the local file is edited and
  verified in a local static-HTML test render (see Verification). A human
  will review your diff and push it live.

## Context: what exists today
There is currently a plain single-line text banner/ticker treatment implied by
the task ("the above section" = whatever currently sits as the top strip of
this page, if anything exists — check the file; if no such element exists yet,
you are building a brand NEW promo banner to insert at the very top of the
`.trp-root` wrapper, before the hero section). Read the full file first
(`sections/taurra-redesign-preview.liquid`, 648 lines) to find:
  1. The `{% style %}` block and its CSS custom properties (`--trp-chalk`,
     `--trp-oat`, `--trp-obsidian`, `--trp-clay`, `--trp-carbon`, `--trp-basalt`,
     `--trp-umber`, `--trp-pumice`, fonts `--trp-serif`/`--trp-sans`/`--trp-mono`).
  2. Where the hero section (`.trp-hero`) begins, so the new banner can be
     inserted immediately above it, inside `.trp-root`.
  3. The JS IIFE at the bottom of the file (scoped to `root =
     document.getElementById('shopify-section-{{ section.id }}')`) — add any
     new banner JS inside this SAME IIFE, do not create a second one.

## Research phase (do this BEFORE writing any code)
1. Web-search for real, currently-shipping premium DTC/e-commerce moving
   announcement-bar / marquee designs for 2025-2026 holiday sales — look at
   brands like Manscaped, Blissy, Ridge, Caraway, OSEA, Dr. Squatch, Solawave,
   Weezie for their current top-of-page scrolling promo bars. Use WebSearch
   and WebFetch; if a brand's live site blocks fetches, search for recent
   screenshots/descriptions instead (archive.org, review articles, Reddit
   threads describing the UX) rather than guessing.
2. The reference screenshot that triggered this task (Manscaped's current
   Cyber Week banner) looked like this — match or EXCEED this quality bar,
   do not just copy it verbatim:
   - Single-row horizontal banner, full width, near the top of the page.
   - Warm gradient background (cream → bronze/copper), white rectangular
     "CYBER OFFER"-style badge on the left in bold caps.
   - Main promo message in light/white text with an underlined bold
     "Shop Now"-style link/CTA inline in the same line.
   - Small decorative imagery on the right (gift boxes) reinforcing the
     holiday theme.
   - A pause/play icon on the far right since the content auto-scrolls
     (marquee/ticker behavior, continuous horizontal movement, not a static
     banner).
3. Identify 2-3 concrete ways to make ours BETTER than that reference, e.g.:
   - Smoother/more premium motion (true CSS `@keyframes` infinite marquee with
     seamless looping — duplicate the content once and translate -50%, not a
     JS-interval hack that jumps/stutters).
   - A true pause-on-hover AND an accessible pause/play toggle button (not
     just decorative — must actually pause the `animation-play-state`).
   - Respect `prefers-reduced-motion: reduce` — freeze the marquee (not
     remove it) when that media query matches. This file already has a
     reduced-motion block near the end of the `{% style %}` section
     (`@media (prefers-reduced-motion:reduce)`) — add to it, don't duplicate it.
   - Use Taurra's own brand tokens (Chalk/Oat/Obsidian/Clay/Carbon — see list
     above) instead of Manscaped's gold/bronze, so it reads as premium-Taurra,
     not a copy. A good direction: Obsidian or Carbon background with Chalk
     text and a Clay accent badge/icon (matches the dark CTA language already
     used elsewhere in this file, e.g. `.trp-cta` and `.trp-foot`).
   - Keep typography consistent with the rest of the page (`--trp-sans` for
     body copy, `--trp-mono` uppercase for the small badge label — same
     pattern as `.trp-label` elsewhere in this file).
4. Write a short summary (3-6 bullet points) of what you found and the 2-3
   specific "better than Manscaped" choices you're making, into a NEW file
   `moving_banner_research_notes.md` in this same repo root. This is for
   human review, not for display on the page.

## Content (confirmed by the owner — use literally, do not invent other copy)
Holiday-sale advertisement, same spirit as Manscaped's Cyber Week banner:
- Badge label: `HOLIDAY SALE` (uppercase, bold, boxed — in Clay `#B98B6F` or
  Obsidian, your call based on contrast testing against the chosen banner bg)
- Main message: `Save 25% sitewide for the holidays.` followed by an inline
  bold/underlined CTA text `Shop now` (link target: `{{ trp_p.url }}` — same
  product the rest of this page links to; reuse the `trp_p` liquid variable
  already assigned near the top of the file, do not re-query the product)
- This is DESIGN-PREVIEW content only — no real discount code needs to exist
  yet; it is static promotional text, not wired to an actual cart discount.

## Implementation requirements
- Pure CSS `@keyframes` marquee: a `<div class="trp-marquee">` containing TWO
  identical copies of the message `<span>` back to back (for seamless looping)
  inside an `overflow:hidden` track, animated via `transform: translateX()`
  from 0 to -50% on a `linear infinite` timer. Pick a speed that reads as
  "moving but legible" — roughly 30-45s for one full loop at normal content
  length (test by eye in your local render, adjust if it feels too fast/slow).
- Pause/play control: a small icon button (reuse the simple SVG icon pattern
  already in this file if one exists for a comparable control, otherwise a
  minimal inline SVG pause/play glyph) that toggles a class on the marquee
  track switching `animation-play-state` between `running`/`paused`, with
  correct `aria-label` text that flips between "Pause scrolling message" /
  "Resume scrolling message", AND actual hover-pause via CSS
  (`:hover { animation-play-state: paused }`) as a fallback/enhancement.
- `prefers-reduced-motion: reduce`: the animation must not auto-play; either
  disable the keyframe animation entirely (static single copy, no duplicate
  content, no translate) or set `animation: none` — follow whichever of
  these the rest of this file's reduced-motion block already does for
  consistency (read it first).
- Insert the whole banner at the very top of `.trp-root`'s rendered markup,
  before the hero `<div class="trp-hero">` section, as its own clearly
  commented block (`<!-- 0 · HOLIDAY BANNER -->` to match this file's existing
  numbered-comment convention, e.g. `<!-- 9a · REVIEWS -->`).
- All new CSS lives in the existing `{% style %}` block, using `{{ s }}`
  prefixing exactly like every other rule in the file.
- All new class names prefixed `trp-`, none exceeding 25 characters
  (e.g. `trp-marquee`, `trp-marquee-track`, `trp-marquee-item`,
  `trp-marquee-badge`, `trp-marquee-toggle` — all compliant, verify any new
  name you invent against this limit).

## Verification (must complete before reporting done)
1. Run `shopify theme check` (or equivalent liquid lint if that command isn't
   available — check `package.json`/repo root for the right command) on the
   touched file; confirm zero NEW offenses versus `git stash` baseline.
2. Build a minimal static HTML test harness locally (extract just the new
   banner's HTML + the relevant CSS variables + the new CSS block into a
   standalone `.html` file under `/tmp/`, open via a headless browser or any
   available render check) and confirm:
   - The marquee visibly moves continuously (sample `getAnimations()` /
     `currentTime` at two points in time and confirm the delta — do not judge
     motion from a single screenshot).
   - The pause button actually freezes `animation-play-state` when clicked
     (toggle it, re-check `getAnimations()[0].playState === 'paused'`).
   - `prefers-reduced-motion: reduce` (emulate via CDP or a media-query
     override) results in no running animation.
   - No horizontal overflow/clipping of the badge, message, or CTA text at
     both ~1440px and ~390px widths.
3. Report a clear summary: what you built, the 2-3 ways it beats the
   Manscaped reference (tie back to your research notes), confirmation that
   ONLY `sections/taurra-redesign-preview.liquid` was modified (plus the new
   `moving_banner_research_notes.md`), and that theme-check is clean.
4. Do NOT commit to git, do NOT push to the Shopify Admin API, do NOT touch
   any other file. Leave the working tree as-is for human review. State
   explicitly in your final report that you stopped here per these
   instructions.
