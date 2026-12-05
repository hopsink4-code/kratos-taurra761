# Spec: Redesign the "5K+ happy customers" video-stories section to look more premium

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront,
isolated under `trp-` prefix / `{{ s }}` scoping — keep that pattern exactly).

Section is "10 · VIDEO STORIES" (search for `<!-- 10 · VIDEO STORIES -->`), class `.trp-vs`. It's a
horizontal-scroll-snap carousel of 10 vertical (9:16) video cards: headline "5K+ happy customers.
Watch it in real hands.", subhead, then a track of cards each with a `<video>` (muted, loop,
poster image), a circular play button overlay, a "Shop Now" CTA that appears pre-play and hides on
play, an optional mute/unmute button on cards with audio, and a thin scroll-progress bar beneath
the whole track. JS handles: play/pause-on-click, progress-bar sync with scroll position, state
classes like `.is-started` that hide the play button + CTA once a video starts. Read the current
markup/CSS/JS yourself first (search `.trp-vs` for the full block, JS is in the `<script>`
immediately after the section's closing `</div>`) — don't rebuild blind, and preserve every
existing behavior listed above exactly, just make it look and feel premium.

## The owner's complaint (verbatim problems found via live screenshot + vision review)
This section currently reads like a stock Shopify UGC-carousel template, not a premium brand
moment:
1. **No visible play affordance treatment** — thumbnails look static/flat, the "tap play"
   instruction in the subhead isn't backed up by a confident, obviously-interactive play button
   design.
2. **Plain, basic scroll-progress bar** — just a flat gray bar with a dark segment, no numbering,
   no refinement, reads like a leftover default carousel UI element rather than a designed
   component.
3. **Overall composition feels like "a row of thumbnails," not an art-directed section** — generic
   spacing, no sense of hierarchy or editorial intention around the video grid itself.
4. **Typography pairing (serif headline + plain gray subhead) under-executes** — reads flat, no
   real visual interest in the heading area.

Note: the actual video content itself (real customer-submitted UGC) is placeholder/real media
content, not something you're changing — the brief is about the SURROUNDING DESIGN: card
treatment, play button, progress indicator, section composition, type pairing. Don't touch what
videos/images are referenced (keep all `trp_vs_videos`/`trp_vs_posters`/`trp_vs_captions`/
`trp_vs_speeds`/`trp_vs_audio` liquid arrays and the for-loop exactly as-is).

## The brief
Redesign the section's visual language to feel premium/boutique, not template. Everything listed
below is your design judgment — pick what actually elevates it:
- Play button: give it real presence — size, elevation/shadow-free depth (NO drop shadows per
  brand law, use border/ring/scale treatments instead), hover/press states, maybe a subtle ring or
  halo using an existing token instead of a flat circle.
- Progress indicator: redesign as something that reads intentional — could be numbered
  segments (echoing the segmented progress bar pattern already used elsewhere in this file for
  the feature carousel, search `trp-fc-seg` for that reference if you want visual consistency
  across sections), a thinner refined track with a clay-colored active fill, or your own better
  idea.
- Card treatment: border, corner radius, hover lift, poster-image framing — refine without adding
  heavy shadows or gradients.
- Headline/subhead pairing: rework the type hierarchy so the "5K+ happy customers" stat and
  "Watch it in real hands" line read with real editorial weight, same caliber as other section
  headlines in this file.
- Section padding/rhythm, gap between cards, whether the first/last card should have extra
  breathing room at the scroll edges — polish these details.
- Caption/attribution treatment if you think adding a small caption overlay (using the existing
  `caption` per-video liquid variable, already available, currently unused in markup beyond
  aria-label) would read more premium than caption-less thumbnails — your call, optional.

## What's locked (brand LAW — do not deviate)
```
--trp-chalk:    #F9F7F2
--trp-oat:      #E8E0D4
--trp-obsidian: #201F22
--trp-carbon:   #1E1C1A
--trp-clay:     #B98B6F   (the ONE interactive accent)
--trp-umber:    #6A5446
--trp-line:     (existing border-color token, reuse don't redeclare)
--trp-ease:     cubic-bezier(.16,1,.3,1)   (the ONE easing)
--trp-serif:    'Newsreader', Georgia, 'Times New Roman', serif
--trp-sans:     'Hanken Grotesk', system-ui, 'Helvetica Neue', Arial, sans-serif
```
Reuse existing custom properties, don't redeclare them. NEVER a gradient anywhere (hard ban).
NEVER a drop-shadow/box-shadow with blur (flat/ring treatments only — check how other sections in
this file handle elevation, follow that pattern). NEVER a second accent color competing with clay.
No raw hex outside these tokens. Headline weight 400 per DESIGN.md (use size/italic-pairing for
contrast, the pattern already used successfully elsewhere in this file, not bold weight).
Motion durations per MOTION.md: micro 150ms / standard 250ms / scene-entrance 400ms / scene-exit
300ms. Respect `prefers-reduced-motion` — this file already has a reduced-motion block, extend it,
don't duplicate it.

## Technical constraints — these are real, functioning mechanics, preserve them exactly
- Horizontal scroll-snap track (`.trp-vs-track`, `overflow-x:auto`, `scroll-snap-type:x mandatory`)
  must keep working — this is how users browse the 10 cards.
- The JS state machine (play/pause, `.is-started` class toggling play-button/CTA visibility,
  scroll-progress sync, mute/unmute per card) must keep working exactly as today — you're
  restyling, not rewriting behavior. If your new progress-indicator design changes the markup
  structure the JS reads from (e.g. `.trp-vs-progress`/`.trp-vs-bar` selectors), update the JS to
  match, and test it actually still functions.
- Any button-like element needs to beat `.trp-root button{background:transparent}` (1-1-1
  specificity) — verify computed background-color in a real browser check.
- No empty `<div>`s (theme's global `div:empty{display:none}` hides them silently).
- No new external dependencies. Vanilla CSS + vanilla JS only.
- Keep all 10 video cards and their exact liquid data arrays unchanged.

## Anti-generic checklist (self-check before finishing)
1. Play button and progress bar should look like deliberate brand components, not library
   defaults — compare mentally against the feature-carousel's segmented progress bar (`trp-fc-seg`)
   for the bar of quality this file already hits elsewhere.
2. No shadows/gradients introduced anywhere.
3. Real typographic hierarchy in the heading block, not just "serif + gray text."
4. Card hover/interaction states feel tactile, not just color swaps.

## Verification (do yourself before ending your turn)
1. `shopify theme check --path .` — re-derive baseline fresh (checkout prior commit, run check,
   note total, restore, re-run, diff) — confirm zero new offenses vs that fresh baseline.
2. Confirm the carousel still scrolls/snaps, play buttons still toggle video playback and hide
   correctly, progress bar still syncs with scroll position, mute buttons still toggle — actually
   exercise this in a headless browser check if you can, don't just assume CSS-only changes are
   safe when you touched markup structure.
3. Local-only commit (never push to a remote) with a clear message.
4. In your final summary: describe exactly what changed (play button, progress indicator, card
   treatment, type pairing), confirm no raw hex/gradients/box-shadows introduced (grep-checkable),
   confirm the JS/interaction mechanics still work, and flag anything you think still needs another
   pass.

Do not touch any other section in this file, any other `.liquid` file, any `templates/*.json`
file, or `config/settings_data.json`. Local commit only — @taurra-shop pushes live (to the preview
page only — never the real storefront) and does the real-browser verification pass afterward.
