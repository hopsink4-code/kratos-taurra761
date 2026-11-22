# Build spec: Footer top-zone text — bold weight pass

## Scope
ONLY `sections/footer.liquid`. Do not touch any other file.

## Request (Nadil, verbatim-condensed)
"Make all the letters here bolder" — referring to the LIGHT sandstone top zone of the
footer (newsletter block, brand description/address, Shop/Company/Help nav columns,
promise row) as shown in his screenshot. This is the zone ABOVE the dark ink closing
band (that band's legal text is already Inter 700 from a prior build — leave it alone,
out of scope here).

## What to change
Bump these currently-400/500-weight Inter (`var(--tft-body)`) elements to 700 (bold):

1. `.tft__consent` (the "By signing up you agree..." disclaimer + Privacy Policy link,
   line ~71) — add `font-weight: 700;`
2. `.tft__brand p` (brand tagline "Premium silicone essentials...", line ~83) — add
   `font-weight: 700;`
3. `.tft__addr` (Calgary, Alberta, Canada, line ~84) — add `font-weight: 700;` (it
   already inherits font-size 13px from the rule above it — keep that, just add weight)
4. `.tft__label` (SHOP / COMPANY / HELP column headings, line ~97-100) — currently
   `font: 500 0.72rem/1.2 var(--tft-body);` — change `500` to `700`
5. `.tft__grp li a` (the actual nav links: The Polish, Catalog, About Taurra, Contact,
   Shipping, Returns, Refund policy, line ~103) — add `font-weight: 700;`
6. `.tft__input::placeholder` (the "Email" placeholder text, line ~62) — add
   `font-weight: 700;` to this rule (currently only sets color/opacity)
7. `.tft__nlh` ("Join the list" heading) — do NOT touch. This uses
   `font-family: var(--tft-display)` (Libre Caslon Display), which has NO real bold
   cut on this theme — a previous build confirmed faux-bolding it looks rough and was
   rejected. Leave its weight at 400. Flag this back to the user in your response:
   this one heading is staying as-is for a typeface-quality reason, not an oversight.
8. `.tft__promise li` (the 4-cell guarantee row: "30-day money-back guarantee" etc,
   line ~110-112) — SAME constraint as #7: this also uses
   `font-family: var(--tft-display)` (Caslon). Do NOT set font-weight:700 on it. Since
   this spec is adding weight at a more general/cascading level in a couple of places
   above, explicitly ADD `font-weight: 400;` to this rule's existing declaration if it
   is not already there, as a defensive guard so it can never inherit a bumped weight
   from a parent by accident.

## Hard constraints
- Do not touch the dark closing-band legal text (`.tft__legal`, `.tft__pol`,
  `.tft__lang` — already Inter 700 from a prior build, out of scope, already correct).
- Do not touch `.tft__nlh` or `.tft__promise li` font-weight (see #7/#8 — Caslon has no
  bold cut, faux-bold is a known-bad outcome here).
- Never touch `config/settings_data.json` or `animations_type` (not in scope anyway).
- No new colors, no new fonts, no font-family changes anywhere.
- Run `shopify theme check` after editing. Baseline ~216 pre-existing offenses. Zero
  NEW errors/warnings allowed in `sections/footer.liquid`.
- Commit locally with a clear message (do not push — @taurra-shop pushes via Admin API
  after independently verifying against the live preview).

## Verification steps (confirm before reporting done)
1. `shopify theme check` — confirm no new offenses vs baseline in footer.liquid.
2. Grep the file to confirm all 6 target selectors above now carry `font-weight: 700`
   (or `700` in the shorthand `font:` property) and that `.tft__disp` / `.tft__promise li`
   still read `400`.
3. Report exact line numbers changed.
