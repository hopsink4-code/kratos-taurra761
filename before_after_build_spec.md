# Build spec: "See the difference" before/after section (Proposal A: "The dated pair")

Implements Proposal A, top-ranked in `before_after_research.md` — read that file first,
especially section 8.0 (shared decisions) and 8.1 (Proposal A full spec). This build creates
the SECTION STRUCTURE with PLACEHOLDER content for the two photos and the customer quote —
Nadil has NOT yet supplied the real before/after photos or the real customer quote. Build the
section so it renders correctly with placeholders now, and so dropping in the real photo URLs +
real quote text later via the theme editor needs ZERO code changes — only data changes.

## What NOT to do

- Do NOT invent, draft, or guess at a customer quote. Leave the quote setting with blank/empty
  default, or a clearly-marked placeholder string like "[Customer quote goes here]" that a
  merchant obviously knows to replace — never a quote that could be mistaken for real.
- Do NOT invent a day count, date, or "N weeks" figure anywhere. The record line (see below)
  must render conditionally — each clause only appears if its corresponding setting is filled
  in. Build the conditional logic now so it's correct when real data arrives.
- Do NOT add stars/rating unless a real customer rating is entered — default to hidden (research
  section 8.0: "Stars: absent by default").
- Do NOT use the words "results," "Verified," or any customer-count claim anywhere in this
  section's copy, defaults, or schema labels.
- Do NOT create a before/after image comparison that implies a specific claim — the whole point
  of this section (confirmed by research) is a TEXTURE/BUILDUP claim, not a skin-condition claim.
  The schema's info text for the photo settings should remind the merchant of this when they
  eventually upload photos (see schema settings below).

## Section structure (new section file, `sections/taurra-before-after.liquid`)

New custom section — this does not exist yet, create it following the pattern of
`sections/taurra-orbit.liquid` or `sections/taurra-face-reviews.liquid` for scoping conventions
(classes prefixed `.tba--{{ section.id }}` so instances cannot clash, `--dr-*` custom properties
with hex fallbacks, phrase-gating pattern for the underlined heading word reused from
`taurra-face-reviews.liquid` lines ~596-599).

**Layout, top to bottom** (full detail in research section 8.1, table "Layout, top to bottom"):

1. **Band** — full-width strip, background `var(--dr-ink, #1F1410)`, text
   `var(--dr-surface, #FBF1E5)`, uppercase, Inter `label` size (~11.5px), 0.1em tracking,
   centered, one line desktop / two lines mobile (breaks at the "·" separator below 750px, drop
   the separator on the break). No chevrons, not a link, nothing rotates.
   - Text (setting, default): `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER`
2. Top padding: 96px desktop / 48px mobile.
3. **Heading** — `<h2>`, Libre Caslon Display ~44px desktop (use the theme's existing responsive
   h1 clamp rule, check `assets/taurra-desert-pages.css` for the exact value already used
   elsewhere rather than inventing a new one), ink color, centered, one underlined word via the
   phrase-gating pattern (wrap only if the heading setting literally contains the target word
   string, so a merchant typo falls back to no underline rather than a broken one).
   - Heading text (setting, default): `Feel the difference for yourself.`
   - Underlined word (setting, default): `Feel`
   - Underline color: `var(--dr-taupe, #9E7B6E)` — NOT rose/tertiary (research measured rose at
     2.48-2.71:1, fails WCAG 3:1 large-text minimum on our light backgrounds; taupe passes at
     3.12-3.41:1). Underline is a `::after` pseudo-element exactly the width of the wrapped word,
     thickness `max(2px, 0.07em)`, positioned 0.08em below baseline, square ends, draws in via
     `transform: scaleX(0)` to `scaleX(1)`, 400ms ease-out-quart, one 70ms stagger step after the
     heading's own entrance, plays once on scroll-into-view, renders fully-drawn with no
     transition under `prefers-reduced-motion: reduce`.
4. Gap: 32px.
5. **Photo pair — static, side by side, never stacked, at every width.** Two `<figure>` elements,
   4:5 aspect ratio, `object-fit: cover`, explicit width/height to avoid CLS, lazy-loaded
   (below the fold). Desktop: ~472×590px each inside a 960px container with 16px gutter. Mobile
   (412px): ~186×232px each, 8px gutter, 16px side padding. Each photo gets a solid label chip
   (NOT bare text over the image) — `var(--dr-surface, #FBF1E5)` text on a
   `var(--dr-ink, #1F1410)` fill chip, `label` token size, uppercase, 8px padding, 4px radius
   (`rounded.sm`), inset 16px from bottom-left on desktop / 8px on mobile.
   - **Image settings (both start empty/placeholder):** `before_image` and `after_image`
     (`image_picker` type). When empty, render a simple placeholder: a `var(--dr-sand, #F5E6D8)`
     filled box at the same 4:5 ratio with a centered ink-colored dashed border and small label
     text "Add before photo" / "Add after photo" (visible ONLY in the theme editor / when the
     setting is empty — this is a merchant-facing placeholder, not something that should ever
     render on the live published page if the section is actually published without photos; add
     a check so the whole section is hidden from the live storefront if BOTH images are empty,
     so it never accidentally goes live half-built).
   - Chip text (settings, default): `Before` / `After` — do NOT make these editable to arbitrary
     day-count text like "Day 1"/"Day 29"; keep them as the honest generic labels per the
     research. If Nadil wants a real date later, that goes in the record line below, not the chip.
   - Alt text (settings, blank default, each with placeholder info text in the schema reminding
     the merchant to describe what's shown, e.g. info: "Describe what's visible, e.g. '[Name]'s
     forearm before using The Polish.' Do not describe a skin condition — texture/buildup only.")
6. Gap: 16px.
7. **Record line** — Inter `body` size, ink at 78% opacity, centered, max-width 640px. Built from
   CONDITIONAL clauses — each one only renders if its setting is filled in:
   - Base clause (always, if any date settings are filled): "One customer's own photos, taken
     [date_before] and [date_after]."
   - If no dates filled: fall back to generic "One customer's own photos." (no date claim at all)
   - Always include if unretouched_confirmed checkbox is true: "Unretouched."
   - Always include (hardcoded, not conditional — this is the honesty/variance disclaimer):
     "Skin differs from person to person, and so will the result."
   - If `product_connection` text setting is filled (e.g. "This customer received The Polish as
     a gift" or similar honest disclosure if relevant): append as its own sentence.
   - Build this as a clear Liquid `{% liquid %}` block assembling an array of present clauses and
     joining them, so it's easy for a future edit to add/remove a clause without restructuring.
8. Gap: 32px.
9. **Quote** — Libre Caslon Display, ROMAN (confirm no italic styling is applied — this font has
   no italic weight), ~22-28px (use the theme's existing responsive h3-equivalent clamp if one
   exists, else clamp between those two values), ink color, centered, typographic quotation
   marks (curly, not straight), `text-wrap: balance`, max-width 640px.
   - Quote text (setting): leave BLANK by default, or use a clearly-marked placeholder that
     obviously reads as "not yet filled in" (e.g. empty is preferred — if a placeholder string
     is needed for preview purposes, something like italicized editor-only helper text, never
     rendered on the live page if blank). Section should hide this quote block entirely if the
     setting is empty rather than show a placeholder on the live page.
10. Gap: 16px.
11. **Attribution** (then stars 8px below, ONLY if customer rated — stars default HIDDEN) —
    `label` token, uppercase, ink at 78%. Pattern: `— [First name]` by default, or
    `— [First name] [Last initial]., [Month Year]` if a date setting is filled. No age, no city,
    no "Verified" anywhere.
    - Name setting: blank default.
    - Optional month/year setting: blank default.
    - Optional star rating setting (range 0-5, default 0 = hidden): if > 0, render 16px solid
      ink stars (NOT gold — keeps single-accent rule intact), 8px apart, with visually-hidden
      text "Rated [N] out of 5 by [First name]".
12. Gap: 32px.
13. **CTA** — centered. Use the Secondary button style per `COMPONENTS.md` (surface background,
    1px `var(--dr-taupe, #9E7B6E)` border, ink text) — NOT the primary rose button, because the
    PDP already has a sticky rose add-to-cart bar on screen and two rose actions in one viewport
    violates the single-accent rule.
    - CTA label (setting, default): `Shop The Polish`
    - CTA link (setting): defaults to the product URL if easily determinable, else blank —
      scrolls to the buy box / add-to-cart area on click if it's an anchor link, confirm how
      other sections on this PDP handle "scroll to buy box" (check if there's an existing anchor
      id on the buy box section, reuse it).
14. Bottom padding: 96px desktop / 48px mobile.

## Schema

- Section name: "Taurra Before After" or similar, under 25 characters if it ever becomes a
  block name reference elsewhere (not required here since there's only one visual block, not a
  repeating block pattern).
- All settings described above as theme editor fields (text, textarea, image_picker, checkbox,
  range, url) with clear labels and info text reminding the merchant of the honesty constraints
  (texture/buildup framing only, no skin-condition language, no fabricated dates/ages).
- Section padding settings: `range`, min 0, max 120, step 3 (Shrine quirk), default 96 — check
  the existing mobile-padding convention other Taurra sections use (×0.75 multiplier, or a
  separate explicit mobile setting) and follow whichever pattern is already established, to land
  on 48 for mobile.

## Placement

Add this NEW section to `templates/product.json`, positioned between `taurra_orbit_skinreset`
and `taurra_ritual` in the `order` array (per the research's recommendation) — confirm the exact
current order array content first (re-read the live/local `templates/product.json`, don't guess
positions from memory) and insert the new section key in the right spot. Do NOT reorder any
other existing section.

**Do not touch** `taurra_moneyback`'s existing headline ("Cleaner Skin In 30 Days Or Your Money
Back") in this build — the research flagged it as needing a reword once this section ships, but
that's a separate, smaller follow-up task, not part of this build. Mention it in your response
as a flagged follow-up, don't fix it here.

## Hard rules (do not violate)

- NEVER touch `config/settings_data.json` → `current.animations_type` (Shrine license token).
- No gradients anywhere — DESIGN.md bans them.
- Colors via `--dr-*` custom properties with hex fallbacks (ink #1F1410, taupe #9E7B6E, sand
  #F5E6D8, surface #FBF1E5) — rose/tertiary (#D97B5A) appears NOWHERE in this section (confirmed
  by research: it fails contrast as both text and a 3:1 decorative element on every light
  background used here).
- Radii only from 4/10/20px scale (`rounded.sm/md/lg`).
- Margins/padding in steps of 3 for Shrine range settings.
- No Shrine badge block (absolute-positioned only) for the photo label chips — those are plain
  in-flow elements in the custom section, not a badge block.
- Block names max 25 characters if any blocks are used.
- Motion: transform/opacity only, entrance fade+12px-rise once (ScrollTrigger 'top 88%'),
  children staggered 70ms in reading order (band → heading → underline → photos [before, then
  after] → record line → quote → attribution → CTA), full reduced-motion fallback (static final
  state, no transitions).
- Run `shopify theme check` after your edits. Zero NEW offenses vs. baseline.

## Verification steps (do these yourself before reporting done)

1. Confirm the section renders correctly with NO images/quote/dates filled in (placeholder
   state) — does NOT show on the live published page (section auto-hides if both photos are
   empty), but CAN be previewed/configured in the theme editor.
2. Confirm the record line correctly omits clauses when their settings are blank (test: fill
   in nothing, fill in only a date, fill in only unretouched-checkbox, fill in everything — four
   states, describe what rendered for each).
3. Confirm the underline word-wrap phrase-gating works (test: change the heading so it no longer
   contains "Feel" — underline should NOT render rather than erroring).
4. `git diff` shows the new section file, the updated `templates/product.json`, and nothing else.
5. `shopify theme check` — zero new offenses.
6. Commit locally (do not push, do not create a new branch) with a clear message explaining this
   is a STRUCTURE-ONLY build awaiting real photos/quote from Nadil.

Report back: the commit hash, confirmation theme check added zero new offenses, and explicit
confirmation that the section is correctly hidden from the live page in its current (empty)
state so nothing broken goes live before the real content arrives.
