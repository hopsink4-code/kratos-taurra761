# RESEARCH TASK: "What customers say" section — deep research → ranked design proposals (NO build)

Owner: Nadil (via @taurra-shop), 2026-11-15. This is a RESEARCH deliverable only. Do not modify any theme files. You have full WebSearch/WebFetch.

## Deliverable
Write your full output to `~/Taurra/Website/shrine-work/what_customers_say_research.md` (this repo). Structure: (1) Competitive teardown, (2) Conversion findings, (3) Our constraints & data, (4) THREE ranked design proposals, (5) Implementation plan per proposal, (6) Sources (cite a URL for every external claim). Aim for depth — this is the foundation for the build.

## The assignment
The owner showed Blue Bebe's "what customers say" section as reference and wants OURS better and higher-converting. Their section (described from screenshot):
- Large quote-style headline: "Best purchase, makes bath time so easy." with the key benefit phrase highlighted in their accent color, plus personal attribution line ("Caitlin H., bathing on her own after a C-section")
- Aggregate rating banner top-right ("4.9 / 5 • 650+ reviews")
- Filter chips row framed as "Tap your worry. See what mums who felt the same say now." — chips like "C-section mumma", "Back and knees, postpartum"
- Credibility line: "Every review is from a verified buyer, copied word for word"
- Horizontal carousel of review cards: 5 teal stars, short tag bubble, review quote, reviewer name, green "Verified buyer"

## Research required (deep, open-ended — find what converts, don't just clone)
1. **Competitive teardown:** Fetch and analyze 4-6 high-converting DTC PDP review/social-proof sections (search: best DTC product page review sections 2025/2026, "review wall", "filterable reviews" UGC patterns; brands like Blueland, OLIPOP, Magic Spoon, Hims/Hers, Fatty15, Bathing Culture). What structural patterns recur? Where does Blue Bebe's approach sit — what does it do well, what's weak?
2. **Conversion findings:** What does evidence say about review presentation that lifts conversion — specificity of quotes, worry-based filtering, star distribution display, review count honesty, objection-handling placement, photos vs text-only, placement on PDP scroll. Cite sources (industry studies, CXL/Baymard/NNG articles, conversion case studies). Distinguish evidence-backed claims from guru folklore.
3. **Filter-by-worry pattern:** deep-dive this specifically — how top stores implement "tap your concern" review filtering, whether it measurably helps, and how to do it without faking data.
4. **Our constraints & data (hard rules — design AROUND these, do not propose violating them):**
   - We have exactly 12 real Judge.me reviews (4.8 average) for The Polish. No more. Any review count or star display must be truthful. "5K+ happy customers" exists elsewhere on the page (owner-approved there) — do not stack another inflated claim in this section.
   - Every quote shown must come from the real review import. Read `~/Taurra/Website/shrine-work/reviews_wall_spec.md` and any JudgeMe CSV in `~/Taurra/Docs/` or `~/Taurra/` to get the ACTUAL 12 quotes and names — proposals must map which real review goes where.
   - Brand law: Desert Rose (DESIGN.md in this repo — read it), Libre Caslon Display + Inter, no gradients, no drop shadows on logo, soft reveals only, quiet-premium voice, no exclamation marks, no bubbles/pills styling excess in the header.
   - Existing section to replace/upgrade: `sections/taurra-face-reviews.liquid` — currently reads live Judge.me metafield but on the live PDP showed "0.0 average · 0 reviews" (metafield returning empty). Investigate why (read the section code) and include the fix in the implementation plan.
5. **Three ranked design proposals** (RECOMMENDED first): each with exact layout (desktop + mobile), the real quotes mapped to slots, headline copy (a big real-review quote headline like Blue Bebe's, with rose highlight — pick which of our 12 real quotes is strongest for it and justify), filter/worry chip set derived from ACTUAL review content, honesty framing (our credibility line can claim word-for-word verified because ours ARE), interaction spec (carousel vs grid, tap-to-expand, hover), and why it converts. Rank them with tradeoffs.

## Rules
- Cite source URL for every external claim; mark anything speculative as [ASSUMPTION].
- Do not modify any theme files. Do not run shopify/push commands. Write only the research .md.
- End the doc with a "DECISION NEEDED" block: the ranked list + your single recommendation in two sentences.
