# Spec: Two independent fixes — stronger icon motion + rating-block avatar rebuild

## PART A — Scope: sections/taurra-orbit.liquid ONLY (icon motion amplitude fix)

The whole-icon motion added to the 4 benefit icons (Silicone/Bristles/Grip/Touch) is live
but TOO SUBTLE — owner reports it reads as a vibrate/jitter, not real motion (unlike the
icon animations currently using the old SVG set where a clearly moving part is visible:
droplet falling, bristles sliding). Fix: make the motion clearly visible without going
cartoonish/bouncy.

Current (too subtle):
```
@keyframes {{ tor_p }}-icon-float {
  0% { transform: translateY(0) scale(1); }
  40% { transform: translateY(-3px) scale(1.04); }
  100% { transform: translateY(0) scale(1); }
}
```
duration 750ms.

Replace with a clearly visible float+settle: travel distance should be roughly 12-16% of
the icon's own box (icon is 64px, so translateY around -8px to -10px, not -3px), scale
bump to around 1.08-1.10 (not 1.04), and duration extended to around 900ms-1100ms so the
motion has time to read before it reverses. Use a spring-like overshoot easing (keep the
file's existing cubic-bezier(0.165, 0.84, 0.44, 1) ease-out-style curve for consistency, OR
if that curve makes the bigger distance look too linear/flat, a bouncier
cubic-bezier(.34,1.56,.64,1) overshoot is acceptable here specifically because this is a
one-shot celebratory icon pop, not a persistent UI element — use your judgment on which of
the two reads better, but the bar is "obviously moved" not "barely twitched."

Example target (adjust to taste within the above constraints):
```
@keyframes {{ tor_p }}-icon-float {
  0% { transform: translateY(0) scale(1); }
  45% { transform: translateY(-9px) scale(1.09); }
  100% { transform: translateY(0) scale(1); }
}
```
duration ~950ms.

Keep everything else about the implementation unchanged (play-once-on-view, replay on
hover/tap, prefers-reduced-motion still fully static, transform/opacity only — same rule,
just bigger numbers). Do not touch the Grip icon URL (already fixed) or any other file.

## PART B — Scope: NEW rating/trust block near the top of the PDP, avatar stack rebuilt

### What's live now (confirmed via DOM)
The current top-of-page rating line is plain: 5 gold stars + text "4.8/5 — 12 reviews",
rendered by `snippets/rating-stars.liquid` inside the theme's native rating-stars block —
NO avatar images at all.

### What the owner wants (reference screenshots: 3 competitor examples, all showing a
small overlapping circular avatar stack to the LEFT of the star rating, roughly 28-32px
circles with a thin border, 2-3 of them overlapping by about a third, sitting directly
beside the stars+text line)

### Required build
Add a small avatar-stack element immediately to the LEFT of the existing rating-stars
block near the top of the PDP (the one currently rendering "4.8/5 — 12 reviews"). Do NOT
replace or modify the existing rating-stars snippet itself (it's a native theme component
used elsewhere) — wrap it: create a new small container that holds [avatar stack] + [the
existing rating-stars render] side by side, and swap that container in wherever the bare
rating-stars render currently sits on the PDP template/section.

**Avatars to use (already uploaded to Shopify Files, use these exact URLs, 3 of them,
left-to-right):**
```
https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-review-avatar-1.png?v=1795013224
https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-review-avatar-2.png?v=1795013224
https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-review-avatar-3.png?v=1795013224
```
These are REAL women shown using the real product in the brand's own lifestyle photography
(same photoshoot already used elsewhere on this PDP — frames from the taurra-video-stories
carousel source clips) — not stock, not AI-generated, not claiming to be named reviewers.
Render each cropped to a circle (border-radius: 50%, object-fit: cover), size ~30px desktop
/ ~26px mobile, each with a 1.5px solid border in var(--dr-surface) or similar light
token so they read as separated circles against the page background, overlapping by about
30-35% (negative margin-left on all but the first, e.g. margin-left: -10px), later avatars
stacked ON TOP (higher z-index) matching all 3 reference screenshots' layering direction
(check the references again if unsure which direction — in all 3 refs the rightward avatar
sits on top of the one to its left).

Do NOT add any text claim alongside the avatars (no "Loved by X customers" — that phrasing/
number is a separate open item on the unapproved-claims list, not part of this ask). Keep
it exactly: [avatar stack] [existing stars+text rating-stars render], nothing else added.
If there isn't enough horizontal room on mobile for both without wrapping awkwardly, stack
them with the avatars above the stars row on narrow viewports (your call on the exact mobile
breakpoint, follow the same breakpoint convention already used elsewhere in this theme,
e.g. 749px) rather than letting them overlap/collide.

### Implementation guidance
- Find wherever `rating-stars` (or the snippet that renders class `rating-stars
  always-display`) is rendered near the top of the PDP (likely `sections/main-product.liquid`
  or a snippet it includes) — grep for `rating-stars__label` or `always-display` to locate
  the exact render call.
- Wrap it in a small new flex container, add the avatar stack as a sibling BEFORE it in
  document order.
- New CSS can live in a `<style>` block scoped to a unique class prefix for this element
  (follow this repo's established scoping pattern — e.g. `.trust-avatars` or similar,
  checked for uniqueness against existing classes first) — do not use unscoped/global
  class names that could collide with Shrine's vendored CSS.
- Keep this static (no animation/motion requirement for this part — only Part A above
  needs motion work).

## Explicitly out of scope (both parts)
- Do not touch `config/settings_data.json` / `animations_type`.
- Do not touch any section/file other than `sections/taurra-orbit.liquid` (Part A) and
  whichever single file renders the top-of-PDP rating-stars block (Part B) — identify that
  file via grep, do not guess and do not spread this across multiple files/sections.
- Do not change the "4.8/5 — 12 reviews" text itself, do not change the star component.
- Do not add any new customer-count or "Loved by" claim text.

## Verification (must do before reporting done)
1. `shopify theme check` — zero NEW offenses in every file touched, vs. the baseline noted
   in CLAUDE.md.
2. Confirm Part A: animation keyframe values changed as specified, nothing else about the
   icon motion implementation (triggers, reduced-motion, scope) changed.
3. Confirm Part B: the 3 avatar URLs render in the correct stacked/overlapping order, the
   existing rating-stars render is untouched (same text, same stars), nothing else on the
   page shifted layout unexpectedly (check surrounding spacing).
4. Commit locally with a clear message per part (can be one commit covering both, or two —
   your call, just make the message describe both changes). Do NOT push to any remote, do
   NOT create a new branch.
5. Report back: exact diffs for both files, confirmation of theme-check pass, and the
   commit hash(es).
