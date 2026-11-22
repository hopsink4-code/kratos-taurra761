# TASK: Icons animate + PDP fixes + branded offline page (stamp 20261015_192955)

## A. Animate all static icons EXCEPT the black ones
- Inventory icons on the PDP; black icon set stays static/untouched.
- All other static icons -> looping SVG animations (2-4s, seamless first==last frame),
  transform/opacity/stroke-dashoffset only, brand palette only, prefers-reduced-motion
  -> static. Subtle (scale <= 1.05, translate <= 4px).
## B. Icon rows: justify-content:center on ALL icon-row containers + size bump 24->34px
  consistently across all sets. One push.
## C. offline.html + sw.js
- offline.html: sandstone bg, ink Caslon heading "You're offline.", Inter subline
  "Check your connection and try again.", animated icons centered. Desert Rose only.
- sw.js: versioned cache, cache offline.html on install, serve on failed navigation,
  register sitewide (theme.liquid, guarded). Returning visitors only (platform limit).
## Verify: theme check zero NEW offenses; live PDP 1440+412 no overflow; offline page
  renders (open file:// after build; screenshot /private/tmp/offline_preview.png).
Push via live read-modify-write. Commit: "Animated icons + icon-row fixes + branded offline page".
Report: list of icons animated, files pushed, verification.
