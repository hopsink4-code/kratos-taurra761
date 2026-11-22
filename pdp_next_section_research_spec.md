# Research spec: what's the next-best PDP section for The Polish (silicone body scrubber)

## Context
Store: Taurra (premium no-drill... actually no-drill is the OTHER product line; The Polish is a
silicone body scrubber). Brand: Desert Rose palette (sandstone/ink/rose), quiet-premium voice,
Libre Caslon Display + Inter. Live PDP: taurra.store/en-ca/products/silicone-body-scrubber-taurra

## Current PDP section order (ALL ALREADY LIVE — do not propose duplicates of these)
1. main-product (buy box, gallery, variant picker)
2. taurra-video-stories (short vertical video cards, swipeable)
3. ugc-marquee (scrolling UGC social-proof strip)
4. taurra-problem (mechanism section: "Your loofah is alive" bacteria/hygiene comparison —
   currently being rebuilt, in progress separately, IGNORE for this research)
5. icon-bar (stat/benefit icon row: 0 pores, 100% silicone, 60s rinse, etc.)
6. taurra-hotspot ("Explore The Polish, feature by feature" — clickable hotspots on a product
   image calling out texture zones)
7. taurra-orbit (a skin-reset/routine visual, orbit-style layout)
8. taurra-before-after (SECTION EXISTS IN TEMPLATE BUT IS EMPTY/UNBUILT — a real open task,
   flag this explicitly in your findings, but do not spend much research time on it; it's being
   tracked separately)
9. taurra-ritual ("Three steps. Every shower." — a 3-step how-to-use routine section)
10. taurra-versus (a comparison section, currently just a single image asset, lightly built)
11. taurra-moneyback ("Cleaner Skin In 30 Days Or Your Money Back" guarantee banner)
12. related-products
13. taurra-face-reviews ("What customers say" — a testimonial section already live, built around
    quote chips the shopper can click through; constrained by only 12 real reviews, the credibility
    line explicitly says "All twelve reviews are here")

## The real problem driving this research
Nadil wants to know what ELSE should go on this page. His first instinct was "a testimonial
section that scrolls left-to-right" but that concept already exists (#13 above, chip-based not a
marquee) and is capped by having only 12 real reviews total — not enough volume for a satisfying
horizontal scroll carousel without visibly repeating or padding with weak content.

So the actual research question is: GIVEN a thin review base (12 reviews, can't fake volume,
Judge.me import still pending separately), what is the single highest-leverage NEW section type
a premium single-SKU DTC personal-care brand should add to a PDP that does NOT depend on having
lots of customer reviews? Look at what mature, well-regarded DTC brands in adjacent categories
(skincare tools, personal care devices, premium bath/body, e.g. brands like Then I Met You,
Dr. Squatch's own quieter competitors, Public Goods, Hero Cosmetics, OUAI, Then I Met You, or any
premium silicone/beauty-tool brand you find in research — don't force a specific brand, let the
research find real examples) use INSTEAD of or ALONGSIDE reviews when review volume is low.

## What to actually research and produce
1. Survey 5-8 real competitor/adjacent-brand PDPs (screenshots not required, describe structure
   in text) that sell a single hero SKU personal-care or beauty-tool product, specifically
   looking at BELOW-session-volume-review tactics: what do they show instead of/next to reviews
   that still builds trust and converts.
2. Identify which of these section archetypes they use and WHY each works (cite the actual
   mechanism, not just "builds trust"): e.g. founder/origin story section, "how it's made" /
   manufacturing transparency section, ingredient/material spec deep-dive, lab-test or
   third-party certification badges, press/media logo strip ("as seen in"), FAQ/objection-handling
   accordion, size-and-fit comparison chart, sustainability/packaging story, unboxing/what's-in-
   the-box section, compatibility/pairs-well-with section, founder video, side-by-side "old way
   vs new way" demo (careful: distinct from taurra-versus which already exists, so only flag this
   if it's meaningfully different from a static comparison image).
3. Cross-reference against Taurra's ACTUAL known facts (don't invent new product claims): The
   Polish is one piece of molded silicone, BPA-free, non-porous, dishwasher-safe, ships 1-3 days,
   price point ~$24.99 CAD, single SKU with color variants, sold DTC via Shopify + CJ dropship
   fulfillment (no in-house manufacturing story to tell — flag honestly if a candidate section
   type (e.g. "how it's made" factory tour) is NOT truthfully available to Taurra given this is a
   sourced/dropshipped product, not an in-house-made one).
4. Rank the top 3 candidate section types specifically for Taurra's situation (thin reviews,
   dropship-sourced single SKU, premium-minimal brand voice, already has: video stories, UGC
   marquee, problem/mechanism section, benefit icon bar, feature hotspots, routine/ritual section,
   comparison, guarantee banner, related products, limited testimonials). For each of the top 3:
   - Name the section archetype plainly.
   - One sentence on the conversion mechanism (why it actually moves the needle, not generic
     "builds trust").
   - What it would need from Taurra to build honestly (what real assets/facts exist vs. what
     would need to be gathered first — e.g. does this need new photography, does it need facts
     Taurra does not currently have documented, does it need Nadil's input, etc.)
   - A rough content sketch: what would actually appear in it (3-5 bullet content items, written
     in the quiet-premium Desert Rose voice, no exclamation marks, no invented statistics or
     reviews).
5. Explicitly flag: is there a strong case for a genuinely different "social proof without
   reviews" format that bridges the gap until Judge.me reviews are imported? (e.g. a creator/UGC
   testimonial spotlight distinct from the existing ugc-marquee — go deeper on what's actually
   different about this vs. what's already live, don't just rename the existing section).

## Hard rules
- Do not propose anything requiring paid tools/subscriptions without flagging it clearly as
  needing Nadil's approval.
- Do not invent statistics, review counts, or customer quotes.
- Do not propose a section that duplicates something already live (see current list above) unless
  you can articulate precisely what's structurally/functionally different and why that difference
  matters.
- No exclamation marks in any sample copy. Quiet-premium brand voice: understated, declarative,
  not hypey.
- This is RESEARCH ONLY. Do not touch theme files, do not write Liquid, do not build anything.
  Produce a markdown research doc only.

## Output
Write the full research doc to `pdp_next_section_research.md` in the repo root
(~/Taurra/Website/shrine-work/). Include a short "DECISION NEEDED" block at the top summarizing
your #1 recommendation in 2-3 sentences for a quick read, before the full detail below it.
