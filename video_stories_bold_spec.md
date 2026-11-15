# Spec: taurra-video-stories — BOLD dual-color headline + genuine design upgrade

Owner: Nadil (via @taurra-shop), 2026-11-14. You are running on the owner's explicit request for a BETTER section than the Blue Bebe reference, not a copy. Previous commits built the base (custom controls, 9:16 cards, autoplay, video on card 1). This pass: typography punch + real design improvements. Only file: `sections/taurra-video-stories.liquid`.

## 1. Headline — bold + dual color (owner explicit)
- Make the headline genuinely BOLD. Libre Caslon Display only ships a 400 weight, so: use it at a LARGER size than now and pair with a real weight strategy — headline in Libre Caslon Display 400 but upscaled (desktop ~clamp(2.4rem, 4vw, 3.4rem)), with the stat phrase "5K+ happy customers." rendered in the section's ink and the phrase "Watch it in real hands." in DUSTY ROSE — but a rose that actually reads: pick the darkest rose that keeps the brand character while passing WCAG AA large-text contrast (≥3:1) against the section background (compute it; the current #D97B5A on #FAF7F2 is borderline — darken toward ~#B85435 only as far as needed, keep it clearly rose).
- This dual-color must be OBVIOUS at a glance (the reference site's teal split is unmistakable; ours currently reads washed).
- Sub-line: Inter 400, 1rem, muted ink, unchanged copy.

## 2. Make it BETTER than the reference — your design judgment within brand law
Improve beyond clone; at minimum ship these:
- **Stat emphasis:** render "5K+" as an oversized emphasized unit (larger optical size within the headline line, rose), so the social proof number is the loudest thing in the section.
- **Card hover affordance (desktop):** on hover, the card's play glyph scales ~1.06 and the card lifts via a 2px translate — soft, 200ms, nothing springy. No shadow.
- **Progress bar polish:** the 3px rose progress line gets a subtle 12px-wide rounded knob at its fill edge.
- **Poster chip upgrade:** caption chips on poster cards get a slightly bolder treatment (Inter 700, letter-spacing 0.04em) so the row reads as a system, matching the headline's new weight confidence.
- Anything else you'd improve as a designer: propose-and-do it, but log every deviation from DESIGN.md/COMPONENTS.md in your response with a one-line reason. Do NOT introduce gradients, new fonts, drop shadows, or a new palette.

## Hard rules
- Never touch config/settings_data.json. Zero new Theme Check offenses. `tvid` prefix + section scoping. Reduced-motion: no autoplay, no hover animation. Mobile: verify 390px wrap-safety of the bigger headline (no horizontal overflow). Commit, do NOT push. Summarize: what you changed, contrast math for the rose you picked, deviations logged.
