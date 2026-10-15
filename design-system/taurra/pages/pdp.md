# Pdp Page Overrides

> **PROJECT:** Taurra
> **Generated:** 2026-10-15 (regenerated + token-bound by CC after the original run drifted to an off-brand blue funnel palette)
> **Page Type:** Product Detail — "The Polish" (silicone-body-scrubber-taurra)

> ⚠️ **IMPORTANT:** Rules in this file **override** the Master file (`../MASTER.md`).
> Only deviations from the Master are documented here. For all other rules, refer to the Master.

---

## Token binding (canon — overrides Master's generic palette)

Taurra brand tokens replace the Master color table wherever they conflict.
The Master's stone palette was close; these are the real values already live:

| Role | Token | Hex |
|------|-------|-----|
| Background (page) | Bone | `#FAF7F2` |
| Card / raised | Bone card or White | `#FAF7F2` / `#FFFFFF` |
| Foreground / headings | Onyx | `#26241F` |
| Muted foreground | Onyx 60% | `rgba(38,36,31,0.6)` |
| Border | Onyx 14% | `rgba(38,36,31,0.14)` |
| Accent / interactive / eyebrow | Clay | `#B98B6F` (hover `#A67B60`) |
| Stars only | Gold | `#E5A84B` |
| Sand / Mist | supporting neutrals | per CLAUDE.md palette |

Rules: gold is reserved for review stars (never buttons). Clay is the only
accent. Backgrounds alternate White ↔ Bone between adjacent sections.

## Section rhythm (binds to pdp_redesign_spec.md Phase A order)

Buy box > Problem + stats > Hotspot (solution) > Face reviews (proof) >
UGC (routines) > Ritual + tips > Comparison (objections) > Money-back
(guarantee) > Judge.me (all reviews). Funnel logic from the pattern match:
problem → solution → action, CTA repetition via sticky ATC (already live).

## Typography (OPEN DECISION — Nadil to pick)

- **Option A (status quo):** DM Sans everywhere (current; zero risk)
- **Option B (Master match):** Cormorant headings + Montserrat body —
  luxury e-commerce mood; the single biggest visual lever of the rebuild.
  Adopt only page-wide in Phase B, never mixed per-section.
Until decided: DM Sans. No mixing.

## Motion

Subtle scroll reveals only (Master tier): fade + 8-12px rise, 300-400ms,
`power1.out`, respect `prefers-reduced-motion`. Shrine's existing `.in`
reveal already does this — reuse, don't add GSAP.

## Page-specific components

- Review cards (`.tfr__*`, Stage 2): keep as the reference card pattern —
  18px radius, 1px border, generous padding, bone bg
- Carousel: scroll-snap mobile / 3-up grid desktop, no arrows
- Guarantee row + Duo cross-sell in cart drawer: stay as shipped (Stage 2)

## Avoid on this page

- Blue funnel palette from the original generated match (off-brand — rejected)
- Vibrant/block-based sections, playful colors (Master anti-pattern)
- Emoji icons; anything but Lucide strokes / taurra-icon set
- Exclamation marks and urgency copy on the PDP (brand voice)
