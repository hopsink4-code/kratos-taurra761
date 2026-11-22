# Task: FULL conversion audit of The Polish PDP — read-only, no edits

READ-ONLY AUDIT. Do not modify, push, or commit anything. Produce a report only.

Store: taurra.store (theme Shrine Pro id 193475608946, live). PDP:
https://taurra.store/en-ca/products/silicone-body-scrubber-taurra
Product: The Polish silicone body scrubber, $24.99 (compare $34.99), colors Black/Gray/Pink.
Duo bundle exists but unpublished. Brand: Desert Rose (DESIGN.md in repo root is law).
Traffic: Meta ads (11% CTR, $0.26 CPC). Known history: 33 landing views → 0 add-to-carts
at launch; since then: guarantee badge under ATC, buy-box rework, UGC marquee added after
the buy box, new 1:1 product video in the orbit section.

## What to audit (work from LIVE files via Admin API + the live page HTML)
Use $SHOPIFY_ACCESS_TOKEN env var for all Admin API calls (API 2026-01). Read the live PDP
HTML (desktop + mobile rendering decisions from the markup), templates/product.json, all
custom sections in template order, snippets, and relevant CSS.

Audit against high-converting DTC PDP standards, section by section:
1. **Media**: gallery composition (how many images/videos, angles, lifestyle vs packshot,
   scale shots, zoom, mobile gallery behavior). Nadil says the page feels like it's missing
   videos — inventory ALL video opportunities (gallery video, demo loops per feature,
   how-to/rinse loop, comparison motion, review-style video slot) and say where each should go.
2. **Buy box**: layout, variant selection clarity, price presentation, ATC prominence,
   guarantee badge, payment icons, sticky ATC behavior, express checkout visibility.
3. **Trust & social proof**: reviews placement/count, press/UGU, guarantee, shipping clarity,
   returns, security cues. (Honesty rule: we do NOT fake reviews or stats — recommendations
   must be buildable with real content only.)
4. **Conversion sections**: audit each section in template order — problem, stats bar, orbit
   details, face reviews, UGC gallery, ritual, comparison, money-back, marquee, reviews —
   for purpose, redundancy, and conversion contribution. Flag any that are dead weight or
   duplicative, and any standard high-converting sections that are MISSING entirely
   (e.g. how-it-works, FAQ, bundle/subscription offer, cross-sell, benefits list, ingredients/
   materials, care instructions, social proof wall).
5. **Interactivity & engagement**: hover states, hotspots, expandable content, micro-interactions,
   video autoplay behavior, anything static that could be interactive. Desert Rose motion
   rules apply (soft reveals only, CSS-first, prefers-reduced-motion).
6. **Mobile experience**: order of sections on mobile, fold, thumb-reach, sticky ATC,
   gallery swipe behavior.
7. **Speed & technical**: render-blocking assets, image sizes on the PDP, layout shift,
   anything that would hurt LCP. (No PageSpeed API — quota exhausted. Static analysis only.)
8. **Offer**: single-product store; evaluate bundle visibility (Duo unpublished — should it
   be published as an upsell?), volume offers, free-shipping framing (free shipping is
   threshold-less — is that message visible enough?).

## Deliverable
Write `pdp_conversion_audit.md` in this directory:
- Executive summary: the 5 highest-impact fixes, ranked, with expected impact rationale.
- Section-by-section findings table (section / verdict / fix).
- "Missing sections" list ranked by conversion impact.
- Video plan: every recommended video, its purpose, placement, and ideal length/aspect.
- Quick wins (same-day, CSS/JSON only) vs bigger builds (new sections) vs content needs
  (photos/videos we must generate).
- What NOT to do (protect what already works; honesty rules; no popups/urgency tactics).

Constraints to respect in all recommendations: no fake social proof, no urgency/popups,
free shipping with no threshold, Desert Rose design law, Shrine quirks (badge blocks
absolute-positioned only; scheme tokens; margins in steps of 3; block names ≤25 chars;
never touch animations_type).
