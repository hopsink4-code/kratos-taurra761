# Task: Full PDP design rebuild — "The Polish" product page (draft for approval)

Status: DRAFT — awaiting Nadil's sign-off before any build work.
Baseline: live PDP as of 2026-10-15, including Stage 1 (duo, sticky qty, protips)
and Stage 2 (face reviews, cart drawer upgrades, commit 4ca2e61).
Design system: generated via ui-ux-pro-max and persisted at
`design-system/taurra/MASTER.md` (Minimalism & Swiss, subtle motion, luxury
type pairing) with PDP overrides at `design-system/taurra/pages/pdp.md`
(Taurra token binding, section rhythm, rejected off-brand palette). The page
override file rules the build where it conflicts with Master.

## Goal
One coherent, quieter, faster-converting product page. Today the PDP stacks
15 sections with overlapping jobs, mixed visual systems, and an offer placed
before any proof. The rebuild re-sequences, de-duplicates, and unifies —
without touching the buy box pipeline (gallery, variant picker, qty, ATC,
sticky ATC, Duo bundle card all stay as-is).

## Current-state audit (what each section does today)
| # | Section | Job | Verdict |
|---|---------|-----|---------|
| 1 | main (buy box + accordions) | convert | KEEP — Stage-1 blocks untouched |
| 2 | taurra_cmp_pro | vs loofah/pouf/washcloth | KEEP, move later (objection-handling) |
| 3 | taurra_moneyback | risk reversal | KEEP, move to pre-ATC-final position |
| 4 | taurra_testi_pro | 4 generic testimonials | DROP — face_reviews replaces it with real Judge.me content |
| 5 | taurra_face_reviews (Stage 2) | real review cards | KEEP — primary social proof |
| 6 | taurra_ugc_gallery | video wall (placeholders) | KEEP once media lands; placeholder tiles read as unfinished — gate on UGC assets |
| 7 | taurra_hotspot | feature callouts on product image | KEEP, earlier (differentiation right after proof) |
| 8 | taurra_ritual | 3-step how-to | KEEP, merge position next to protips |
| 9 | taurra_protips | usage tips | MERGE INTO ritual (one "ritual + tips" block, not two sections) |
| 10 | taurra_problem | loofah disgust + stats | KEEP, move UP (problem before solution) |
| 11 | taurra_5reasons | 5 icon rows | DROP — every point covered by hotspot/comparison/statsbar; page length killer |
| 12 | taurra_statsbar | 4 mini stats | KEEP — anchor directly under problem section |
| 13 | taurra_reviews_header | 4.8 stars bar | DROP — buy-box stars + face_reviews subline already carry it |
| 14 | judgegem_reviews | full Judge.me widget | KEEP — canonical reviews + SEO, stays last |
| 15 | related-products | (disabled) | leave disabled |

Net: 15 → 10 sections (2 dropped, 2 merged, rest re-sequenced).

## Proposed order (the narrative arc)
1. main — buy box (unchanged)
2. taurra_problem + statsbar — "your loofah is alive" (problem, proof of problem)
3. taurra_hotspot — explore The Polish (solution, feature by feature)
4. taurra_face_reviews — real customers (proof it works on people)
5. taurra_ugc_gallery — see it in action (proof in real routines — if media ready)
6. taurra_ritual + protips merged — the ritual (how-to, one section)
7. taurra_cmp_pro — how it compares (objection handling)
8. taurra_moneyback — 30-day guarantee (risk reversal, last push)
9. judgegem_reviews — all reviews (long-form trust + SEO tail)
10. (footer)

Arc: want → problem → solution → people → routine → objections → guarantee.

## Design-system unification pass (Phase B — driven by design-system/taurra/)
Per MASTER.md + pages/pdp.md:
- One rhythm: alternating #FFFFFF page sections and #FAF7F2 bone sections;
  no two adjacent same-bg sections; consistent 36px padding scale (steps of 3)
- One header system: small clay eyebrow badge (uppercase, letterspaced) +
  onyx heading + muted subline — same markup pattern in every Taurra section
  (ritual/testi/hotspot already do this; problem/cmp/moneyback get aligned)
- Type: OPEN DECISION — DM Sans status quo vs Master's Cormorant + Montserrat
  luxury pairing (see pages/pdp.md; pick before Phase B starts)
- Stars: #E5A84B everywhere (buy box currently #ffcc00 — align)
- Accents: clay #B98B6F reserved for interactive + eyebrow; gold only for stars
- Motion: reuse Shrine's `.in` scroll reveals (Master's subtle tier) — no new GSAP
- Icons: existing taurra-icon set + inline Lucide strokes only; no material font glyphs
- Copy: quiet-premium, no exclamation marks, no urgency theater (countdown timer
  in cart drawer stays — it converts — but PDP copy stays calm)

## Build phases (each independently shippable + revertible)
- Phase A (re-sequence, zero new code): reorder product.json, drop testi_pro +
  5reasons + reviews_header, merge protips into ritual position. Push, verify,
  screenshot diff. Lowest risk, immediately faster page.
- Phase B (design-system pass): header/badge unification + bg rhythm + star
  color alignment across kept sections. CSS-level, no structural changes.
- Phase C (ritual+protips merge): one combined section file replacing both.
- Phase D (polish): UGC gallery gates on real media; moneyback CTA re-check;
  final overflow + theme-check gate at 1440/412.

## Verification gates (every phase)
- shopify theme check: zero NEW offenses vs baseline (~220)
- Playwright 1440×804 + 412×915: section order assert, scrollWidth ===
  clientWidth, no console errors, ATC + Duo add still work end-to-end
- Screenshots to /private/tmp/pdp_redesign_phase{A,B,C,D}_{desktop,mobile}.png

## Do NOT
- Buy-box blocks (Stage-1), Duo bundle card, sticky ATC, cart drawer work
- settings_data.json / animations_type
- Any content invention: reviews stay real Judge.me data; dropped sections are
  recoverable from git history if a verdict is wrong
