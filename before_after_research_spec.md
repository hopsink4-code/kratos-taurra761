# Research task: honest before/after "see the difference" section — better than Blissal

RESEARCH ONLY. Do not write Liquid/CSS/JS, do not touch sections/templates, do not run
`shopify theme check`, do not commit. Deliverable is one markdown report, written
INCREMENTALLY (append as you finish each section — a kill mid-run must not lose progress).

**RESUMING A PRIOR RUN.** `before_after_research.md` already has sections 0-7 written and
verified good (contrast math, repo facts, competitor scan, compliance findings, visual
mechanics, copy drafts, image spec for the real photos) — a prior run crashed (host machine
went to sleep) before reaching the ranked proposals. DO NOT redo sections 1-7, read them,
trust them, and continue by writing section 8 onward (ranked proposals A/B/C, section 9
recommendation, section 10 open questions) exactly as specified below. If any of sections 1-7
look truncated or missing when you check, note it and redo only the missing piece.

**RUN WITH SUBAGENTS.** You have the Task tool. Spawn parallel sonnet subagents for the
independent tracks below (at minimum: track 1 competitor/pattern scan for before/after
sections, track 2 compliance-safe copy framing for a body-scrubber texture claim, track 3
layout/typography mechanics for a photo-comparison component). YOU stay the single writer to
the deliverable file so subagent results never clobber each other on a concurrent write. Run
tracks concurrently, not sequentially.

Deliverable file: `/Users/nadilperera/Taurra/Website/shrine-work/before_after_research.md`

## Context

Taurra brand law: `DESIGN.md` (Desert Rose: sandstone #F5E6D8, dusty-rose #D97B5A as the ONLY
accent, ink #1F1410, Libre Caslon Display headings, Inter body, no gradients, single-accent
rule, radii 4/10/20px, spacing in 8/16/32 steps) and `COMPONENTS.md` (motion vocabulary, card/
button specs, gallery/slider specs). Both are LAW — read them, never propose a different
palette/font/motion token. `CLAUDE.md` in this repo has the Shrine Pro theme quirks (badge
block absolute-positioned only, margin steps of 3, block names max 25 characters, NEVER touch
`settings_data.json` -> `current.animations_type`).

Product: "The Polish", a silicone body scrubber.

## The reference, and the critical correction already made

Nadil supplied a screenshot of a competitor section ("Blissal") and originally wanted "the same
thing but way better" using real customer before/after photos. Two decisions are ALREADY MADE —
do not re-open them, build on top of them:

1. **Nadil confirmed he has real customer before/after photos and will supply them.** This
   section is NOT hypothetical or a placeholder exercise — it will ship with real photos. The
   photo files are not in hand yet at research time; design around that (the layout must work
   once real files are dropped in, note image specs/aspect ratios needed).
2. **The claim is reframed, already decided, not up for debate:** the reference's quote claims
   skin goes "acne-free" — that is a drug-level/medical claim the Polish (a silicone body
   scrubber, not a dermatological product) cannot make under this brand's standing honesty
   rules (FTC/Health Canada risk, same category as previously-caught "dermatologist tested"
   language). Nadil explicitly chose the REFRAME: **texture/buildup only** — "smoother, less
   rough", NOT any skin-condition claim (never acne, eczema, pore-clearing, bacteria,
   dermatological anything). Every proposal below must honor this reframe throughout — heading,
   quote, captions, banner, everything.

Measured structure of the reference (from an earlier vision analysis of the screenshot):
- A narrow full-width dark promo banner at the very top with left/right nav chevrons and a
  centered claim (in the earlier screenshot: "FREE SHIPPING OVER C$57" — this specific one
  varies between screenshots of the same site; treat it as a rotating announcement pattern, not
  fixed text).
- Centered serif heading, "See the difference yourself.", last word underlined in bright yellow.
- A large rounded-corner image split into two halves, labeled "Day 1" (left) and "Day 29"
  (right) in white text at the bottom-left of each half — this is the core visual, a single
  wide image or two images side by side showing the same subject at two time points.
- Below that: centered italic serif quote, then attribution "- Jenay North, 39", then a 5-star
  rating row in the accent color.
- Below that (partially visible in one screenshot): a large yellow CTA button, "CLAIM TODAY'S
  OFFER".
- A small cartoon mascot graphic near the heading (brand-specific, ignore, not reusable).

**Upgrade mandate, not a clone brief.** Cited for structural ingredients only (banner +
underlined heading + before/after visual + quote + stars + CTA). You have design judgment on
sizes, motion, composition, and embellishments within brand law. The explicit goal: something
genuinely better, grounded in real research, not a pixel clone — and, unlike the reference,
fully honest (real photos, texture-only claim, no fabricated age/identity details beyond what
the actual customer consents to show).

## CRITICAL: read before drafting ANY copy, label, or claim

Read `what_customers_say_research.md` and `testimonial_spotlight_research.md` in this repo
FIRST — both already document this store's live review-honesty problems (CSV-imported reviews
are not "verified buyer"; the store's own audit found contradicted "5K+ happy customers"/"BEST
SELLER" claims; two fabricated reviewer names "Alina K."/"Marcus T." exist in a homepage
section). Carry the same discipline here:

1. **No "Verified buyer" badge** on the before/after customer unless their review/photo
   genuinely traces to a real store order — flag this as an open question if unclear, do not
   assume it's fine.
2. **No fabricated age or identity detail.** The reference shows "Jenay North, 39" — do not
   invent an age for whoever's real photo this ends up being. If Nadil's real customer
   consented to an age/name being shown, that's his call to supply; the research should NOT
   draft a placeholder age and present it as if settled.
3. **No "DAY 1 / DAY 29" or any specific day-count label unless the real photos' actual dates
   are known.** Research generic labeling patterns (e.g. "Before" / "After", or a real date
   range once known) rather than inventing a 28-day window that isn't verified.
4. **The promo banner claim must be true and already-stated elsewhere in this repo** (same
   standard as the testimonial spotlight research) — check `templates/product.json` and
   `templates/index.json` for real, checkable facts (shipping policy, guarantee, etc). Do NOT
   propose a popularity/bestseller claim; the store's own conversion audit
   (`pdp_conversion_audit.md` if present, or check for it) already flags those as unsupportable
   given real order volume.
5. **Underline/accent color: verify WCAG contrast with real math** (same pattern as the
   testimonial spotlight research found rose #D97B5A fails 3:1 on our light backgrounds — do
   not assume it passes here either; compute it yourself using the WCAG relative-luminance
   formula, cite the formula source).
6. **Stars: our brand review data context.** If a star rating accompanies this quote, it must
   trace to a real review in `~/Taurra/Products/judgeme-import.csv` if drawing from that file,
   OR be clearly the result of this specific customer's own stated rating if it's a distinct
   photo-submission customer outside the CSV — do not mix an unrelated CSV star count with this
   customer's photo+quote unless they are verifiably the same person.

## Research tasks (cite source URLs for every claim)

1. **Competitor/pattern scan — honest before/after sections.** How do other premium DTC brands
   (skincare, grooming, home, bath) build before/after comparison sections WITHOUT drug-level
   claims — i.e. texture, buildup, wear, cleanliness, not medical/dermatological outcomes? Look
   for brands that caption photos honestly (real dates, no invented demographics) and brands
   that use a slider/toggle vs a static split image. Minimum 4 distinct real examples, cited
   URLs, with notes on what specifically is compliant vs risky in their approach.
2. **Before/after visual mechanics.** Research common implementation patterns for a photo
   comparison: static split image (half-and-half, like the reference) vs an interactive
   drag-slider reveal vs a toggle/tap-to-switch. Note accessibility considerations (an
   interactive slider needs a keyboard-operable control and an ARIA-labeled alternative, per
   WCAG), image aspect-ratio consistency requirements (both photos should share framing/crop/
   lighting conditions to be a fair comparison — note this as a photo-capture requirement for
   Nadil, not something the research can fix after the fact), and loading/CLS considerations
   (explicit width/height, matches `COMPONENTS.md` rule "Images: explicit width/height, no
   CLS"). Cite sources.
3. **Compliant copy drafting.** Draft: (a) 2-3 heading options with one word to underline,
   parallel to "See the difference yourself" but honest to a texture/buildup claim, not a skin-
   condition claim; (b) 2-3 generic before/after image-label pairs that don't assume an unknown
   day-count (e.g. "Before" / "After", or options that work once real dates are known); (c) 2-3
   quote-attribution PATTERNS (not a fabricated quote — there is no real quote yet since the
   photos aren't in hand; draft the STRUCTURE/voice guidance for when Nadil supplies the real
   customer's actual words, e.g. "keep it to texture/feel language, avoid skin-condition nouns,
   name only unless the customer's detail is independently confirmed"); (d) promo banner
   options using only real, already-stated store facts (shipping/guarantee), not popularity
   claims.
4. **Image spec for the real photos.** Once Nadil supplies real before/after photos, what
   technical spec should they ideally meet (aspect ratio match, consistent crop/lighting between
   the two shots, minimum resolution for the layout's largest breakpoint)? Write this as
   guidance for Nadil/whoever captures or selects the photos, separate from the build spec.

## Deliverable: ranked proposals

Produce exactly 3 ranked structural proposals (A, B, C — A = top pick), each with:
- Full layout spec (banner present/absent + why, heading treatment, before/after visual
  mechanic — static split vs slider vs toggle, with accessibility notes if interactive, quote
  treatment, star row if used, CTA if any, spacing in the 8/16/32 scale or step-of-3 for theme
  settings)
- Typography assignment citing exact DESIGN.md token names (flag any missing token as an open
  question, same pattern as prior research docs — do not invent new tokens)
- Exact copy: banner text (with source citation proving it's true), heading, image labels,
  quote-voice guidance (not a fabricated quote), attribution pattern, CTA text if used
- Concrete "better than the reference" list tied to findings (honest claim vs drug-level claim,
  real accent-contrast math vs assumed, accessible interaction if a slider is used, no
  fabricated age/day-count)
- Any Shrine Pro quirk to flag for the future build spec (margin steps of 3, block name <=25
  chars, badge-block constraint if relevant, image CLS requirements — do not build, just flag)

End with a one-paragraph recommendation and an "open questions for Nadil" list. The promo
banner claim, the interactive-vs-static visual choice, and "what exact data comes with the real
photos (date range? consented age/name? which product variant?)" MUST be in that list.

Do not build. Reading (not modifying) other files/git history in the repo is fine.
