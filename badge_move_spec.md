# TASK: Stop the BEST SELLER / 5,000+ badges covering the new first gallery slide (LIVE theme 193475608946)

Context: gallery slide order is now: 1 = hf_s1 infographic ("GENTLE ON SKIN. TOUGH ON GRIME." headline at top),
2 = final-01-hero packshot, 3..7 = other infographics. The two absolute-positioned badges (blocks `bestseller` and `happy_customers`,
`.bestseller-badge-block`, top-right of `.product__media-wrapper`) currently show on slide 1 and sit ON the headline at desktop and 412 mobile,
hiding the end of "SKIN." and "GRIME." They overhang the image right edge too.

Rules: live read-modify-write via Admin API (token /private/tmp/taurra_token; refresh via /Users/nadilperera/Taurra/Docs/shopify-token.sh),
push specific files only, never wholesale theme push, never touch animations_type. Shrine badge block is absolute-positioned only.
Desert Rose design law (DESIGN.md/COMPONENTS.md). scrollWidth == viewport at 1440 and 412 after every push. Playwright:
NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules node <script>.js

## Fix
1. FIND where `data-badge-hidden` is set on `.product__media-wrapper` (base.css line ~265 reads it; the setter is not in the local repo
   so search the LIVE theme assets/snippets/sections via the API, e.g. product-media-gallery / theme.js / inline script). Understand the current rule
   ("badges only on the first gallery slide").
2. Change the rule so the badges show ONLY on slide 2 (the packshot, which is a clean product image), and are hidden on every other slide
   including slide 1 (infographic with headline). Do it by slide identity, not index, if feasible: show badges only when the active slide's
   image src contains `final-01-hero`; otherwise hidden. Fall back to index 2 if identity is unreliable.
   Keep the 0.2s opacity transition. Keep pointer-events none while hidden.
3. Both badges must sit fully INSIDE the image frame on slide 2 at 1440 and 412 (no overhang past the right edge): adjust right offset if needed.
4. Do not change copy, colors or the badge blocks themselves.

## Verify (real)
Playwright at 1440x804 and 412x915: slide 1 active -> both badges opacity 0 (computed) and headline fully visible in a screenshot;
navigate to slide 2 (click thumbnail / next arrow) -> badges visible and within the image bounds (getBoundingClientRect vs media rect);
navigate to slide 3 -> hidden again. Save screenshots /private/tmp/badge_fix_*.png, check overflow, commit with a clear message.
Report evidence concisely.
