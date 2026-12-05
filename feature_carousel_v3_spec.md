# Spec: Feature carousel v3 — fix transition + photo dominance, raise it to premium/high-end

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront,
isolated under `trp-` prefix / `{{ s }}` scoping — keep that pattern exactly, same as every other
section in this file).

This is the THIRD pass on this one section. v1 (basic peek+arrows+dots) and v2 (alternating
light/dark editorial bands, Opus-built) were both reviewed live by the owner and rejected as not
premium enough. v2's specific problems, in the owner's own words:
1. **The peek is wrong.** Showing a sliver of the next slide is not what the reference
   (Manscaped's product carousel) actually does. Do NOT show any part of the next/previous slide
   at any time — only the active slide is visible.
2. **No zoom-in effect either** — the owner explicitly ruled out a "zoom into the photo" style
   transition after I floated it. Whatever transition you choose, it is NOT a peek and NOT a
   zoom.
3. **The photo doesn't dominate.** v2 used a 58/42 split (photo/text) side by side. The owner
   wants the placeholder/photo block to fill the large majority of the slide — explicitly
   80-90% of the slide width/area — with the text treated as a small overlay or caption ON TOP of
   the photo, not a separate side-by-side column competing for space.
4. **Overall direction: "make sure everything looks premium and high-end."** This is the actual
   bar — not a specific instruction, a quality standard. Treat every decision (type pairing,
   spacing, icon treatment, button/nav styling, caption placement, color use) as needing to read
   expensive and considered, the way the Manscaped reference does, not as a checklist to satisfy.

Read the CURRENT v2 markup/CSS/JS yourself first (`git show a34bcc1` or just read the file) to see
exactly what you're replacing and why the owner rejected it — don't rebuild blind.

## Reference (ingredients only, never pixel-clone)
Manscaped's PDP ("The Body Buffer") carousel: reverse-engineered via Wayback at
`http://web.archive.org/web/20250830045142/https://www.manscaped.com/products/the-body-buffer`
(their live site Cloudflare-blocks direct fetch). Confirmed facts: real macro product photography
fills nearly the entire slide; a small amount of text (headline + short line) sits as an overlay
near one edge/corner of the photo, not beside it in an equal column; navigation (arrows/dots) is
minimal and set apart from the photo, not fighting it for attention. The actual transition
mechanism between slides was NOT successfully confirmed from the DOM this session (worth
re-checking yourself if useful, but don't block on it) — the owner's instruction is clear
regardless: no peek of adjacent slides, no zoom-into-photo effect. Pick something that reads
premium: strong candidates are a clean crossfade (one slide's opacity goes to 0 as the next goes
to 1, no horizontal movement at all) or a full-bleed slide-in (the next slide slides in completely
covering the current one edge-to-edge, with zero sliver of any other slide ever visible). Your
call which, or something better — just confirm your choice against the two hard rules above
before finalizing.

## What's open (your design judgment)
- Which exact transition (crossfade vs. full-bleed slide vs. something you think is better) —
  just no peek, no zoom-in-on-photo.
- Caption/text treatment over the dominant photo: could be a bottom gradient-free scrim (NOT a
  gradient per DESIGN.md's gradient ban — use a flat semi-transparent color overlay instead, or
  no scrim at all if contrast works without one), a bordered card floating in a corner, or
  whatever reads most premium. Keep it legible against the placeholder block's flat color.
- Icon treatment, kicker/label style, nav controls (arrows/progress/counter) — carry over what
  worked from v2 if you think it's still good (the line-icon formula, the "Fig." numbering, the
  segmented progress bar were not part of the owner's complaints), or improve further at your
  judgment. The complaint was specifically the transition mechanic and the photo/text ratio, not
  necessarily everything else in v2.
- Whether slides keep alternating light/dark backgrounds now that photo dominates — reconsider
  this given the new proportions; if the photo now fills ~85% of the slide there may be very
  little background visible at all, so decide what's actually visible and premium in that case.

## What's locked (brand LAW — do not deviate, same as before)
```
--trp-chalk:    #F9F7F2
--trp-oat:      #E8E0D4
--trp-obsidian: #201F22
--trp-carbon:   #1E1C1A
--trp-clay:     #B98B6F   (the ONE interactive accent)
--trp-umber:    #6A5446
--trp-basalt:   #9B9D99 / --trp-pumice: #9D988F
--trp-ease:     cubic-bezier(.16,1,.3,1)   (the ONE easing, no linear, no manual overshoot)
--trp-serif:    'Newsreader', Georgia, 'Times New Roman', serif
--trp-sans:     'Hanken Grotesk', system-ui, 'Helvetica Neue', Arial, sans-serif
```
These are already declared as CSS custom properties near the top of the file's `{% style %}`
block — reuse them, don't redeclare. NEVER a gradient anywhere (hard ban, both DESIGN.md and
MOTION.md). NEVER a second accent color competing with clay. Headline weight stays 400 per
DESIGN.md (v2 solved the "needs weight contrast" problem via size/italic-pairing instead of bold
— that workaround is still valid, reuse it if it still fits).
Motion durations per MOTION.md: micro 150ms / standard 250ms / scene-entrance 400ms / scene-exit
300ms. Respect `prefers-reduced-motion` (grep the file for the existing pattern and extend it).

## Technical constraints (same as before, still apply)
- Block sits immediately before `<!-- sticky buy bar: shows once the hero CTA scrolls out of
  view -->`; its `<script>` must be placed BELOW its own markup in the file (a script above its
  section's markup queries an empty DOM and silently no-ops — this has bitten this exact file
  before).
- Scope every CSS rule under `{{ s }}`; any button-like element needs `{{ s }} .trp-root
  <your-class>` to beat the file's pre-existing `.trp-root button{background:transparent}` reset
  (1-1-1 specificity beats a plain 1-1-0 scoped class rule) — verify computed background-color in
  a real browser check, don't trust the CSS "should" win.
- Any placeholder `<div>` for a photo must not be left empty — the theme's global
  `div:empty{display:none}` rule hides empty divs silently. Keep non-empty content (e.g. the
  existing `&nbsp;` + figure-caption pattern from v2, or your own equivalent).
- No new external dependencies. Vanilla CSS + vanilla JS only.
- Keep 4 slides (owner's explicit, repeated choice).

## Anti-generic checklist (self-check before finishing)
1. Real weight/size contrast in type, not uniform weight.
2. Photo-dominant layout + caption treatment should compensate for the current lack of real
   photography (still only placeholder blocks) — motion, caption placement, and composition carry
   the premium feeling, not imagery yet.
3. No stock vocabulary (no repeated identical pill-eyebrow, no generic "Learn more →").
4. If icons are kept/added, one shared visual formula across all of them.

## Verification (do yourself before ending your turn)
1. `shopify theme check --path .` — re-derive the baseline fresh (`git stash`/checkout prior
   commit, run check, note total, restore, re-run, diff) — confirm zero new offenses in this file
   vs. that fresh baseline, don't trust a hardcoded number.
2. Local-only commit (never push to a remote) with a clear message referencing this spec.
3. Confirm in a real browser (or at minimum describe clearly) that at no point during any
   transition is any sliver of an adjacent slide visible, and that the dominant photo block is
   visually ~80-90% of the slide.
4. In your final summary: state the transition mechanism you chose and why, confirm the photo/text
   ratio achieved, list exact CSS variable names used for every color (grep-checkable, no raw hex
   introduced), and flag anything you think still isn't premium enough that you'd want another
   pass on.

Do not touch any other section in this file, any other `.liquid` file, any `templates/*.json`
file, or `config/settings_data.json`. Local commit only — @taurra-shop pushes live and does the
real-browser verification pass afterward.
