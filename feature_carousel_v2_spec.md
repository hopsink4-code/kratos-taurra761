# Spec: Rebuild the feature carousel section — upgrade mandate, not a clone

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront).
The file is isolated: every selector/id/class is already prefixed `trp-`, every CSS rule is
scoped under `{{ s }}` (`#shopify-section-{{ section.id }}`), and the JS is a self-contained IIFE.
Keep that isolation pattern exactly — nothing in this file may leak to any other page.

There is an existing "feature carousel" block in this file — markup + scoped CSS + a `<script>`
IIFE — currently sitting right before the line `<!-- sticky buy bar: shows once the hero CTA
scrolls out of view -->`. It renders 4 slides (oat placeholder block + headline + copy),
clay circular prev/next arrows, 4 dots, with a next-slide "peek." **The owner has reviewed it
live and judged it too basic/amateur next to the reference it was modeled on (Manscaped's
product-feature carousel).** Your job: REPLACE that entire block (markup, its CSS inside the
`{% style %}...{% endstyle %}` block, and its `<script>` block) with a genuinely more premium,
more polished version. Full creative authority on how — see "What's open" below.

## Reference (for structural/interaction ingredients ONLY — do not clone pixel-for-pixel)
Manscaped's PDP ("The Body Buffer") carousel, reverse-engineered live via Wayback Machine
(their live site Cloudflare-blocks direct fetch) at
`http://web.archive.org/web/20250830045142/https://www.manscaped.com/products/the-body-buffer`.
Confirmed structure (grep the live Wayback DOM yourself if you want to re-verify — don't trust
this paraphrase as gospel):
- The underlying content model is 8 full-width feature "bands" (one claim per band: image ~58%
  width + a small circular icon + bold headline + 1-2 sentence body), alternating which side the
  image sits on, alternating light/dark background between bands. That alternation + the icon are
  why it reads as premium rather than samey.
- Wrapped in a carousel: active slide large, next slide visibly peeking off the right edge,
  bottom-center circular arrow buttons, dot pagination, horizontal slide transition.
- Real product macro photography is the backbone of why it looks expensive — ours uses oat
  placeholder blocks (NO real photos exist yet; the owner supplies those later). Your job is to
  make the STRUCTURE, MOTION, and TYPOGRAPHY read premium even with flat placeholder blocks
  standing in for photos — don't rely on imagery to carry the design.

## What's open (your call, use real design judgment — this is the actual ask)
The owner's complaint is "ours looks so basic" — so the brief is an upgrade, not parity. Consider
(not mandatory, pick what you think is actually better):
- Alternating light/dark slide backgrounds (chalk vs. carbon/obsidian) across the 4 slides, not
  one flat background for all of them — this was the single biggest "premium" driver in the
  reference and ours currently has none of it.
- A small circular icon per slide (line-art, currentColor, simple) next to/above each headline —
  reuse the existing icon system/pattern in this repo if one exists (check
  `snippets/taurra-animated-icon.liquid` for the established visual language — matte icons,
  sandstone/ink/dusty-rose tokens) rather than inventing a new icon style from scratch.
- Richer slide transition: don't just translateX — consider a slight scale/opacity shift on the
  inactive peeking slide, a subtle parallax between the placeholder block and its text, or a
  progress indicator instead of (or alongside) dots.
- A more considered typography hierarchy inside each slide: weight CONTRAST (400 body / 700 only
  on the headline or a kicker label), not uniform weight — see "AI-made look" tell #1 below.
- A kicker/eyebrow label per slide (e.g. "01 — TEXTURE") IF you do it without creating a repeated
  pill/badge that reads as a stock AI-generated tell (see anti-generic checklist below).
- Arrow/dot styling: current clay-circle is fine as an ingredient, but reconsider size, hover
  state (lift? fill-in? scale?), and whether a thin progress bar reads more premium than dots.
- Slide count: stay at 4 unless you have a specific reason more/fewer reads better — 4 is the
  owner's explicit choice from an earlier clarify(), don't silently change it without a strong
  reason stated in your summary.

## What's locked (brand LAW — do not deviate)
Palette/type/motion tokens are NOT negotiable, pulled directly from this repo's own law files
(`DESIGN.md`, `MOTION.md`) and the preview section's own already-scoped CSS custom properties
(defined near the top of `sections/taurra-redesign-preview.liquid`, in the `{% style %}` block):
```
--trp-chalk:    #F9F7F2   (page/light background)
--trp-oat:      #E8E0D4   (placeholder-block fill, light card bg)
--trp-obsidian: #201F22   (darkest background — use for a "dark slide" if you do alternation)
--trp-carbon:   #1E1C1A   (primary text/ink)
--trp-clay:     #B98B6F   (the ONE interactive accent — arrows, active dot, any CTA-like element)
--trp-umber:    #6A5446   (secondary accent text, already used for the video-stories section)
--trp-basalt:   #9B9D99 / --trp-pumice: #9D988F   (muted secondary text/borders)
--trp-ease:     cubic-bezier(.16,1,.3,1)   (the ONE easing curve used everywhere else in this
                file — MOTION.md also bans linear easing and manual-keyframe overshoot; use this
                cubic-bezier or a spring-like approximation, never linear)
--trp-serif:    'Newsreader', Georgia, 'Times New Roman', serif   (headlines)
--trp-sans:     'Hanken Grotesk', system-ui, 'Helvetica Neue', Arial, sans-serif   (body/labels)
```
Reuse these exact CSS variables (they're already defined in scope, don't redeclare). Durations
per MOTION.md: micro 150ms / standard 250ms / scene-entrance 400ms / scene-exit 300ms. Stagger
60-80ms if you stagger any text reveal. NEVER a gradient (repo-wide ban, both DESIGN.md and
MOTION.md state this explicitly). NEVER a second accent color alongside clay for interactive
elements — single-accent rule is load-bearing per DESIGN.md.

Shrine Pro theme quirks (apply if relevant to anything you touch):
- margin/padding values in steps of 3
- this file's own section-wrapper padding convention is 42-45px top/bottom for full sections
  (grep `.trp-sec{` rules elsewhere in the file for the exact pattern before adding a new one)
- block/class names you introduce should stay under ~25 chars where they'd ever become a Shopify
  block name (not strictly required for plain CSS classes, but keep names short and `trp-`
  prefixed per the existing convention)

## Anti-generic checklist (read before finishing, verify your own output against it)
This repo's own skill notes have caught generic/"AI-made" output before — self-check against all
four tells before calling this done:
1. Not all-one-weight text. Headline gets real display weight; body stays 400.
2. Imagery absence is expected here (placeholders only) — compensate with alternation,
   typography, and motion, don't just leave it flat.
3. No stock vocabulary — no floating pill-eyebrow repeated identically on every slide, no
   generic "arrow-in-circle-button" if every icon in the whole design already looks exactly like
   that (vary it or make it clearly intentional), no "Learn more →" style link text.
4. If you add icons, they should share ONE visual formula with each other (don't make slide 1's
   icon a different stroke-weight/style than slide 3's).
Also run the repo's own anti-slop scanner if present:
`python3 ~/.claude/skills/tastemaker/scripts/anti_slop_scan.py` against a saved copy of your
rendered section HTML, if that script exists in this environment — if it's not present, skip it,
don't block on it.

## Technical constraints
- Keep the exact same section anchor point: the new block must still sit immediately before the
  `<!-- sticky buy bar: shows once the hero CTA scrolls out of view -->` comment, and the
  `<script>` for it must be placed BELOW its own markup in the file (a prior bug: a script placed
  above its section's markup queries an empty DOM and silently no-ops — verified painfully this
  session, don't repeat it).
- Scope every new CSS rule under `{{ s }}` exactly like the rest of the file already does. Any
  rule targeting a `button` element specifically may need to be scoped under `{{ s }} .trp-root
  <your-class>` (not just `{{ s }} <your-class>`) — this file has a pre-existing site-wide
  `.trp-root button{background:transparent;...}` reset with specificity (1-1-1) that silently
  beats a plain scoped class rule (1-1-0). Verify any button-like element's computed
  background-color in a real browser DOM check — don't trust that the CSS rule you wrote "should"
  win.
- Any placeholder `<div>` standing in for an image must NOT be left completely empty — this
  theme has a global `div:empty{display:none}` rule that silently hides empty divs. Put `&nbsp;`
  or similar non-empty content inside any placeholder div, exactly like the existing placeholder
  divs in this same block already do (grep `trp-fc-media` for the current pattern before you
  delete it).
- Preserve keyboard accessibility and `prefers-reduced-motion` handling the rest of the file
  already applies elsewhere (grep `prefers-reduced-motion` in this file for the existing pattern
  and extend it to cover whatever new motion you add).
- No new external dependencies/libraries — vanilla CSS + vanilla JS only, matching every other
  section in this file.

## Verification (do this yourself before ending your turn)
1. `shopify theme check --path .` from the repo root — confirm your change adds ZERO new
   offenses vs. the pre-existing baseline (re-derive the baseline fresh: `git stash`, run theme
   check, note the total, `git stash pop`, re-run, diff totals — don't trust a hardcoded number).
2. Local-only commit (do NOT push to any remote) with a clear message describing what changed and
   why, referencing this spec file.
3. In your final summary, state plainly: what structural/motion/typography choices you made and
   why, which anti-generic checklist items you specifically addressed, and exact CSS variable
   names used for every color (so the orchestrating agent can grep-verify no raw hex/gradient was
   introduced).

Do not touch any other section in this file. Do not touch `templates/*.json`, any other `.liquid`
file, or `config/settings_data.json`. Local commit only — the orchestrating agent (@taurra-shop)
will push to the live theme and do the real-browser verification pass afterward.
