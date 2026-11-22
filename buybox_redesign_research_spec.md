# Research task: redesign the buy box (set picker + color swatches) — inspired by Grovo+, better than it

RESEARCH ONLY. Do not write Liquid/CSS/JS, do not touch sections/templates/settings, do not run
`shopify theme check`, do not commit. Deliverable is one markdown report, written
INCREMENTALLY (append as you finish each section — a kill mid-run must not lose progress).

**RUN WITH SUBAGENTS.** You have the Task tool. Spawn parallel sonnet subagents for independent
tracks (at minimum: track 1 competitor/pattern scan of premium DTC buy-box/plan-picker UI,
track 2 Shrine Pro theme settings audit for `product_quantity-selector` + swatch picker +
accessibility, track 3 copy/badge drafting within compliance). YOU stay the single writer to
the deliverable file. Run tracks concurrently.

Deliverable file: `/Users/nadilperera/Taurra/Website/shrine-work/buybox_redesign_research.md`

## Context

Taurra brand law: `DESIGN.md` (Desert Rose: sandstone #F5E6D8, dusty-rose #D97B5A as the ONLY
accent, ink #1F1410, Libre Caslon Display headings, Inter body, no gradients, single-accent
rule, radii 4/10/20px, spacing in 8/16/32 steps) and `COMPONENTS.md` (button/stepper/swatch
specs — read section 1 "BUTTONS" and section 3 "SWATCHES / VARIANT PICKERS" closely, they
already define swatch size/ring/hover rules that any proposal must honor or explicitly argue
to change). `CLAUDE.md` has Shrine Pro theme quirks (badge block absolute-positioned only,
margin steps of 3, block names max 25 chars, NEVER touch `settings_data.json` ->
`current.animations_type`).

Product: "The Polish", a silicone body scrubber, single variant option "Color" (Pink, Black,
Gray — Pink now first/default, just changed via Admin API `productOptionsReorder`, already
live — do not revert this).

## Current state (read before proposing anything)

The live buy box on the PDP is NOT custom Liquid — it is Shrine Pro's native
`product_quantity-selector` block, configured in `templates/product.json` around line 228
(section key `main` > block `quantity_selector_4KXChJ`). Read that full block's settings in
`templates/product.json` (it runs roughly lines 228-500) before proposing anything — it exposes
granular theme-setting controls for: quantity-tier cards ("Buy 1" / "Buy 2" etc, badges,
benefit chips, selected/non-selected colors), swatch picker colors/size, upsell checkboxes, and
pricing layout. A redesign here is PRIMARILY a theme-SETTINGS exercise (colors, text, radii,
layout toggles already exposed by the block), not necessarily new Liquid — flag clearly in your
proposals which parts are achievable via existing settings vs. which would need actual custom
Liquid/CSS (e.g. if Shrine's block can't do something DESIGN.md or the reference implies).

**A known problem already visible in the current settings:** several non-selected/selected
colors are hardcoded hex values with purple accents (`#a16ac0`, `#6d388b` — visible at lines
250, 257, 262 etc.) that do NOT match Desert Rose at all. This is pre-existing drift from the
Shrine default theme demo content, never cleaned up. Flag this explicitly — any proposal must
replace these with `DESIGN.md` tokens (`--dr-ink`, `--dr-rose`, `--dr-sand`, `--dr-surface`,
`--dr-taupe` or their hex fallbacks), not carry the purple forward.

Also check `COMPONENTS.md` section 3 "SWATCHES / VARIANT PICKERS" — it specifies solid 32px
circles with a 2px ink selection ring, offset 2px, scale-in animation. Confirm whether the live
swatch picker settings in `templates/product.json` match that spec or drift from it too.

## The reference (two screenshots Nadil supplied)

**Screenshot 1 — our own live buy box, as it currently renders:**
"CHOOSE YOUR SET" header, two card-style radio options (The Polish = one scrubber, $24.99;
Two scrubbers, second one 50% off, $37.49, badged "MOST POPULAR"), a "COLOR" row with three
circular swatches (now Pink/Black/Gray in that order, Pink selected), and a solid "ADD TO CART"
button in the dusty-rose accent. This largely already follows Desert Rose but the exact spacing/
weight/hierarchy should be measured against DESIGN.md and COMPONENTS.md, not assumed correct —
check it properly, note any drift (e.g. does "MOST POPULAR" badge comply with the "badge block
absolute-positioned only" Shrine quirk, is the badge color an accent token).

**Screenshot 2 — Grovo+'s subscription plan picker (external reference, structural ingredients
only, NOT a clone target):**
Two full-width card options: "3-Month Plan" (selected, orange/accent border, badge "BEST VALUE"
top-right, price CA$96.65 struck through from CA$168.00, a "CA$1.15/day" per-day equivalent in
a distinct accent color, a dotted divider, then a benefits row below the selected card only:
"Free shipping" / "Cancel anytime" / "30-day guarantee" each with a check icon) and "Monthly
bundle" (unselected, badge "BUILD YOUR STACK" in dark ink, price CA$48.52, "CA$1.73/day").
Radio buttons on the left of each card, not swatches — this is a plan/frequency picker for a
subscription product, structurally different from our one-time single-variant purchase, so
NOT everything transfers directly; identify what structural ingredients genuinely apply to a
non-subscription single-variant buy box and what doesn't.

**Upgrade mandate.** Nadil wants our buy box "even better" than the Grovo+ reference, using it
as inspiration, not a clone target. Our product does not currently have a subscription model —
do not invent one; if a genuine subscription/duo-bundle opportunity is visible in the repo
(check for any existing "Duo" bundle references, upsell blocks, or bundle-deals sections),
flag it as a possibility but do not assume Nadil wants to add subscriptions in this task unless
the existing settings already configure something close to it (the upsell_1/2/3 blocks visible
in the quantity_selector settings suggest bundle upsells may already be a planned feature —
check if they're populated/active).

## Research tasks (cite source URLs for every claim)

1. **Competitor/pattern scan — premium DTC buy boxes (not just Grovo+).** How do other premium
   DTC brands (not subscription-specific — look at single-purchase AND subscription options)
   structure: (a) the per-day-equivalent price pattern (does it help or clutter for a one-time
   purchase product under $30?), (b) benefit-row placement (inside the card vs below all cards
   vs in a separate trust-bar section — we may already have a trust bar elsewhere on the PDP,
   check), (c) badge conventions ("BEST VALUE" / "MOST POPULAR" / "BUILD YOUR STACK" — which
   badge text patterns are honest/checkable vs vague marketing fluff), (d) swatch-vs-radio
   choice for color options specifically (not plan/frequency options) in premium minimal
   brands. Minimum 4 distinct real examples, cited URLs.
2. **Shrine Pro settings audit.** Fully read the live `quantity_selector_4KXChJ` block settings
   in `templates/product.json` and map which Grovo+-inspired ingredients are ALREADY possible
   via existing exposed settings (badge text/color, benefit chips, selected/non-selected
   styling) vs which would need new Liquid. Also audit the swatch picker
   (`5fcc0428-e768-4cb7-bea3-eb0274198dd1` block) settings the same way. Produce a clear table:
   ingredient | achievable via settings only | needs custom code | current drift from
   DESIGN.md.
3. **Compliant badge/claim copy.** "MOST POPULAR" is currently live — is it checkable (do we
   actually know Two-Scrubbers outsells One-Scrubber)? If not verifiable, propose an honest
   alternative framing (e.g. "Second one 50% off" is itself the honest hook already visible in
   the card — consider whether a badge is even needed, or whether the badge should restate a
   true mechanical fact like "BEST VALUE" only if the per-unit math actually supports it,
   compute the real per-unit price for both tiers and confirm). Same standard as prior research
   docs in this repo: no fabricated popularity claims.
4. **Accessibility of the swatch/radio patterns.** Both the circular color swatches and the
   card-style radio buttons need proper labels/contrast per WCAG — check COMPONENTS.md's stated
   ring/offset spec against actual accessible-swatch best practice (name on hover/focus, not
   color alone per SC 1.4.1 "Use of Color").

## Deliverable: ranked proposals

Produce exactly 3 ranked proposals (A, B, C — A = top pick) for the buy box redesign. Each with:
- Settings-only changes list (exact setting keys + new values, citing `templates/product.json`
  line numbers) vs custom-code-needed list, clearly separated
- Typography/color assignment citing exact DESIGN.md token names (flag missing tokens as open
  questions, do not invent new ones)
- Exact copy for any badges/benefit chips/labels proposed
- Concrete "better than the Grovo+ reference" list tied to findings (honest badges vs vague
  ones, settings-driven vs needing a full rebuild, accessible swatches, single-accent-rule
  compliance replacing the stray purple)
- Any Shrine Pro quirk to flag for a future build spec if custom code ends up needed

End with a one-paragraph recommendation and an "open questions for Nadil" list — whether to
pursue a Duo/bundle upsell structure at all MUST be in that list, as must the "MOST POPULAR"
badge honesty question.

Do not build. Reading (not modifying) other files/git history in the repo is fine.
