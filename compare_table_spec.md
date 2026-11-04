# Spec: Interactive Comparison Table — "The Polish vs. your shower shelf"

## Goal
Replace the current static comparison section on the PDP of taurra.store (Shrine Pro, theme id 193475608946) with a fully interactive comparison section that beats Blissal's "Everything you've tried, versus Blissal" section.

## Reference to beat (Blissal)
- Tool-switcher pills (Loofah / Back brush / Washcloth) that swap the comparison panel
- Big score "2/6 vs 6/6" per side
- Every row carries a short WHY text under the icon (e.g. "Can't reach" vs "Every inch, hands-free")
- Winner column visually elevated, ends in a CTA ("Make the switch")

## Our design (Desert Rose, flat/matte — no gradients)
- Tokens: sandstone `#F5E6D8` backgrounds, dusty-rose `#D97B5A` for CTA + winner-column accents only, ink `#1F1410` text. Headings Libre Caslon Display, body Inter 400/700.
- Layout: headline "Everything in your shower, versus The Polish." + sub "Pick what's on your shelf right now."
- Switcher: three pill buttons — LOOFAH / PLASTIC POUF / WASHCLOTH (active pill: ink bg, white text).
- Two panels side by side:
  - LEFT = the selected competitor: off-white card, product image (loofah/pouf/washcloth — reuse existing section images from the current comparison section), score "X/7" (small), rows with red-circle ✗ or amber-circle ○ icons + short why text.
  - RIGHT = THE POLISH: sandstone-tinted card with dusty-rose 2px border, score "7/7" (large, animated count-up on section enter), all rows green-ink ✓ + confident why text. Product image: existing Polish gallery image.
- Rows (7, keep exact current claims — truth-only, no banned claims):
  1. Anti-mold by design — competitor: "Traps bacteria, stays damp" / Polish: "Non-porous silicone. Rinse it, hang it, done."
  2. Rinses clean in seconds — competitor: "Holds water and soap scum" / Polish: "Nothing gets in, nothing grows."
  3. Hangs to dry with built-in hook — competitor: "Lies wet on the shelf" / Polish: "Tag-hole hangs anywhere."
  4. Gentle on sensitive skin — competitor: loofah ○ "Can be rough", pouf ✓ "Soft but sheds", washcloth ✗ "Rubs skin raw" / Polish: "Soft bristles, no scratching."
  5. Lasts for years — competitor: "Replace every month" / Polish: "One Polish. Years of showers."
  6. Works with any wash — competitor: "Needs its own soap" (loofah ✓ "Any wash") / Polish: "Any soap, less of it."
  7. No microplastic shedding — competitor: "Sheds into waterways" (washcloth ✓ "No shedding") / Polish: "Pure silicone. Zero shedding."
- CTA at the bottom of the Polish panel: solid dusty-rose button "Make the switch" → scroll to the buy box / trigger add-to-cart (same behavior the theme's ATC supports; if in-page scroll, target the main product form).
- Motion: CSS-only transitions for pill switching (fade/slide 200ms), row hover highlight (bg tint + slight indent), icon pop on switch. Count-up via ~600ms rAF. All gated behind `prefers-reduced-motion` (static swap when reduced). Never touch theme settings `animations_type`.
- Mobile (≤749px): panels stack — competitor card collapses into a compact strip (score + 3 top negatives), Polish card full. Switcher pills scrollable horizontally. No horizontal overflow at 390px; verify scrollWidth == viewport at 1440 and 390.
- No libraries, no external fonts, vanilla JS + CSS only. Section CSS inline or a small asset file.

## Implementation rules (hard)
- Read the LIVE theme files via Admin API, mutate, push complete JSON — never push local-only templates blindly.
- Find the current comparison section (check `templates/product.json` section order; the section currently named/type "comparison" near the bottom). Replace it or create a new section file `sections/taurra-versus.liquid` + swap it in `templates/product.json` at the same position.
- Keep theme settings untouched. Do not modify `animations_type`.
- Theme Check must stay at baseline (68 errors / 148 warnings).
- After push: verify live (fetch PDP HTML, confirm new markup + no overflow), commit locally, never push remote.

## Deliverables
1. New/updated section liquid + CSS live on the theme.
2. Local commit with a clear message.
3. Live verification notes appended to this file.

---

## Live verification notes (2026-11-03)

**Pushed via Admin API (theme 193475608946):**
- `sections/taurra-versus.liquid` (new, 1038 lines, self-contained CSS + vanilla JS, schema with competitor + row blocks)
- `templates/product.json` (`taurra_cmp_pro` / `taurra-comparison-pro` replaced by `taurra_versus` / `taurra-versus` at the same position in `order`, between `taurra_ritual` and `taurra_moneyback`). Live JSON re-read and diffed against local: identical. `config/settings_data.json` untouched.

**Theme check:** 68 errors / 148 warnings total, matching the baseline in this spec. Zero offenses in `sections/taurra-versus.liquid` and `templates/product.json`.

**Live PDP (https://taurra.store/products/silicone-body-scrubber-taurra, Playwright + Chrome):**
- Markup present: heading "Everything in your shower, versus The Polish.", 3 pills (Loofah / Plastic Pouf / Washcloth, each showing 1/7), 7 rows per panel, `data-tvs-count="7"`. No trace of the old `taurra-comparison-pro` markup. All 4 images (cmp-cut-loofah/pouf/washcloth/polish) load with natural dimensions.
- 1440: `document.documentElement.scrollWidth` 1440 == innerWidth 1440. Section scrollWidth 1440.
- 390: scrollWidth 390 == innerWidth 390, also after switching pills and after expanding the strip. Pills scroll inside their own track.
- Pill switching: aria-selected flips, inactive panels visibility hidden / opacity 0, active panel visible / opacity 1. Mark icons pop in (scale 0.6 to 1, staggered 30ms) and all settle at opacity 1 within 300ms.
- Count-up: Polish score ends at "7" after the rAF count.
- Mobile strip: competitor card shows 3 rows (top negatives) with "Show all 7 rows"; after tap shows 7 rows and "Show top 3 only".
- CTA: href `#MainContent`, JS scrolls to `product-form[data-main="true"]` wrapper and focuses the ATC button; main product form present on the page.
- Reduced motion: transitions / pop / count-up gated behind `prefers-reduced-motion`; static swap when reduced.
