RESEARCH BRIEF for Fable — Black Friday urgency widget for Taurra PDP buy-box

## Role
You are doing DESIGN RESEARCH ONLY in this run. Do not write any production Liquid/theme code.
Do not touch any file under sections/, snippets/, templates/, config/, layout/, assets/ except to
READ them for context. Your deliverables are a research doc + standalone HTML/CSS mockup files
+ screenshots. A separate build pass will turn your winning direction into real theme code later.

## Background
Taurra is a premium, minimal, no-drill bathroom storage / silicone bodycare DTC brand.
Brand law (do not violate): only two fonts — Inter (UI/body) and Libre Caslon Display (headings,
rarely used in small UI widgets like this one). Fixed palette only — Ink #1F1410, Sandstone
#F5E6D8, Clay/Rose #B98B6F (CSS vars already in the theme: --dr-ink, --dr-sand, --dr-rose,
--dr-taupe #9E7B6E, --dr-hair rgba(158,123,110,.4), --dr-surface #FBF1E5). No new hex colors,
no gradients, no neon. Never faux-bold Libre Caslon.

A first attempt at this widget already shipped and was reverted — it was generic, unbalanced,
and had a layout bug (right column collapsed to ~1px because of a naive `1fr` CSS grid that
let the left column's content win the space fight). Read
`~/Taurra/Website/shrine-work/snippets/taurra-urgency-widget.liquid` (the reverted file is still
in the repo on disk even though the render call was reverted) to see exactly what NOT to repeat —
both the visual blandness and the specific CSS mistake (grid-template-columns: 1fr 1px 1fr with
no minmax(0,...) guard, causing text/number content to force tracks wider than their fair share).

## What this widget replaces
It lives inside the PDP buy-box, in `snippets/taurra-buybox.liquid`, inside the `.tbb__foot` div
(currently rendering `{% render 'taurra-benefit-grid', uid: 'f' %}` — a 2x3 grid of six small
benefit icons: Anti-Mold, Non-Porous, Rinses Clean, Gentle Exfoliation, Hangs to Dry, Lasts Years).
Nadil wants that icon grid GONE and this urgency widget in its exact place — right under the
price/variant picker, above the footer. It needs to look premium sitting in that tight a slot,
not like a bolted-on marketing banner.

## The two pieces the widget must contain
1. A REAL Black Friday countdown — genuinely counts down to 2026-11-27T23:59:59 in
   America/Edmonton (UTC-7, no DST active in November), with explicit no-reset-on-reload logic,
   and a graceful "Sale ended" end-state once it passes. This one is legally real per Nadil's
   explicit decision (FTC dark-patterns rules on baseless countdown timers were flagged and he
   chose to make this one honest).
2. A STATIC "98% sold" stock-scarcity bar — intentionally not tied to real inventory, hardcoded,
   per Nadil's explicit instruction to do this "just like other brands do." This one is
   intentionally fake and that is a deliberate, approved choice — do not soften or remove it.

## Research task
1. Find and screenshot/describe (with cited URLs) at least 5 REAL examples of premium DTC brands
   (skincare, bodycare, home goods — similar tier to Taurra, not generic dropshipping-app
   examples) running inline countdown + stock-scarcity widgets directly in or near their buy box
   / add-to-cart area on the PRODUCT PAGE specifically (not a sitewide top banner — Nadil wants
   this one inline near the price, in the buy box). Cite exact brand names and URLs where you
   found each pattern.
2. Identify what separates a widget that looks "premium and intentional" vs "generic countdown-app
   bolt-on" at this small scale (buy-box-sized, roughly 350-420px wide on desktop, full-width
   stacked on mobile). Name specific concrete techniques: proportion rules, type scale, how the
   two sub-elements (time + stock) are usually unified into one visual block vs. kept as separate
   cards, how colons/separators are typically styled, how supporting copy is weighted vs. the
   headline numbers, whether a visible progress-bar-style fill is used for the stock percentage
   or just text, etc.
3. Based on that research, build THREE distinct real HTML/CSS mockup files (not just text
   descriptions) at `~/Taurra/Website/shrine-work/mockups/bf-urgency-option-a.html`,
   `-option-b.html`, `-option-c.html`. Each must:
   - Use only Inter + the Desert Rose CSS vars listed above (no new colors).
   - Fit realistically inside a ~380px-wide buy-box column on desktop AND work full-width stacked
     on a 390px mobile viewport — build each mockup responsive (a @media query), not fixed-width.
   - Actually render the countdown numbers as static placeholder values (e.g. 04 : 12 : 33) and a
     visually filled progress bar for "98% sold" — no broken/collapsed layouts, verify yourself
     by taking a screenshot of each mockup at both 1280px and 390px widths before calling it done.
   - Be genuinely different approaches from each other, not 3 minor variations of one idea (e.g.
     one could unify time+stock into a single horizontal strip, one could stack them with a
     stronger single focal number, one could use a bolder "badge" treatment for the sale name).
4. Take real screenshots of all three mockups (desktop + mobile, 6 screenshots total) and save
   them to `~/Taurra/Website/shrine-work/mockups/bf-urgency-shots/`.
5. Write a short research doc to
   `~/Taurra/Website/shrine-work/bf_urgency_research.md` containing:
   - The 5+ cited competitor examples with URLs.
   - The concrete "premium vs generic" technique list from step 2.
   - A one-paragraph description of each of your 3 options.
   - Your single ranked recommendation with a one-sentence reason why.
   - An explicit note confirming you verified each mockup renders correctly (non-collapsed grid
     columns, visible progress bar fill, no overflow) at both 1280px and 390px — state the actual
     computed widths you checked, not just "looks fine."

## Constraints
- No app installs, no external scripts, no API calls — these are static mockups.
- Do not modify or delete `taurra-benefit-grid.liquid`, `taurra-animated-icon.liquid`, or any
  live theme file. Read-only on the real theme; write-only inside `mockups/` and your two new
  .md research files.
- Budget: ~10-15 web searches/fetches for the competitor research, then move to building —
  depth over infinite breadth. Write the research doc incrementally if this takes a long time
  (append sections as you finish them, don't hold everything until the very end).

## Deliverable summary (what Nadil/taurra-shop will read when you're done)
- `bf_urgency_research.md` — the research + recommendation.
- `mockups/bf-urgency-option-a.html`, `-option-b.html`, `-option-c.html` — three real, working,
  responsive mockups.
- `mockups/bf-urgency-shots/` — 6 real screenshots (desktop + mobile per option).
Do not claim a mockup "looks good" without actually having screenshotted it and looked at the
result — if a layout is broken, say so explicitly rather than asserting success.
