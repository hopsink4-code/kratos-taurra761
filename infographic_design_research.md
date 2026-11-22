# Infographic Hero Research — Making Taurra's AI overlay heroes look better and convert harder

**Date:** 2026-11-01 · **Scope:** read-only research · **Spec:** `infographic_design_research_spec.md`
**Assets analyzed:** current hero (hf_20261102_030925), live PDP slide `hf_s1.png` (same formula), blissal.com hero set (`Shower_Towel_-_5_-_Optimized.webp` + 5 more gallery slides), plus web research (sources listed per section).

---

## TL;DR — the 10 highest-impact improvements, ranked

> Ranked by (visible polish gained × conversion logic × how directly each can be expressed in the overlay-prompt). Each is written so it can be dropped into the Nano Banana Pro overlay pass.

1. **Give the chips and bubble real separation from the background.** Measured today: chip fills `#D2BBAB/#D1BCAB/#D2B495` vs background `#D5BC94` = **1.00–1.07:1 luminance contrast**; bubble `~#C5C5C5` vs bg = **1.06–1.23:1**. They survive only via soft shadows, which is why the image reads "mushy." Fix in prompt: *pure warm cream fills (`#FFF9F0`) with a single crisp 0.5%-offset soft shadow* → 1.75:1 + shadow edge; or the premium-editorial option: **ink (`#1F1410`) chips with cream text → 9.8:1**.
2. **Kill the gray cast on the bubble.** The bubble interior samples neutral gray (`#C5C5C5–#DCDCDC`), not brand cream — classic AI tint drift against a warm scene. Specify: *"speech bubble fill is warm cream #FFF9F0, slightly warm white, NOT neutral gray/white; no cool tones anywhere in UI overlays."*
3. **Fix the gold stars (1.6:1 on the bubble = washed out).** Specify a deeper gold with filled, heavy glyphs: `#C9961E`/`#B8860B` range, 5 filled stars in one tight row, consistent 2–3% star diameter, aligned to the quote's left edge (or on a thin ink bar for guaranteed contrast).
4. **Size text for the rendered image, not the 4096px master.** Measured cap heights → at real render sizes: quote line 1 ≈ 8px mobile / 15px desktop (borderline), quote line 2 ≈ 6/11px, attribution ≈ 3/5px, **chip text ≈ 5/9px, tagline ≈ 5/9px — sub-legible decoration at both sizes.** Prompt rule: *quote cap-height ≥ 4% of image height, chips ≥ 3%, nothing smaller* — and cut copy until the remaining text can be that big.
5. **Shrink and reseat the bubble.** It currently spans ~x2–52%, y3–33% (≈ half the frame width) — bigger than blissal's (~35%) and it eats the left negative space. Move to ~30–35% width, anchored to the upper-left third, tail pointing at the model's face, with clear daylight between bubble and chips.
6. **Fix chip hierarchy — the check chip is losing to the negatives.** Three red-X chips + one sage check chip read as four equal shouts, with the actual benefit visually weakest. Either (a) drop to **two** "No more…" chips, or (b) restyle the benefit chip as the accent piece (terracotta or ink fill, cream text) and demote the X-chips to quieter cream fills.
7. **Rethink the blurred decorative circles.** They read as AI artifacts, not art direction (biggest offenders: the pink-edged blob at bottom-left overlapping the tile, the muted disc top-right). Either remove entirely (quiet-premium) or replace with **one** structural element: a soft terracotta arc/oval *behind* the chip stack that groups it.
8. **Earn the tagline or cut it.** Bottom italic serif tagline renders ≈5px on mobile — it's noise at reading distance and duplicates buy-box copy. Either double its size (≥3% cap height) and set it in Inter caps tracking-wide on a cream bar, or move it out of the image.
9. **Add a "what is it" anchor.** The scrubber is mid-use at small scale; nothing tells a cold visitor what the product is. Blissal solves this with a mascot + clean packshot slide. Cheaper than a mascot: a **small crisp product-only inset chip** (rounded-cream card, scrubber on sandstone, thin ink border) near the chips, or an arrow callout from the bubble to the product.
10. **Warm the scene edges / mind the crop.** The base photo pulls cold at the edges (upper-right `#72625C` doorway, bottom-right `#B7BDC7` glass). Prompt: *"warm-toned reflections only, no cool gray/blue in frame edges,"* and keep all overlays inside a center-safe area so a 4:5 or 0.75 crop for ads doesn't clip the bubble tail.

**One-line summary:** the composition is right; the image fails on *separation* (1.0–1.2:1 contrasts), *rendered-size legibility* (5px text), and *tint discipline* (gray bubble, cool edges). All three are prompt-fixable in one pass.

---

## 0. Measured baseline (my own pixel analysis of the current hero)

All numbers sampled from the 4096px PNG (analysis at 1600px, positions in % of frame).

| Element | Position (x, y) | Size | Fill (sampled) | Luminance contrast vs bg |
|---|---|---|---|---|
| Speech bubble | x 2–52%, y 3–33% | ~50% × 30% of frame | `#C5C5C5–#DCDCDC` **neutral gray** | 1.06–1.23:1 |
| Quote text (2 lines) | inside bubble, y 13–22% | cap-height 2.44% / 1.88% | ink | 13.1:1 (on bubble) ✓ |
| Attribution + stars | y ~10–12% | star glyph ~2% | gold `~#C8A24B` | **1.62:1 on bubble** ✗ |
| X-chip 1 ("No more towel fuzz") | y ~37–45% | — | `#D2BBAB` | **1.00:1** ✗ |
| X-chip 2 ("No more grimy loofah") | y ~49–58% | — | `#D1BCAB` | **1.00:1** ✗ |
| X-chip 3 ("No more dry, dull skin") | y ~62–71% | — | `#D2B495` | **1.07:1** ✗ |
| Check chip ("Yes to polished skin") | x ~67–92%, y 5–14% | — | sage/ink-mix sampled `#5A4742` | dark-on-dark risk |
| Tagline (italic serif) | bottom-center, y ~88–90% | cap 1.44% | ink on warm bg | ~11:1 ✓ but tiny |
| Background (open sandstone, left) | — | — | `#DEC49C–#D5BC94` | reference |

**Rendered-size math** (Shrine PDP: media column ≈ 550–650px at 1440 desktop; full-width ≈ 343–396px at 375–412 mobile):

| Text | Cap height (% of image) | Mobile ≈ | Desktop ≈ | Verdict |
|---|---|---|---|---|
| Quote line 1 | 2.44% | 8.4px | 14.6px | borderline |
| Quote line 2 | 1.88% | 6.4px | 11.3px | too small |
| Attribution | 0.88% | 3.0px | 5.3px | unreadable |
| Chip text | ~1.5% | 5.1px | 9.0px | unreadable |
| Tagline | 1.44% | 4.9px | 8.6px | unreadable |

**WCAG anchors:** 4.5:1 (normal text), 3:1 (large text / graphical objects). Brand checks: ink `#1F1410` on sandstone `#F5E6D8` = **14.75:1** ✓; ink on terracotta `#D97B5A` = **5.95:1** ✓; cream `#FFF9F0` on photo bg = 1.75:1 (needs shadow); terracotta on sandstone = 2.48:1 (decorative only, never text).

Also observed (AI-render artifacts flagged by visual inspection): ligature collisions in the quote ("cl e a n se"), ligature-shaped gaps in chips, slightly squashed star glyphs, hairline dark outline on tagline caps, wobble in chip left-accent bars, soft vs crisp icon edges inconsistent across chips, bubble tail curve slightly CCW-distorted with a kink, and the two blurred circles (bottom-left with pink rim bleeding onto tile grout, top-right muted olive disc) reading as unintentional.

---

## 1. Bubble/chip design refinement

*(merge point — research agent findings on bubble/chip norms, star widgets in images, plain vs decorated)*

### What blissal does (direct visual teardown, `Shower_Towel_-_5_-_Optimized.webp`)
- White speech bubble, **upper-left (~6% x, 12% y), ~35% of frame width**, tail pointing toward the model's head; **5 gold stars ABOVE the quote**, small avatar circle, attribution "George K." + verifiedbuyer tag; quote = 6 words ("Best shower towel I have ever tried!").
- **Red-X chips:** white/paper fill, bold red `#E53935` X icons, short 3–4 word labels ("No more loofah funk").
- **Yellow check chip:** cream `#FFF6E9` fill, green `#4CAF50` check, "Skin feels amazing."
- **Mascot:** cartoon towel character (cream body, stitched edges, dot eyes, blush cheeks) at **bottom-right (~78% x, 82% y)**, waving, holding a tiny star — does "friendly brand" + "what the product is" jobs at once.
- Scene: light periwinkle-blue background with white bokeh circles — deliberately *cool* backdrop so white chips pop (contrast by hue temperature, not just luminance).

**Read-across for Taurra:** blissal's overlays work because the background is cool/saturated and the chips are white — they get separation free. Our warm-sandstone-on-warm-cream scene has no such gift, so separation must be built deliberately (ink or pure-cream fills + shadows).

*(agent findings pending merge)*

---

## 2. Layout & composition

### The gallery is where the battle is won (verified data)
- **56% of users' first action on a PDP is to explore the product images** (Baymard, eyetracking/testing research: https://baymard.com/research-articles/ensure-sufficient-image-resolution-and-zoom). The overlay hero is the single highest-attention asset on the page — more than description, reviews, or size chart (Convertibles' heatmaps claimed the same ordering, self-reported).
- **The only controlled experiment found anywhere:** Convertibles.dev A/B/n test (Intelligems, 5 arms, Shopify PDP, hero slide only): clean control vs +text overlay vs +angle vs +passive human vs +**active use with hands in foreground**. Winner: **text overlay + active human use, +$15,824/month revenue.** Caveats: self-reported agency case study, single unnamed brand, one metric, no significance data. (https://convertibles.dev/blogs/case-studies/product-gallery-image-optimization-case-study) — This is close to Taurra's exact formula (woman actively using product + overlay), which is direct if imperfect evidence the current direction is right.
- **Humans in frame are a Baymard guideline, not a gimmick:** images with humans attract more attention and evoke stronger emotion (biophilia), and "Usage Inspiration"/"Human Model"/"In Scale" images reduce abandonment — 42% of users try to judge product size from images; 37% of sites lack an In-Scale image; 23% lack a Human Model image. Baymard's caution: a human can distract from the product itself — keep the product crisply visible and consider one dedicated scale shot. (https://baymard.com/research-articles/ux-product-image-categories, https://baymard.com/research-articles/current-state-ecommerce-product-page-ux)
- **Counter-pressure to respect:** NN/g eyetracking finds "text embedded in the image" is literally one of the traits that triggers banner blindness — elements that look like ads get skipped and poison adjacent content (https://www.nngroup.com/articles/banner-blindness-old-and-new-findings/). Mechanism-level caution for PDP galleries: overlays must read as *product information*, not as a promo sticker — i.e. restrained, systematic, brand-consistent graphics (which also matches the quiet-premium brand). And Baymard notes on-image text creates a zoom/readability dependency (a Newegg participant: "It's really hard to read that [text on image]") — text must be legible WITHOUT zoom (see §0 rendered-size math).

### Gallery order and structure (practitioner consensus; no independent numbers exist)
- Convertibles: lead with the strongest text-overlaid image, follow with clean shots, add one or two more text-led images — "uniformity kills the rhythm," one clear message per image.
- Retouchable (uncited but coherent checklist): the **6-image stack** — 1 clean hero → 2 lifestyle/in-use → 3 feature callouts → 4 dimensions/scale → 5 comparison or **social proof (review quote, rating badge)** → 6 materials/what's-in-box; 4–6 images per listing, 3–4 of them infographic. (https://retouchable.ai/blog/infographic-product-images-that-convert)
- Local grounding: our live gallery today is `final-01-hero` (clean), `final-08-lifestyle`, `final-09-harbor`, `hf_s1…s6`, `polish-colorstory-square` — i.e. we already run "clean first, infographic after," which matches the consensus stack. The overlay hero should slot in as the *second or third* slide (in-use + social proof), not replace the clean hero — consistent with both Convertibles ("respect category conventions") and Baymard's signal-to-noise rule for the white/neutral shot.
- Platform note: text-overlaid heroes are fine on our owned Shopify channel; Amazon hero images prohibit text/graphics and Google Shopping feed images prohibit promo text (per Retouchable's rules summary — Seller Central is login-gated, unverified against primary).

### Mobile crop safety
- Shopify renders square gallery images full-width at ~343–396px on phones (theme-dependent 300–600px per Retouchable); design at the theme's aspect (1:1 for Shrine) and keep overlays inside a center-safe area (~8% margin) so 4:5/0.75 ad crops don't clip the bubble tail.
- Practitioner legibility floor: **minimum 18–20px type in the final rendered image** (Retouchable). My §0 measurement shows our chip text renders at ~5–9px — a 2–3× shortfall, independent of any source.

---

## 3. Conversion copy on images

*(merge point — research agent findings: word counts, reading grade, loss vs gain framing, social-proof placement, claim legal risk)*

---

## 4. Color psychology & palette

*(merge point — research agent findings; my measured contrast table in §0 is the local evidence)*

---

## 5. Specific fixes for our current hero

Full teardown of hf_20261102_030925 (4096×4096):

**Composition.** Model right ~40% (head to mid-thigh, three-quarter back view, over-shoulder glance), left ~55–60% is open sandstone backdrop — correct macro layout, strong subject. Base lighting is warm with cool intrusions at upper-right (doorway `#72625C`) and bottom-right (glass `#B7BDC7`).

**What to change, in priority order (beyond TL;DR):**
1. Bubble: 50% → 30–35% width; interior warm cream; radius consistent (spec "uniform corner radius ~4% of bubble width, identical on all four corners" — current render has slight corner inconsistency); tail toward the model's face; add subtle 1px warm-gray inner edge instead of heavy soft shadow.
2. Stars: currently sit ABOVE/left with an avatar-sized gap and read as a separate widget; make them one tight row on the same baseline grid as the quote, deeper gold, equal-size filled glyphs.
3. Quote: 2 lines of 4 words each. Trim attribution to name + one credential word ("Georgia, verified buyer"); it renders at 3px today.
4. Chips: cap at 3 total (2 negative + 1 positive). Positive gets the accent treatment. Icons: uniform Lucide-style 2px-stroke X/check, same optical size, vertically centered on the text's x-height — current renders mix soft and crisp icon edges.
5. Circles: cut, or replace with one terracotta arc behind the chip stack (see TL;DR #7).
6. Tagline: cut from image, or restyle (see TL;DR #8). "Gentle on skin. Ruthless on grime." is the strongest line in the asset — it belongs where it can be read.
7. Add product anchor (TL;DR #9) and enforce warm edges (TL;DR #10).
8. Text-craft QC checklist for the overlay pass (AI text is the #1 authenticity leak): verify every ligature pair (cl, th, se, sk), uniform baselines, consistent letter spacing, no mixed weights in one word, star glyphs perfectly circular, chip corner radii identical, icon strokes same width across chips.

---

## 6. Real examples — DTC brands using photo + overlay infographic heroes

**1. blissal.com — Exfoliating Shower Towel** (verified visually, this research)
Hero gallery images use: white testimonial bubble (stars above quote, avatar, verified tag) upper-left ~35% width; 2–3 white red-X chips left-center; cream/green check chip; cartoon towel mascot bottom-right waving with a star; cool periwinkle backgrounds with bokeh. Aspect 1:1, ~1400px. Polish level: high — consistent icon weights, clean type, single accent temperature. Gallery mixes this with clean packshots and split-panel infographics (photo left / type panel right in `shower_towel_3` and `shower_towel_4`).

*(merge point — 3–5 more brands from research agent)*

---

## 7. Three improved overlay-pass prompt snippets (finalized by taurra-shop from §0–§6)

**Snippet A — "Quiet-premium" (ink chips, maximum separation):**
> Take this exact image and add graphic overlays, changing nothing underneath. On the left side, add three solid ink-black (#1F1410) rounded chips with warm cream (#FFF9F0) text, cap-height at least 3% of the image height, each with a 2px-stroke cream X or check icon of identical optical size: 'No more musty loofahs', 'No more slimy buildup', and one accent chip in dusty terracotta (#D97B5A) with cream text reading 'Unclogs pores. Softens skin.' Above them, a speech bubble no more than 33% of the frame width, warm cream fill (#FFF9F0, never neutral gray), uniform corner radius, thin 1px warm-gray inner edge instead of a heavy shadow, containing five deep-gold (#C9961E) filled stars in one tight row above the quote 'Shower clean that actually lasts.' in crisp serif italic, cap-height at least 4% of image height, tail pointing at the model's face. Behind the chip stack only, one soft terracotta arc grouping the chips. Warm-toned edges only, no cool gray or blue anywhere in frame edges. No other text.

**Snippet B — "Fixed Blissal formula" (decorated, contrast-corrected — recommended):**
> Take this exact image and add professional marketing overlays, changing nothing underneath. Upper left: a white paper-fill speech bubble, about 33% of the frame width, uniform rounded corners, subtle crisp shadow, containing five deep-gold (#C9961E) filled stars in one tight row, a tiny circular avatar of the model, and the quote 'Best shower scrubber I have ever tried.' in bold serif, cap-height at least 4% of the image height, attributed 'Georgia, verified buyer' in small clean sans-serif, tail pointing toward the model. Below: three white paper-fill rounded chips with bold red (#E53935) X icons and 3–4 word labels in ink text at cap-height ≥3% of image height: 'No more loofah funk', 'No more slimy buildup', 'No more monthly replacing'. Below those, one cream (#FFF6E9) chip with a green (#4CAF50) check reading 'Skin feels amazing.' Replace the decorative circles with one soft terracotta arc behind the chip stack. All overlays inside the center-safe area, warm edges only, every icon stroke identical width, every baseline aligned. No other text.

**Snippet C — "Social-proof-first" (stars-led, single benefit, minimal):**
> Take this exact image and add one overlay only, changing nothing underneath: upper left, a clean white rounded card about 30% of frame width with five deep-gold filled stars on an ink bar, the single line 'Best shower scrubber I have ever tried.' in bold serif at cap-height ≥4% of image height, and 'Georgia, verified buyer' below in small sans-serif — nothing else on the image. Warm edges only. No other text.

*(Snippet C exists because the §2 banner-blindness research says overlays that read as promo stickers get skipped — one restrained proof element is the safest-performing variant. Test B against A/C.)*

## Sources
- Baymard Institute — product image UX research: https://baymard.com/research-articles/ux-product-image-categories · https://baymard.com/research-articles/ensure-sufficient-image-resolution-and-zoom · https://baymard.com/research-articles/current-state-ecommerce-product-page-ux
- Convertibles.dev — gallery A/B case study (+$15.8K/mo): https://convertibles.dev/blogs/case-studies/product-gallery-image-optimization-case-study
- Retouchable.ai — infographic image checklist (type-size floors, 6-image stack): https://retouchable.ai/blog/infographic-product-images-that-convert
- NN/g — banner blindness (on-image text risk): https://www.nngroup.com/articles/banner-blindness-old-and-new-findings/
- Alcove Studio — merchant infographic examples: https://alcove.studio/blogs/call-to-action/infographic-product-images
- Blissal teardown: direct pixel analysis of blissal.com gallery assets (this report §1, §6)
