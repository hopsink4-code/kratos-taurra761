# Spec: Merge "Lead Time + Returns" and "Questions" into ONE new combined section

## Context
File: `sections/taurra-redesign-preview.liquid` (design-preview page only, NOT live storefront,
served at /pages/redesign-preview). The file is isolated: every selector/id/class is prefixed
`trp-`, every CSS rule is scoped under `{{ s }}` (= `#shopify-section-{{ section.id }}`), and
each section's JS (if any) is a self-contained IIFE placed BELOW its own markup. Keep that
pattern exactly.

## The problem (owner's own words: "these two sections are repetitive")
Two sections currently sit back-to-back in this file and both use the IDENTICAL layout formula
(a 200px-wide left-hand label column + content on the right, in a `trp-sec-head`/similar grid),
making the page feel repetitive when scrolled in sequence:

1. **"8 · LEAD TIME + RETURNS"** (~line 763-773): kicker "Fig. 3 / Order to door", headline
   "How long it takes, and what happens if you change your mind.", then a 4-column timeline
   grid (Order / Dispatch / Delivery / Returns, each with a day-offset label + bold word + one
   sentence). CSS classes: `.trp-lead`, `.trp-cell`.
2. **"9b · QUESTIONS"** (~line 808-821): a left label "Questions / Answered plainly" + a native
   `<details>` accordion of 6 FAQ items on the right (How long will it last? / Does it lather? /
   How firm is it? / How do I clean it? / Why does delivery take 10-20 business days? / Is it a
   good gift?). CSS classes: `.trp-qa`.

Notice the content ALSO overlaps substantively, not just visually: the lead-time section's
"Delivery: +10-20 business days" timeline cell and the FAQ's "Why does delivery take 10-20
business days?" question answer the exact same fact twice in two different formats, one
section later. That duplication is the real "repetitive" problem, not just a layout coincidence.

## The task
Replace BOTH sections 8 and 9b with ONE new, single, combined section that:
- Covers the same real facts as both (shipping is free / price shown is price paid; dispatch
  1-3 business days + tracking email; delivery 10-20 business days to Canada, 8-15 to the US;
  30-day returns, free, no restocking fee; silicone doesn't fray/shed, replace when bristles
  show wear; lathers better with liquid wash than bar soap; bristles are soft/flexible, use
  light pressure; rinse + air dry to keep fresh; a 2-pack lets you pick a different finish each).
- Does NOT just visually mash the two old layouts together or stack them in a wrapper — actually
  REDESIGN the information architecture so the timeline facts and the FAQ facts read as one
  coherent unit, not two adjacent old sections wearing a shared border. Full creative authority
  on the exact structure (see "What's open" below).
- Eliminates the literal content duplication (the 10-20 day delivery fact should appear ONCE in
  the new section, not twice).
- Removes the OLD "Why does delivery take 10-20 business days?" FAQ item specifically (its
  answer is now covered by the timeline part of the new section) UNLESS your new structure
  genuinely still needs it as a distinct FAQ entry — your call, state your reasoning either way.
- Keeps every other real fact from both old sections somewhere in the new one. Nothing gets
  silently dropped.

## What's open (your call — use real design judgment, this is the actual ask)
This is a genuine redesign, not a mechanical merge. Consider (not mandatory, pick what's best):
- A single section head (one kicker, one headline) covering both the logistics AND the
  questions framing, instead of two separate heads ("Order to door" / "Questions / Answered
  plainly").
- Restructuring so the 4-step timeline becomes the visual spine, and genuinely NEW questions
  (the ones NOT already answered by a timeline step — lather, firmness, cleaning, lifespan,
  gift) attach to it as an expandable detail per relevant step, OR sit in a second column/row
  that complements rather than repeats the timeline. Either is valid — your call on which reads
  less repetitive and more "designed as one thing."
- A different combined grid entirely (e.g. one flowing editorial read: timeline strip across
  the top, FAQ accordion below sharing the same section head and same left-column rhythm) is
  also valid if you think it's the better solution — the point is ONE coherent section, not
  preserving either old section's exact shape.
- Figure numbering: the old lead-time section was "Fig. 3". Check what figure numbers are used
  immediately before and after this spot in the file (grep `Fig\.` across the file) and pick a
  sensible single figure number for the new combined section — don't leave two Fig numbers or an
  orphaned one.
- Kicker/eyebrow label text, exact headline wording, exact order of the FAQ items, and whether
  the FAQ stays a native `<details>` accordion or becomes something else (your call, as long as
  it stays keyboard-accessible and doesn't require a new JS framework).

## What's locked (brand LAW — do not deviate)
Pull these from this repo's own law files (`DESIGN.md`, `MOTION.md`, `COMPONENTS.md`) and the
already-scoped CSS custom properties at the top of `sections/taurra-redesign-preview.liquid`
(inside its `{% style %}` block) — reuse the EXACT existing variable names, do not redeclare or
invent new ones:
```
--trp-chalk:    #F9F7F2   (page/light background)
--trp-oat:      #E8E0D4   (card/placeholder fill where used)
--trp-obsidian: #201F22   (darkest background, if you use a dark zone)
--trp-carbon:   #1E1C1A   (primary text/ink — also most border/rule color via color-mix)
--trp-clay:     #B98B6F   (the ONE interactive accent color, sparingly — same role as repo-wide)
--trp-umber:    #6A5446   (secondary/dim text — already used for dim labels, FAQ body copy)
--trp-basalt:   #9B9D99 / --trp-pumice: #9D988F   (muted secondary text/borders)
--trp-line / --trp-line-oat (pre-mixed border tokens, already defined, reuse them)
--trp-ease:     cubic-bezier(.16,1,.3,1)   (the ONE easing curve used everywhere in this file)
--trp-serif:    'Newsreader', Georgia, 'Times New Roman', serif   (headlines, numerals, "+"/"-")
--trp-sans:     'Hanken Grotesk', system-ui, 'Helvetica Neue', Arial, sans-serif   (body/labels)
--trp-mono:     'DM Mono', ui-monospace, 'SF Mono', Menlo, monospace   (kickers, fig labels, day labels)
--trp-wrap / --trp-gut (existing page-width/gutter tokens, reuse via .trp-wrap)
```
Read `DESIGN.md`/`MOTION.md`/`COMPONENTS.md` in this same directory before writing any CSS —
they are LAW for palette/type/radii/motion tokens, not advisory. NEVER a gradient (explicit
repo-wide ban in both files). NEVER a second accent color alongside clay for interactive
elements (single-accent rule is load-bearing). Durations per MOTION.md: micro 150ms / standard
250ms / scene-entrance 400ms / scene-exit 300ms — use the existing `--trp-ease` curve, never
linear, never manual keyframe overshoot.

Also reuse this file's own existing conventions rather than inventing new ones:
- `.trp-sec` wrapper pattern + `.trp-wrap` inner container (grep both for the current usage).
- `.trp-sec-head` grid pattern (200px label column + content) IS fine to keep using for the
  section's own head — the repetition complaint is about having the SAME two-column formula
  appear as two entire back-to-back sections, not about this one top-level head grid existing
  once per section (every other section in the file also uses a `trp-sec-head`-style head).
- The `trp-mono` kicker style, the `+`/`-` details-marker CSS trick already used in `.trp-qa`
  (`summary:after{content:"+"}` / `details[open] summary:after{content:"–"}`) if you keep an
  accordion — no need to reinvent that specific interaction if it still fits your new structure.

## Shrine Pro theme quirks (apply if relevant to anything you touch)
- margin/padding values in steps of 3.
- grep `.trp-sec{` and the `@media (max-width:980px)` block (~line 288) for this file's existing
  responsive collapse pattern for two/three-column `trp-*` grids (they collapse to
  `grid-template-columns:minmax(0,1fr)` and get added to that shared selector list) — add your
  new section's grid classes to that SAME shared media-query selector list rather than writing a
  brand new breakpoint block, exactly like every other section here already does.
- Any CSS class name you introduce that could ever become a Shopify block name should stay
  under ~25 chars (not strictly required for a plain CSS class, but keep `trp-` prefixed and
  short like the rest of the file).

## Anti-generic checklist (self-check before finishing)
1. Not all-one-weight text — serif headline gets real display weight, body/labels stay 400.
2. No stock vocabulary: no generic "Learn more →" link text, no floating pill-eyebrow repeated
   identically if it would read as a stock AI tell, no arrow-in-circle button unless it already
   matches this file's existing icon/arrow formula elsewhere.
3. If you keep the FAQ accordion, its open/close "+"/"–" treatment should feel considered, not
   default-browser `<details>` styling with zero customization.
4. The new section must NOT just look like "old section A's CSS block directly above old section
   B's CSS block with a shared border" — if you catch yourself copy-pasting both blocks verbatim
   and only trimming the duplicate FAQ item, stop and actually redesign the hierarchy per
   "What's open" above.

## Technical constraints
- The new section replaces BOTH old sections' markup AND their scoped CSS rules (inside the
  `{% style %}...{% endstyle %}` block) — delete `.trp-lead`/`.trp-cell` rules and
  `.trp-qa`/`.trp-qa summary`/etc. rules entirely once their markup is gone, don't leave orphaned
  dead CSS behind.
- It must occupy the SAME position in the document: immediately where section 8 currently starts
  (right after the `<!-- 7 · SPECIFICATION -->` section's closing, before where `<!-- 9a ·
  REVIEWS -->` currently starts). Section 9a (Reviews) and everything after/before it is
  untouched and must still render exactly as it does now, just with sections 8 and 9b gone and
  your one new section in their place. Update or remove the now-stale `<!-- 8 · ... -->` and
  <!-- 9b · ... -->` comments accordingly (replace with one clear comment for the new section,
  keep the rest of the numbering scheme legible to a future reader — your call whether to
  renumber subsequent comments, not required).
- If your new structure needs any Liquid variables (e.g. for the money-formatted 2-pack prices
  already used in the old FAQ's "Is it a good gift?" answer — `trp_two_cents`, `trp_each_cents`),
  those variables are already assigned near the top of this file in the big `{%- liquid ... -%}`
  block — reuse them, don't recompute or hardcode the dollar amounts.
- Any placeholder-style `<div>` you might introduce must not be left completely empty — this
  theme has a global `div:empty{display:none}` rule. (Likely moot since this section is
  text/timeline/FAQ based with no imagery, but keep it in mind if you add any empty-looking
  container.)
- Preserve keyboard accessibility (any accordion/expand interaction must be operable via
  keyboard, same standard as the native `<details>` it may replace or keep).
- No new external dependencies/libraries — vanilla CSS + vanilla JS only (and only if genuinely
  needed — a `<details>`-based accordion needs zero JS, prefer that if your structure allows it).

## Verification (do this yourself before ending your turn)
1. `shopify theme check --path .` from the repo root — confirm your change adds ZERO new
   offenses vs. the pre-existing baseline. Re-derive the baseline fresh: `git stash`, run theme
   check, note total errors/warnings, `git stash pop`, re-run, diff totals — don't trust a
   hardcoded number from an old run.
2. Local-only commit (do NOT push to any remote, do NOT run any Shopify CLI push/deploy command)
   with a clear message describing what changed and why, referencing this spec file by name.
3. In your final summary, state plainly:
   - The exact new structure you chose and why (which "What's open" option, or your own).
   - Confirmation every real fact from both old sections survived somewhere in the new one (list
     them and where each landed), and what (if anything) you deliberately dropped as true
     duplication and why.
   - Which anti-generic checklist items you specifically addressed.
   - Exact CSS variable names used for every color (so the orchestrating agent can grep-verify no
     raw hex value or gradient was introduced).
   - The new section's CSS class name(s) so they're easy to find and the old `.trp-lead`/
     `.trp-cell`/`.trp-qa` rules are confirmed fully removed (grep count = 0 for each old class
     name in the file, state those three counts explicitly).

Do not touch any other section in this file. Do not touch `templates/*.json`, any other
`.liquid` file, or `config/settings_data.json`. Local commit only — the orchestrating agent
(@taurra-shop) will push to the live theme and do the real-browser verification pass afterward.
