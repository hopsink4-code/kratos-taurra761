# Build spec: Testimonial Spotlight (Proposal A, "Offer-backed spotlight")

Implements the top-ranked proposal from `testimonial_spotlight_research.md` (read it first for
full reasoning — this spec locks down the exact decisions). Nadil approved Proposal A and the
homepage-replacement placement. All copy below is FINAL, do not alter wording.

## What this replaces

Rewrite `sections/taurra-testi-teaser.liquid` IN PLACE (keeps the template key and homepage
position — same pattern used for the `taurra-face-reviews.liquid` rebuild). Do NOT create a
new section file. Update its settings in `templates/index.json` (section key
`taurra_testi_teaser`, currently 4th in `order`, between `taurra_shades` and
`taurra_ritual_teaser` — keep that exact position).

**Remove entirely from this section:**
- The two fabricated reviewers "Alina K." and "Marcus T." (`templates/index.json` lines
  ~100-120) — neither name exists in `~/Taurra/Products/judgeme-import.csv`, the store's real
  review data.
- The `verified_badge` setting/checkbox and all "Verified customer" markup — not supportable,
  these are CSV-imported reviews predating the store's creation date.
- Review photos (`image_picker` block setting, placeholder SVG fallback) — Nadil does not want
  images in this section.
- The `@import url(...)` for DM Sans / DM Serif Display (lines 25) — use the theme's existing
  Libre Caslon Display + Inter (already loaded via `assets/taurra-desert.css`), never a new
  font import.
- The two-card grid layout, avatar-initial circles, "VERIFIED REVIEWS" badge pill.

## Layout (top to bottom), per the research report section 8.1

1. **Band** — full-width strip, background `var(--dr-ink, #1F1410)`, text
   `var(--dr-surface, #FBF1E5)` (16.14:1 contrast), uppercase, Inter, ~11-12px, 0.1em letter
   spacing, centered, one line desktop. Padding 16px vertical. No arrows/chevrons (nothing to
   rotate — single static line). On mobile (<750px) the line may wrap to two centered lines at
   the "·" separator.
   - Text: `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER`
2. Section ground below the band: `var(--dr-surface, #FBF1E5)` (or `var(--dr-sand, #F5E6D8)` if
   the section immediately above/below also uses surface — check `taurra_shades` and
   `taurra_ritual_teaser` live backgrounds and pick whichever keeps this section visually
   distinct from its neighbors).
3. Gap: 96px desktop / 48px mobile (top padding of the content area, satisfies both the 8/16/32
   spacing scale and the Shrine step-of-3 range-setting quirk).
4. **Heading** — `<h2>`, Libre Caslon Display, same size as the theme's existing `h1` token
   (44px desktop; use the theme's live clamp rule for mobile — check
   `assets/taurra-desert-pages.css` for the existing h1/h2 responsive clamp and reuse it,
   do not invent a new one), ink color, centered, one line.
   - Text: `Feel it for yourself.` — wrap the word "Feel" in its own `<span>` so the underline
     can target it alone.
5. **Underline under "Feel"** — a `::after` pseudo-element (not `text-decoration`, not a
   background-image/gradient) exactly the width of that one word: `transform: scaleX(0)` to
   `scaleX(1)`, `transform-origin: left center`, thickness `max(2px, 0.07em)`, positioned
   `0.08em` below the baseline, square ends, color `var(--dr-taupe, #9E7B6E)` (this is the
   `secondary` DESIGN.md token — 3.41:1 on surface / 3.12:1 on sandstone, passes WCAG 3:1 on
   either ground; do NOT use the rose/tertiary accent here, it measures 2.48-2.71:1 on our
   light grounds and fails). Draw-in animation: 400ms ease-out-quart, starts after the
   heading's own entrance (one 70ms stagger step later), plays once on scroll-into-view.
   Under `prefers-reduced-motion: reduce`, render the stroke already fully drawn, no transition.
6. Gap: 32px.
7. **Quote** — Libre Caslon Display, roman (NOT italic — this font has no italic weight;
   do not synthesize one with `font-style: italic`, check it renders upright), size ~22-28px
   (use the theme's existing responsive `h3`-equivalent clamp rule from
   `assets/taurra-desert-pages.css` if present, else clamp between 22px mobile and 28px
   desktop), ink color, centered, max-width ~640px, wrapped in real quotation marks.
   - Text: `"Feels great, cleans easily, and the quality is obvious the moment you pick it up."`
8. Gap: 16px.
9. **Attribution** — Inter, uppercase, ~11-12px, 0.1em letter spacing, ink at 78% opacity
   (`rgba(31,20,16,.78)`), centered. Name only, no age, no date, no "Verified" label.
   - Text: `Y. EDWARDS`
10. Gap: 16px.
11. **Star row** — 5 filled stars, ink color (`var(--dr-ink, #1F1410)`, NOT gold — this keeps
    rose as the only possible accent in the page and spends zero accent at rest here), 16px
    SVG stars same style as other Taurra sections use, centered, below the attribution. Include
    visually-hidden text `Rated 5 out of 5 by Y. Edwards` for screen readers (do not rely on
    the visual stars alone to convey the rating).
12. Gap: 8px.
13. **Context line + link** — Inter body size, ink at 78%, centered: `One of twelve reviews.`
    followed by a text link `Read them all` (Inter, ink, 1.5px accent underline that grows
    from left on hover per `COMPONENTS.md` text-link spec) linking to the PDP's reviews
    section. Find the actual anchor/ID used by `taurra-face-reviews.liquid` (check its root
    section wrapper for an `id`) and link to
    `/products/silicone-body-scrubber-taurra#<that-id>`; if no anchor id exists on that
    section, add `id="taurra-reviews"` to its root element in this same push and link to
    `/products/silicone-body-scrubber-taurra#taurra-reviews`.
14. Bottom padding: 96px / 48px.

## Entrance motion (all of it)

Fade + 12px rise on the whole section, ScrollTrigger `start: 'top 88%'`, once — reuse the
theme's existing GSAP ScrollTrigger pattern already used by other Taurra sections (check
`taurra-versus.liquid` or similar for the exact init/guard/destroy pattern, do not add a second
GSAP registration). Children (band, heading, underline, quote, stars, context line) stagger in
70ms apart in reading order. All transform/opacity only. Everything renders in its final state
with no animation under `prefers-reduced-motion: reduce`.

## Schema changes

- Keep the section type key as `taurra-testi-teaser` (do not rename the file or schema `name`
  unless needed — check if renaming it e.g. to "Taurra Testimonial Spotlight" in the schema
  `name` field, staying under 25 characters if it becomes a block name anywhere, is cleaner;
  either is fine, just update `templates/index.json` to match whatever settings keys the new
  schema uses).
- Remove settings/blocks no longer used: `badge_text`, `heading_accent`, `stars_color` default
  gold, the `testimonial` block's `photo` and `verified_badge` fields.
- Add settings as needed for: band text, heading text, underlined word (or hardcode which word
  — simplest is a `text` setting for the full heading plus a separate `text` setting for just
  the word to underline, matched via Liquid `contains` check so a merchant typo falls back to
  no underline rather than a broken one — reuse the phrase-gating pattern from
  `sections/taurra-face-reviews.liquid` lines ~596-599), quote text, attribution name, star
  count, context line text + link.
- Section-level `range` padding settings MUST stay `step: 3` compatible (Shrine Pro quirk) —
  use min 0, max 120, step 3, and set the default to 96 (top) and 96 (bottom), since 96 is a
  multiple of both 3 and the 8/16/32 scale's building block (32×3=96). Mobile uses the
  existing `× 0.75` convention if that lands on 72, OR add a dedicated mobile padding setting
  if 48 is required exactly — check how other Taurra sections resolve this (`taurra-face-
  reviews.liquid` padding logic) and follow the same convention for consistency.

## Hard rules (do not violate)

- NEVER touch `config/settings_data.json` → `current.animations_type` (Shrine license token).
- No gradients anywhere (underline, backgrounds, anything) — DESIGN.md bans them.
- No new font imports — Libre Caslon Display + Inter only, already loaded globally.
- No Shrine badge block (absolute-positioned only) — the band is in-flow section markup, not a
  badge block.
- Colors via the theme's existing `--dr-*` custom properties with hex fallbacks, matching the
  pattern in `sections/taurra-orbit.liquid` and other custom Taurra sections — not Shrine color
  schemes, unless the section needs `color_scheme` set to a `custom-solid` path to make the
  ink-background band render correctly (check how `taurra-face-reviews.liquid` handles its own
  background-color override for the pattern to copy).
- Block names (if any) max 25 characters.
- Margins/padding in steps of 3 where they are theme range settings.
- No "Verified", no fabricated age/location, no customer-count claim anywhere in this section.
- Run `shopify theme check` after your edit. Zero NEW offenses vs. the existing baseline
  (baseline is ~222 offenses / 73 errors / 149 warnings — do not fix Shrine's pre-existing
  issues, just don't add new ones in files you touch).

## Verification steps (do these yourself before reporting done)

1. `git diff` shows only `sections/taurra-testi-teaser.liquid` and `templates/index.json`
   changed.
2. `shopify theme check` — confirm no new errors/warnings introduced in either changed file.
3. Confirm "Alina K.", "Marcus T.", "Verified customer", "DM Sans", "DM Serif Display" no
   longer appear anywhere in the changed section file or its index.json settings.
4. Confirm the quote text matches byte-for-byte: `Feels great, cleans easily, and the quality
   is obvious the moment you pick it up.`
5. Commit locally (do not push, do not create a new branch) with a clear message describing
   what changed and why (fabricated reviewers removed, real CSV review spotlighted, honest
   banner claim).

Report back: the commit hash, confirmation theme check added zero new offenses, and the final
section markup structure (brief summary, not a full dump) so it can be pushed and verified live.
