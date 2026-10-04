# Task: Cover the remaining homepage buttons with the CTA animation (CSS-only)

## Context
The consolidated CTA animation block ("TAURRA CTA ANIMATION CONSISTENCY") in
`assets/base.css` already covers `.button--primary`, `.atc-button`, newsletter submit,
contact submit, and money-back sweep. LIVE scan of the homepage found these buttons
STILL without the full animation:

1. `.tsd__card` ×3 — shades section cards ("Pink Shop →", "Gray Shop →", "Black Shop →")
   — no pulse, no sweep
2. `.tsd__cta` — "Shop The Polish — $24.99" button in the meet-the-product section
   — no pulse, no sweep
3. money-back CTA `.tmb__btn` / `[class*="taurra_moneyback-cta"]` — has sweep but
   PULSE is not applying (its own hover transform likely conflicts; check why the
   consolidated pulse rule doesn't hit it — probably the selector list missed the
   scoped class `[class*="taurra_moneyback-cta"]`)

## Goal
All homepage buttons behave exactly like the hero CTA:
- shine sweep on hover
- soft idle pulse (5s, 1.025 scale + clay glow), pulse off :hover and off ≤749px,
  everything off under prefers-reduced-motion, disabled excluded

## Steps
1. Read the existing consolidated block in `assets/base.css` (search
   "TAURRA CTA ANIMATION CONSISTENCY") and the target buttons' own hover rules
   (`.tsd__card`, `.tsd__cta`, moneyback CTA) — respect their existing hover
   transforms (shine owns hover, pulse gated off :hover like the rest).
2. Add `.tsd__card`, `.tsd__cta`, and the moneyback CTA selector to the animation
   rules (overflow hidden, position relative, isolation).
3. `shopify theme check` — zero NEW offenses vs baseline.
4. Commit: "CTA animation: shades cards, meet-product CTA, money-back pulse".
5. Report selectors touched.

## Do NOT
- settings_data.json / animations_type / templates / liquid
- Secondary/outline buttons or text links
