# Footer closing-zone research — Option A recommended

## Problem (Nadil, verbatim-condensed)
Current live closing band: big "taurra" wordmark alone on the same light sandstone
background as the rest of the footer, floating in empty space, feels bolted-on.
Wants: (1) real design research not a guess, (2) logo stays big but integrated with
other content instead of alone, (3) bolder type (Inter 700, not Libre Caslon regular),
(4) darker background for this zone specifically — cites "that's what everyone else does."

## Competitor pattern confirmed
Reviewed Cowboy Colostrum (dark brown ~#4A3C32 closing band, logo bottom-left sharing
the row with nav columns + legal, cream text) plus the broader DTC pattern from the
Nov 18 footer_redesign_research.md pass (13 competitor footers, NN/g/Baymard/Omnisend/
Klaviyo cited) — a darker, inverted-contrast closing band distinct from the lighter
footer body above it is a common, real pattern, not an invented one. Confirms Nadil's
read is accurate.

## Two built options (mockups/footer-closing-zone-option-{a,b}.html)

**Option A — Signature band.** Logo + legal line (copyright, Privacy Policy, Terms,
language selector) share ONE dark ink (#1F1410) band at the very bottom. The wordmark
stays large and centered; the legal line sits inline with/around it in sandstone text,
so the band is never "logo alone" — it always has supporting content filling the width.
Screenshotted desktop: clean, finished, correctly on-brand (ink bg, sandstone text/logo,
rounded pill controls preserved from the approved footer above it).

**Option B — Signature row.** Logo moves UP into the newsletter/tagline zone (still
light sandstone), inline with the brand tagline + social icon row. Legal line stays
light, at the very bottom, un-darkened. Screenshotted desktop: also clean, but it does
NOT satisfy requirement #4 (darker background) — the dark ink treatment never appears
anywhere in this option, it just repositions the logo within the existing light zone.

## Recommendation: Option A

Option A is the only one of the two that satisfies all four of Nadil's requirements
simultaneously: integrated (shares the band with legal line, no empty space), big
logo preserved, darker background (ink #1F1410, already in palette, no new color),
and it is a real, confirmed competitor pattern (Cowboy Colostrum below). Option B
solves the "alone/integrated" complaint but silently drops the "darker" requirement,
so it is not a full fix.

## Exact values for the build spec
- Background: `var(--tft-ink)` / `#1F1410` for the closing band only (`.tft__close`)
- Text/logo color: existing sandstone token, inverted (mask stays, swap mask bg or
  use the sandstone CSS var as the masked fill instead of ink)
- Legal line (copyright / Privacy Policy / Terms of Service / language selector)
  moves from its current light position DOWN into this same dark band, sitting
  above or below the wordmark in Inter 700 at the current legal-line font size
- Typography for this zone's display text: Inter 700 (bold), not Libre Caslon
  Display at 400 — Libre Caslon Display has no real bold cut, confirmed previously
  as a bad faux-bold
- No new colors, no new fonts — both tokens already live in the theme
