# The Polish PDP: Conversion Audit

Date: 2026-10-27. Read-only audit; no theme files edited, nothing pushed or committed.
PDP: https://taurra.store/en-ca/products/silicone-body-scrubber-taurra

## Method and limits (read first)

- **Revision 2 (API-verified).** An earlier pass today ran with an empty token. This pass used `SHOPIFY_ACCESS_TOKEN` (Admin API 2026-01, read-only GETs) and closed the items previously marked "(verify)".
- Sources: live public page HTML, live theme assets via the Admin API, product, media, inventory and discount data via the API, and the repo at HEAD `a46d5e7`.
- **Live vs repo:** `sections/main-product`, `taurra-orbit`, `taurra-ugc-gallery`, `ugc-marquee` and `taurra-face-reviews` are byte-identical. `templates/product.json` differs only in JSON escaping (`<\/p>` vs `</p>`, `\/`), with no content difference. Repo and live are in sync.
- Not measurable: PageSpeed (quota), real-device behaviour, Judge.me's dataset. Static analysis only, so impact estimates are directional, not forecasts.

### API-verified facts (new in this revision)

| Fact | Result | Consequence |
|---|---|---|
| Total orders in the store (`orders/count`, any status) | **1** | "5,000+ Happy Customers", "BEST SELLER", "4.8/5 - 12 reviews", "MOST POPULAR" and six "Verified" review cards **cannot be true**. See Fix 1. |
| Gallery media | **18 images, 0 videos** (all `IMAGE`) | Confirms the missing-video read. |
| Variant-image mapping | Black -> `polish-variant-black`, Gray -> `polish-variant-grey`, Pink -> `final-01-hero` (position 2). Pink maps to a lifestyle hero, not a packshot, and the gallery's first image `hf_s1` is unmapped | Colour switching jumps to different image types per colour; add a Pink packshot. |
| Alt text | Present and descriptive on all 18 | Good for SEO and accessibility. Keep. |
| Duo product (`the-polish-duo-2-pack`) | status `active` but `published_at` null: not on the online store channel. Variants $37.49 (compare $49.98) | Matches "unpublished". Its $37.49 equals the buy box's Two set; the compare price ($49.98) differs from the buy box's $69.98. Do not publish alongside. |
| Automatic discount "Second Polish 50% off" | **ACTIVE** since 2026-10-17, "Buy 1 get 1 at 50% off", no end date | The buy box's Two-set price is backed. The earlier concern is resolved. Keep `tbb_discount_live` honest if it is ever paused. |
| Other discounts | `NADILTEST`: **ACTIVE, 100% off The Polish**, limit 1 use, 0 used. `IG-EMAIL-Q217IOXN`: 15% off, single customer, 0 used | NADILTEST is a free-product code that is live. Disable it once testing is done. |
| Inventory | 12,484 / 12,203 / 13,285 units, tracked, deny oversell | Stock figures look like placeholder values. Never display them ("only X left" is out of bounds anyway). |

---

## 1. Executive summary: five highest-impact fixes, ranked

**1. Resolve the trust and honesty mismatch in the top third of the page. This is the highest risk and probably the highest impact.**
- The gallery shows "BEST SELLER" and "5,000+ Happy Customers" badges (`templates/product.json`, blocks `bestseller` and `happy_customers`). The rating row says "4.8/5 — 12 reviews".
- The Judge.me widget at the bottom of the same page renders "Be the first to write a review" with **0 reviews**.
- The six review cards are hardcoded fallback cards, tagged "Verified". One is attributed to "Amazon Customer". The card source comment says they "mirror the Judge.me content", yet Judge.me shows zero.
- **Provenance is unclear.** If these are real, verified, collected-from-our-buyers reviews, import or confirm them in Judge.me so the widget matches. If they were imported from another source (a supplier or an Amazon listing), they must not be presented as Taurra customer reviews.
- **API-verified: the store has exactly 1 order in total.** "5,000+ Happy Customers" and "BEST SELLER" are therefore false, not merely unsubstantiated. Same for "4.8/5 - 12 reviews" unless the 12 reviews exist elsewhere and can be proven.
- A paid-traffic visitor sees "5,000+ happy customers", scrolls, and finds "Be the first to write a review". That contradiction costs more trust than the badges earn. It also breaks the "no fake social proof" rule.
- Fix, in order of preference:
  - Remove or replace the two badges with something true (e.g. "30-day money-back guarantee").
  - Make the review count, the star row and Judge.me agree. If real reviews exist, put them in Judge.me. If not, drop the "12 reviews" figure and the six fallback cards.
- Expected impact: protects conversion and the ad account. Meta and Shopify policy risk is real for unsubstantiated claims. This is a ten-minute JSON edit.

**2. Add express checkout (Shop Pay, Apple Pay, Google Pay) and payment icons at the buy box.**
- `show_dynamic_checkout: false` and the live HTML contains no `shopify-payment-button`. The only fast path is the custom "Buy it now" button.
- Meta mobile traffic converts disproportionately on wallet checkout. Shop Pay and Apple Pay remove address and card entry, which is the largest mobile drop-off point.
- Payment icons are also absent from the buy box. Adding them is a small trust cue directly under the ATC.
- The custom buy box keeps the theme form hidden in the DOM. Wallet buttons need to render for the *selected* variant, so this is a **small build, not a toggle**: render `{{ form | payment_button }}` in the Taurra buy box and keep it in sync with the variant and set selection.
- Expected impact: high on mobile.

**3. Fix the dead "See it in action" section. It currently ships six "Coming soon" tiles to paying traffic.**
- `taurra_ugc_gallery` renders six placeholder cards: "Morning routine", "Post-workout", "Evening reset" and so on, each with "Coming soon". It sits mid-page, between reviews and the ritual.
- This reads as a half-built page. It is the single most visible quality problem after the buy box.
- Either hide the section until there are real videos, or fill it with real clips (see the video plan). Hiding is a same-day JSON change.
- Expected impact: moderate. It removes a credibility leak and shortens the scroll to the guarantee.

**4. Put video where the decision is made: the gallery.**
- The gallery has **18 images and zero videos**. The only video on the page (`taurra_orbit`) sits about 60% down the page, after the problem and stats sections.
- Nadil's read that the page feels like it is missing videos is correct. Visitors who never scroll that far never see motion.
- Add a 1:1 or 4:5 "rinse and hang" loop as gallery slide 2 or 3, and a short how-it-works loop. The full plan is in the Video plan section.
- Expected impact: high for a tactile product that is hard to judge from stills. A silicone scrubber's selling points (flex, lather, rinse) are motion properties.

**5. Reconcile contradictory claims and the shipping widget.**
- The delivery widget says "Delivered [start_date] - [end_date]" with `min_days 10`, `max_days 12`. The Shipping accordion says transit is 8–15 business days to the US and 10–20 to Canada. The stats bar says "1-3 Days processing". The problem section says "60S to rinse" while the stats bar says "30 Sec". The guarantee banner promises "Cleaner skin in 30 days".
- The raw HTML contains literal `[start_date]` placeholder text. It is filled client-side. If the JS fails or is slow, visitors see raw tokens, and the dates can understate the real window.
- Pick one set of numbers and use it everywhere. Shipping honesty drives chargebacks, refunds and "where is my order" tickets, and it is a common trust-killer for slow-shipping DTC stores.
- Also: "Cleaner skin in 30 days" is an outcome claim the product page does not otherwise support. Reword to the guarantee itself ("30-day money-back guarantee, no questions asked").

---

## 2. Section-by-section findings

Template order (live and repo): `main` (gallery + buy box) → `ugc_marquee` → `taurra_problem` → `taurra_statsbar` → `taurra_orbit` → `taurra_face_reviews` → `taurra_ugc_gallery` → `taurra_ritual` → `taurra_cmp_pro` → `taurra_moneyback` → `judgeme_reviews` → footer.
`taurra_hotspot` and `related-products` are **disabled** in the template. `promo-popup` and `global-music-player` render empty sections on the PDP.

| Section | Verdict | Fix |
|---|---|---|
| Gallery (`main` media) | 18 images, no video. Contains good packshots and lifestyle, but the first slide is `hf_s1` and there is no scale or in-hand shot identified. Mobile uses numeric pagination ("1 / 18") with no thumbnails. 18 is too many to swipe through; most shoppers stop at 3–5. | Reorder: hero, in-use lifestyle, **video**, scale-in-hand, three colors together, then detail shots. Cut or hide the near-duplicate variant packshots from the default view. Add a short video at slot 2 or 3. |
| Gallery badges | "BEST SELLER" and "5,000+ Happy Customers" are unsubstantiated. | Remove or replace with true claims (see Fix 1). |
| Rating row | "4.8/5 — 12 reviews" conflicts with Judge.me's 0 reviews. | Make it match the real review source, or remove. |
| Title and bullets | Clear and concise. Three bullets repeat the benefit grid directly below them. | Keep the bullets. Drop one of the benefit grids. The theme renders the grid **three times** in the DOM (`benefit_grid`, `benefit_grid_mobile`, and the buy box's own `tbb__foot`). Show one per breakpoint. |
| Price row | Clear. $24.99 with $34.99 struck and "SAVE 28%". This is good. | Keep. Do not restyle. |
| Set selector ("Choose your set") | One vs Two, with "MOST POPULAR" on Two and "Second one 50% off". Clear, and a real mix-and-match offer. **Colors for Two use a separate pair of pickers.** | Keep. "MOST POPULAR" is itself an unsupported claim on a store with no sales history; rename to "BEST VALUE" (true by arithmetic). |
| Color picker | Swatches work, with a text label. Fine. | Keep. Confirm the swatch changes the gallery image (verify; a `verify_variant_media.md` exists in the repo). |
| ATC and Buy it now | Two buttons of similar weight. ATC is primary. | Keep ATC as the single primary. Make "Buy it now" visually secondary, or replace it with the wallet buttons from Fix 2. |
| Guarantee line | "30-Day Money-Back Guarantee — Try It, Love It or Return It." sits directly under the buttons. Good placement. | Keep. Add a link to returns policy. |
| Shipping line | "Free shipping on every order." small, plain text under the guarantee. | Raise visibility; see Offer. |
| Payment icons | Absent. | Add under the buy box. |
| Delivery widget | Raw `[start_date]` tokens in HTML; dates 10–12 days vs 8–15 and 10–20 in copy; "inverse" scheme block. | Align the numbers (Fix 5). Consider hiding the widget until the JS has filled it. |
| Sticky ATC | Configured, `display_when: after_scroll`, with image, price and variant picker on desktop; image and price on mobile. The Taurra buy box repoints the theme's sticky bar at its own ATC. `stars_label` still reads "(xxxx Reviews)" but `rating_stars` are off, so it is not shown. | Keep. Remove the placeholder string. Verify on a real phone that the bar appears after the buy box and that the bar's ATC uses the current set and colors (verify). |
| Accordions (Details / How To / Material & Care / Shipping) | Useful and honest. Content is good, closed by default. Details repeats the bullets. | Keep. Open "Shipping & Delivery" by default, or move its key line into the buy box. Merge "Details" and "Material & Care". |
| `ugc_marquee` | Auto-drifting strip right after the buy box. Images are named `ugc-01-bralette-arm.jpg` and so on, but the source of the images is not documented. If they are generated or stock imagery, labelling them "UGC" or showing them as customers is misleading. | Confirm the provenance. If generated, caption them as illustrative, or replace with real photos. Heading "In the shower, every day" is fine. Its position (directly under the buy box, before any explanation) pushes the problem story down; it works better lower, as texture, or as a gallery supplement. |
| `taurra_problem` | "Your loofah is alive." Strong hook and on-brand copy. Three stats: 0 pores, 100% premium silicone, 60S to rinse. | Keep. Change "60S" to match the 30 Sec on the stats bar. |
| `taurra_statsbar` | Four icon stats directly after the problem section. Overlaps the problem stats and the buy-box benefit grid (anti-mold, rinse, years). Also includes "1-3 Days processing", which belongs in shipping, not benefits. | **Dead weight and duplicative.** Cut it, or merge it into the problem section. This is the strongest candidate for removal. |
| `taurra_orbit` | The one video: a 1:1 turning-on-a-pedestal clip with four feature callouts that highlight with playback time. Well built. A visual product explainer rather than a demo. | Keep. Do not add overlay dots (the code deliberately has none). Placed too low to carry the page; see the video plan. Same file serves both mobile and desktop (the `max-width: 749px` source is identical), so mobile downloads the full asset. Encode a smaller mobile file. |
| `taurra_face_reviews` | Six hardcoded cards with portrait avatars labeled "Verified". Avatar photos (`taurra-reviewer-N.jpg`) may not be of the real reviewers. | **Highest honesty risk on the page.** Confirm each review is real, from a real buyer, and that the avatar is that person or removed. Otherwise remove the section. |
| `taurra_ugc_gallery` | Six "Coming soon" placeholders. | Hide until filled (see Fix 3). |
| `taurra_ritual` | Three steps (Wet, Glide, Rinse) plus three tips. Overlaps the How To Use accordion and the video opportunity. | Keep, but convert to the how-it-works video (see the video plan). Remove the accordion duplicate. |
| `taurra_cmp_pro` | Comparison table vs loofah, plastic pouf, washcloth. Strong for a considered purchase. Claims such as "No microplastic shedding" and "Partial" ratings need to be defensible. | Keep. Review each cell against what we can substantiate. Table on mobile should scroll or stack cleanly (verify on device). |
| `taurra_moneyback` | "Cleaner Skin In 30 Days Or Your Money Back" with a SHOP NOW button. Duplicates the guarantee line, but it is the right place to close. | Reword the headline to drop the skin-outcome promise. Keep the CTA. |
| `judgeme_reviews` | Renders "0 reviews, be the first to write a review" with five empty 0% bars. **This is the section that contradicts the rest of the page.** | Hide until real reviews exist, or make the page consistent with it. |
| `related-products` | Disabled. | Correct for a single-SKU store. |
| `taurra_hotspot` | Disabled. | Leave disabled until there is a photo worth annotating. |
| Footer divider and footer | Not audited in depth. | n/a |

---

## 3. Missing sections, ranked by conversion impact

1. **Express checkout wallet buttons and payment icons** (not a section; part of the buy box). Highest impact on mobile.
2. **Gallery video(s) and a short in-page how-it-works video.** See the video plan.
3. **Real reviews with real photos** (a Judge.me request flow: post-purchase email, photo reviews). The page has no verifiable social proof today. Needs real customers and time. No shortcut that stays honest.
4. **FAQ section.** Only partly covered by accordions. The top objections are: does it scratch or hurt, how do I clean it, does it really not get moldy, how long does it last, where does it ship from, how long is delivery, what if it doesn't work. Put these in one block just before the guarantee. Content is all already on the site.
5. **Volume offer visibility.** The 2-for-1.5 deal exists inside the buy box but is not echoed anywhere else on the page. A one-line mention in the guarantee banner or below the comparison would help.
6. **Shipping and returns summary near the buy box**, in one place, with consistent numbers.
7. **Size and scale reference** ("palm-sized, X cm"). The Details accordion says "palm-sized" only. Add real dimensions and an in-hand photo.
8. **Care instructions** exist (Material & Care) but are buried. Fine as is.
9. **Subscription or replace-every-N-months offer.** Skip. A scrubber lasts years by the page's own claim; a subscription contradicts the product story.
10. **Press or "as seen in" bar.** Skip until real placements exist.

---

## 4. Video plan

All videos are 100% real or clearly-labeled brand footage. No fake customer testimonials.
Format notes: H.264 MP4, muted, looping, `playsinline`. Poster frame on every one. `preload="none"` or `metadata`, matching `taurra_orbit`. Respect `prefers-reduced-motion` by showing the poster only. Soft reveals only per MOTION.md.

| # | Video | Purpose | Placement | Length / aspect |
|---|---|---|---|---|
| 1 | **Rinse and hang loop** (tap on, scrub, rinse, hang on hook) | Answers "is it really easy to clean" and "does it stay dry" in one loop. The core differentiator versus a loofah. | **Gallery slide 2 or 3** | 6–8 s loop, 1:1 or 4:5 to match the gallery |
| 2 | **Lather and scrub close-up** (macro of bristles working suds on skin) | Shows texture, flexibility and gentleness. The thing a still cannot show. | Gallery slide 4 to 5 | 5–6 s loop, 1:1 |
| 3 | **Flex and squeeze demo** (hand bending the silicone) | Communicates "soft, premium, not a hard plastic brush". | Gallery or the problem section | 3–4 s loop, 1:1 |
| 4 | **How-it-works, three steps** (Wet, Glide, Rinse, matching the ritual copy) | Replaces the static ritual section with motion. | `taurra_ritual` section | 12–15 s, 16:9 desktop and 9:16 mobile, or a single 1:1 |
| 5 | **Loofah vs Polish mold race** (existing concept; `mold_race_*_spec.md` in repo) | Dramatises the comparison. **Must be clearly labeled as an illustration, not a lab test, unless it is one.** Any claim must be substantiated. | `taurra_cmp_pro`, above the table | 10–15 s, 16:9 or 1:1 |
| 6 | **Three colors together / color story** | Helps choice of color, which reduces variant hesitation. | Gallery, near the color picker | 4–5 s loop, 1:1 |
| 7 | **Real customer clips** (UGC) | Fills the "See it in action" section honestly. Only footage from real buyers, with their permission. Until it exists, the section should be hidden. | `taurra_ugc_gallery` | 8–15 s each, 9:16 (the section is built for portrait tiles) |
| 8 | **Review-style video slot** (customer talking to camera) | Strongest social proof format. Same real-content rule: no actors posing as customers, no scripts presented as reviews. | Beside or above the review cards once available | 15–30 s, 9:16 |
| 9 | **Orbit (existing)** | Keep. | `taurra_orbit` | Existing, 1:1 |

Technical note: the gallery is configured with `video_player: play_btn`, `enable_video_looping: false`, no pause button and no timeline. For short silent loops, switch to autoplay-looping behavior in the gallery settings (a settings change, no code) once video exists. Check that the theme's autoplay obeys reduced motion (verify).

---

## 5. Interactivity and engagement

- **Gallery zoom:** `product-image-zoom.js` loads. Confirm tap-to-zoom works on mobile (verify).
- **Color swatches** and the set selector are interactive and clear. Good.
- **Hover states:** nothing notable beyond the theme defaults. Not a priority for a mobile-first paid audience.
- **Hotspots:** the `taurra-hotspot` section is built but disabled. Keep it off until there is a real macro photo to annotate; the orbit section already covers feature callouts.
- **Expandable content:** four accordions are closed by default. Open the Shipping one by default (see above).
- **Static things that could move:** the ritual steps (video), and the comparison table (animate rows in softly).
- **Motion rules:** soft reveals only, CSS-first, `prefers-reduced-motion`. The marquee already degrades to a scroll row under reduced motion. Good.
- **Do not add** autoplaying sound, popups, exit-intent, countdown timers or scroll-jacking. `global-music-player` renders an empty section on the PDP; confirm it stays inert.

---

## 6. Mobile experience

Derived from markup and settings, not from a device test. Verify on a real phone.

- **Fold:** gallery first (padding 0, full width), then the badges, rating, title, bullets, benefit grid, price, set selector, colors, ATC. The ATC is likely **below the fold** on most phones. That is why the sticky bar matters. The repo history shows the ATC-above-fold overrides were tried and reverted at Nadil's preference (commit `61e0880`). Do not reopen that.
- **Order after the buy box:** marquee, problem, stats, orbit, reviews, placeholders, ritual, comparison, guarantee, Judge.me. The marquee between the buy box and the problem story delays the pitch. Moving it lower is a template reorder, but this was a recent deliberate change (`66e3d16`), so raise it with Nadil rather than assume.
- **Gallery swipe:** `mobile_pagination: numeric`, thumbnails hidden, arrows on sides. With 18 slides, "1 / 18" signals a long haul. Cut the slide count and consider dots for 6 or fewer.
- **Thumb reach:** the buy buttons sit in the natural thumb zone mid-screen. The sticky bar should hold the primary action at the bottom. Confirm it does not overlap the scroll-to-top button, which is bottom-right (verify).
- **Benefit grid** renders separately for mobile and desktop. Make sure only one is visible, since both are in the DOM.
- **Comparison table:** verify horizontal scroll or stacking on narrow screens.

---

## 7. Speed and technical (static analysis)

- **Document size:** 624 KB HTML, with about 75 KB inline CSS and about 137 KB inline JS. The main section alone is about 267 KB of markup, largely because the 18 gallery images are rendered **three times** each (main slide, thumbnail, and modal/zoom copy at 416 px, 1946 px and 2048 px). That inflates the DOM, though only the first image loads eagerly.
- **LCP candidate:** `hf_s1.png` is `fetchpriority="high"` and eager, which is correct. The source file is a PNG; Shopify's CDN will serve WebP/AVIF by content negotiation, but the master files are large, so check transferred sizes in DevTools (verify).
- **`fetchpriority` hygiene:** the HTML shows `fetchpriority="high"` appears on lazy gallery images too (every slide carries the attribute; the first is eager, the others are lazy with `fetchpriority` set). Mixed signals can pull bandwidth toward slides that aren't visible. Set `high` only on the first image (verify the markup per slide).
- **Render blocking:**
  - Several stylesheets load in the body or as normal `<link rel="stylesheet">` (`taurra-desert.css`, `taurra-animated-icons.css` twice, `taurra-buybox.css`, `taurra-marquee.css`). `taurra-animated-icons.css` is linked twice. Deduplicate.
  - Google Fonts Material Symbols is a render-blocking stylesheet from a third-party origin, in the head. Preload or subset it, or move icons inline (the team has been moving to inline SVG already).
  - `js.shrinetheme.com/.../main.js` (Shrine licence/runtime) is `defer`. Fine.
  - Judge.me loads CSS and a loader on a page whose widget is empty. Minor.
- **Layout shift:** images have width and height attributes, which is good. Risk points: the delivery widget (placeholders replaced by JS), the buy box (the `html.tbb-on` class hides the theme blocks only after JS runs, so the theme's own price, picker and buttons can **flash before being hidden**), and the sticky bar. Set the class server-side or in the head, and reserve the height of the buy box.
- **Video:** orbit video is `preload="none"` with a poster (about 55 KB). Good. Mobile and desktop use the same MP4. Provide a smaller mobile encode.
- **Marquee:** 8 images ×2 sets, 300×400, JPGs, first two eager. Cheap. Fine.
- **Third-party:** `flagcdn.com` loads three small flag images, for the country selector. Negligible.

---

## 8. Offer

- **Current structure:** single SKU at $24.99 (compare $34.99, SAVE 28%). Inside the buy box a "Two scrubbers, second one 50% off" set at $37.49 versus $69.98 "compare" total, mix-and-match colors. Free shipping on all orders, no threshold.
- **Duo product:** `the-polish-duo-2-pack` exists but is unpublished. The `taurra-duo-bundle` snippet renders nothing for it today (confirmed: no `taurra-duo` markup in the live HTML). **Do not publish it as well.** The buy box already sells a two-pack with the same logic through an automatic discount. Showing both gives two competing two-packs with different prices. The automatic discount "Second Polish 50% off" is **verified ACTIVE** (since 2026-10-17, no end date). `tbb_discount_live` is hard-set to `true`, so if the discount is ever paused the page makes a false price claim; tie them together.
- **Compare-at framing:** the "$34.99" compare price and "SAVE 28%" need to reflect a price the product was genuinely sold at, or the page should not show a compare price. Confirm this is defensible. The Two-set "$69.98" is simply 2 × $34.99 and carries the same caveat.
- **"MOST POPULAR" tag on the 2-pack** is not supported by sales data. Use "BEST VALUE".
- **Free shipping visibility:** currently small plain text under the guarantee, plus "Ships free" in the stats bar and the accordion. Because shipping is free with no threshold, this is the strongest friction-remover and deserves more weight. Show a short line with an icon directly under the price ("Free shipping on every order") and keep one in the sticky bar.
- **Volume offers beyond two:** not warranted for a $25 single product. Skip.
- **Cross-sell:** nothing to cross-sell yet (planned SKUs: Grip, Pool, Sheen, Dune, Reel). Keep `related-products` disabled until a second SKU is live.

---

## 9. Quick wins, bigger builds, content needs

### Quick wins (same day, CSS or JSON only)
1. Remove the "BEST SELLER" and "5,000+ Happy Customers" blocks or replace them with true statements (JSON).
2. Make the rating row, review cards and Judge.me agree, or hide the unsupported pieces (JSON: `disabled` on `taurra_face_reviews` and `judgeme_reviews` until real reviews exist).
3. Disable `taurra_ugc_gallery` until real clips exist (JSON `disabled: true`).
4. Disable or merge `taurra_statsbar` (JSON).
5. Align the delivery, shipping and processing numbers across the widget, accordion, stats and FAQ (JSON copy).
6. Change "60S" to "30 Sec" in the problem section; reword the guarantee headline to drop the outcome claim.
7. Rename "MOST POPULAR" to "BEST VALUE" (Liquid string in the buy box snippet; a one-line change but needs a spec).
8. Open the Shipping accordion by default; remove the "(xxxx Reviews)" placeholder.
9. Cut the gallery to the strongest 8–10 images in the order given above (media order is set in the product, not the theme, so this needs Admin or the product page).
10. Remove the duplicate `taurra-animated-icons.css` link.

### Bigger builds (need a spec, since theme code changes route through Claude Code)
1. Express checkout (Shop Pay, Apple Pay, Google Pay) rendered in the Taurra buy box and kept in sync with the selected set, plus a payment icons row.
2. Gallery video support: confirm the theme's gallery plays product-level videos with autoplay-loop on mobile, and make the first-slide ordering robust.
3. FAQ section (new section, Desert Rose styling, accessible accordion).
4. Buy box: stop the flash of hidden theme blocks (set `tbb-on` early) and render only one benefit grid per breakpoint.
5. Smaller mobile encode for the orbit video and a different source per breakpoint.
6. Preload or inline the Material Symbols icons.
7. Ritual section rebuilt around the how-it-works video.
8. Review collection: Judge.me post-purchase request flow with photo reviews.

### Content we must generate or collect
- Rinse and hang loop, lather close-up, flex demo, three-color story (videos 1, 2, 3, 6).
- How-it-works video (4) and, if wanted, the labeled mold-race illustration (5).
- Scale shot: the scrubber in a hand, with real dimensions measured from the product.
- **Real customer photos, videos and reviews** (7, 8). Seed by sending the product to real early buyers and asking for honest feedback with permission to use it.
- Provenance documentation for the six current review cards and the eight marquee images.

---

## 10. What NOT to do

- **No fake or borrowed social proof.** No invented review counts, star averages, "sold" figures, customer photos or testimonials. If the current reviews cannot be shown to be real Taurra customers, take them down.
- **No urgency tactics:** no countdown timers, "only X left", fake stock bars, "X people are viewing", or exit-intent popups. `promo-popup` should stay empty.
- **No free-shipping threshold or "spend $X" banners.** Shipping is free on every order; say so plainly.
- **Do not reopen the mobile ATC-above-fold overrides** (reverted in `61e0880` at Nadil's preference).
- **Do not publish the Duo product** as a second two-pack alongside the buy box's 2-for-1.5 set.
- **Protect what works:** the buy-box layout and set selector, the price row, the guarantee line under ATC, the problem hook "Your loofah is alive.", the comparison table, the orbit section (do not add overlay dots), and the quiet-premium voice with no exclamation marks.
- **Desert Rose is law.** No new palettes, fonts or gradients. The Judge.me and set-selector blocks still carry leftover purple values (`#6d388b`, `#a16ac0`, `#f2eaf6`) in `templates/product.json`. They are hidden by the Taurra buy box today, but they would show if the theme blocks are ever re-exposed (e.g. a JS failure). Clean them up in the same pass as the buy box work.
- **Shrine quirks:** badge blocks absolute-positioned only; scheme tokens unless `*_scheme=custom-solid`; margins in steps of 3; block names at most 25 characters. Never touch `settings_data.json` → `current.animations_type`.
- **No outcome claims** such as "cleaner skin in 30 days" or medical-adjacent claims (the Details accordion lists "eczema, keratosis pilaris and bacne"; review that for substantiation). Stick to what the product does: non-porous, rinses clean, hangs to dry.
- **No sound autoplay**, and no new popups or overlays.

---

## 11. Open questions for Nadil

1. Where did the six review cards, the "12 reviews / 4.8" figure and the "5,000+ Happy Customers" claim come from? Are any of them from real Taurra orders?
2. Are the eight marquee images and the six reviewer avatars real customers, or generated or stock imagery?
3. Is the "Second Polish 50% off" automatic discount active in Shopify right now?
4. Was $34.99 ever the selling price, or is it a reference price only?
5. What are the real delivery windows (US vs Canada) so every instance of the shipping copy can be made consistent?
6. Disable the live `NADILTEST` 100%-off code when testing is finished.
7. Add a Pink packshot so the Pink variant image matches Black and Gray.
