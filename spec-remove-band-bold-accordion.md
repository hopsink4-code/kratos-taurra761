# Build spec: Remove before/after band + bold the PDP accordion headings

## Scope
Two independent, small changes. Touch ONLY `sections/taurra-before-after.liquid` for #1 and
`templates/product.json` for #2. Do not touch any other file.

## Change 1 — Remove the dark promo band above the before/after carousel

File: `sections/taurra-before-after.liquid`

Nadil wants the dark ink band reading "30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY
ORDER" (currently sitting at the very top of this section, above the heading and carousel)
REMOVED. This is the `<p class="tba__band tba__reveal" ...>` element around line 312-317,
rendered from `section.settings.band_text` (schema setting around line 532).

Remove the markup block:
```
<p class="tba__band tba__reveal" style="--i: 0">
  {%- for part in tba_band -%}
    {%- unless forloop.first -%}<span class="tba__sep" aria-hidden="true"> · </span>{%- endunless -%}
    <span>{{ part | strip }}</span>
  {%- endfor -%}
</p>
```
Delete these lines entirely.

Then handle the now-unused Liquid variable: `tba_band` (assigned around line 50 from
`section.settings.band_text | escape | split: '·'`) is only read by the block you just
deleted — removing the markup without removing the assign will trigger theme check's
`UnusedAssign` warning. Per this repo's standing rule for this exact situation: reuse the
variable for something real rather than deleting it blind (in case another branch needs it
later), OR simply delete the `assign tba_band = ...` line too since nothing else in this file
references `tba_band` — check with a grep before deciding which path, and take whichever one
produces zero theme-check warnings in this file.

Also check: do the `.tba__band`, `.tba__band span`, `.tba__sep` CSS rules (around lines
80-94) become dead/unused CSS once the markup is gone? Shrine's theme check does not flag
unused CSS selectors as an error, but for cleanliness, leaving a dead ruleset scoped to a
class with zero remaining HTML usage is acceptable — you MAY remove those CSS rules too for
tidiness, but it is not required for theme-check to pass. Your call; note what you did either
way.

Do NOT touch anything else in this file — the heading, the carousel, the pair blocks, the
schema's `band_text` SETTING definition itself (leave the schema setting in place even though
it's now unused by the template — removing a schema setting risks breaking saved theme-editor
state for existing merchants/presets; just stop rendering it).

## Change 2 — Bold the PDP accordion headings (Product Details / How To Use? / Material & Care / Shipping & Delivery)

File: `templates/product.json`

These four headings currently render via the native Shrine `collapsible-row` block
(`blocks/collapsible-row.liquid`), each as `<h2 class="h4 accordion__title">`. Live computed
style confirms: `font-family: "Libre Caslon Display", "Libre Caslon Text", Georgia, serif;
font-weight: 400; font-size: 15.6px`. Nadil wants these BOLDER.

**Check first**: grep `collapsible-row.liquid`'s schema for an existing per-block
setting that controls heading font weight (there is NOT one as of this read — the block has
`heading_size` select (small/medium/large) which changes SIZE not WEIGHT, and
`enable_custom_style` which only controls colors/padding/borders, not typography weight).
Confirm this is still accurate before proceeding — if a weight setting exists that was missed,
use it via `templates/product.json` settings instead of a CSS override.

**CONFIRMED (checked live, do not re-derive): Libre Caslon Display has NO loaded bold weight
on this theme** — zero `@font-face` bold variant exists in any loaded stylesheet. Forcing
`font-weight: 700` on it would produce a browser-synthetic fake-bold, the same bad outcome
already rejected elsewhere in this theme (footer "Join the list" heading, promise row — both
intentionally kept at 400 for this exact reason).

**Nadil's decision (given after being shown this tradeoff): switch these four accordion
heading labels to Inter 700 instead of faux-bolding Caslon.** Inter already has a real 700
cut and is already used this way elsewhere in this theme (footer nav links/labels). This is a
deliberate, approved font swap for ONLY these four labels — not a mistake, do not flag it as
one.

Add a SCOPED CSS override in `sections/main-product.liquid` (or wherever the product
template's wrapping section renders its `{% stylesheet %}`/`{%- style -%}` block — find the
correct file, this repo's main product section) targeting ONLY these four accordion
instances by their block IDs (`acc_details`, `acc_howto`, the Material & Care block id, the
Shipping & Delivery block id — read `templates/product.json` under
`sections.main.blocks.Details.blocks` to get their exact block ids/keys) via
`#Accordion-{{ block.id }}` (the wrapper div each accordion already renders with this id
pattern, confirmed in `collapsible-row.liquid` line ~67) or more simply, scope by the existing
`.product__accordion` class if ALL accordions on the PDP should get this treatment (confirm
with Nadil's screenshot: only product-page accordions are shown, no indication other
accordions elsewhere in the theme should change — scope narrowly to avoid unintended changes
elsewhere the theme uses this same `collapsible-row` block type).

Add to the `.accordion__title` selector (scoped under whichever selector you determine is
correctly narrow — prefer `.product__accordion .accordion__title` if that class is unique to
the product template's accordion instances, verify by grep before committing to this
selector):
```
font-family: Inter, var(--font-body-family, sans-serif);
font-weight: 700;
```
Do NOT touch the font-family of anything else on this page — this swap is scoped to exactly
these four accordion heading `<h2 class="h4 accordion__title">` elements, nothing broader.

## Hard constraints
- Never touch `config/settings_data.json` or `animations_type`.
- No new colors, no new fonts.
- Run `shopify theme check` after editing. Baseline ~216 pre-existing offenses (68 errors,
  148 warnings as of the last clean run). Zero NEW errors/warnings in any file you touch.
- Commit locally with a clear message (do not push).

## Verification steps
1. `shopify theme check` — confirm no new offenses vs baseline.
2. Confirm `.tba__band` markup is gone from `taurra-before-after.liquid`'s rendered output
   (grep the file) and no `UnusedAssign` warning was introduced.
3. Confirm the accordion heading CSS change is scoped correctly (does not leak to accordions
   elsewhere in the theme if this block type is reused outside the PDP) and report whether
   Libre Caslon Display actually has a usable bold cut here or whether you're flagging a
   faux-bold risk instead.
4. Report exact line numbers changed per file.
