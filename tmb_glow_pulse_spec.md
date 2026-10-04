# Task: Money-back SHOP NOW pulse via ::before glow (one CSS rule)

## Problem
`.tmb__btn` / money-back CTA (`[class*="tmb--"][class*="-cta"]`) already has:
- shine sweep ✓ (via ::after)
- BUT no pulse: the element already carries the section's entrance animation
  (animate fade-up) in its `animation` property — a second animation cannot stack,
  so the consolidated `taurra-cta-pulse` never applies to it.

## Fix (no liquid, CSS only, in assets/base.css inside the existing
"TAURRA CTA ANIMATION CONSISTENCY" block)
Add a glow-only pulse on the element's `::before` pseudo-element (free — ::after
is taken by the shine):

```css
[class*="tmb--"][class*="-cta"]:not(:hover, [disabled], .disabled,
[aria-disabled="true"])::before {
  content: "";
  position: absolute;
  inset: -3px;
  border-radius: inherit;
  pointer-events: none;
  animation: taurra-cta-glow 5s ease-in-out 3s infinite;
}
@keyframes taurra-cta-glow {
  0%, 92%, 100% { box-shadow: 0 0 0 rgba(185,139,111,0); opacity: 0; }
  95%           { box-shadow: 0 6px 22px rgba(185,139,111,0.45); opacity: 1; }
}
@media (prefers-reduced-motion: reduce), (max-width: 749px) {
  [class*="tmb--"][class*="-cta"]::before { animation: none !important; }
}
```

Ensure `::before` doesn't collide with any existing `::before` on that button
(grep first; if occupied, apply the glow via `box-shadow` keyframe directly on the
button's existing entrance animation by instead targeting the button's PARENT wrapper
`.tmb__btn-wrap` if present — report which route you took).

## Steps
1. Grep for `[class*="tmb--"]` `::before` usage in base.css and the liquid.
2. Add the rule per above.
3. `shopify theme check` — zero NEW offenses.
4. Commit: "Money-back CTA: glow pulse via ::before (entrance animation occupies animation slot)".

## Do NOT
- Liquid/settings/templates; other buttons
