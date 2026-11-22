# Research task: single-testimonial spotlight section — better than reference

RESEARCH ONLY. Do not write Liquid/CSS/JS, do not touch sections/templates, do not run
`shopify theme check`, do not commit. Deliverable is one markdown report, written
INCREMENTALLY (append as you finish each section — a kill mid-run must not lose progress).

**RUN WITH SUBAGENTS.** You have the Task tool. Spawn parallel sonnet subagents for the
independent tracks below (at minimum: track 1 competitor/pattern scan, track 2 our own data
audit, track 3 copy drafting). YOU stay the single writer to the deliverable file so subagent
results never clobber each other on a concurrent write. Run tracks concurrently.

Deliverable file: `/Users/nadilperera/Taurra/Website/shrine-work/testimonial_spotlight_research.md`

## Context

Taurra brand law: `DESIGN.md` (Desert Rose: sandstone #F5E6D8, dusty-rose #D97B5A as the ONLY
accent, ink #1F1410, Libre Caslon Display headings, Inter body, no gradients, single-accent
rule, radii 4/10/20px, spacing in 8/16/32 steps) and `COMPONENTS.md` (motion vocabulary, card/
button specs). Both are LAW — read them, never propose a different palette/font/motion token.

Product: "The Polish", a silicone body scrubber.

## The reference

Nadil supplied a screenshot of a competitor section (vision-analyzed description below) and
wants something similar and BETTER, reusing the structural ingredients only — but explicitly
WITHOUT the before/after product photos (he does not want a before/after image comparison on
this section; treat that whole element as out of scope, not to be replaced with any other
image either).

Measured structure of the reference:
- A narrow full-width dark promo banner at the very top, with left/right nav chevrons and a
  centered all-caps claim: "OUR MOST GIFTED PRODUCT · 2025 & 2026".
- Below it, on a light blue-grey background: a centered serif heading, "See the difference
  yourself.", with the last word underlined in a bright accent color.
- [SKIPPED PER NADIL: a before/after two-photo comparison with "Day 1" / "Day 29" labels.
  Do not design a replacement visual for this slot — the section without it is shorter.]
- Below that: a centered italic serif testimonial quote, "After using this product for a
  month, my back has completely transformed. My skin is smooth, clean and acne-free. I am
  very grateful to this company." then an attribution line "- Jenay North, 39".
- Below the quote: a centered 5-star rating row in the accent color.
- A small cartoon mascot graphic peeks in near the heading (brand-specific, not reusable;
  ignore it).
- No buttons/CTAs.

**Upgrade mandate, not a clone brief.** Cited for structural ingredients only (promo banner +
heading-with-underline + single-quote spotlight + star rating). Sizes, motion, exact
composition and embellishments are open to your judgment within brand law. The goal is
something demonstrably better, not a pixel clone.

## CRITICAL: read this before drafting ANY copy or label

This store already has a live, documented honesty problem in its reviews system — read
`what_customers_say_research.md` in this repo FIRST, specifically "Read this first: three
findings that change the brief" near the top. Summary of what you must not repeat here:

1. Our 12 reviews (`~/Taurra/Products/judgeme-import.csv`) are CSV/Amazon imports predating
   the product's store creation (2026-09-13). Judge.me's own policy is that imported and
   Amazon-sourced reviews are NOT verified-buyer reviews. Any attribution line you draft for
   this new section MUST NOT carry a "Verified buyer" badge or claim unless the specific
   review genuinely qualifies — treat all 12 as unverified by default.
2. None of the 12 reviews mention "back", "acne", or "skin transformation" results like the
   reference's quote — that quote is for a different (skincare) product category. Do not
   invent or adapt a quote to sound like the reference's. Pull a REAL quote verbatim from the
   CSV (or a real excerpt from it, clearly still representing what that reviewer wrote), for
   a body/bath scrubber, not a skincare-transformation claim.
3. No reviewer in the CSV has a disclosed age. Do not fabricate one (the reference shows
   "Jenay North, 39"). Use name only, or name + a real detail from the review if present
   (e.g. a verifiable qualifier), never an invented age/demographic.
4. The top promo banner's claim ("OUR MOST GIFTED PRODUCT · 2025 & 2026") is an unverifiable
   superlative. Do NOT propose an equivalent fabricated claim for Taurra (e.g. "our best
   seller", "most gifted") unless you can point to a real, checkable fact already stated
   elsewhere in this repo (`templates/product.json`, `templates/index.json`) that supports it.
   If no such fact exists, propose the banner either (a) carrying a different, true, already-
   stated fact (check the stats bar / rating / "5K+ happy customers" line used elsewhere), or
   (b) being dropped from this section entirely with the reasoning stated. Flag this choice
   explicitly as an open question for Nadil either way.
5. The underline accent color: check WCAG contrast of dusty-rose (#D97B5A) as an underline/
   decorative line (not text) on the section's background — decorative strokes need 3:1
   (SC 1.4.11), not the 4.5:1 text minimum. Confirm with real math, don't assume it passes.

## Research tasks (cite source URLs for every claim)

1. **Competitor/pattern scan.** How do other premium DTC brands build a single-testimonial
   "spotlight" section — one big quote, star rating, a short claim banner above it — without
   relying on a photo grid or carousel? Look at how they handle attribution honesty (do they
   show "verified buyer" only when it's true?), how they style the quote typographically
   (serif italic vs sans, size), and how the promo-claim banner (if present) ties to a
   real stated fact elsewhere on the page. Minimum 4 distinct real examples, cited URLs.
2. **Decorative underline / accent-stroke patterns.** Research common techniques for a single
   accent-colored underline beneath one word in a serif heading (how thick, how it's
   positioned — baseline rule vs free-floating stroke vs highlighted background), and confirm
   the 3:1 non-text-contrast WCAG math for our rose-on-sandstone and rose-on-the-reference's
   light-blue-equivalent (our palette doesn't have blue — note what Taurra surface token would
   stand in).
3. **Copy drafting using REAL data only.** Pull 2-3 real candidate quotes verbatim (or a
   faithful excerpt) from `judgeme-import.csv` that would work as a single spotlighted quote
   (favor clear, confident, non-superlative-dependent lines). Draft attribution options (name
   only / name + verifiable detail). Draft a heading option with one word that can carry an
   underline naturally (parallel structure to "See the difference yourself" but accurate to a
   bath/body tool, not a skin-transformation claim).
4. **Promo banner options.** Per point 4 above: find what true, already-stated claims exist
   in this repo that could fill the top banner slot, or recommend dropping the banner.

## Deliverable: ranked proposals

Produce exactly 3 ranked structural proposals (A, B, C — A = top pick), each with:
- Full layout spec (banner present/absent + why, heading treatment, quote treatment, star row,
  spacing in the 8/16/32 scale or step-of-3 for any theme-setting range)
- Typography assignment citing exact DESIGN.md token names (do not invent new ones; flag it as
  an open question if a needed size doesn't exist in DESIGN.md, same pattern as the prior
  research doc)
- Exact copy: banner text (or "omitted, see reasoning"), heading, quote (verbatim/excerpt from
  CSV with source line cited), attribution, any caption
- Concrete "better than the reference" list tied to findings (e.g. accurate instead of
  fabricated claims, honest attribution labeling, real accent-contrast math vs assumed)
- Any Shrine Pro quirk to flag for the future build spec (margin steps of 3, block name <=25
  chars, badge-block constraint if relevant — do not build, just flag)

End with a one-paragraph recommendation and an "open questions for Nadil" list — the promo
banner claim and the attribution-detail choice MUST be in that list.

Do not build. Do not touch any file outside this new research markdown file. Reading (not
modifying) other files/git history in the repo is fine.
