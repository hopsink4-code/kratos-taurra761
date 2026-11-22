# Taurra live store: UX and craft audit (read-only)

- **Date:** 2026-10-17
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`)
- **Pages:** `https://taurra.store/` (Home) and `/products/silicone-body-scrubber-taurra` (PDP)
- **Viewports:** 1440×804 and 412×915 (Playwright Chromium, mobile run with isMobile + hasTouch)
- **Evidence:** rendered DOM, computed styles, fold and full-page screenshots, Tab-order focus walk, swatch click test, plus the tastemaker scripts listed below. Raw captures are in `/tmp/uxa/` (not in the repo).
- **Law files:** DESIGN.md (Desert Rose) and COMPONENTS.md. **MOTION.md does not exist in the repo**, so the motion tokens come from the COMPONENTS.md header (MICRO 150–250ms, ENTRANCE 400ms/12px, REVEAL stagger 70ms).
- **Caveat:** `audit_motion.py` read the *local* assets (`assets/taurra-motion.js`, `taurra-animated-icons.css`, `base.css`, `taurra-desert*.css`). The DOM, contrast and screenshot evidence is from *live*.

---

## 1. Scores (ux-laws-reviewer, Standard mode)

| Dimension | Home | PDP | Notes |
|---|---|---|---|
| Cognitive Efficiency | 16 | 13 | Home: one clear promise and one CTA. PDP: 18-dot gallery, and 6 benefit icons push the price below the fold on mobile |
| Motor Efficiency | 15 | 12 | Home CTA 50px tall, nav fine. PDP: ATC not in the first mobile viewport, 20px gallery dots, 27×34 sticky stepper |
| Visual Hierarchy | 13 | 12 | Taupe caption text fails AA on both pages. Home H1 is the logo. PDP has a second rose element (SAVE badge) next to the ATC |
| Feedback & Responsiveness | 15 | 12 | PDP opens with Black selected but the Pink image showing. Header focus ring differs from spec |
| Consistency & Familiarity | 13 | 13 | Rating is 4.9 on Home and 4.8 on PDP. Gallery dot ARIA names are wrong |
| **Total** | **72 / 100 (B)** | **62 / 100 (C)** | |

**Review Confidence: High.** Observed: 15 findings. Inferred: 2 (icon-loop attention cost, mobile fold reach). Assumptions: 0.

**WCAG 2.2 snapshot (both pages)**

| Check | Status | Detail |
|---|---|---|
| Color contrast (4.5:1) | ❌ | Taupe `#9E7B6E` text measures 3.12:1 on Sand and 3.41:1 on Surface. Judge.me date 3.79:1, Duo compare price 3.50:1, "COMING SOON" 2.82:1, skip link 2.81:1. Ink-on-rose CTA passes at 5.95:1 |
| Keyboard navigable | ✅ | Skip links present. Tab order header → hero CTA → shade cards is logical |
| Focus indicators visible | ⚠️ | Taurra components use 2px ink, offset 3px (spec). Shrine header links/icons use 2px `rgba(38,36,31,.5)` inset at -2px (3.07:1). The live hero CTA computes to 3px at offset 0 |
| Touch targets ≥ 24px | ⚠️ | PDP mobile gallery dots 20×20 (18 of them). Statsbar/trustbar dots 18×18. Desktop slider arrows 135×9. Search modal close button 17px wide |
| ARIA roles correct | ⚠️ | Gallery dots are all named "Load slide 1 of N" (snippet bug). 12 ticker `<img>` have no `alt` attribute |
| Error messages in text | ✅ | Newsletter and quantity inputs have programmatic labels. Status regions exist (`role=status` ×8 on PDP) |

---

## 2. Top 10 findings (ranked)

| # | Sev | Page | Element (selector) | Law / criterion | Evidence (measured) | Concrete fix |
|---|---|---|---|---|---|---|
| 1 | 🟠 Major | PDP (both) | `input[name=Color]:checked` vs `.product__media-list` first image | Feedback Principle, Mental Model | On load, **Black** is checked but the main image is `final-01-hero` (pink). Clicking Pink keeps the same image; Gray switches to `polish-variant-grey`. So the Black variant has no image of its own | Admin → Products → Polish → Black variant: set the variant image to the black product shot (the same pattern Gray already uses). An alternative is to reorder variants so Pink is first, which makes the default match the hero image. No code change |
| 2 | 🟠 Major | Both | `.rating-stars__label`, `.price-item--regular.main-comapre-price`, `.quantity__label`, `.tsd__badge`, `.ttt__badge`, `.tsd__price-note`, `.tpr__label`, `.tfr__verified`, `s.price-item--regular` | WCAG 1.4.3, Von Restorff | `#9E7B6E` on `#F5E6D8` = **3.12:1**; on `#FBF1E5` = **3.41:1**. These are 13.6–18.4px regular/600 text, so 4.5:1 is required | Text only: `color: rgba(31,20,16,.78)` (renders `#4E423C`, **7.93:1**). This ink tint already exists in the system (`.tpr__text`, icon-bar copy). Keep `#9E7B6E` for borders and `--dr-hair`. **Spec conflict:** DESIGN.md assigns Secondary to "captions", but at caption sizes it can't pass AA. Recommend amending DESIGN.md to say "borders + ≥24px text only" |
| 3 | 🟠 Major | PDP 412 | `.atc-button.main-product-atc`, `sticky-atc` | Fitts's Law, Goal-Gradient, Serial Position | Viewport is 915px. The price sits at y=902 (cut off) and the ATC at **y=1155**. The sticky bar is off-screen at load (top=915). Above them: rating, title, badge, and a 6-icon benefit grid of about 230px | At ≤749px, move the benefit-grid block below `buy_buttons`. You can duplicate it in `templates/product.json` with Shrine's mobile/desktop visibility, keeping the block name under 25 chars, or use CSS `order` on `.product__info-container > *`. Target: price + ATC fully visible above 915px |
| 4 | 🟠 Major | PDP 412 | `button.slider-counter__link--dots` (×18) | WCAG 4.1.2, WCAG 2.5.8, Hick's/Miller's Law | Every dot is 20×20 with a 20px pitch. Each `aria-label` reads "Load slide **1** of {i}" because the arguments are swapped at `snippets/product-media-gallery.liquid:220`. 18 dots carry no useful position information | (a) In `templates/product.json` change `"mobile_pagination": "dots_overlay"` to `"numeric"`. (b) Fix the label: `aria-label="{{ 'sections.slideshow.load_slide' \| t }} {{ i }} {{ 'general.slider.of' \| t }} {{ media_count }}"` |
| 5 | 🟠 Major | Home ↔ PDP | `.hero-pro-rating__text` (Home) vs `.rating-stars__label` (PDP) | Mental Model, Consistency (Jakob's Law) | Home hero says **"4.9/5"**. PDP and Judge.me say **"4.8/5 — 12 reviews"**. The same product shows two different averages, one click apart | No new claim needed: render the hero figure from the same source, `{{ product.metafields.reviews.rating.value.rating \| round: 1 }}` (pass the product into the hero via a product setting), or edit the hero text to 4.8 |
| 6 | 🟡 Minor | Home | `h1.header__heading` > logo `img`; `h2.hero__heading` | Visual Hierarchy (single, meaningful H1) | The H1 is the wordmark image with `alt="taurra wordmark clay traced high resolution"`. The real page headline ("Stays clean. Never smells…") is an H2 | Header section setting `logo_as_h1_on_homepage: false`. At `sections/slideshow-hero.liquid:350` render `h1` when `forloop.first and template.name == 'index'`, otherwise `h2`. Change the logo alt to `Taurra` |
| 7 | 🟡 Minor | Both | `.header__menu-item`, `.header__icon`, `.header__heading-link` `:focus-visible`; `.skip-to-content-link` | WCAG 2.4.7 / 2.4.11, COMPONENTS §11 | Header ring is 2px at 50% alpha, inset -2px (3.07:1, below spec). Live hero CTA is 3px at offset 0. Skip link is bone on `#B98B6F` = **2.81:1** | In `taurra-desert.css`: `.header__menu-item:focus-visible,.header__icon:focus-visible,.header__heading-link:focus-visible{outline:2px solid var(--dr-ink)!important;outline-offset:3px!important;box-shadow:none!important}`. Add `.skip-to-content-link:focus{background:var(--dr-ink)!important}` (16.9:1) |
| 8 | 🟡 Minor | PDP 412 | `sticky-atc quantity-input button` | Fitts's Law, COMPONENTS §2 (40px hit areas) | Minus/plus buttons measure **27×34**. They pass WCAG 2.5.8, but miss the 40px spec and the 44px touch guidance | `@media (max-width:749px){.sticky-atc quantity-input button{min-width:40px;min-height:40px}}`. If the row overflows at 412px, hide the sticky thumbnail ≤420px |
| 9 | 🟡 Minor | PDP | `.price__badge-sale` / `span.nowrap` "SAVE 28%" | DESIGN.md single-accent rule, Von Restorff | Rose `#D97B5A` background sits about 240px above the rose ATC, so two accent fills share one viewport and the ATC's isolation is weakened | Match the hero "NOW ON SALE" badge: `background:var(--dr-ink);color:var(--dr-surface)` (16.9:1). Rose stays reserved for the ATC |
| 10 | 🟡 Minor | Both | `.tai-*` loops (droplet, stopwatch, infinity, truck, scrubber, hook, handwash) | Selective Attention; review-animations Std 1–2; COMPONENTS §5 ("keep static icons") | Up to 6 SVGs loop **infinitely** (2.6–3s) in the icon bar, stat bar and ritual tips. They are never paused off-screen. Reduced-motion *is* handled (`taurra-animated-icons.css:90`) | This conflicts with your commissioned work (84ca00d), so it's your decision. Lowest-cost fix: play 2 cycles on reveal and then rest, e.g. `.tai *{animation-iteration-count:2}` with play-state gated by an `.in` class from the existing reveal, or `animation-play-state:paused` until it enters view. Alternatively, amend COMPONENTS.md §5 |

**Other measured issues (below the top 10):**
- 12 ticker `<img>` (`ticker-*-bold4.png`) have no `alt`. Add `alt=""` plus `aria-hidden="true"` on the duplicated marquee copies.
- Judge.me dates `#7B7B7B` on Surface measure 3.79:1.
- Duo strikethrough `s.taurra-duo__compare` (55% ink) measures 3.50:1. Use 72% ink, which gives 5.84:1.
- `.tug__soon` "COMING SOON" (48% ink) measures 2.82:1.
- The scroll-to-top FAB on mobile PDP sits over the "Shipping & Delivery" accordion `+`.
- Statsbar/trustbar Splide dots are 18×18.

### Positives (🟢)
- **Single CTA per viewport (Von Restorff):** the hero has one rose CTA, and on mobile `initStickyOverlap` hides the buy-box ATC while the sticky bar covers it.
- **CTA contrast:** ink on rose measures 5.95:1 on the hero, ATC, sticky ATC and shades CTA.
- **Reduced motion:** GSAP is never loaded under `prefers-reduced-motion`. The hero pulse, card lifts, shine and icon loops are all disabled.
- **Interaction states (Feedback Principle):** the ATC has a loading state with locked width, a 16px ink spinner, and disabled at 40% opacity, matching COMPONENTS §1.
- **Labels and status:** quantity and newsletter inputs have `<label for>`, and there are 8 `role=status` regions on the PDP.
- **No horizontal overflow** at 412px on either page (scrollWidth = 412).

---

## 3. Tastemaker audit scripts (no generate_palette, no style-lock)

**check_contrast.py** (real DOM pairs):

| Pair | Ratio | Result |
|---|---|---|
| CTA / sticky ATC / SAVE: `#1F1410` on `#D97B5A` | 5.95 | PASS |
| DESIGN.md `on-primary` `#FBF1E5` on `#D97B5A` | 2.71 | FAIL (live correctly uses ink) |
| Taupe captions `#9E7B6E` on `#F5E6D8` | 3.12 | FAIL |
| Taupe kickers `#9E7B6E` on `#FBF1E5` | 3.41 | FAIL |
| Nav pill `#FAF7F2` on `#1F1410` | 16.86 | PASS |
| Ink 78% on Sand (`#4E423C`) | 7.93 | PASS (recommended caption colour) |
| Ink 66% hotspot desc | 5.35 | PASS |
| UGC caption 72% | 5.84 | PASS |
| Duo compare 55% | 3.50 | FAIL |
| COMING SOON 48% | 2.82 | FAIL |
| Judge.me date `#7B7B7B` | 3.79 | FAIL |
| Skip link `#FAF7F2` on `#B98B6F` | 2.81 | FAIL |
| Header focus ring (50% ink) on bone | 3.07 | Passes the 3:1 non-text minimum, but below spec |

**anti_slop_scan.py** (live HTML):
- 7 HIGH missing-alt (ticker): real issue, see above.
- About 30 HIGH em-dash hits: a copy-voice preference rather than a UX/WCAG defect. Many are in customer review quotes. Left to the copy owner.
- MEDIUM emoji: the 🔥 in the PDP "BEST SELLER" badge plus review content.
- `game-changer`: appears inside customer reviews, so don't edit.
- One `href="#"`: Shrine's country disclosure links. These are JS-driven, so it's a false positive.

**audit_motion.py:**
- `ease-in` (`taurra-animated-icons.css:72-74`): falling drops, which is correct gravity physics, so a false positive.
- `ease-in` (`taurra-desert-home.css:118`): actually `ease-in-out` on the hero idle pulse, so a false positive.
- `scale(0)` (`taurra-desert-home.css:73`): a `scaleX(0)` underline grow, so a false positive.
- `box-shadow` transitions (`taurra-desert-home.css:62`, `taurra-desert.css:252`): spec-mandated hover lift, desktop-only. See below.
- Long-duration and transform-origin hits in `base.css`: vendored Shrine baseline, out of scope.

## 4. review-animations + make-interfaces-feel-better (quick)

| Before | After | Why |
|---|---|---|
| `.tai-*` `animation: … infinite` (`taurra-animated-icons.css:6-77`) | Limit to 2 iterations, or play only while in view | Std 2 (frequency): perpetual motion beside the price competes with the decision |
| Card lift `transition: transform 250ms, box-shadow 250ms` (`taurra-desert-home.css:62`, `taurra-desert.css:252`) | Keep the transform. Put the shadow on a `::after` and transition its `opacity` | Std 7: animating box-shadow repaints every frame. Low impact (hover only, desktop) |
| `@media (hover: hover)` gating (`taurra-desert-home.css:61`, `taurra-desert.css:251`) | `@media (hover: hover) and (pointer: fine)` | Std 8: hybrid touch laptops report hover |
| ATC/sticky shine `:hover::before` ungated (`taurra-desert.css:197`) | Wrap in `@media (hover:hover) and (pointer:fine)` | A tap triggers a sticky-hover shine on iOS |
| GSAP `.from()` timelines built at boot (`taurra-motion.js:103-105`) | Optional: `immediateRender:false` on items, or `gsap.set` before first paint | Elements already inside the 88% line can flash visible, then hidden, then fade in at boot. Not observed at load in capture, so not verified |

**Verdict:** **Needs changes (no feel-breaking regressions).**
- Easing is `cubic-bezier(.165,.84,.44,1)` (ease-out-quart) throughout.
- Durations are within spec: 150–250ms for micro, 400ms for reveal, 600ms for the decorative shine.
- Only transform and opacity are animated, apart from the hover shadow.
- Reduced motion is respected.
- Header bg fade is opacity-only. Reveal timelines are once-only and killed on pagehide.
- **Not verified:** 10%-speed frame inspection and the cart drawer open/close timing (the drawer stayed closed during the audit).

---

## 5. Quick wins under 15 minutes
1. **Black variant image:** Admin, assign the black shot to the Black variant (fixes #1). About 2 min.
2. **Gallery pagination:** `templates/product.json` set `"mobile_pagination": "numeric"`. Fix the label at `snippets/product-media-gallery.liquid:220` with `{{ i }} … {{ media_count }}` (#4). About 5 min.
3. **Caption contrast:** one CSS rule in `taurra-desert.css` that sets taupe *text* selectors to `rgba(31,20,16,.78)` (#2). About 10 min.
4. **Header focus ring and skip link:** CSS (#7). About 5 min.
5. **SAVE badge:** switch to ink/bone (#9). 2 min.
6. **Sticky stepper:** 40px min hit area (#8). 3 min.
7. **Hero rating:** align with Judge.me's 4.8 (#5). 2 min (text edit) or 10 min (metafield bind).
8. **Ticker images:** `alt=""` + `aria-hidden="true"`. Logo alt to "Taurra". 5 min.
9. **Duo compare price:** 55% ink to 72% ink (3.50 → 5.84:1). 1 min.

## 6. Do NOT change (intentional, protect from regression)
- **Colour system:** single rose accent, flat matte surfaces, no gradients, no new palette.
- **CTA label:** ink `#1F1410` on rose (5.95:1). Do **not** "fix" it to DESIGN.md's `on-primary #FBF1E5`, which measures 2.71:1 and fails AA. Recommend updating the DESIGN.md token instead.
- **Hero heading face:** DM Sans 700 is a documented choice for photo legibility (`taurra-desert-home.css:110`).
- **Hero entrance:** no entrance animation on hero text or photo (LCP).
- **Hero CTA pulse:** the 5s idle pulse (1.025×) is the one COMPONENTS-sanctioned exception.
- **Reveal motion:** GSAP reveal at 400ms, `power3.out`, 12px rise, 70ms stagger, once, `top 88%`. Never loaded under reduced motion.
- **Icon animations:** `ease-in` on falling drop icons, and the `scaleX(0)` link-underline grow. Both are correct, and the scanners' hits on them are false positives.
- **Desktop hover polish:** card hover lift of -4px with the 0 8px 24px shadow, and the 600ms shine sweep on accent CTAs.
- **Mobile sticky ATC:** it hides the buy-box ATC while overlapping (enforces one accent on screen).
- **Inputs:** borderless, no 3px focus ring (Nadil rule). Accordion Material glyph icons stay unchanged.
- **PDP buy box:** no evidence/trust microcopy stacks under the ATC (removed by request).
- **Copy:** all marketing copy is truth-only and fixed. Customer review text, including "game-changer", is verbatim and stays.
- **Licence token:** `config/settings_data.json` → `animations_type` must never be touched.
