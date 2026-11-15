# Spec: taurra-video-stories — card ratio 3:4 → 9:16

Owner: Nadil (via @taurra-shop), 2026-11-14. Only file: `sections/taurra-video-stories.liquid` (current branch).

## Change
Make the video cards the same portrait size as the Blue Bebe reference: 9:16 aspect ratio (social-video vertical), replacing the current 3:4.
- Card width: desktop `min(22vw, 240px)` (so ~4.5 cards + peek are visible in the row); mobile ~62vw. Keep gap 15px.
- Update the placeholder poster rendering and the `<video>` rendering to the new ratio (`aspect-ratio: 9/16` on the card media box).
- The big centered play glyph, caption chip, CTA and control strip positions must all still sit correctly at the taller ratio.
- Keep `object-fit: cover` so posters fill the taller card without distortion.

## Hard rules (unchanged)
- DESIGN.md/MOTION.md law; no gradients; no settings_data.json; zero new Theme Check offenses; keep the existing `tvid` prefix and `.tvid--{{ section.id }}` scoping. Commit, do NOT push. Print a short summary.
