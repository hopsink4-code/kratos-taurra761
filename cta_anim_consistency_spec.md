# Task: Consistent CTA animation across all primary buttons (CSS-only)

## User request
All similar buttons should have the SAME animations for consistency.
Reference animation (already live on the homepage hero CTA, in the Taurra hero block):
- shine sweep on hover: `.button--primary::after` skewed white streak
  `linear-gradient(100deg, transparent, rgba(255,255,255,0.35), transparent)`
  animating `left: -80% → 130%`, 0.8s ease, on `:hover`
- soft idle pulse: `scale(1 → 1.025)` + clay glow
  `0 6px 22px rgba(185,139,111,0.35)` at 95%, 5s cycle, starts 3s in

## Target buttons (all primary/clay CTAs across the store)
1. Shrine `.button--primary` (site-wide class: PDP add-to-cart, catalog, newsletter
   submit, contact submit, other sections' CTAs)
2. `.tmb__btn` (money-back section "SHOP NOW" clay pill — sections/taurra-moneyback.liquid)
3. Any other Taurra custom CTA classes found by grepping the repo for
   `border-radius: 999px` buttons with clay backgrounds (e.g. email-capture subscribe)

## Design decision to respect
- SHINE SWEEP: apply to ALL of the above (hover-only, harmless).
- IDLE PULSE: apply to all as well per the user's consistency request, BUT with a
  stagger consideration — it's fine since only 1-2 CTAs are visible per viewport.
- Keep existing hover colors/transforms: merge with existing `:hover` rules, do not
  remove Shrine's own hover styles. The pulse `animation` must not fight existing
  `transform` on hover: if a button has its own hover translateY, scope the pulse to
  non-hover and let the shine own the hover, or combine transforms carefully — test
  by reading the existing rules first.
- Disabled state: exclude `[disabled]`, `.disabled`, and `a[aria-disabled="true"]`.
- prefers-reduced-motion: disable both animations.
- overflow hidden + position relative + isolation isolate on each target.

## Steps
1. Grep repo for target button classes; list every match found.
2. In `assets/base.css` (Taurra block, near the existing hero CTA animation rules),
   add a consolidated rule set applying shine + pulse to all targets. Prefer ONE
   consolidated selector list over duplicating the keyframes (keyframes defined once,
   names not section-scoped since base.css is global).
3. Remove/replace the hero-scoped duplicate animation rules only if they'd now double
   up — otherwise leave the hero ones as the source of the pattern and reference the
   same keyframes.
4. `shopify theme check` — zero NEW offenses vs baseline (~222).
5. Commit: "Consistent CTA animation: shine sweep + soft pulse on all primary buttons".
6. Report: every selector touched, keyframes reused, any conflicts found.

## Do NOT
- settings_data.json / animations_type / templates / liquid files
- Secondary/outline buttons, text links, icon buttons
