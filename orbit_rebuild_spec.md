# Task: rebuild the orbit section stage so the new 1:1 product video fills it properly

The Polish PDP (theme id 193475608946, live). Section: `sections/taurra-orbit.liquid`
("Four details, one calm routine" — video left, 4 numbered features right).

Problem: the stage is `aspect-ratio: 1920 / 1072` (wide) while the new product video is
square 1:1 (`https://cdn.shopify.com/videos/c/o/v/04693d05588d466d86a25e3ceeb22e93.mp4`).
With object-fit: contain it renders as a small centered square with large empty side areas
— Nadil says it "doesn't fit". Nadil wants the section rebuilt so the video fits properly.

## Rebuild requirements
1. **Stage becomes a true square**: `aspect-ratio: 1 / 1`, video `object-fit: cover; width:100%;
   height:100%` — the 1:1 video then fills the card edge-to-edge with zero bars and zero crop.
   Keep the existing hairline border + 20px border-radius + card background tokens
   (`--dr-hair`, `--dr-card`) exactly as-is.
2. Keep the two-column desktop layout (video card left, features list right). The left column
   width should be sized so the square stage is substantial (roughly 480-520px wide at 1440px
   viewport, i.e. max-width on the card). Do NOT stretch the card weirdly wide — a square card
   ~500px wide looks right next to the text column.
3. **Mobile (≤750px)**: stack — video card full-width square (100vw minus page padding),
   features list below it. No side-by-side.
4. Keep all existing functionality: muted/loop/playsinline autoplay, `preload="none"`,
   poster attribute, lazy behavior. Do not change the video URLs (desktop+mobile settings).
5. Keep the section heading + eyebrow + the 4 numbered features and their copy EXACTLY as-is.
   No text changes.
6. Desert Rose / DESIGN.md rules: flat/matte, no gradients, no drop shadows, no glow;
   Inter (400/700) + Libre Caslon for headings; margins in steps of 3; scheme tokens unless
   *_scheme=custom-solid. Motion: keep the existing soft reveal behavior if present; do not
   add new animation. prefers-reduced-motion respected as currently.
7. Do not touch any other section. Do not touch config/settings_data.json (license token).
8. Read LIVE files via Admin API (2026-01, fresh token in $SHOPIFY_ACCESS_TOKEN env), edit,
   push complete files back. Commit locally starting "Orbit rebuild:". No remote push.

## Verify & report
- Fetch the live PDP; confirm the section renders with a square stage (grep the CSS file is
  served with aspect-ratio 1/1 and object-fit cover).
- Write orbit_rebuild_result.md: what changed, before/after aspect behavior, verification.
