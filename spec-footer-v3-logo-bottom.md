Spec: Footer v3 - 1:1 structural match to reference, logo moved to bottom, bigger newsletter block

SCOPE
Edit sections/footer.liquid ONLY. Do not touch sections/footer-group.json, config/settings_data.json, or any other file. Do not touch settings.animations_type (Shrine license token) anywhere, ever.

CONTEXT
We shipped two footer iterations already (commits a9230f0, 68f87ba, 4f9fbab). Nadil says the current version (v2, commit 4f9fbab) still does not match the reference closely enough. Two specific corrections this time:
1. The big wordmark logo currently sits in the LEFT ZONE, below the newsletter block. Nadil wants it REMOVED from there and MOVED to the very BOTTOM of the entire footer (below everything else, including the promise row and legal line - it should be the last thing in the footer, likely as its own full-width closing band).
2. The newsletter block (heading + email input + submit button) is too small/thin relative to the reference. Match the reference proportions closely: the heading should be large and bold (comparable scale to how "Sign Up for 20% Off" dominates the left column in the reference - noticeably bigger than our current "Join the list" heading), the email input field should be a pill/rounded-rectangle box with a light fill background (not a plain bottom-border underline like we currently have), tall enough to feel substantial (roughly 56-64px height, not 48px), and the round arrow submit button should sit flush against the input's right edge, matching the input's height exactly, both forming one cohesive rounded unit (like a single pill-shaped control with the button as its rounded end-cap, OR input + separate close-fitting round button - closest visual read to the reference is fine, use your judgment on exact implementation as long as the proportions and "cohesive unit" feel match).

REFERENCE PROPORTIONS (measured from the reference screenshot, structure only - NOT colors)
- Newsletter heading: visually the most dominant text in the left column (after the big logo). Make it noticeably larger than body text, similar scale jump to how it reads in the reference - roughly 1.3-1.5x the current .tft__disp size.
- Email input: full-width within its column, rounded corners (12-16px radius), light background fill distinct from the page background (use an existing lighter Desert Rose token like sandstone-on-sandstone with a subtle fill, e.g. a slightly different shade or a thin border - do not invent a new color, reuse existing tokens creatively, e.g. --tft-sand or similar with reduced opacity against --tft-ink78 text).
- Submit button: round, same height as the input, positioned at the input's right edge (can overlay flush inside the input's rounded end, or sit immediately beside it with no gap - closest to reference reads as "attached").
- The input+button combined width should span close to the full newsletter column width (reference: ~90-95% of the column).

NEW BOTTOM-OF-FOOTER LOGO BAND
- Remove the .tft__brand big-logo block from its current position in the left zone (keep the "Premium silicone essentials..." tagline and Calgary address - relocate them too, directly below or beside the moved logo, your call on cleanest arrangement, OR keep tagline/address in the left zone if that reads better and only move the logo graphic itself - use judgment, but the WORDMARK GRAPHIC must end up at the very bottom).
- Add a new full-width band at the very bottom of the footer, AFTER the legal line (after copyright/Privacy Policy/Terms of Service/language selector - that content stays where it is, unchanged). This new band contains ONLY the big wordmark logo, centered, rendered LARGE (keep the existing 360px desktop / scaling-down-on-mobile sizing already built, or go bigger if it reads better as a true closing/signature band - use judgment, should feel like a deliberate "closing statement" similar to brands that end their footer with a giant logo).
- Reasonable padding above/below this band so it doesn't feel cramped against the legal line above it.
- Logo band background: same sandstone as the rest of the footer (no new color), ink-masked logo (same technique as before).

WHAT STAYS UNCHANGED
- Two-zone structure above the promise row: left zone (newsletter + social icons, since logo is leaving), right zone (two link columns: Shop+Company / Help) - keep as-is otherwise.
- Social icons row (has_social_icons logic, stays hidden until real URLs are set) - unchanged, stays in left zone where the logo used to be or wherever reads cleanest now that the logo is gone.
- Promise row (4-cell guarantee/shipping/quality/reply) - unchanged, unchanged position.
- Legal line (copyright, Privacy Policy, Terms of Service, language selector) - unchanged, unchanged position, stays ABOVE the new bottom logo band.

COLOR RULES (hard constraint, same as before)
- Stay entirely within existing Desert Rose tokens already defined in this file (--tft-ink, --tft-sand, --tft-rose #D97B5A, --tft-taupe, --tft-hair, --tft-ink78, etc). Do not introduce new hex values. If you need a "light fill" look for the email input, derive it from an existing token via opacity/rgba, not a brand-new color.

RESPONSIVE
Match existing breakpoint pattern (989/749/359px) already in this file. The bottom logo band should scale down proportionally on mobile same as the current .tft__wm sizing already built (300px/240px/200px), or similar - keep it readable and prominent at every width.

VERIFICATION REQUIRED BEFORE YOU FINISH
1. Run `shopify theme check` - zero new offenses in footer.liquid vs the pre-existing baseline (currently ~216 total repo-wide).
2. Confirm settings.animations_type is untouched (you are not editing settings_data.json at all).
3. Report in your final summary: exact final heading font-size value, exact input height value, exact button size/position relationship to the input, and the bottom logo band's width at each breakpoint plus how much vertical padding you gave it.
4. Do not push or deploy - @taurra-shop will review the diff and push live separately after visual QC. Just commit locally with a clear message once theme check passes.
