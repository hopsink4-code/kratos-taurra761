# Spec: rebuild taurra-problem.liquid with the mechanism-split design (approved v2)

## Context
Live section file: `sections/taurra-problem.liquid`, section type `taurra-problem`, instance id
`taurra_problem` in `templates/product.json` (around line 988). This section currently renders
a dark onyx "emotional contrast band" with a DM Sans/DM Serif Display headline ("Your loofah is
alive."), a body paragraph, and 3 flat stat chips (72H / 30X / 60S).

Nadil approved a full visual + copy rebuild of this section after reviewing mockups. The
APPROVED mockup is `mockups/loofah-bacteria-revised-v2.html` in this repo — open and read that
file FIRST; it is the literal visual target. Match its layout, copy, spacing, and asymmetric
composition as closely as the Shrine section-schema system allows. Do not reinvent the design.

## What changes in `sections/taurra-problem.liquid`

### 1. Palette and typography: switch to the real Desert Rose tokens
The CURRENT file hardcodes its own dark onyx/clay/bone palette (`--tpr-onyx: #26241f` etc.) and
loads DM Sans/DM Serif Display via its own `@import`. REPLACE this with the real brand tokens
already defined site-wide in `assets/taurra-desert.css` (`--dr-sand: #F5E6D8`, `--dr-surface:
#FBF1E5`, `--dr-taupe: #9E7B6E`, `--dr-rose: #D97B5A`, `--dr-ink: #1F1410`, `--dr-hair: rgba(158,
123, 110, 0.4)`, `--dr-display: 'Libre Caslon Display', 'Libre Caslon Text', Georgia, serif`).
Do NOT re-import Libre Caslon Display via `@import` in this file if it's already loaded
elsewhere in the theme (check `layout/theme.liquid` or `assets/taurra-desert.css` first; only
add the `@import` here if it is not already loaded site-wide, to avoid a duplicate font fetch).
Body copy uses Inter (the storefront already loads Inter via Shrine's Shopify-font system;
confirm this before adding a second Inter import).

The ONE exception: "The Polish" product card at the end of the section is intentionally dark
(ink background, sand/surface text, rose accent) exactly as the mockup shows. This is a
deliberate contrast moment, not a palette violation — ink-on-surface everywhere else, this one
card inverts to surface-on-ink.

### 2. Markup structure: asymmetric head + mechanism band + breakout card
Follow `mockups/loofah-bacteria-revised-v2.html`'s structure exactly:
- `.head-row`: two-column grid (narrower kicker column + wider heading/body column), NOT a
  centered stacked head. The kicker is a short multi-line label with a left rose border-accent
  (`border-left: 2px solid var(--dr-rose)`), not a pill/badge shape.
- `.mech`: an unequal two-column band (roughly 0.8fr / 1.2fr, not 50/50) with a rounded
  container, hairline border, sandstone background. Left column holds one large circular
  "cross-section" diagram icon + a caption. Right column holds a vertical list of 4 "offender"
  rows (Natural loofah / Mesh pouf / Cotton washcloth / Konjac sponge), each with an icon, a bold
  name, and a note sentence with one bolded phrase.
- `.polish-break`: "The Polish" card breaks OUT of the mechanism band's bottom edge (negative
  top margin pulling it up so it visually overlaps the band above it), right-aligned on desktop,
  slightly rotated (`transform: rotate(-1.4deg)`), dark ink background, drop shadow. This is the
  intentional rule-break — do not make it align flush or remove the rotation/overlap; that is
  the point of this element per the approved design.
- Footer source citation line in small muted text below everything.

### 3. Icons: use the NEW snippet cases already added to `snippets/taurra-animated-icon.liquid`
Six new static (non-animated) SVG cases already exist in that file: `fiber_cutaway` (the large
cross-section diagram), `loofah`, `mesh_pouf`, `washcloth`, `konjac` (the four offender-row
icons), and `polish_pill` (The Polish's icon, traced from the real product's elongated-pill
silhouette with its chevron grip). Render each via:
`{% render 'taurra-animated-icon', name: 'loofah' %}` etc. These already render with zero
animation classes (static matte SVGs), so no extra CSS override is needed to stop them moving —
just render them directly, do not wrap them in `.taurra-icon-anim` sizing spans that other
components use for FONT-GLYPH fallback routing (that wrapper is for `material-icon.liquid`'s
icon-name-to-image system, which does not apply here since these are direct snippet renders by
name, not icon-alias lookups).
Size icons via a dedicated CSS class scoped to this section (e.g. `.tpr__offender-icon { width:
54px; height: 54px; }`, `.tpr__cutaway svg { width: 230px; height: 230px; }`, `.tpr__polish-icon
{ width: 58px; height: 58px; }`) — do not reuse `--tai-size` custom property conventions from
OTHER components (checkpoint row, benefit grid) since this section's icon sizing is unique to its
own layout per the mockup.

### 4. Copy: use this exact content (sourced, no em dashes, matches the mockup)
- Kicker label: "What's actually living in your bathroom" (set as a multi-line short phrase, not
  a single long line — the mockup breaks it across ~3 lines via a narrow column width, not a
  manual `<br>`; let it wrap naturally in its column).
- Headline: "Your loofah is alive."
- Subhead: "A damp, fibrous surface is the easiest place for bacteria to set up shop.
  Dermatologists have cultured E. coli and Staph off loofahs straight out of the package. It
  isn't the material. It's the shape." (Italicize "E. coli" and "Staph" with `<em>`.)
- Cross-section caption: "A fiber network has nowhere for trapped moisture and skin cells to go.
  That trapped layer is where bacteria actually grow."
- Offender 1 — Natural loofah: "The dried gourd fiber holds water long after you rinse. A 1994
  study found pathogenic bacteria growing in brand-new loofahs within hours of first contact
  with water." (bold "long after you rinse")
- Offender 2 — Mesh pouf: "Dozens of plastic mesh layers bunch around one tied center knot. That
  knot never fully dries between showers, even if the outside feels dry to the touch." (bold
  "never fully dries")
- Offender 3 — Cotton washcloth: "Lowest bacterial load of the group in testing, but only if
  it's washed after every single use. Reused once before laundering, it reloads the same
  bacteria back onto skin." (bold "washed after every single use")
- Offender 4 — Konjac sponge: "Soft plant-fiber sponge. The manufacturer's own care instructions
  call for weekly boiling just to keep bacteria at bay, a maintenance step most people skip."
  (bold "weekly boiling")
- The Polish card name: "The Polish"
- The Polish card copy: "One piece of molded silicone. No seams, no fibers, nowhere to hide. It
  dries in the time it takes to put the cap back on your body wash." (bold "No seams, no fibers,
  nowhere to hide.", rose-colored)
- Footer source line (small, muted): "Bottone et al., Journal of Clinical Microbiology (1994).
  Cleveland Clinic dermatology, 2024. Rossi et al., Revista do Instituto Adolfo Lutz (2020),
  30-sponge comparative study. Lam et al., IDCases (2022), confirmed loofah-to-skin transmission
  case."

NO EM DASHES anywhere in this copy or in any CSS comment you add — use periods, commas, or
parentheses instead. This is a hard rule (Nadil flagged a previous draft for exactly this).

### 5. Schema settings
Keep the section schema settings-driven where sensible (so Nadil can edit copy in the theme
editor without a code change), following the EXISTING pattern in this file (text/textarea
settings for label/heading/text, numbered settings for repeating content). Specifically:
- Keep `label`, `heading`, `text` settings (update their DEFAULT values to the new copy above).
- Replace the old `stat_1/2/3_value/text` settings with 4 new offender settings:
  `offender_1_name`, `offender_1_note` (and 2, 3, 4) as `text`/`textarea` pairs, each defaulting
  to the copy above. Icon choice per offender can stay HARDCODED to the matching icon name
  (loofah/mesh_pouf/washcloth/konjac in that fixed order) rather than schema-configurable, since
  these are fixed research-backed claims, not a generic repeatable block.
- Add a `cross_section_caption` text setting defaulting to the caption copy above.
- Add `polish_name`, `polish_copy`, and `source_citation` text/textarea settings with the
  defaults above.
- Keep the existing `padding_top`/`padding_bottom` range settings (steps of 3, per the Shrine
  margin-step rule already respected in this file's schema). Adjust min/max/default if the new
  layout needs different padding, but keep the step value a multiple of 3.

### 6. Responsive behavior
Port the mockup's `@media screen and (max-width: 749px)` block treatment: head-row collapses to
single column, mechanism band collapses to single column (icon-diagram column on top, offender
list below), the breakout card loses its rotation and overlap offset and just sits as a normal
full-width card below the band (still dark/ink, still the visual "answer" moment, just not
physically overlapping on narrow screens where that would risk clipping). Mirror the exact
breakpoint values from the mockup file rather than guessing new ones.

## Hard constraints (Shrine Pro / Taurra rules, do not violate)
- NEVER touch `config/settings_data.json` `current.animations_type` (Shrine license token).
- Margin/padding RANGE settings in the schema must use `step: 3` (already true in this file,
  keep it true).
- Block names max 25 characters (n/a here, no new blocks, just settings).
- No exclamation marks in any copy.
- `shopify theme check` baseline is 217 offenses (68 errors, 149 warnings) as of the last
  verified run today. Confirm ZERO new offenses in `sections/taurra-problem.liquid` or
  `snippets/taurra-animated-icon.liquid` after your changes (the icon snippet already has its
  new cases added in a prior commit, you likely don't need to touch it further, just render from
  it).

## Verification required before calling this done
1. `shopify theme check` in repo root. Report the total offense count and confirm it matches
   baseline (no new offenses in the files you touched).
2. Commit with a clear, specific message describing what changed (full section rebuild: palette
   swap to Desert Rose tokens, asymmetric mechanism-split layout, new copy, new icon set) and
   why (Nadil-approved mockup v2, replaces the old dark-onyx stat-chip design).
3. Do NOT push to the live theme yourself. @taurra-shop (the orchestrating agent) handles the
   live push via Admin API after your commit lands and theme check passes.

## Out of scope
- Do not touch `templates/product.json`'s `taurra_problem` instance settings values (the
  orchestrating agent will update the live instance's settings to the new schema defaults after
  push, via a live read-modify-write, separately from this spec).
- Do not touch any other section file.
- Do not re-add the old dark onyx palette or DM Sans/DM Serif Display fonts anywhere; this
  section's new look fully replaces the old one, it is not an alternate variant.
