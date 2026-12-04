# RESEARCH TASK: Full Brand Identity + Product Page Redesign — Deep Competitive Research → Ranked Concepts with Real Mockups

Owner: Nadil (via @taurra-shop), 2026-11-27. **This is a RESEARCH + MOCKUP deliverable only — do NOT modify any live theme files, do NOT touch Shopify Liquid, do NOT push anything to the store.** Output is plain HTML/CSS mockup files plus a markdown research doc. No limits on research depth, no limits on creative direction. Nadil explicitly said: "no limits, no issues, make me a full high quality template" and "custom is no problem." Take him at his word — do not self-censor into something timid or template-safe.

## Why this task exists

Nadil's friend (an ecommerce professional) told him the current Taurra store "looks too much like a dropshipping store." Nadil wants a ground-up rethink: not a patch, a genuine upgrade that could stand next to premium DTC brands. He is explicitly reopening BOTH the brand identity (palette, typography, logo direction) AND the product page structure for this pass — nothing is locked for this research. Normal operating rule is that DESIGN.md/Desert Rose is LAW; for THIS task only, that rule is suspended — propose freely, including alternatives to the current palette/type.

## MANDATORY FIRST STEPS — read before researching anything

1. Read the team knowledge vault for full context on what has already been tried, decided, and shipped:
   - `~/Kratos files/Kratos Brain/1-Projects/Taurra/` — read everything here (Glob for *.md, read each). This is the authoritative history of brand decisions, past approvals, and rejections.
   - **IMPORTANT CAVEAT:** `~/Taurra/Website/shrine-work/CLAUDE.md` in this repo references an OLDER brand-pivot concept (palette "Bone/Sand/Clay/Mist/Onyx", a no-drill bathroom-caddy product line named "The Ledge / Grip / Pool / Sheen / Dune / Reel"). That is NOT what is live today. Treat it as historical/abandoned context only — do not build around it, do not assume it's current.
2. Read these local design-law files to understand current (but NOW OPEN for revision) brand state:
   - `~/Taurra/Website/shrine-work/DESIGN.md`
   - `~/Taurra/Website/shrine-work/COMPONENTS.md`
   - `~/Taurra/Website/shrine-work/MOTION.md`
3. Ground truth on what's LIVE right now (fetch these directly, don't trust any doc):
   - Homepage: https://taurra.store/en-ca
   - Product page: https://taurra.store/en-ca/products/silicone-body-scrubber-taurra
   - The current live product is **"The Polish"** — a silicone body/face scrubber. Palette in use today: sandstone `#F5E6D8` background, dusty-rose `#D97B5A` as the one CTA accent, ink `#1F1410` text, Libre Caslon (serif headings) + Inter (sans body). This is the CURRENT baseline to beat, not a constraint on the new proposals.
4. Current live PDP section order (for reference — what sections exist today, after Nadil already had some sections moved/removed this session): buy box → video stories → problem/science → orbit "how it works" → versus comparison → face reviews. Homepage has its own hero, ticker, UGC marquee, shades, testimonial teaser, ritual teaser, trustbar, meet, reasons, FAQ, versus, before/after, moneyback.

## Competitive audit — READ EVERY ONE OF THESE, do not skim

Fetch and deeply analyze each full product page (desktop layout, section order, copy tone, buy-box mechanics, trust signals, imagery style, typography, color use):

1. **Manscaped — The Body Buffer**: https://ca.manscaped.com/products/the-body-buffer
   - Editorial feature-spotlight carousel, "goes great with" cross-sell, structured FAQ accordion, VIP subscription upsell mechanic, zero countdown timers.
2. **Tooletries — Body Scrubber 2.0**: https://tooletries.com/products/body-scrubber-2-0
   - Also audit their homepage: https://tooletries.com/
   - Bundle-first buy box (1-pack vs 2-pack with per-unit price shown), real review count (10,000+ 5-star), moneyback as a small trust badge not a giant urgency block, "2,000,000+ scrubbers sold" scale stat.
3. **Sud Scrub**: https://www.sudscrub.com/products/sud-scrub-2-0
   - Antimicrobial silver/zinc material claim (narrower, more defensible framing than generic "kills bacteria" — study how they word it), color-variant grid.
4. **Boie**: https://boieusa.com/products/body-scrubber
   - NOTE: Boie markets directly to eczema/psoriasis/keratosis pilaris — those are medical claims WE CANNOT legally make for The Polish (not a dermatological device). Audit their STRUCTURE and copy tone, but flag explicitly in your output that the medical-condition framing is off-limits for us.
5. **Konsilee — Koko Body Scrubber**: https://ca.konsilee.com/collections/scrubbers/products/koko-body-scrubber
   - Architectural/design-object positioning ("terrazzo-inspired design," "beautifully considered bathroom"), premium price point ($34 CAD), aesthetic-object framing rather than purely functional.
6. **Ghar Soaps — Exfoliating Body Glove**: https://www.gharsoaps.shop/products/exfoliating-body-glove-copy
   - **THIS IS AN ANTI-PATTERN, NOT A REFERENCE TO EMULATE.** It has fake-feeling urgency ("Only 57 Left!!!", countdown timer "00:52:04"), unverifiable stat claims ("93% said skin became smoother," "91% agreed it removed body acne" — a medical claim with no study cited), review-count padding. In your output, explicitly call out every dropshipping tell this page has — this is the reference for what NOT to do, directly answering the friend's original complaint.

Beyond these 6, **search broadly yourself** (Nadil's instruction: "large scale, multiple subagents, no limit on research") for other premium DTC personal-care/bathroom brands with product pages that convert well and look expensive — do not limit yourself to only the links given. Look at brands like Hims/Hers skincare lines, Byredo, Aesop, Our Place, Graza, or any premium bathroom/self-care DTC brand with a strong PDP. Cite sources for every structural claim you make.

## Subagent orchestration (REQUIRED — Nadil explicitly asked for this)

You have the `Task` tool. Spawn parallel subagents for independent research tracks so this doesn't run sequentially:
- **Subagent A:** Full competitor PDP structural audit (section-by-section breakdown of all 6 named competitors + any you find yourself) — screenshots/DOM where fetchable, exact copy patterns, buy-box mechanics.
- **Subagent B:** Brand identity exploration — propose 2-3 full alternative-or-evolved brand directions (palette with real hex values, typography pairing, logo/wordmark direction, voice) benchmarked against premium personal-care/DTC brand identity trends. Can keep Desert Rose as one option if it tests as genuinely best, but must generate real alternatives, not just rubber-stamp the existing palette.
- **Subagent C:** Conversion/CRO mechanics research — bundle pricing patterns, trust-signal placement, review-section patterns, guarantee framing, comparison-table mechanics, what order of sections on a PDP statistically holds attention/converts best for a $20-40 personal care item.
- **Subagent D:** Compliance/legal check — cross-reference every claim pattern you plan to recommend against FTC/Competition Bureau dark-pattern rules (fake urgency, fabricated reviews, medical claims) and against our own house rules below. Flag anything borrowed from a competitor that we legally cannot replicate.

YOU (the top-level Fable process) remain the SOLE WRITER to the deliverable files — subagents report findings back to you, you synthesize and write. Do not end your turn until every subagent has reported AND the deliverable files below exist on disk with real, substantial content. "I spawned the subagents" is not a stopping point.

## House rules that apply regardless of creative freedom

- No fake urgency: no countdown timers unless tied to one real, fixed, honest deadline. No fabricated "X left in stock."
- No medical/skin-condition claims (acne, eczema, psoriasis) — The Polish is a cosmetic exfoliation tool, not a treatment device. Reframe any competitor medical-claim pattern as texture/buildup language instead.
- No fabricated reviews, review counts, or "verified buyer" labels that aren't backed by real data (real review data lives in `~/Taurra/Products/judgeme-import.csv` if you want to ground any review-section mockup in real content).
- A claim resting on a material-science/hygiene mechanism (e.g. "silicone doesn't trap bacteria") needs the narrower, defensible framing — "nothing to trap, nothing to hold," not "bacteria cannot grow on it." Check real literature if you draft this kind of line, don't just copy the popular DTC phrasing.
- Shrine Pro theme technical quirks (margin steps of 3, badge block absolute-positioned only, block names max 25 chars) do NOT need to constrain this research pass — these mockups are plain HTML/CSS for Nadil to react to, not live Liquid yet. Build-to-Liquid is a LATER phase, not this one.

## Deliverable structure (REQUIRED, exact)

Write to `~/Taurra/Website/shrine-work/full_brand_and_pdp_redesign_research.md` — write incrementally as you go (don't hold everything to the end), with these sections in this order:

1. **Executive summary** — the core diagnosis (why the current page reads as dropshippy, in specific terms) and a one-paragraph preview of each concept.
2. **Competitive audit findings** — per-competitor breakdown (structure, buy-box mechanics, trust signals, typography/color, what to steal, what to avoid), Ghar Soaps section explicitly labeled "ANTI-PATTERN."
3. **Concept A, B, and C (exactly 3 full concepts)** — each with:
   - Brand identity proposal: palette (real hex values with names), typography pairing (real font names/pairings, Google Fonts or similar available), logo/wordmark direction description, one-line brand voice description.
   - Full PDP section-by-section structure: name every section top to bottom, what it contains, why it's there, citing which competitor pattern (if any) inspired it and what makes ours better/different.
   - A **real, complete, standalone HTML+CSS mockup file** at `~/Taurra/Website/shrine-work/mockups/redesign_concept_[a|b|c].html` — fully self-contained (inline or linked CSS in the same folder), using placeholder/representative imagery (solid color blocks or free stock-style placeholder divs are fine, labeled clearly as placeholders), real representative copy (not lorem ipsum), desktop-width layout at minimum. This must be openable in a browser and screenshotted — not a text description of a mockup.
   - Explicit compliance check: confirm this concept has zero house-rule violations.
4. **Ranked recommendation** — your pick of the three, with reasoning, and what you'd blend from the other two if asked.
5. **Open questions for Nadil** — anything that needs his call before building (e.g. does he have real customer photos for X, does he want subscription mechanics, etc).

## Verification notes for the orchestrating agent (not for you to act on — just context)

After you finish, the deliverable file and all three mockup HTML files will be checked for existence and real content (not placeholders/stubs), and the mockups will be opened in a real browser and screenshotted for Nadil to review. Build quality and completeness matter more than speed here — Nadil said take as long as needed, do not rush to a shallow result.
