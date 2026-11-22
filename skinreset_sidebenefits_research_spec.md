# Research task: redesign the skin-reset "How It Works" section (video-center, benefits-flank)

RESEARCH ONLY. Do not write Liquid/CSS/JS, do not touch sections/templates, do not run
`shopify theme check`, do not commit anything. Produce ONE markdown file,
`skinreset_sidebenefits_research.md`, in this directory, with the structure specified at the
bottom. Use the Task tool to spawn parallel subagent tracks as instructed below — this mirrors
the successful pattern from `before_after_research.md` and `buybox_redesign_research.md` in this
same directory; skim one of those first for the expected depth and rigor, then match it.

CRITICAL — do not end your turn until every subagent has actually reported back and you have
written the final file. A prior run spawned subagents, said "I'll write the file once they
report back," and ended its turn early — the subagents were then killed by the 10-minute
background-idle timeout before they ever reported, and nothing was written. Block on
Task-tool results (wait for them synchronously, same turn) rather than treating "spawned the
subagents" as a stopping point. Your run is not finished until `skinreset_sidebenefits_research.md`
actually exists on disk with real content.

## What this replaces, and why the last attempt in chat was wrong

The live section today is `taurra_orbit_skinreset` (`sections/taurra-orbit.liquid`,
`templates/product.json`): a 12s product video on the left, a numbered list (1/2/3/4) of full
sentences on the right — "1. Lifts away the old — Surface buildup and dead skin, cleared in
seconds." etc. Nadil wants this REDESIGNED, inspired by Grovo+/Grüns's layout: video/product
shot centered, 3 short benefit callouts flanking it (split across both sides, not a single-side
list), each callout being ICON above/with a SHORT ONE-OR-TWO-WORD HEADING, then a short
supporting sentence below — NOT a numbered list of full sentences as the primary unit.

Confirmed real reference DOM (grovoplus.com, read directly via browser automation just now, not
guessed): each benefit block is `<div class="ht-benefit-link">` containing, in order:
1. `<div class="ht-icon">` — a single-color line-art SVG icon
2. `<h3 class="ht-benefit-title">Energy</h3>` — ONE WORD, a true heading, not a numbered label
3. `<div class="ht-benefit-copy">Vitamins B6, B12, C and niacin contribute to the reduction of
   tiredness and fatigue.</div>` — one short sentence

An assistant earlier in this chat thread misread this as "icon + sentence" and nearly shipped a
restyle with placeholder headings and no real plan. That was wrong and the user corrected it
("i don't think you understand the benefits would be the [heading] on top ... they are just
headings like this"). Do not repeat that mistake: the heading is the primary visual unit, same
weight/prominence as "Energy"/"Immunity"/"Brain" in the reference, not a number badge.

## Architecture requirement: each benefit slot must be independently swappable

Nadil: "i wanted each unique section to be able to switch with different benefits etc" — the
three benefit callouts (icon + heading + sentence) must NOT be hardcoded to "Material"/"Skin"/
"Gentle" in the Liquid. Each slot is its own repeatable unit (Shopify block, same pattern as
`taurra-orbit.liquid`'s existing `feature` block type, which already lets a merchant add/reorder/
edit blocks in the theme editor) — so a merchant can swap any slot's icon, heading, or sentence
independently via the theme editor, with no code change, same as swapping the existing numbered
feature blocks today. The three benefits below are the DEFAULT content for this instance, not a
fixed/locked design. Confirm in the research whether 3 is a hard cap (max_blocks) or whether the
layout math (track 2) needs to tolerate a merchant adding a 4th/5th block later without breaking
the centered-video arrangement — flag this explicitly as a layout constraint to solve for, since
an odd-vs-even split (section 6 below) gets harder if block count isn't fixed at exactly 3.

## Fixed facts (do not re-derive, do not contradict)

- Live section file: `sections/taurra-orbit.liquid`. Two instances currently render from it:
  `taurra_orbit` (REMOVED from the PDP this session — do not resurrect it in any proposal) and
  `taurra_orbit_skinreset` (the one being redesigned here).
  `taurra_orbit_skinreset` settings: kicker "How it works", heading "A reset for your skin,
  every time" (word "reset" already colored #C86848, keep that), video at
  `poster/video_1080/video_720` fields (the skin-reset product demo clip — hand + scrubber +
  layered skin model, dead-skin flakes lifting away).
- Benefit count and content are OPEN. Nadil: "make it open ended so it makes the best one
  possible" — do NOT treat "Material"/"Skin"/"Gentle" as fixed. Research and propose the
  strongest possible set of benefit headings + sentences from scratch, grounded in the product's
  real facts (silicone body scrubber, non-porous material, textured chevron pattern, center grip
  pad, hanging hook, exfoliation/dead-skin-lift mechanism — pull real facts from the existing
  `taurra_orbit`/`taurra_orbit_skinreset` copy and `templates/product.json` elsewhere on this PDP,
  do not invent product facts not already established on this site). Recommend the best NUMBER
  of benefits too (3 is a reasonable default matching the reference pattern, but justify it —
  don't assume it's locked; if 4 or 5 genuinely reads better for this product and this layout,
  propose that instead, with reasoning). "Material"/"Skin"/"Gentle" may end up being exactly the
  right answer, or something else might beat it — treat them as one candidate to beat, not the
  target.
- Icons: each benefit block gets its OWN swappable icon setting (see architecture requirement
  above and research track 3) — not a single hardcoded icon shared across slots, and not one
  fixed placeholder image. Research the right Shopify-native mechanism for this.
- Brand constraint (hard, DESIGN.md/COMPONENTS.md): single-accent-color discipline. Grovo+/Grüns
  color every icon AND heading in a saturated per-category color (purple/orange/red). That is
  explicitly REJECTED already this session (Nadil + assistant agreed: wrong positioning fit,
  "quiet premium" vs their "fun/energetic" brand). Icons and the benefit headings must stay ink,
  NOT colored — only the one already-approved accent word in the main "A reset for your skin,
  every time" h2 gets #C86848. Flag clearly if any candidate layout makes an all-ink icon set
  hard to visually parse (contrast/differentiation problem) rather than silently adding color to
  fix it.
- Benefits split both sides of a centered video, not a single list: pick the most legible split
  for whatever benefit count the research recommends. Research real examples across both odd and
  even counts (Grovo+ runs 2-and-2 for four; for an odd count, look at how multiple premium sites
  handle it — 1-and-2, 2-and-1, or a different arrangement entirely). Give an honest, evidence-
  based recommendation rather than assuming any particular split.

## Research tracks (spawn via Task tool, run in parallel, Fable is the sole writer of the final file)

1. **Competitor/premium-site scan (center-anchored video/product + flanking benefit layouts).**
   Find real, live sites (not just Grovo+/Grüns, which are already covered) using a product/video
   centered with benefit callouts on both sides, where the callout structure is icon + short
   heading + short sentence. Cover BOTH odd and even benefit counts (3, 4, 5) since the final
   count is not fixed — note which counts read best and why. Screenshot or describe DOM structure
   for at least 3 additional real sites found via search, not invented. Note exact heading
   font-weight/size relationship to the body sentence (how much visual weight does "Energy" carry
   vs. the paragraph under it — same source as the grovoplus.com DOM pull above if useful, but
   find independent confirmation elsewhere too).

2. **Layout math for benefits flanking a centered video, responsive down to 390px mobile.**
   Desktop: how does "video center, benefits split" collapse — side-by-side columns with the
   video literally in a 3-column grid middle slot, or an overlay/absolute-position approach, or
   video-top-benefits-below on mobile only? Give concrete grid/flex specs (column counts, gap
   sizes in px, breakpoint at which it stacks) grounded in Shrine's existing breakpoint
   conventions already used in `taurra-orbit.liquid`/`taurra-before-after.liquid` (read both
   files in this repo first) — reuse the project's established breakpoint (750px) and spacing
   scale (steps of 3) rather than inventing new ones. The layout must tolerate the benefit count
   the research recommends in track 1, plus at least one more/fewer block added later via the
   theme editor without breaking.

3. **Icon-placeholder treatment + swappable icon setting + real WCAG contrast check for ink-only
   icons on this section's background.** Each benefit block needs its own icon SETTING in the
   schema (not a hardcoded SVG per slot) so a merchant can change it per block independently —
   research the best Shopify-native way to do this (an `image_picker` per block for a custom-
   uploaded icon, vs. a small fixed `select` of pre-built ink-outline SVG shapes baked into the
   section file, vs. both with a toggle) and recommend one, same decision-with-reasoning pattern
   as the rest of this file. The section sits on alternating sandstone/surface bands — a
   prior aborted run of this exact research found the real mechanism is `taurra-desert.css`
   (NOT `taurra-desert-pages.css`, which is not loaded on the product template): it defaults
   every section to sand and overrides a fixed allowlist of section ids to surface. Read
   `taurra-desert.css` directly to confirm the current allowlist and whether this section's
   id needs adding to it. Verify ink icons at whatever stroke-width/size is proposed pass a
   real contrast check against BOTH band colors,
   with actual computed numbers, not estimates. Give the placeholder's exact dimensions, stroke
   width, and container shape (circle/square/none) so it swaps for a real icon later with zero
   layout shift.

4. **Benefit content development + copy legibility pass.** Develop the actual recommended set of
   benefit headings + sentences from the real product facts available on this site (see above —
   do not invent facts). Produce at least 2 alternative candidate sets (different benefit counts
   and/or different angles) and recommend one, with reasoning. For the recommended set, confirm
   each heading reads clearly as a scannable one-or-two-word label at the proposed size (not
   truncated weird, not confusable with the others at a glance), and sanity-check every sentence
   against the no-banned-claims rule already established this session (texture/buildup framing,
   no skin-condition language, no fabricated claims) — these should be product-mechanism claims
   (material, function, gentleness, etc.) not skin-outcome claims; flag anything that drifts into
   an implied result claim.

## Required output: `skinreset_sidebenefits_research.md`

Structure (match the rigor of `before_after_research.md` / `buybox_redesign_research.md` in
this directory — skim one for exact section numbering conventions before writing):

0. Executive summary (what's being proposed, why, confidence level)
1. Current state audit (what's live today on `taurra_orbit_skinreset`, verified via this repo's
   files, not assumed)
2. Competitor/premium-site findings (track 1), with real example URLs
3. Layout math + responsive behavior (track 2), concrete numbers
4. Icon placeholder + contrast verification (track 3), real computed contrast numbers
5. Benefit content development + copy/legibility check (track 4) — at least 2 candidate content
   sets with reasoning, one clear recommendation
6. 2-3 ranked ALTERNATIVE layouts for how the recommended benefit count flanks a centered video,
   each with a clear pro/con and an explicit stance on the split question for that count
7. Final recommendation: one specific layout, with exact grid/flex spec, breakpoint, spacing
   values (steps of 3), the per-block schema design (icon setting mechanism, heading field,
   sentence field, block name under 25 characters, max_blocks decision), confirming it fits
   inside the existing `taurra-orbit.liquid` section (same file, new internal layout + new block
   type or modified `feature` block) vs. needing a new section file — give a clear yes/no +
   reasoning on which approach is cleaner
8. Open questions for Nadil (anything this research could not resolve on its own)

Do not write a build spec. Do not touch any code. When finished, stop — a human will read this
and decide the next step.
