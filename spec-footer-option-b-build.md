# Spec: Build footer Option B from the approved mockup

## Scope
`sections/footer.liquid`, `sections/footer-group.json`, `config/settings_data.json`
(ONLY the footer-related settings keys needed to supply new content — do NOT touch
`current.animations_type` under any circumstances, that is the Shrine license token).
Also OK to touch/add: `snippets/` files if you choose to extract the footer markup into a
snippet (your call), and any new locale string additions if this theme uses locale files
for footer copy (check first — do not assume, follow whatever pattern the EXISTING footer
content uses for translatable strings).

## Ground truth: the approved design
Owner picked **Option B ("full service")** from
`mockups/footer-redesign-proposal.html` (already built, reviewed, screenshotted,
self-QC'd by a prior research pass — `footer_redesign_research.md` has full detail/sources
if useful context). Read the `<template id="tpl-b">` markup block and the `.ft-b` CSS rules
in that mockup file directly — that IS the approved pixel-accurate design. Your job is to
port it into the real Shopify theme footer, not redesign it.

### What Option B contains (for reference — read the real markup, this is a summary)
- Ink-background newsletter card ("Join the list" heading, lede, email field, Sign up
  button in dusty-rose #D97B5A with ink label text, consent line) spanning the top
- Below it: 5-column row — Brand (wordmark + tagline + city), Shop, Help, Company, Follow
  (3 social links as icon+label rows)
- A bordered "promise" row with 4 items: "30-day money-back guarantee", "Free shipping on
  every order", "Quality-inspected before shipping", "We reply within 1 business day"
- Bottom legal line: copyright, Privacy Policy, Terms of Service, language selector
- Full responsive breakpoints already written and tested in the mockup CSS (`@container ft`
  rules) — port these breakpoints faithfully, they were already verified at 8 widths with
  no overflow/overlap.

## Current live footer — what you're replacing
`sections/footer.liquid` + `sections/footer-group.json` currently render 4 blocks (brand
text, Shop link list, Help link list, newsletter) in the OLD color scheme (#26241F dark
background, DM Sans headings, #B98B6F button) — confirmed stale against Desert Rose, which
every other section on the site now uses. The repo's local `sections/footer-group.json` is
ALSO stale against the live theme (3 blocks vs the live 4) — **sync `footer-group.json`
from the live theme FIRST** (fetch the live asset via Admin API, compare, update the local
file to match live reality) before writing any new block structure against it, same lesson
as the taurra-before-after /templates/product.json sync-back earlier this session.

## Content for the new footer (use these exact strings — do not invent new copy)
- Newsletter heading: "Join the list" (unchanged from live)
- Newsletter lede: "Get exclusive offers and updates. No spam." (unchanged from live)
- NEW consent line (needs to render under the email field): "By signing up you agree to
  receive emails from Taurra. Unsubscribe at any time. Privacy Policy" with "Privacy
  Policy" as a link to the privacy policy page.
- Brand tagline: "Premium silicone essentials, built for the modern bathroom." (this is
  NEW joined copy approved by the owner — use this exact string)
- Brand city line: "Calgary, Alberta, Canada"
- Shop column: The Polish (link to the product), Catalog (link to the collection/catalog
  page)
- Help column: Shipping, Returns, Refund policy (link to `/policies/refund-policy`,
  confirmed live and working per the research doc)
- Company column: About Taurra, Contact
- Follow column: Instagram, TikTok, Facebook — each a real icon (THIS THEME ALREADY HAS
  `snippets/icon-instagram.liquid`, `snippets/icon-tiktok.liquid`, `snippets/icon-facebook.liquid`
  — render these real snippets, do not use the mockup's placeholder inline SVGs) + label
  text beside each icon, href pulled from `settings.social_instagram_link` /
  `settings.social_tiktok_link` / `settings.social_facebook_link` (same settings keys the
  OLD footer already read from `snippets/header-drawer.liquid` — reuse the identical
  settings keys). These are currently BLANK in `config/settings_data.json` — leave the
  liquid logic correctly pulling from settings (so it activates the moment real URLs are
  added later), but do NOT hardcode a placeholder `#` href in the actual theme file — if a
  social setting is blank, that one platform's link/icon should not render at all (same
  "has_social_icons" blank-check pattern already in the old footer.liquid, reuse that
  pattern rather than the mockup's always-visible `#` placeholders).
- Promise row (4 items, use exactly): "30-day money-back guarantee", "Free shipping on
  every order", "Quality-inspected before shipping", "We reply within 1 business day"
- Legal line: "© {{ current year }} Taurra" (use Liquid's `now | date: '%Y'` or equivalent,
  do not hardcode 2026), Privacy Policy link, Terms of Service link, existing language
  selector control (reuse the existing live language-selector markup/logic from the current
  footer.liquid, do not rebuild it from scratch).

## Design tokens (must match exactly, these are already verified against DESIGN.md)
- ink #1F1410, sandstone #F5E6D8, surface #FBF1E5, dusty-rose #D97B5A (Sign up button only,
  ink label text on it — NOT bone/cream text, per DESIGN.md's stricter later contrast
  ruling noted in the research doc), taupe #9E7B6E (borders/rules only)
- Libre Caslon Display for the "Join the list" heading and the promise-row items; Inter for
  everything else
- `#C86848` is NOT used anywhere in this footer (it's reserved for PDP headline accents)
- No gradients, no glow
- Radius: 10px on the Sign up button, 20px on the newsletter card and the promise-row
  border box
- Margins/padding in steps of 3 (Shrine quirk)
- Text links get the 1.5px rose underline-grows-from-left-on-hover treatment already
  defined in the mockup CSS (`.lnk` class) — port this exact hover behavior
- Minimum 44px touch targets on every interactive element (social icons, legal links,
  language button) — the mockup CSS already enforces this, port the sizing faithfully

## The wordmark
The brand column uses the wordmark at 168px wide (per the mockup's `.wm-sm` class). The
LIVE theme already has a real wordmark image asset referenced elsewhere in the theme (check
`taurra-wordmark-traced-clay.png` / `taurra-wordmark-traced-onyx.png` or similar — these
were found live on the homepage/header per the research doc) — use the EXISTING real
wordmark Shopify Files asset, do NOT use the mockup's locally-generated placeholder PNG
(`footer-redesign-assets/taurra-wordmark-ink.png` was a recolored mockup stand-in, not a
production asset). If the existing wordmark asset's color doesn't naturally work on this
footer's background, use CSS (e.g. a mask or filter, matching how the mockup achieved
recoloring) on the real asset rather than generating a new image file.

## Verification (must do before reporting done)
1. `shopify theme check` — zero NEW offenses in every touched file vs baseline.
2. Confirm `sections/footer-group.json` was synced from LIVE before this build (state
   explicitly what the live structure was vs. the stale repo copy, and that your change is
   built against the correct live structure).
3. Confirm social links render ONLY when their setting is non-blank (test the blank-state
   behavior explicitly — right now all 3 are blank, so currently NONE of the 3 should
   render on live until real URLs are added).
4. Confirm the wordmark uses the real existing Shopify Files asset, not a new generated
   image.
5. Confirm responsive behavior at the breakpoints the mockup already defined (container
   queries or media queries, your call based on what's more consistent with this theme's
   existing patterns — check how other taurra-* sections handle their breakpoints and match
   that convention rather than introducing container queries if the rest of the theme uses
   plain media queries).
6. Commit locally with a clear message. Do NOT push, do NOT branch.
7. Report back: exact diff across all touched files, confirmation of the live
   footer-group.json sync, theme-check pass confirmation, and the commit hash.

## Explicitly out of scope
- Do not add a newsletter discount/incentive (confirmed in research: none exists live to
  reuse, do not invent one).
- Do not populate real social URLs (owner hasn't supplied them yet — leave settings blank,
  build the liquid logic to pick them up correctly once they're added later via Admin API).
- Do not touch Option A's design at all — Option B is what's being built.
- Do not touch `config/settings_data.json` → `current.animations_type` under any
  circumstances.
