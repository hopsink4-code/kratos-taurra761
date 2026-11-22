# Skin Reset "How It Works" explainer — research report

Research only. No theme files touched, no theme check run, nothing committed.
Spec: `skinreset_explainer_research_spec.md`. Date: 2026-11-17.
Status of this file: written incrementally; the last section present is the last one finished.

---

## 0. Ground truth read from the repo (before any web research)

Read directly from `DESIGN.md`, `COMPONENTS.md`, `MOTION.md`, `templates/product.json`
and `sections/taurra-orbit.liquid`.

### 0.1 Brand law that constrains every proposal

| Token (DESIGN.md) | Value | Use here |
|---|---|---|
| `colors.primary` | #1F1410 ink | all text |
| `colors.tertiary` | #D97B5A dusty rose | the single accent |
| `colors.neutral` | #F5E6D8 sandstone | page |
| `colors.surface` | #FBF1E5 | card |
| `colors.secondary` | #9E7B6E taupe | borders, and text at 24px and up only |
| `typography.h1` | Libre Caslon Display 2.75rem / 400 | section heading |
| `typography.body` | Inter 1rem / 1.65 | checklist |
| `typography.label` | Inter 0.72rem / 0.1em tracking | pill, kicker |
| `rounded.sm / md / lg` | 4 / 10 / 20px | card = lg |
| `spacing.sm / md / lg` | 8 / 16 / 32px | gaps |
| `components.card` | surface bg, ink text, rounded.lg, 24px padding | the video card |

Hard rules: no gradients ("flat on purpose"), one accent, captions use ink at 78% and never taupe.

### 0.2 Contrast numbers computed for this report (WCAG relative luminance)

| Pair | Ratio | Verdict |
|---|---|---|
| rose text on surface | 2.71:1 | fails AA at every size |
| rose text on sandstone | 2.48:1 | fails |
| rose text on a 16% rose tint | 2.35:1 | fails |
| ink on solid rose | 5.95:1 | passes AA |
| ink on 16% rose tint (#F6DECF) | 13.95:1 | passes AAA |
| ink on surface | 16.14:1 | passes AAA |
| ink at 78% on surface | 8.34:1 | passes AAA |

Consequence: the reference's pill (accent-coloured text on an accent tint) cannot be
copied in our palette. Rose text fails AA on every Desert Rose surface at label size.
Our pill has to be ink text, with rose carried by the pill fill or a dot. This is one
of the concrete "better than the reference" axes: the reference pattern is not
accessible in our palette and ours will be.

### 0.3 The asset, and a conflict to know about up front

- Section key `taurra_orbit_skinreset` (type `taurra-orbit`) is live in the PDP order:
  `main, taurra_video_stories, ugc_marquee, taurra_problem, taurra_statsbar, taurra_hotspot,
  taurra_orbit, taurra_orbit_skinreset, taurra_ritual, taurra_versus, taurra_moneyback,
  related-products, taurra_face_reviews`.
- That section's stage is `aspect-ratio: 1 / 1`, video element `1080 x 1080`,
  `muted loop playsinline preload="none"`, autoplay only in view, poster as reduced-motion
  fallback. So the Skin Reset video is square. A card that is not square will crop it.
- **Conflict:** that live section already carries kicker "How it works", heading
  "A reset for your skin, every time", and four feature rows ("Lifts away the old",
  "Reveals what's underneath", "Gentle, not abrasive", "Every shower, reset"). A second
  "How it works" section with the same video would duplicate it on the same page. The
  proposals below assume the new section REPLACES `taurra_orbit_skinreset` rather than
  sitting beside it. See open questions.
- `COMPONENTS.md` says primary CTA text is #FBF1E5; `DESIGN.md` says button text on rose
  is ink because bone on rose fails at 2.71:1. Not in scope (this section has no CTA) but
  the same maths governs the pill, so the pill follows `DESIGN.md`.

