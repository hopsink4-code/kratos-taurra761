# Spec: Site-wide restyle to match new PDP design system (Phase 2)

## Context
The real product page (`/products/silicone-body-scrubber-taurra`) now opens with a new
hero/design built in `sections/taurra-redesign-preview.liquid`. Its design system (the
ACTUAL current brand law, confirmed live, supersedes the older DESIGN.md/COMPONENTS.md
files which are stale):

- Colors: Chalk `#F9F7F2` (bg), Oat `#E8E0D4` (secondary bg), Obsidian/Carbon `#201F22`
  (ink/dark), Clay `#B98B6F` (CTA/accent — solid fill buttons, never outline)
- Fonts: `Newsreader` (serif, headings, font-weight 400 — never bold, see `#MainContent
  h2 fw400 !important` override already live sitewide) + `Hanken Grotesk` (sans, body/UI)
  — both loaded via the Google Fonts link already in taurra-redesign-preview.liquid line 73;
  reuse that exact `<link>` tag or @font-face, don't re-derive URLs.
- CTA buttons: SOLID clay fill, never a text link or outline — Nadil has explicitly
  rejected outline/text-link CTAs before ("looks bad, wanted solid clay buttons")
- Input fields: NO border/outline — Shrine's native 3px focus outline creates a visible
  double line Nadil has flagged before; override `outline:none` and use a bottom-border or
  background-shift focus state instead
- No logo shadow/glow, no colored emojis, no header bubbles/pills, logo flush to container
  edge, nav items centered
- Hero/banner images: 16:9 aspect ratio where applicable
- Text alignment: left on desktop, center on mobile for marketing copy blocks
- Scope every new rule to its own section's `{{ s }} .selector{...}` pattern (CSS scoped to
  `#shopify-section-{{ section.id }}`) — the existing convention in taurra-redesign-preview.liquid.
  Never touch global/unscoped selectors unless explicitly instructed.

## Files to restyle (do NOT touch anything else)
1. `templates/index.json` sections (homepage) — order is:
   taurra_hero_v2, taurra_ticker, ugc_marquee, taurra_shades, taurra_testi_teaser,
   taurra_ritual_teaser, taurra_trustbar, taurra_meet, taurra_homereasons, taurra_homefaq,
   taurra_versus, taurra_before_after, taurra_moneyback
   -> find each section's .liquid file under `sections/` by its `type` key, restyle its
   CSS/typography/colors/buttons to the Chalk/Oat/Carbon/Clay + Newsreader/Hanken system.
   Do NOT change section content, copy, block structure, or order — ONLY visual tokens
   (colors, fonts, button fills, border/outline treatment, spacing-to-match).
2. `templates/collection.json` sections: taurra_catalog_banner, main-collection-banner,
   main-collection-product-grid, taurra_coll_trustbar — same restyle treatment.
3. `templates/page.contact.json` -> `taurra_contact` section — same restyle.
4. `sections/footer.liquid` + `footer-group.json` — same restyle (links, newsletter input
   field per the no-outline rule above, social icons no glow/shadow).
5. `templates/list-collections.json` sections (main, newsletter) if visually distinct from
   the above — same restyle.

## Hard constraints (apply everywhere)
- Margin values in steps of 3 only (Shrine Pro quirk)
- Block names max 25 characters
- Badge blocks stay absolute-positioned only
- NEVER touch `config/settings_data.json` -> `current.animations_type` (Shrine license —
  under ~196 chars hides every page)
- Theme settings use scheme tokens unless `*_scheme=custom-solid`
- Zero new theme-check offenses in any touched file (baseline currently 68 errors / 149
  warnings on this repo — re-derive fresh via `shopify theme check -o json` before AND
  after, sum errorCount/warningCount, confirm no increase)

## Verification required before reporting done
1. `shopify theme check -o json` — compare total to baseline, confirm zero new offenses.
2. Push every touched file to the LIVE theme (`193475608946`) via Admin API
   (`themeFilesUpsert` or REST PUT `/themes/{id}/assets.json`, body NOT query string for
   the key — see shrine-theme-ops skill pitfall).
3. Byte-verify every push: REST GET the file back, compare to what was sent.
4. Live-check via raw curl (uncached, spoofed UA) on: homepage `/`, a real collection page,
   `/pages/contact`, and confirm the footer on any page — grep for the new color hexes
   AND confirm no leftover old-style buttons/fonts remain for the touched sections.
5. Screenshot + vision_analyze at least homepage above-the-fold and the footer to confirm
   it reads as one coherent design system with the new PDP hero, not a patchwork.

## Report back
List every file touched, confirm theme-check delta, confirm live verification passed for
each of the 4 page types, and flag anything that looked ambiguous (e.g. a section whose
`type` could not be found, or a color token conflict) rather than guessing silently.
