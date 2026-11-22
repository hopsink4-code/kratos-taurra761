# Research task: "How It Works" infographic section — better than Blissal reference

You are doing RESEARCH ONLY. Do not write any Liquid/CSS/JS, do not touch the repo's
sections/templates, do not run `shopify theme check`, do not commit. Deliverable is a single
markdown report. Write it INCREMENTALLY (append sections as you finish them, don't hold
everything until the end — the run may be killed mid-way and partial progress must survive).

**RUN WITH SUBAGENTS.** You have the Task tool. Spawn parallel subagents (sonnet) for the
independent research tracks in section "Research tasks" below — at minimum: (track 1)
competitor/pattern scan, (track 2) video-in-card legibility patterns, (track 3) checklist copy
+ pill/headline copy drafting. Each subagent should return its findings as structured text to
you; YOU (the orchestrator) are the one who writes/appends them into the deliverable file and
produces the final ranked proposals — do not have subagents write directly to the deliverable
file (avoids concurrent-write clobbering). Run the 3 tracks concurrently, not sequentially.

Deliverable file: `/Users/nadilperera/Taurra/Website/shrine-work/skinreset_explainer_research.md`

**Progress already exists in this file from a prior partial run — section "0. Ground truth
read from the repo" is already written and verified good (brand tokens table, WCAG contrast
math, the video-is-square / duplicate-section conflict). A backup copy is at
`skinreset_explainer_research.partial1.md`. Do NOT redo section 0 — read it, trust it, and
continue appending sections 1 onward after it. If the live file's section 0 is somehow missing
when you start, restore it from the backup copy first.

## Context

Taurra is a premium no-drill bathroom storage / bath-tool brand (Desert Rose brand system:
sandstone #F5E6D8, dusty-rose #D97B5A as the ONLY accent/CTA color, ink #1F1410, Libre Caslon
Display for headings, Inter for body/labels, no gradients, flat design, single-accent rule,
radii 4/10/20px, spacing in 8/16/32 steps). Full tokens: `DESIGN.md` in this repo — read it,
it is LAW, never propose a different palette or font.

Product in scope: "The Polish" — a silicone body scrubber. We already have an approved,
compliance-checked 10s video asset called "Skin Reset": a premium 3D cutaway-style demo
showing the scrubber dragging across a skin cross-section, lifting surface dead skin/debris,
leaving a smooth clean finish. It is ALREADY uploaded to Shopify Files and live elsewhere on
the PDP (video id 55154615746930, poster also uploaded, CDN sources in
`templates/product.json` under section key `taurra_orbit_skinreset`). Reuse this existing
asset — do not propose generating a new video.

**Compliance boundary (non-negotiable, carried from the original creative brief):** the video
depicts ONLY surface-level dead skin/debris removal. No claims, copy, or label text in any
proposal may reference pores, pore-clearing, follicles, bacteria, or any dermatological/medical
claim. "Buildup" / "surface debris" / "dead skin" / "smooth finish" framing is fine; "bacteria",
"clogged pores", "dermatologist" are banned (FTC / Meta ad-review risk on this brand per
standing store rules). Any benefit copy you draft must stay in this lane.

## The reference

User (Nadil) supplied a screenshot of a competitor section ("How Blissal Works") and wants
"something similar and better" using the Skin Reset video.

Measured structure of the reference (from vision analysis of the screenshot, image is
2592x1286px — use these as explicit targets, not guesses):
- Two-column layout, left column ~40-45% width, right column ~55-60% width, generous
  whitespace around both.
- Left column: serif heading ("How [Brand] Works"), below it a 2-column x 3-row grid of short
  benefit bullets (6 total), each with a small circular checkmark icon in the accent color.
  Sans-serif body type for bullets, serif for heading — a deliberate type-voice contrast.
- Right column: one large rounded-corner card (soft radius, ~20-24px), filling the column.
  Inside the card: a small uppercase pill-shaped label top-left ("INSIDE YOUR SKIN") in the
  accent color on a tinted background; a bold black callout headline below the pill
  ("Dead skin traps dirt in your pores" — note: THIS exact line is banned copy for us, do not
  reuse, it's an example of the reference's structural pattern only); a large illustration/image
  filling the lower 2/3 of the card; a small brand wordmark + logo mark bottom of the card.
- No buttons/CTAs in this section — it's pure education, not a conversion push.

**Upgrade mandate, not a clone brief.** The reference is cited for its STRUCTURAL ingredients
only (two-column split, checklist-with-icons, labeled card-with-overlay-text pattern,
illustration-in-card). You are NOT trying to match it pixel-for-pixel. Your job is to propose
something that keeps Taurra's brand law (palette/fonts/motion/single-accent-rule) and is
demonstrably BETTER along concrete axes — list what "better" means for each axis explicitly
(e.g. "uses our real product video instead of a static illustration — motion is proof, not
decoration" / "checklist copy is honest and specific to this product instead of generic
dermatology claims" / "typography hierarchy is clearer" / etc). Sizes, hover/motion behavior,
exact card internal composition, and embellishments are open to your judgment within brand law.

## Research tasks (cite source URLs for every claim)

1. **Competitor/pattern scan.** Search for how OTHER premium DTC skincare, bath, and personal
   care brands (not just Blissal) build "how it works" / problem-solution infographic sections
   on their PDPs — specifically sections that put a PRODUCT VIDEO (not a static illustration)
   inside a labeled card with overlay text, and sections using a benefit-checklist next to a
   visual. Note brands, screenshots-you-can-describe-from-search-results, and what specifically
   works about the layout (contrast, legibility of text over moving video, pill-label
   conventions, checklist iconography). Minimum 5 distinct real examples with URLs.
2. **Video-in-card legibility patterns.** Research best practice for overlaying static text
   (pill label, callout headline, brand mark) on top of an autoplaying muted video inside a
   rounded card — scrim/gradient techniques, safe-area placement, how text stays readable
   against a moving, visually busy background (our Skin Reset video has visual motion and
   color variation, unlike a static illustration). Cite sources.
3. **Checklist copy draft (within compliance).** Propose a 6-item benefit checklist in Taurra's
   quiet-premium voice (no exclamation marks, no superlative-everything) that is honest and
   specific to this product and the Skin Reset video's actual content (surface dead skin /
   buildup removal, smooth finish, daily-use friendly, works in the shower, silicone material,
   gentle). Do NOT invent claims not supported by the product. Flag any item you're unsure is
   compliant.
4. **Pill-label + callout headline options.** Propose 2-3 alternative pill-label short-phrases
   (parallel to "INSIDE YOUR SKIN" but accurate to Taurra/compliant) and 2-3 callout headline
   options for the card overlay — compliant, on-brand voice, no claims.

## Deliverable: ranked proposals

Produce exactly 3 ranked structural proposals (A, B, C — A = your top pick) for this section.
Each proposal needs:
- Grid ratios (left/right column % split, card aspect ratio, border-radius value from the
  4/10/20px scale or a step-of-3 margin value matching existing Shrine quirks)
- Typography assignment (which brand token for heading vs bullets vs pill vs callout — cite
  DESIGN.md token names, do not invent new ones)
- How the video replaces the illustration specifically (is it full-bleed in the card behind the
  overlay text with a scrim, or does it occupy only part of the card with text in dedicated
  whitespace — pick one and justify against your legibility research)
- Full copy for all text (6 checklist items, 1 pill label, 1 callout headline, section
  kicker/heading if different from "How It Works")
- Concrete list of what makes THIS proposal "better than Blissal" (not generic — specific
  claims tied to your research findings)
- Any Shrine Pro theme quirk interaction to flag for the eventual build (margin steps of 3,
  block name <=25 chars if reusing the block-based section pattern, badge-block
  absolute-positioning if any badge is used — do not build anything, just flag constraints the
  future build spec will need)

End the report with a one-paragraph recommendation of which proposal to build and why, and a
short "open questions for Nadil" list (anything you were unsure about re: compliance,
placement on the PDP, or asset reuse).

Do not build. Do not touch any file outside this new research markdown file. Do not run git
commands that modify the tree (reading `git log`/`git show` for context is fine).
