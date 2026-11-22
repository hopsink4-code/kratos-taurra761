# Testimonial spotlight section — research report

Status: COMPLETE. Sections 1-10 written; four research tracks run as parallel sonnet subagents
(competitor scan, underline/WCAG, repo claims audit, real-quote copy), with a single writer to this file.
Key citations from the subagents were re-opened and confirmed before being written down.
Date: 2026-11-17. Research only — no Liquid/CSS/JS written, no theme files touched, nothing committed.

Scope: a single-testimonial "spotlight" section for The Polish PDP/homepage, built from the
reference's structural ingredients (promo banner + heading with one underlined word + one
quote + star row). The reference's before/after photo comparison is OUT OF SCOPE per Nadil and
is not replaced by any other image.

## Summary — five findings that shape the proposals

1. **Rose on sandstone fails the contrast check.** `tertiary` #D97B5A as an underline measures 2.48:1 on
   `neutral` and 2.71:1 on `surface` — under 3:1. It passes only on ink (5.95:1). Section 1.
2. **There is no true popularity claim for the banner.** "5K+ happy customers" and "BEST SELLER" are
   contradicted by the repo's own API-verified audit (one order in total, 2026-10-27). The true,
   already-stated facts are the 30-day guarantee and free shipping. Section 3.
3. **Three real quotes qualify** — Y. Edwards, Sophie, Brad — as whole-sentence excerpts about the tool,
   with name-only attribution. No age, no "Verified". Section 2.
4. **The reference's italic serif quote cannot be reproduced honestly:** Libre Caslon Display has no
   italic. The quote is set in roman. Section 5.5.
5. **The exact pattern is rare.** No brand scanned shows one static customer quote with stars; all use
   carousels or card rows. The minimum of four clean examples asked for in the brief was not met — four
   partial matches and one from earlier research are reported as such. Section 6.

**Top pick: Proposal A, "Offer-backed spotlight"** (section 8.1) — recommendation in section 9, open
questions in section 10.

---

## 1. Accent-underline contrast — the real math (brief point 5)

Computed in this session with the WCAG 2.x relative-luminance formula
(`L = 0.2126 R + 0.7152 G + 0.0722 B` on linearised sRGB channels; ratio `(L1 + 0.05) / (L2 + 0.05)`;
formula source: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance and
https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio). Hex values are from `DESIGN.md` lines 6-11.

| Stroke colour | on `neutral` #F5E6D8 (sandstone, page) | on `surface` #FBF1E5 (card) | on white | on `primary` #1F1410 (ink) |
|---|---|---|---|---|
| `tertiary` rose #D97B5A | **2.48:1 — FAILS 3:1** | **2.71:1 — FAILS 3:1** | 3.03:1 | 5.95:1 passes |
| `--tvid-rose-text` #C86848 (already live in `sections/taurra-video-stories.liquid:18`) | 3.11:1 passes (thin margin) | 3.40:1 passes | 3.80:1 | 4.74:1 passes |
| `secondary` #9E7B6E | 3.12:1 passes | 3.41:1 passes | 3.81:1 | 4.73:1 |
| `primary` ink #1F1410 | 14.75:1 | 16.14:1 | 18.01:1 | — |
| Gold stars #E5A84B (current page stars) | 1.71:1 fails | 1.88:1 fails | 2.09:1 fails | 8.61:1 passes |

Cross-checks against figures already recorded in the repo: `DESIGN.md:59` gives ink-on-rose 5.95:1 and
`DESIGN.md:58` gives secondary-on-Sand 3.12:1 — both reproduce exactly, so the method matches the
house numbers. `what_customers_say_research.md:237-238` gives rose-on-surface 2.71, #C86848-on-surface
3.40 and gold-on-surface 1.88 — all reproduce.

**Result: the brief's assumption does not hold. Dusty-rose #D97B5A as an underline on sandstone
measures 2.48:1 and does NOT meet the 3:1 non-text threshold** (it would need a luminance of 0.2365 or
lower on sandstone; rose is 0.2966). It also misses on the lighter `surface` token (2.71:1).

**The reference's light blue-grey has no Taurra equivalent.** `DESIGN.md` defines exactly two light
grounds: `neutral` #F5E6D8 (page foundation) and `surface` #FBF1E5 (card ground). The stand-in for the
reference's tinted band is therefore `surface` on a `neutral` page (or the reverse) — the two differ by
only 1.09:1, so the "band" reads as a quiet tonal shift, not a coloured panel. For scale: an
illustrative light blue-grey of #E9EEF2 (my estimate — the reference hex was not supplied) would put
rose at 2.59:1, so Taurra's rose would fail on a ground like that too. The reference's own accent
colour was not supplied, so I make no claim about whether the reference passes. No blue is proposed anywhere in this report.

What this means for the design (whether 3:1 is strictly *required* for a purely decorative stroke is
settled in section 3 from the WCAG text; the options below hold either way):

1. **Rose stroke on an ink ground** — 5.95:1, passes outright. Only possible if the heading sits on an
   `primary` ink band.
2. **Darker text-rose #C86848 stroke on sandstone/surface** — 3.11 / 3.40:1, passes. This hex is already
   live on the page but is NOT a `DESIGN.md` token (flagged as an open question).
3. **Rose #D97B5A stroke on sandstone, declared pure decoration** — 2.48:1; relies on the WCAG
   decoration exemption and on the heading being fully understandable without the stroke.
4. **Ink stroke** — 14.75:1, passes everywhere, spends no accent at all.

---

## 2. Our review data and the candidate quotes (track 3 — real data only)

Source: `/Users/nadilperera/Taurra/Products/judgeme-import.csv`, parsed with Python's `csv` module by the
copy subagent and re-parsed by me to confirm. 13 physical lines: header on line 1, one record per line
on lines 2-13 (so "CSV line N" below is exact). Columns: `product_handle, rating, review_title,
review_body, reviewer_name, review_date, pictureURLs`.

### 2.1 What the file actually contains

- 12 reviews. Ten 5-star, one 4-star (Mayco, line 4), one 3-star (Jack Harvey, line 8). Sum 57, mean
  **4.75** (displays as 4.8).
- Dates run 2023-03-01 to 2026-09-16. Ten predate the product's store creation on 2026-09-13
  (`what_customers_say_research.md:13`); "Amazon Customer" (line 5) is dated that same day; only Brad
  (line 3, 2026-09-16) is later.
- No review mentions "back", "acne" or any transformation. No reviewer states an age, location or
  profession. None of the 12 bodies contains an exclamation mark (two titles do).
- Names exactly as given: `W.S`, `Brad`, `Mayco`, `Amazon Customer`, `Videogamefan`, `G. M.`,
  `Jack Harvey`, `Y. Edwards`, `Sascha T.`, `Rocky Tkalcic`, `Joshua`, `Sophie`.
- "Verbatim" in this report means verbatim to the CSV. The bodies look tidied relative to their titles
  (`what_customers_say_research.md:14`), and the original source text is not on disk, so no proposal
  uses "word for word", "unedited" or "in their own words".

### 2.2 Reviews ruled out for a spotlight, and why

| CSV line | Reviewer | Reason it is not spotlighted |
|---|---|---|
| 2 | W.S | Contains a skin-result sentence ("My skin feels smoother after a week of use."), and its first sentence is ALREADY the headline quote of `taurra_face_reviews` (`templates/product.json:1076`). |
| 4 | Mayco | Skin-result sentence ("My skin texture is noticeably better after two weeks."); title says "skin care". |
| 5 | Amazon Customer | The name is a marketplace placeholder, not a person — as the single attribution on a spotlight it advertises another retailer. Body also makes a comparative hygiene claim ("way more hygienic than a pouf"). The copy subagent ranked this first; I overrule that for these two reasons. |
| 6 | Videogamefan | "Your body will thank you." reads as a result claim; username attribution. |
| 7 | G. M. | "no bacteria buildup" — objective hygiene claim, already barred as a pull-quote (`what_customers_say_research.md:198`). |
| 8 | Jack Harvey | The 3-star. Belongs in the full set, not a spotlight. |
| 11 | Rocky Tkalcic | Opens with a skin result ("Noticeably smoother skin after the first week."). |
| 12 | Joshua | Too generic to carry a section. |

### 2.3 The three candidates (ranked)

All three are whole-sentence excerpts with no word changed. The only typesetting change proposed is
rendering the CSV's straight apostrophes as typographic ones, which alters no wording.

**Q1 — Y. Edwards, CSV line 9, 5 stars, 2026-08-22**
- Display text: "Feels great, cleans easily, and the quality is obvious the moment you pick it up." (15 words, 81 characters)
- Full body: "Buy it. Simple as that. Feels great, cleans easily, and the quality is obvious the moment you pick it up."
- Cut: the first two sentences ("Buy it. Simple as that."). The kept sentence is the review's entire
  substantive content; the cut removes only the reviewer's sales instruction, so the excerpt understates
  rather than overstates their enthusiasm.
- Why it ranks first: it is about touch, cleaning and build (the tool, not skin); it is short enough to
  set at display size on a 412px screen; no superlative, no comparison, no hygiene claim.
- Risk: "Feels great" is unspecific. Low.

**Q2 — Sophie, CSV line 13, 5 stars, 2026-08-16**
- Display text: "Survived a month of daily showers with zero wear. The silicone is thick and the texture hasn't softened at all." (20 words)
- Full body: "5/5 durable product. Survived a month of daily showers with zero wear. The silicone is thick and the texture hasn't softened at all. Will buy again as a gift."
- Cut: sentence 1 (a title echo that restates the rating) and sentence 4 (gifting intention). Neither
  qualifies the kept sentences.
- Why: the most concrete, time-bounded statement in the file, about durability only.
- Risk: "zero wear" is a durability statement the reader may take as the brand's; it is bounded by
  "a month". The review date is four weeks before the product existed in the store, so no label may
  imply a store purchase.

**Q3 — Brad, CSV line 3, 5 stars, 2026-09-16**
- Display text: "The silicone feels premium, the bristles are firm but not scratchy, and it doesn't get that gross slimy feeling like my old loofah did." (24 words)
- Full body: "Honestly a really solid scrubber. The silicone feels premium, the bristles are firm but not scratchy, and it doesn't get that gross slimy feeling like my old loofah did. Highly recommend."
- Cut: sentence 1 and sentence 3 (general praise).
- Why: the only review dated after the product's store creation, and the most distinctive voice.
- Risk: "gross slimy" is a register below quiet-premium; "premium" echoes the brand's own vocabulary; at 24
  words it needs a smaller quote size on mobile than Q1.

Honourable mention, not ranked: Sascha T., CSV line 10 — "A bit pricey compared to a basic loofah, but
the quality is clearly better." A quote that concedes the price is credible precisely because it is not
flattering, but leading a spotlight with "pricey" is Nadil's call, not mine.

### 2.4 Duplication on the PDP — a finding that affects placement

Every one of the 12 reviews is already printed in full on the PDP in `taurra_face_reviews`
(`templates/product.json:1086-1217`), and that section already opens with a spotlighted pull-quote with a
highlighted phrase: `headline_quote` "Switched from a loofah and I'm never going back." with
`headline_highlight` "never going back" and attribution "W.S · five stars · switched from a loofah"
(`templates/product.json:1076-1078`). So:

- On the PDP, a new spotlight necessarily repeats a review shown again lower down, and it is the second
  "one big quote with an accented phrase" on the same page.
- On the homepage it would not duplicate anything from the CSV — `templates/index.json` uses none of the
  12 reviews.

Placement is therefore an open question for Nadil (see the end of this report).

### 2.5 Attribution options

| Option | Q1 | Q2 | Q3 | What it implies |
|---|---|---|---|---|
| (a) Name only, exactly as in the CSV | `Y. Edwards` | `Sophie` | `Brad` | Nothing beyond the name. Safest. |
| (b) Name + rating in words (the rating is a real CSV field) | `Y. Edwards · five stars` | `Sophie · five stars` | `Brad · five stars` | Matches the live convention at `templates/product.json:1078`. Redundant if a star row sits directly below. |
| (c) Name + a detail the reviewer states | none available — the body states no detail beyond the quote | `Sophie · a month of daily showers` (the reviewer's words: "Survived a month of daily showers") | `Brad · had a loofah before` (the review says "my old loofah") | Adds context but, for Q2, repeats the quote itself. |
| (d) Name + real month and year | `Y. Edwards · August 2026` | `Sophie · August 2026` | `Brad · September 2026` | True, but two of the three dates precede the product's store listing and invite the question. |

Labels that must NOT appear with any of these: "Verified buyer", "Verified", "Verified customer", "Real
customer", an age, a city, or a check-icon badge. Note `COMPONENTS.md:50` specifies a "| Verified" badge
on review cards — that spec line cannot be applied to this section with the current data.

---

## 3. Promo banner — which true, already-stated claims exist (track 2, brief point 4)

Audited by a subagent across `templates/product.json`, `templates/index.json`, `sections/taurra*`,
`snippets/taurra*` and the repo's `.md` files; I re-opened every line cited below to confirm it.

### 3.1 The claims the brief suggested checking do NOT hold up

| Claim on the site | Where | Verdict | Evidence |
|---|---|---|---|
| "5K+ happy customers." | `templates/product.json:1458` (`taurra_video_stories` heading) | **Not usable. Contradicted by the repo's own API-verified audit.** | `pdp_conversion_audit.md:17` (2026-10-27, Admin API `orders/count`): total orders in the store = **1**. Line 35: "'5,000+ Happy Customers' and 'BEST SELLER' are therefore false, not merely unsubstantiated." No source for the figure exists anywhere in the repo or `~/Taurra/**`. |
| "5,000+ Happy Customers" | `templates/product.json:102` (gallery badge) | Same | Same |
| "BEST SELLER" | `templates/product.json:84` (gallery badge) | **Not usable** | Same audit line. This is exactly the kind of superlative the brief bars. |
| "Most popular" | `templates/product.json:207` (variant-picker badge) | **Not usable** | Same audit line. |
| "4.8/5 — 12 reviews" | `templates/product.json:130`, `templates/index.json:405` | **Arithmetically true of the CSV (57 ÷ 12 = 4.75), provenance unresolved.** Usable only without "verified"/"customers" wording and only where the 12 reviews are shown on the same page. | `what_customers_say_research.md:13`; `pdp_conversion_audit.md:35` ("unless the 12 reviews exist elsewhere and can be proven"). |
| "VERIFIED REVIEWS" + "Real showers. Real reviews." | `templates/index.json:129,131` (`taurra_testi_teaser`) | **Not usable, and a live problem in its own right** | The teaser's two reviewers, "Alina K." and "Marcus T." (`templates/index.json:108,118`), are not in the CSV and both carry `verified_badge: true` (`:110,:120`). Out of scope here; listed under open questions. |

Caveat on the order count: it is one audit, dated 2026-10-27, and I did not re-query the Admin API
(research-only session, no store calls). If real orders have arrived since, the customer-count claim is
still unsupported — 5,000 is not reachable in three weeks from 1 — but Nadil holds the real number.

**So the direct answer to brief point 4(a): the "5K+ happy customers" line is NOT a true fact that can
fill the banner.** I am not carrying it into any proposal, and I recommend against repeating it in a
new section even though it is live elsewhere.

### 3.2 Claims that ARE true, store-controlled and already stated

These are offers the store itself sets, so they are checkable by any visitor and do not depend on review
provenance or sales volume.

| Fact | Already stated at | Consistency |
|---|---|---|
| **30-day money-back guarantee** | `templates/index.json:407` ("30-Day Money-Back Guarantee"), `:350` ("If you don't love it, email us and we'll refund every penny. No restocking fee, no questions asked."), `:531-533`; `templates/product.json:1006-1008`; `snippets/taurra-buybox.liquid:144` | 30 days in every Taurra section and in `index`, `product`, `cart`, `collection` and `page.contact` templates (my own grep). One exception: `templates/page.advertorial-2.json:1562` says "90-Day Money Back Guarantee" — it looks like leftover Shrine demo content; I did not check whether any live page uses that template. Caveat: the `/pages/returns` policy text is not in the repo, so the banner wording should be checked against it once. |
| **Free shipping on every order** | `templates/product.json:628` ("Free shipping on every order."), `snippets/taurra-buybox.liquid:146`, `templates/index.json:92,477`, `COMPONENTS.md:64` | Consistent in live templates. (An unused section's schema default says "over $60" — `sections/taurra-hero-pro.liquid:808` — not rendered anywhere.) |
| 12 reviews, average 4.75 | Section 2.1 above; `templates/product.json:1080` already prints "All twelve reviews are here. Nothing filtered out, the three-star included." | True of the data on the page; says nothing about verification. |

One wording to avoid even though it is live: the moneyback headline "Cleaner Skin In 30 Days Or Your
Money Back" (`templates/product.json:1007`, `templates/index.json:532`) ties the guarantee to a skin
outcome. The banner should state the guarantee as an offer, not as a result.

### 3.3 Banner options

| Option | Banner text | True today? | Trade-off |
|---|---|---|---|
| **B1 — offer facts (recommended where a banner is kept)** | `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER` | Yes, both store-controlled and stated in five-plus places | Not a popularity claim like the reference's. It is, however, the fact that makes an invitation heading ("…for yourself") an actual offer. On the PDP it repeats the buy box and `taurra_moneyback`. |
| B2 — review count | `12 REVIEWS · 4.8 OUT OF 5` | Arithmetically yes | Inherits the provenance question; and the page's Judge.me widget has shown "0 reviews" (`what_customers_say_research.md:157-160`), so a visitor can find a contradiction. Use only after Nadil confirms where the 12 came from. |
| B3 — no banner | omitted | n/a | Nothing to defend, shortest section, but drops one of the four structural ingredients Nadil cited. An Inter `label` eyebrow can hold the band's visual role without making any claim. |
| ✗ popularity / superlative | "OUR BEST SELLER", "MOST GIFTED", "5K+ HAPPY CUSTOMERS", "MOST LOVED" | **No** | Barred by the brief and contradicted by `pdp_conversion_audit.md:17,35`. |

Structural note on the reference banner: its left/right chevrons signal a rotating announcement. With one
true line there is nothing to rotate, `COMPONENTS.md:43` rules out autoplay ("no autoplay anywhere"), and
chevrons that do nothing are a false affordance — so no proposal keeps them. The store's own Shrine
announcement bar is currently `disabled: true` in the header group, so an in-section band would be the
only dark band on the page above the footer.

---

## 4. Brand law and theme facts that bind the design

Read directly from `DESIGN.md` (75 lines), `COMPONENTS.md` (92), `MOTION.md` (15) and the live theme CSS.

### 4.1 Tokens available (exact names)

| Kind | Token | Value | Source |
|---|---|---|---|
| Colour | `primary` | #1F1410 (ink) — "Headlines and core text" | `DESIGN.md:6,57` |
| Colour | `secondary` | #9E7B6E — "Borders and text of 24px and larger only" | `DESIGN.md:7,58` |
| Colour | `tertiary` | #D97B5A (rose) — "The sole driver for interaction. Reserve it." | `DESIGN.md:8,60` |
| Colour | `neutral` | #F5E6D8 — "The page foundation" | `DESIGN.md:9,61` |
| Colour | `surface` | #FBF1E5 | `DESIGN.md:10` |
| Colour | caption ink | rgba(31,20,16,.78) — "captions and metadata use ink at 78%" (7.93:1 on neutral, reproduced) | `DESIGN.md:58` |
| Type | `display` | Libre Caslon Display, 4.75rem, 400, letter-spacing -0.015em | `DESIGN.md:13-17` |
| Type | `h1` | Libre Caslon Display, 2.75rem, 400 | `DESIGN.md:18-21` |
| Type | `body` | Inter, 1rem, line-height 1.65 | `DESIGN.md:22-25` |
| Type | `label` | Inter, 0.72rem, letter-spacing 0.1em | `DESIGN.md:26-29` |
| Radius | `rounded.sm` / `md` / `lg` | 4 / 10 / 20px | `DESIGN.md:30-33` |
| Spacing | `spacing.sm` / `md` / `lg` | 8 / 16 / 32px | `DESIGN.md:34-37` |
| Motion | MICRO | 150-250ms ease-out-quart | `COMPONENTS.md:2` |
| Motion | ENTRANCE | 400ms rise+fade (12px) | `COMPONENTS.md:2` |
| Motion | REVEAL | 300-400ms on scroll-enter, stagger 70ms; "All transform/opacity only" | `COMPONENTS.md:3` |
| Motion | section entrance | "fade + 12px rise, ScrollTrigger start 'top 88%', once" | `COMPONENTS.md:71` |
| Motion | reduced motion | "Respect prefers-reduced-motion: disable all non-essential motion." | `COMPONENTS.md:4` |

### 4.2 What the law does NOT define (each becomes an open question, not an invention)

- **No size between `body` (1rem) and `h1` (2.75rem).** A spotlighted quote wants to sit between the two.
  The live theme already has a responsive heading scale that is not in `DESIGN.md`:
  `h2 = clamp(28px, 20px + 1.8vw, 40px)` / line-height 1.12 and `h3 = clamp(22px, 18px + 0.8vw, 28px)` /
  line-height 1.2 (`assets/taurra-desert-pages.css:26-27`). Proposals cite those live rules where a
  token is missing and flag it.
- **No mobile sizes** for `display` or `h1`.
- **No italic rule, and italics are force-disabled inside headings.** `assets/taurra-desert-pages.css:23,29`
  set `font-style: normal !important` on `h1-h3` and on any `span/em/strong` inside them. Section 5
  records whether Libre Caslon Display ships an italic at all.
- **No star-colour rule.** Gold #E5A84B is a per-section default, not a token.
- **No banner / announcement component spec.** Only "Ticker: continuous CSS marquee (existing), pause on
  hover" (`COMPONENTS.md:74`).
- **No quote / testimonial component spec.** Nearest: cards, "Surface bg, radius 20px, 24px padding;
  entrance: REVEAL stagger" (`COMPONENTS.md:49`).

### 4.3 Rules that directly constrain this section

1. **Single accent.** "Do use Tertiary for exactly one action per screen" and "Don't mix Tertiary with
   alternate accents; the single-accent rule is load-bearing" (`DESIGN.md:72,75`). `MOTION.md:10-11`: accent
   "reserved for ONE active element per scene". The reference spends its accent twice (underline + stars).
   Under Taurra law the section gets one rose element at most.
2. **Rose means "interactive" in this system.** `DESIGN.md:60` reserves it for interaction, and
   `COMPONENTS.md:19` defines text links as "Ink text, 1.5px accent underline grows from left on hover
   (200ms)". A thin rose underline under a heading word is therefore visually identical to this
   system's hovered link. A decorative underline must be unmistakably not that: heavier than 1.5px, and
   never the same geometry.
3. **No gradients** (`DESIGN.md:74`; `MOTION.md:11` "NO gradients, NO glow, ever"). This matters for the
   underline technique — see section 5.
4. **Neutral carries the composition** — "negative space is a feature" (`DESIGN.md:73`). Losing the
   before/after photos helps here rather than hurts.
5. **Motion is transform/opacity only**, entrance once, 12px rise, reduced-motion respected.
6. **Verified badge.** `COMPONENTS.md:50` ("verified badge as small check-icon + '| Verified'") cannot be
   applied — see section 2.5.
7. **Voice.** No exclamation marks; quiet-premium (`CLAUDE.md`).

### 4.4 Theme facts the future build spec must know (flag only — nothing built)

- **The theme root font-size is 62.5%** (comment at `sections/taurra-face-reviews.liquid:84`: "px
  throughout: theme root is 62.5%"). `DESIGN.md` rem values must be converted at 16px = 1rem and written
  in px: `h1` 2.75rem = 44px, `display` 4.75rem = 76px, `label` 0.72rem = 11.52px, `body` 1rem = 16px.
  Using the rem values literally would render 37.5% too small.
- **Heading spans are locked to ink.** `assets/taurra-desert-pages.css:29` forces
  `color: var(--dr-ink) !important` on spans inside h1-h3. The existing override pattern is an ID-scoped
  selector (`sections/taurra-face-reviews.liquid:102-105`). An underline drawn with
  `text-decoration-color` or a pseudo-element is not affected by the colour lock, only text colour is.
- **A phrase-gating pattern already exists** and should be reused rather than rebuilt:
  `sections/taurra-face-reviews.liquid:596-599` wraps the highlight phrase in a span only if the headline
  actually `contains` it, so a merchant typo cannot produce a broken highlight.
- **Section padding settings** in Taurra sections are `range`, min 0, max 120, **step 3**, default 45
  (`sections/taurra-face-reviews.liquid:964-980`), and the section multiplies by 0.75 on mobile. Values
  that satisfy both the step-of-3 quirk and the 8/16/32 scale are multiples of 48: **48 and 96**.
- **Block names max 25 characters; margins in steps of 3; badge block absolute-positioned only**
  (`CLAUDE.md`). No proposal uses a Shrine badge block.

---

## 5. Accent underline — techniques, weight, and what WCAG actually requires (research task 2)

Web research by a subagent; font metrics and the italic check re-run by me. Items the subagent could not
verify are listed in 5.6 rather than filled in.

### 5.1 Does a decorative underline need 3:1? What the WCAG text says

- SC 1.4.11 Non-text Contrast (AA) applies 3:1 to "Parts of graphics required to understand the
  content". The Understanding document: "Not every graphical object needs to contrast with its
  surroundings - only those that are required for a user to understand what the graphic is conveying",
  and 3:1 is not required when "The graphic is for aesthetic purposes that does not require the user to
  see or understand it to understand the content or use the functionality."
  (https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- WCAG 2.2 defines pure decoration as "serving only an aesthetic purpose, providing no information, and
  having no functionality" (https://www.w3.org/TR/WCAG22/).
- SC 1.4.1 Use of Color (A): "Color is not used as the only visual means of conveying information,
  indicating an action, prompting a response, or distinguishing a visual element."
  (https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

**Reading (mine, from those quotes):** the brief states that decorative strokes need 3:1. Strictly, they
do not — a stroke that is purely aesthetic is exempt, and 3:1 applies once the stroke carries meaning
(for example, if it is the only thing marking the key word, or if it could be mistaken for a link
state). So a rose underline at 2.48:1 would not be a WCAG failure **provided** the heading reads
completely without it. That is a defensible position but a weak one to design on: a reader with low
contrast sensitivity simply does not get the emphasis, and in this system an accent underline has a
meaning (hovered link — section 4.3 rule 2). Every proposal below is therefore specified to reach 3:1
anyway, and none depends on the exemption.

### 5.2 Technique catalogue

| Technique | Wraps | Descenders | Animatable within house rules ("transform/opacity only") | Notes and source |
|---|---|---|---|---|
| (a) Native `text-decoration` + `text-decoration-thickness` + `text-underline-offset` | Yes, per line fragment | `text-decoration-skip-ink: auto` breaks the line around g/y/p | No — only colour/thickness can transition | `text-decoration-thickness` Baseline widely available since March 2021; `text-underline-offset` since November 2020; `skip-ink` since March 2022. MDN recommends `em` units so the line scales with the type. https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-thickness · https://developer.mozilla.org/en-US/docs/Web/CSS/text-underline-offset · https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-skip-ink |
| (b) `border-bottom` / inset `box-shadow` on a span | Start/end of the inline box only, unless `box-decoration-break: clone` (limited availability, needs `-webkit-`) | Cannot skip; sits at the box edge, not the baseline | No | CSS-Tricks: border underlines "sat too far below the text". https://css-tricks.com/?p=295079 · https://developer.mozilla.org/en-US/docs/Web/CSS/box-decoration-break |
| (c) `background-image` + `background-size` ("highlighter") | Yes | Sits behind or below text | `background-size` transitions, but that is neither transform nor opacity | **Requires `linear-gradient(c, c)`** to draw a flat bar: `background-color` cannot be sized, and `image(<color>)` has no browser support per MDN (https://developer.mozilla.org/en-US/docs/Web/CSS/image/image()). Pattern source: https://www.dannyguo.com/blog/animated-multiline-link-underlines-with-css |
| (d) `::after` pseudo-element, absolutely positioned | No — the word must be `inline-block` / `nowrap` | No skip-ink; free-floating | **Yes — `transform: scaleX(0→1)` with `transform-origin: left`** | Thickness, offset and length fully controllable. |
| (e) Inline SVG brush stroke with `stroke-dashoffset` draw-on | No | n/a | Not transform/opacity | No authoritative source found on usage; hand-drawn strokes also fight a formal Caslon. |

**Ruled out by brand law:** (c). It renders a flat colour, but it is written with a gradient function,
and with "Don't introduce gradients" in force (`DESIGN.md:74`) there is no reason to open that
argument when (a) and (d) do the job. Also ruled out: (e), on register.

**Recommended: (d)** where the stroke draws in, **(a)** where it is static. (d) is the only technique
that animates inside the house rule "All transform/opacity only" (`COMPONENTS.md:3`). Its one limit —
no descender skipping — is solved in copy rather than code: underline a word with no descenders
(see section 7).

### 5.3 How thick, and where

- **The font's own answer.** Read from `LibreCaslonDisplay-Regular.ttf`
  (https://github.com/google/fonts/raw/main/ofl/librecaslondisplay/LibreCaslonDisplay-Regular.ttf, parsed
  in this session): units-per-em 1000, `post.underlineThickness` **50** (0.05em), `underlinePosition`
  **-75** (0.075em below the baseline), x-height 424, cap-height 690.

  | Heading size | Font-metric thickness (0.05em) | Font-metric offset (0.075em) |
  |---|---|---|
  | 28px | 1.4px | 2.1px |
  | 32px | 1.6px | 2.4px |
  | 44px (`h1`) | 2.2px | 3.3px |
  | 56px | 2.8px | 4.2px |

- **The house link underline is 1.5px** (`COMPONENTS.md:19`). At 28-32px the font-metric stroke is
  1.4-1.6px — the same weight as a link. So the font metric is the floor, not the target.
- **Proposed spec (my judgment; no source gives a ratio for display serifs):** thickness
  `max(2px, 0.07em)` → 2px at 28px, 3.1px at 44px; offset 0.08em below the baseline; stroke exactly the
  width of the word, square ends (`rounded` tokens are for boxes; a 3px rule gains nothing from a
  radius). That is twice a link's weight at desktop size, which is what separates "emphasis" from
  "hovered link".
- Examples in documentation use 0.1-0.2em (CSS-Tricks) and 1-5px / 0.1em (MDN); I found no data on what
  live brand sites use.

### 5.4 Motion for the stroke

- One-shot draw: `transform: scaleX(0)` → `scaleX(1)`, `transform-origin: left center`, starting after
  the heading's own entrance so the eye lands on the word last.
- Duration and easing come from house tokens, not from research — the subagent found no authoritative
  typical values: 400ms ("scene entrance", `MOTION.md:3`), ease-out-quart (`COMPONENTS.md:2`), delayed by
  one 70ms stagger step after the heading's ENTRANCE (`COMPONENTS.md:3,72`), once
  (`COMPONENTS.md:71`).
- Reduced motion: stroke rendered in its final state with no transition. WCAG 2.3.3: "Motion animation
  triggered by interaction can be disabled, unless the animation is essential"
  (https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html); MDN on
  `prefers-reduced-motion`: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion.
  House rule: `COMPONENTS.md:4`.
- The stroke element is decorative: no text content, `aria-hidden` not needed for a CSS pseudo-element.

### 5.5 Italic — the reference's quote style cannot be copied faithfully

The reference sets its quote in italic serif. Libre Caslon Display has **no italic**: the Google Fonts
CSS API returns HTTP 400 for `family=Libre+Caslon+Display:ital@1` and serves a single style
(`font-style: normal; font-weight: 400`) for the family (checked in this session; the font file's
`italicAngle` is 0). An italic would be a browser-synthesised slant of a high-contrast display face.
Libre Caslon Text does have a true italic, but it is not a `DESIGN.md` font. All proposals therefore set
the quote in **roman** Libre Caslon Display and mark it as a quotation with real quotation marks and
`<blockquote>` semantics instead of with a slant.

### 5.6 Not verified

- No live example of a single underlined word in a serif heading was found: the subagent fetched about
  25 brand homepages and found none (closest: an italic accent word on https://www.studio-mcgee.com).
  The underline pattern is therefore specified from documentation and font metrics, not from observed
  competitor practice.
- Stem and hairline widths of Libre Caslon Display were not measured; the 0.07em figure should be
  checked by eye against the stems in the mockup stage.
- No Material / Apple HIG guidance on underline weight was found. Butterick's Practical Typography
  advises against underlining at all ("If you feel the urge to underline, use bold or italic instead",
  https://practicaltypography.com/underlining.html) — neither bold nor italic exists in this typeface,
  which is the honest argument for a drawn rule here.

---

## 6. Competitor / pattern scan (research task 1)

Run by a subagent on 2026-11-17: about 45 premium DTC homepages requested with a browser user agent and
rendered in headless Chrome; DOM text and computed styles read directly. Desktop width only; product
pages were not checked.

### 6.1 The headline finding: the exact pattern was not found

**No page examined shows the reference's pattern as specified — one static, large customer quote with an
attribution and a star row, and no carousel.** The brief asked for at least four examples of it. I can
give four *partial* matches observed today, plus one from this repo's earlier research, and I am not
going to present them as more than that. Every brand that puts a quote on its homepage puts it in a
slider or a row of cards, and most quote the press rather than customers.

| # | Brand, URL, where | Quote typography | Attribution | Stars | Claim line, and is it checkable on the page? | Static single quote? |
|---|---|---|---|---|---|---|
| 1 | **Vitruvi** — https://www.vitruvi.com/ (homepage, below the fold) | 32px sans (Founders Grotesk), upright, centred, curly quotation marks; attribution 18px | Publication name only (Architectural Digest, Esquire, CNN, Oprah Daily) — press quotes, so no "verified" label | Text "★★★★★", 28px, black, **above** the quote | "14,000+ 5 Star Reviews" — no review widget on the page to check it against; appears hard-coded | No — one-slide-at-a-time slider |
| 2 | **Magic Spoon** — https://magicspoon.com/ (homepage, "Amazing reviews & great lineup") | 24px sans (Poppins), upright, centred, straight quotation marks | "- Ferdinand R." (first name + last initial); no "verified" text in the section | Text stars, 24px, brand pink, **above** the quotes | "80,000+ 5-STAR REVIEWS" — plain HTML, no widget count on the page to check against | No — carousel, two cards |
| 3 | **Brooklinen** — https://www.brooklinen.com/ (homepage, by the "Read Our Reviews" link) | 20px sans (BrandonTextWeb), upright, left-aligned, curly quotation marks; a short headline above each quote | "Sarah T.", "Linda B.", "James A."; no "verified" text | None | No claim line; a "Read Our Reviews" link beside the section | No — three cards |
| 4 | **Tonal** — https://www.tonal.com/ (homepage, "Real people. Real results.") | Not captured | — | Trustpilot rating graphic | "4.5 on Trustpilot", "840+ independent reviews", **linked to https://www.trustpilot.com/review/tonal.com** — the only example whose claim points to a source the reader can check | No — carousel of photo cards |
| 5 | **Bleue Bébé** — https://bleuebebe.com/products/bleue-bebe-baby-bath-shell (PDP). *From this repo's earlier research, read from the live page on 2026-11-15 (`what_customers_say_research.md:27-59`); not re-fetched today.* | Not recorded | Name + situation ("Caitlin H., bathing on her own after a C-section"); "✓ Verified buyer" on every card | Five stars on every quote | "★ 4.9 / 5 · 650+ reviews", repeated consistently four times | **Closest:** "Between most sections sits a single five-star quote matched to the claim just made" (`:49`) |

Looked at and not usable: Ritual (https://www.ritual.com/ — about five rotating customer quotes, "Jessica
G." + product name, no verified label); Casper (https://www.casper.com/ — three press quotes in a
carousel); Jones Road (https://jonesroadbeauty.com/ — press-quote swiper with logos). Failed to load or
blocked: Aesop (403), AG1 (429), Hims (403), Dieux (access denied), Our Place (empty), Nécessaire, Olipop,
Caraway. No customer quote in rendered homepage text: Parachute, Rhode, Soft Services, Glossier, Graza,
Kosas, Tower 28, Cocokind, Saatva, Allbirds, Away, Salt & Stone, Summer Fridays, Native.

### 6.2 What the examples do show

1. **Quote type in the wild is upright sans, 20-32px, usually centred.** No example sets a customer
   quote in italic serif. The 22-28px roman serif proposed here sits inside the observed size range, and
   upright is the norm rather than a compromise.
2. **Attribution on curated homepage quotes is a first name and last initial, with no "verified" label**
   (Magic Spoon, Brooklinen, Ritual). "Verified" appears where a review platform renders the card
   (Bleue Bébé's 37 labels with Loox's script on the page; Fatty15's "Verified Buyer" — `what_customers_say_research.md:49,55,71`).
   Name-only attribution is ordinary practice, not a visible omission.
3. **Stars go above the quote** in both examples that pair stars with a quote, attached to a review-count
   claim. The reference puts them below.
4. **The claim line is usually a large hard-coded count with nothing on the page to check it against**
   (Vitruvi, Magic Spoon). Only Tonal links its number to an outside source. That is the pattern to beat,
   and the pattern Taurra's own "5K+" line currently follows.
5. **Bleue Bébé's "copied word for word" claim was not true of its own headline** (`what_customers_say_research.md:56`) — a reminder of why this report labels excerpts as excerpts.
6. **A single static quote is rare, which is an opening rather than a warning.** NN/g on rotating panels:
   "Accordions and carousels should show a new panel only when users ask for it", and users "are more
   likely to ignore an animated item that looks like an ad" (https://www.nngroup.com/articles/auto-forwarding/,
   https://www.nngroup.com/articles/designing-effective-carousels/). Neither article is about testimonials
   specifically. A single quote that does not move cannot be skipped past mid-rotation, and
   `COMPONENTS.md:43` already bans autoplay.

### 6.3 Rules on "verified" and on testimonial honesty

- **Judge.me.** Verification is tied to an order: "This status is determined by whether it is linked to an
  order, not by its content", and "we don't manually mark reviews as Verified"
  (https://judge.me/help/en/articles/8376284-enhancing-trust-with-verified-reviews). Amazon imports:
  "Reviews imported from Amazon won't be verified in Judge.me"
  (https://judge.me/help/en/articles/9813299-importing-reviews-from-your-amazon-store). The CSV-template
  article (https://judge.me/help/en/articles/8223181-importing-reviews-using-judge-me-template) was not
  fetched today; this repo's earlier research cites it for the same point (`what_customers_say_research.md:13`).
- **US — 16 CFR § 465.2** (text retrieved from the eCFR API in this session,
  https://www.ecfr.gov/current/title-16/part-465/section-465.2): "(b) It is an unfair or deceptive act or
  practice … for a business to … disseminate or cause the dissemination of a consumer testimonial …
  about the business or one of the products or services it sells, which the business knew or should have
  known materially misrepresented, expressly or by implication: (1) That the reviewer or testimonialist
  exists; (2) That the reviewer or testimonialist used or otherwise had experience with the product,
  service, or business that is the subject of the review or testimonial; or (3) The reviewer's or
  testimonialist's experience with the product".
  The FTC's Q&A says the rule "authorizes courts to impose civil penalties for knowing violations"
  (https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers).
- **Canada — Competition Bureau:** "Anyone who writes or permits writing reviews that give a false or
  misleading impression to consumers could be liable." "This applies to all types of reviews, including
  testimonials on social media."
  (https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html)

This is not legal advice. The practical reading for this section: point (2) of § 465.2(b) is why review
origin is an open question (section 10, question 3) — a spotlighted testimonial implies the reviewer used
*this* product — and why an invented age or a "Verified" label is not a styling choice.

### 6.4 Research on ratings and credibility

- Spiegel Research Center (Northwestern): "purchase likelihood typically peaks at ratings in the 4.0 –
  4.7 range" and falls as ratings approach 5.0; "negative reviews can have a positive impact because they
  establish credibility and authenticity"; a verified-buyer badge "enhances the credibility of a review
  and improves the odds of purchase by 15%"
  (https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales — wording confirmed on the
  page, not against the full PDF).
- What that means here: five bare stars under one glowing quote is the least credible way to show a
  rating. The context line "One of twelve reviews" with a path to the full set — three-star included —
  is the cheap fix. The same research is the honest case for *earning* the verified badge through real
  post-purchase review requests rather than printing it.

### 6.5 Not verified

- No Baymard or NN/g primary source was found on single featured testimonial versus carousel, or on
  full-name versus initial credibility; search results were marketing blogs and were excluded.
- Whether any "verified" label on the sites above is rendered by a review platform was not checked.
- Mobile layouts and product pages of the brands in 6.1 were not examined.

---

## 7. Heading and caption drafts (research task 3, continued)

Rules applied: accurate to a bath/body tool; no skin-transformation, hygiene or popularity claim; no
exclamation marks; sentence case; the underlined word has **no descenders** (so the drawn stroke in
section 5 never collides with a letter tail); and the heading must read completely with the underline
removed (so the stroke stays decoration, section 5.1). The underlined word is shown in [brackets].

| Rank | Heading | Pairs with | What supports it | Risk |
|---|---|---|---|---|
| H1 | **[Feel] it for yourself.** | Q1 (Y. Edwards) — "…the quality is obvious the moment you pick it up." | The same construction as the reference ("See the difference yourself") with the sense that is true of a tactile tool. 7 of the 12 review bodies use "feel/feels" (CSV lines 2, 3, 4, 7, 9, 10, 12). It is an invitation, not a claim — and the 30-day guarantee (section 3.2) makes the invitation a real offer. The emphasis moves from the reference's last word to the verb, which is the point of the sentence. | Lowest. Makes no factual assertion. |
| H2 | **Better [felt] than told.** | Q1 | Same idea, more distinctive, further from the reference. | Slightly ironic directly above a testimonial; reads as wit or as a contradiction depending on the reader. |
| H3 | **See how it [holds] up.** | Q2 (Sophie) only | Keeps the reference's "See…" opening; answered literally by "Survived a month of daily showers with zero wear." | Only one review speaks to durability (CSV line 13), so the heading promises more evidence than a single month-long account. |
| H4 | **The loofah, [retired].** | Q3 (Brad) | 6 of 12 reviews compare it with a loofah or pouf (CSV lines 2, 3, 5, 7, 8, 10); the page already carries a versus section. | Implies a comparative claim in the brand's voice. |

Rejected: "Feel the difference." (the reference with one word swapped — a clone, and "difference" asserts
an unstated comparison); anything with "transformed", "results", "glow"; "In their own words" and "Word
for word" (the bodies look edited — section 2.1); "Loved by…", "Our most…", "Best…" (popularity claims —
section 3.1).

**Context line under the stars** (honest framing the reference lacks — one quote should not pose as the
whole picture):

- Preferred, where the full set is on the same page: `One of twelve reviews.` followed by a text link
  `Read them all` to the reviews section. True and checkable on the PDP
  (`templates/product.json:1080,1086-1217`), and it tells the reader the five stars belong to this
  reviewer, not to the product (the average is 4.75 with a three-star in the set).
- Count-free variant, if the number will change: `Read every review`.
- Not to be used: any "Verified", "Real customers", "4.8 from thousands", or a bare five-star row with no
  indication of whose rating it is.

**Star row wording for assistive tech:** `Rated 5 out of 5 by Y. Edwards` (name swapped per quote) — a
text alternative so the rating never depends on star colour (`COMPONENTS.md:85`: "Buttons never rely on
color alone" is the same principle; SC 1.4.1).

---

## 8. Three ranked proposals

Structure and copy are separable: any of the three quote/heading pairs (H1+Q1, H3+Q2, H4+Q3) can sit in
any of the three structures. Each proposal is shown with the pairing that suits it best. Nothing here
is built.

### 8.0 Decisions shared by all three

- **No image of any kind.** No before/after, no avatar, no product shot, no mascot. The slot the
  reference gives to its photo pair is simply absent, so the section is roughly a third of the
  reference's height.
- **Markup intent (for the build spec):** heading as `<h2>`; the testimonial as
  `<figure><blockquote>…</blockquote><figcaption>…</figcaption></figure>`; the star row as one element
  with a text alternative ("Rated 5 out of 5 by …"), individual stars hidden from assistive tech.
- **Quote type:** Libre Caslon Display, roman, weight 400, `primary` ink, typographic quotation marks,
  centred, `text-wrap: balance`, measure capped at 640px (20 × `spacing.lg`). Not italic (section 5.5).
- **Quote size — NOT IN `DESIGN.md`, open question.** Nothing exists between `body` (16px) and `h1`
  (44px). Proposed: reuse the theme's live h3 rule `clamp(22px, 18px + 0.8vw, 28px)`
  (`assets/taurra-desert-pages.css:27`) with line-height 1.3 (the live rule's 1.2 is set for one-line
  headings; a three-line quote needs more — my judgment).
- **Heading size:** `h1` token = 44px on desktop. **Mobile size NOT IN `DESIGN.md`, open question** —
  proposed: follow the live h2 rule `clamp(28px, 20px + 1.8vw, 40px)` below 750px
  (`assets/taurra-desert-pages.css:26`), which gives 28px at 412px.
- **Attribution:** `label` token (Inter, 0.72rem = 11.52px, letter-spacing 0.1em), uppercase, colour ink
  at 78% (`DESIGN.md:58`). Flag: live eyebrows on this site run at 13.6px
  (`sections/taurra-face-reviews.liquid:84`), larger than the token — Nadil to say which wins.
- **Stars:** five solid stars, 16px, 8px apart (`spacing.sm`), colour `primary` ink (14.75:1 on
  `neutral`). Not gold (1.71:1, and a second accent — section 1 and `DESIGN.md:75`), not rose (would
  spend the accent on a non-interactive element). Open question, because the rest of the page uses gold.
- **Context line under the stars:** `body` token (Inter 16px / 1.65), ink at 78%:
  "One of twelve reviews." + text link "Read them all" styled per `COMPONENTS.md:19` (ink text, 1.5px
  accent underline grows from left on hover, 200ms) with the global focus ring (`COMPONENTS.md:82`).
  This is the section's only interactive element and the only place `tertiary` can appear on hover.
- **Section entrance:** "fade + 12px rise, ScrollTrigger start 'top 88%', once" (`COMPONENTS.md:71`);
  children staggered 70ms in reading order (`COMPONENTS.md:72`); transform/opacity only; everything
  rendered in its final state under `prefers-reduced-motion` (`COMPONENTS.md:4`).
- **Section padding:** 96px desktop / 48px mobile — the two values that satisfy both the 8/16/32 scale
  and Shrine's step-of-3 range settings (section 4.4).
- **Never present:** "Verified" in any form, an age, a location, a date that implies a store purchase,
  a customer count, a superlative.

---

### 8.1 Proposal A — "Offer-backed spotlight" (TOP PICK)

The reference's four ingredients, each one made true. The banner states the offer that turns the
heading's invitation into something the reader can act on.

**Layout, top to bottom**

| # | Element | Spec |
|---|---|---|
| 1 | **Band — present.** | Full-width strip, ground `primary` #1F1410, text `surface` #FBF1E5 (16.14:1), `label` token, uppercase, centred, one line on desktop. Block padding 16px (`spacing.md`). **No chevrons, no rotation, not a link.** Below 750px the line breaks at the interpunct into two centred lines and the interpunct is dropped. Why present: it is one of the four ingredients Nadil cited and there are true facts to put in it (section 3.2). |
| 2 | Ground | `surface` #FBF1E5 beneath the band — the Taurra stand-in for the reference's tinted panel (section 1). If the neighbouring sections already sit on `surface`, use `neutral` #F5E6D8 instead so the section still reads as its own band. |
| 3 | Gap | 96px desktop / 48px mobile from band to heading (this is the section's top padding). |
| 4 | **Heading** | `<h2>`, `h1` token (44px; mobile per 8.0), `primary` ink, centred, one line at every width (22 characters). |
| 5 | **Stroke under one word** | Technique (d) — a pseudo-element exactly the width of the word. Thickness `max(2px, 0.07em)` (3.1px at 44px), 0.08em below the baseline, square ends. Colour **`secondary` #9E7B6E — 3.41:1 on `surface`, 3.12:1 on `neutral`: passes 3:1 on either ground** with an existing token. Draws in left-to-right, 400ms, ease-out-quart, one 70ms step after the heading lands, once. |
| 6 | Gap | 32px (`spacing.lg`). |
| 7 | **Quote** | Per 8.0. Q1 is 81 characters: about two lines on desktop and three to four at 412px (estimate — to be confirmed in a mockup). |
| 8 | Gap | 16px (`spacing.md`). |
| 9 | **Attribution** | Per 8.0, name only. |
| 10 | Gap | 16px. |
| 11 | **Star row** | Per 8.0, below the attribution as in the reference, so the rating reads as this reviewer's. (Both live examples that pair stars with a quote put them above it — section 6.2; Proposal B does that.) Stars fade in one after another on the 70ms stagger (opacity only), after the quote. |
| 12 | Gap | 8px (`spacing.sm`). |
| 13 | Context line + link | Per 8.0. |
| 14 | Bottom padding | 96px / 48px. |

**Typography assignment**

| Element | Token | Rendered |
|---|---|---|
| Band text | `label` | Inter 11.52px, 0.1em, uppercase |
| Heading | `h1` | Libre Caslon Display 44px, 400 |
| Quote | none — open question (live h3 rule proposed) | Libre Caslon Display 22-28px, 400, roman |
| Attribution | `label` | Inter 11.52px, 0.1em, uppercase, ink 78% |
| Context line | `body` | Inter 16px / 1.65, ink 78% |

**Exact copy**

- Band: `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER`
  (sources: `templates/index.json:407`, `templates/product.json:628`, `snippets/taurra-buybox.liquid:144,146`)
- Heading: `[Feel] it for yourself.` — stroke under "Feel"
- Quote: `“Feels great, cleans easily, and the quality is obvious the moment you pick it up.”`
  (excerpt, third sentence of the review at `judgeme-import.csv` line 9; cut: "Buy it. Simple as that.")
- Attribution: `Y. EDWARDS` (name exactly as in the CSV, set in uppercase by style only)
- Star alt text: `Rated 5 out of 5 by Y. Edwards`
- Context line: `One of twelve reviews.` `Read them all`

**Better than the reference — tied to findings**

1. **The banner is true.** Two offers the store controls and states in five-plus places (section 3.2),
   instead of an uncheckable "most gifted" superlative. The equivalent Taurra superlatives ("BEST
   SELLER", "5K+") are contradicted by the store's own order count (section 3.1) and are not used.
2. **The banner and heading mean something together.** "Feel it for yourself" is an invitation; "30-day
   money-back guarantee" is what makes it risk-free. The reference's banner and heading are unrelated.
3. **No dead controls.** The reference's chevrons imply rotation; ours has one line and no chevrons.
4. **The underline's contrast is measured, not assumed:** 3.41:1 / 3.12:1 (section 1). The colour the
   brief expected (rose #D97B5A) measures 2.48:1 on sandstone and would have failed.
5. **The accent is not spent.** The reference uses its accent twice (underline and stars). Here
   `tertiary` appears nowhere at rest, which keeps the single-accent rule intact next to the PDP's
   rose add-to-cart controls (`DESIGN.md:72,75`).
6. **The quote is real and about the product** — a body-tool review about feel, cleaning and build,
   not a borrowed skin-transformation story (section 2).
7. **Honest attribution:** the name as given, no invented age, no "Verified" (section 2.5).
8. **One quote is not passed off as the whole picture:** the stars are labelled as this reviewer's, and
   the context line leads to all twelve, three-star included.
9. **A true roman cut instead of a synthesised italic** (section 5.5).
10. **Purposeful motion within house rules:** one drawn stroke and a quiet stagger, both
    transform/opacity only, both off under reduced motion.
11. **Static, where the market rotates.** Every homepage quote found in the scan sits in a slider or a
    card row (section 6.1); NN/g reports that rotating panels get ignored. One quote that does not move
    is the rarer and calmer choice.
12. **A claim line the reader can check.** Of the scanned brands only one tied its claim to a verifiable
    source; the rest print large hard-coded counts (section 6.2). Ours states offers the visitor can
    confirm at checkout and on the policy page.

**Shrine Pro flags for the build spec**

- The band must be section markup, **not** Shrine's badge block (absolute-positioned only).
- Ink band and `surface` ground need the `custom-solid` scheme path (pattern at
  `sections/taurra-face-reviews.liquid:67-71`); otherwise Shrine scheme tokens override the colours.
- Padding settings: `range`, step 3; use 96 and 48. Check the existing sections' "× 0.75 on mobile"
  convention (`sections/taurra-face-reviews.liquid:63-64`) — 96 × 0.75 = 72, so a separate mobile
  setting is needed to land on 48.
- Schema name and any block names ≤ 25 characters (e.g. "Testimonial spotlight" = 21).
- `DESIGN.md` rem values must be written as px (theme root is 62.5% — section 4.4).
- The underlined word sits in a span inside an `<h2>`; the store-wide span lock
  (`assets/taurra-desert-pages.css:29`) forces its colour and style but does not affect a pseudo-element
  stroke. Reuse the phrase-gating pattern (`sections/taurra-face-reviews.liquid:596-599`).
- On the PDP this band would sit near `taurra_moneyback` and repeat the buy-box guarantee line — see
  placement in the open questions.

---

### 8.2 Proposal B — "Ink masthead"

The band grows into a short ink masthead that holds both the claim line and the heading. This is the
one layout in which the brief's exact accent — `tertiary` rose #D97B5A — passes 3:1 as the underline
(5.95:1 on ink) without introducing any colour outside `DESIGN.md`.

**Layout, top to bottom**

| # | Element | Spec |
|---|---|---|
| 1 | **Masthead — band present, merged with the heading.** | Full-width block, ground `primary` #1F1410. Padding 48px top and bottom (desktop and mobile). |
| 2 | Claim line | `label` token, uppercase, `surface` #FBF1E5 on ink (16.14:1), centred. Same true offer line as Proposal A; same mobile two-line break. No chevrons. |
| 3 | Gap | 16px (`spacing.md`). |
| 4 | **Heading** | `<h2>`, `h1` token (44px; mobile per 8.0), colour `surface` #FBF1E5 on ink, centred. |
| 5 | **Stroke under one word** | Technique (d), `max(2px, 0.07em)`, 0.08em below the baseline. Colour **`tertiary` #D97B5A on ink — 5.95:1.** Draws in as in Proposal A. This stroke is the section's single accent element. |
| 6 | Lower block | Ground `neutral` #F5E6D8. Top padding 48px. |
| 7 | **Star row** | Per 8.0, ink — placed ABOVE the quote here, so the light block opens with the rating and the eye then drops into the words. |
| 8 | Gap | 16px. |
| 9 | **Quote** | Per 8.0. Q2 is 20 words: about three lines on desktop, five at 412px (estimate). |
| 10 | Gap | 16px. |
| 11 | **Attribution** | Per 8.0. |
| 12 | Gap | 8px. |
| 13 | Context line + link | Per 8.0. |
| 14 | Bottom padding | 96px / 48px. |

**Typography assignment**

| Element | Token | Rendered |
|---|---|---|
| Claim line | `label` | Inter 11.52px, 0.1em, uppercase, `surface` |
| Heading | `h1` | Libre Caslon Display 44px, 400, `surface` |
| Quote | none — open question (live h3 rule proposed) | Libre Caslon Display 22-28px, roman |
| Attribution | `label` | Inter 11.52px, uppercase, ink 78% |
| Context line | `body` | Inter 16px / 1.65, ink 78% |

**Exact copy**

- Claim line: `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER`
- Heading: `See how it [holds] up.` — stroke under "holds"
- Quote: `“Survived a month of daily showers with zero wear. The silicone is thick and the texture hasn’t softened at all.”`
  (excerpt, sentences 2-3 of the review at `judgeme-import.csv` line 13; cut: "5/5 durable product." and
  "Will buy again as a gift.")
- Attribution: `SOPHIE` — or, with the reviewer's own stated detail, `SOPHIE · A MONTH OF DAILY SHOWERS`
  (it repeats the quote, so name-only is recommended)
- Star alt text: `Rated 5 out of 5 by Sophie`
- Context line: `One of twelve reviews.` `Read them all`

**Better than the reference — tied to findings**

1. **The accent underline passes on real math, with the exact brand accent:** 5.95:1, versus 2.48:1 for
   the same rose on a light ground (section 1).
2. **One accent element, not two** — stars are ink (`DESIGN.md:75`).
3. **True banner claim**, no chevrons (section 3).
4. **A dated, bounded, concrete quote** — "a month of daily showers" — in place of an unbounded
   transformation story; name only, no age, no "Verified".
5. **The heading asks a question the quote answers literally**, so the pair reads as evidence rather
   than as slogan plus endorsement.
6. Context line to the full set; quote semantics; reduced-motion handling — as in A.

**Risks specific to B**

- A dark block of this size is not described anywhere in `DESIGN.md`, which says to "let Neutral carry
  the composition" (`DESIGN.md:73`). It is the heaviest of the three on a quiet page. Needs Nadil's
  explicit yes.
- On the PDP the rose stroke shares the screen with the rose add-to-cart controls, which strains "use
  Tertiary for exactly one action per screen" (`DESIGN.md:72`) even though the stroke is not an action.
- The heading promises durability evidence and the file contains exactly one durability review
  (section 7, H3).

**Shrine Pro flags for the build spec**

- **The store-wide heading lock will make this heading invisible unless overridden.**
  `assets/taurra-desert-pages.css:23-24` sets headings to `var(--dr-ink)` and line 29 forces spans inside
  them to ink with `!important` — ink text on an ink ground. The build needs the ID-scoped override
  pattern from `sections/taurra-face-reviews.liquid:102-105` for both the heading and the word span.
- Two grounds in one section: both need the `custom-solid` path.
- Padding step 3 (48 and 96 comply); names ≤ 25 characters; px not rem; no Shrine badge block.

---

### 8.3 Proposal C — "Card, no banner"

The lowest-risk reading: no claim band at all, and the quote held in the house card component. Nothing
in it needs defending, and it needs no JavaScript.

**Layout, top to bottom**

| # | Element | Spec |
|---|---|---|
| 1 | **Band — omitted.** | Reasoning: with no popularity fact that is true (section 3.1), the only honest band content is the offer line, which on the PDP already appears in the buy box and in `taurra_moneyback`. Dropping it removes the repetition and every claim from the section. |
| 2 | Ground | `neutral` #F5E6D8. Top padding 96px / 48px. |
| 3 | Eyebrow | `label` token, uppercase, ink 78%, centred. Holds the band's visual role without asserting anything. |
| 4 | Gap | 16px. |
| 5 | **Heading** | `<h2>`, `h1` token (44px; mobile per 8.0), ink, centred. |
| 6 | **Stroke under one word** | Technique (a), native `text-decoration`: thickness `max(2px, 0.07em)`, `text-underline-offset: 0.08em`, colour **`primary` ink — 14.75:1.** Static; it arrives with the heading's entrance. |
| 7 | Gap | 32px. |
| 8 | **Card** | `components.card` exactly: ground `surface` #FBF1E5, radius `rounded.lg` 20px, padding 24px (`DESIGN.md:44-48`), max-width 640px, centred. No shadow, no hover lift (it is not interactive — `COMPONENTS.md:43` reserves lift for slider cards). Enters with REVEAL. |
| 9 | Inside the card | Star row (ink) → 16px → quote (per 8.0) → 16px → attribution (per 8.0). All centred. |
| 10 | Gap | 16px. |
| 11 | Context line + link | Per 8.0, below the card. |
| 12 | Bottom padding | 96px / 48px. |

**Typography assignment**

| Element | Token | Rendered |
|---|---|---|
| Eyebrow | `label` | Inter 11.52px, 0.1em, uppercase, ink 78% |
| Heading | `h1` | Libre Caslon Display 44px, 400 |
| Quote | none — open question (live h3 rule proposed) | Libre Caslon Display 22-28px, roman |
| Attribution | `label` | Inter 11.52px, uppercase, ink 78% |
| Context line | `body` | Inter 16px / 1.65, ink 78% |

**Exact copy**

- Band: omitted, see reasoning in row 1.
- Eyebrow: `FROM THE REVIEWS`
- Heading: `The loofah, [retired].` — stroke under "retired"
- Quote: `“The silicone feels premium, the bristles are firm but not scratchy, and it doesn’t get that gross slimy feeling like my old loofah did.”`
  (excerpt, second sentence of the review at `judgeme-import.csv` line 3; cut: "Honestly a really solid
  scrubber." and "Highly recommend.")
- Attribution: `BRAD`
- Star alt text: `Rated 5 out of 5 by Brad`
- Context line: `One of twelve reviews.` `Read them all`

**Better than the reference — tied to findings**

1. **Zero claims to defend** — no banner superlative at all (section 3.1).
2. **Underline at 14.75:1**, the strongest of the three, and it spends no accent.
3. **The only review written after the product's store listing date** (2026-09-16 — section 2.1), with
   the most recognisably human voice of the twelve.
4. Honest attribution, context line to all twelve, quote semantics — as in A.
5. **No JavaScript and no custom motion** beyond the house entrance: the cheapest to build and the
   hardest to break.

**Risks specific to C**

- It drops one of the four ingredients Nadil cited (the banner).
- "Gross slimy" is a register below quiet-premium; and the heading is a comparative statement in the
  brand's voice.
- A review card here echoes the review cards further down the PDP.
- An ink underline is the least like the reference's bright accent.

**Shrine Pro flags for the build spec**

- Native `text-decoration` on a span inside the `<h2>` is unaffected by the heading colour lock (it
  inherits ink, which is what is wanted here).
- Card ground needs `custom-solid`; padding step 3; names ≤ 25 characters (e.g. block "Quote" if the
  quote is a block); px not rem; no Shrine badge block.

---

### 8.4 Side by side

| | A — Offer-backed spotlight | B — Ink masthead | C — Card, no banner |
|---|---|---|---|
| Banner | Present: true offer line | Present, merged into masthead | Omitted |
| Heading | [Feel] it for yourself. | See how it [holds] up. | The loofah, [retired]. |
| Quote | Y. Edwards (CSV line 9), 15 words | Sophie (CSV line 13), 20 words | Brad (CSV line 3), 24 words |
| Underline colour → contrast | `secondary` → 3.41:1 on `surface` | `tertiary` → 5.95:1 on ink | `primary` → 14.75:1 on `neutral` |
| `tertiary` spent at rest | None | One element (the stroke) | None |
| Colours outside `DESIGN.md` | None | None | None |
| Open type questions | Quote size, mobile heading | Quote size, mobile heading | Quote size, mobile heading |
| Custom motion | Stroke draw-in + star stagger | Stroke draw-in | None |
| Claims in the section | 2 (both store-controlled offers) | 2 (same) | 0 |
| Main risk | Repeats the guarantee line on the PDP | Heavy dark block; rose beside ATC | Loses the banner; informal quote |
| Build weight | Medium | Medium, plus the heading-lock override | Low |

---

## 9. Recommendation

Build **Proposal A, "Offer-backed spotlight"**, with heading "Feel it for yourself." and the Y. Edwards
excerpt. It keeps all four ingredients Nadil cited — band, heading with one underlined word, single
quote, star row — and makes each one true: the band states two offers the store controls instead of a
popularity claim the store's own order count contradicts; the heading is an invitation that the band's
guarantee backs; the quote is a real review about the tool, attributed by name only with no age and no
"Verified"; and the underline reaches 3:1 on measured numbers using an existing `DESIGN.md` token,
where the rose the brief assumed would pass measures 2.48:1 and fails. It also leaves the rose accent
unspent, which matters on a page whose add-to-cart controls already use it. Its one real weakness is
that the offer line repeats the guarantee already shown on the PDP, which is why I recommend placing it
on the **homepage in place of `taurra_testi_teaser`** — the spot where a single honest quote would also
retire two reviewer cards that are not in the review file and are currently labelled verified. If Nadil
wants the underline to be unmistakably rose, B is the only way to get that and still pass. If the preference
is to make no claim at all, C.

## 10. Open questions for Nadil

1. **The promo banner claim (required).** No true popularity fact exists: "5K+ happy customers" and
   "BEST SELLER" are contradicted by the 2026-10-27 audit (1 order in total —
   `pdp_conversion_audit.md:17,35`). Choose: (a) the offer line "30-DAY MONEY-BACK GUARANTEE · FREE
   SHIPPING ON EVERY ORDER" (recommended, A and B); (b) "12 REVIEWS · 4.8 OUT OF 5" once the origin of
   the reviews is confirmed; or (c) no banner (C). Related, and outside this section's scope: do "5K+
   happy customers" (`templates/product.json:1458`), "5,000+ Happy Customers" (`:102`), "BEST SELLER"
   (`:84`) and "Most popular" (`:207`) stay live elsewhere? A new honest section beside them makes the
   contrast more visible.
2. **The attribution detail (required).** Name only (recommended: `Y. Edwards`), name + "five stars",
   name + a detail the reviewer states, or name + real month and year (two of the three candidates are
   dated before the product's store listing). No age and no "Verified" under any option.
3. **Where did the 12 reviews come from?** If they are from an earlier marketplace listing of this same
   product, the context line can say so and "customer" wording becomes defensible. If they came from a
   supplier or another product's listing, they should not be spotlighted at all. Only Nadil knows; this
   question is still open from `what_customers_say_research.md:726-728` and `pdp_conversion_audit.md:247`.
4. **Placement.** Homepage replacing `taurra_testi_teaser` (recommended) — or the PDP, where every
   candidate quote is already printed in `taurra_face_reviews` and that section already opens with a
   highlighted pull-quote (`templates/product.json:1076-1078`). If PDP: between `taurra_versus` and
   `taurra_moneyback`, in which case the band should be dropped because the guarantee section follows
   immediately.
5. **Underline colour.** `secondary` #9E7B6E (3.41:1, a `DESIGN.md` token — recommended); the darker
   text-rose #C86848 already live in two sections (3.40:1 on `surface`, 3.11:1 on `neutral`, but not a
   `DESIGN.md` token — would need ratifying); or `tertiary` rose, which only passes on an ink ground
   (Proposal B). Rose #D97B5A on a light ground is 2.48-2.71:1 and is not recommended.
6. **Two type sizes missing from `DESIGN.md`:** the quote size (proposed: the live h3 rule, 22-28px,
   line-height 1.3) and the mobile heading size (proposed: the live h2 rule, 28px at 412px). Also: the
   `label` token is 11.52px but live eyebrows run 13.6px — which wins?
7. **Star colour.** Ink (recommended: 14.75:1, no second accent) or the page's current gold #E5A84B
   (1.71:1 on sandstone, a second accent)?
8. **Which quote.** Y. Edwards (recommended), Sophie, or Brad — or the Sascha T. line that concedes the
   price ("A bit pricey compared to a basic loofah, but the quality is clearly better."), which is the
   most credible and the least flattering.
9. **Is a dark ink block acceptable** as a section ground (Proposal B only)? `DESIGN.md` does not
   describe one.
10. **Found in passing, not part of this brief:** the homepage teaser shows "Alina K." and "Marcus T."
    with `verified_badge: true` under a "VERIFIED REVIEWS" badge (`templates/index.json:108-131`);
    neither name is in the review file. And `templates/page.advertorial-2.json:1562` says "90-Day Money
    Back Guarantee" against 30 days everywhere else. Both want a decision before the offer line is
    reused in a new banner; the returns policy page text is not in the repo and should be checked once
    against "30 days".
11. **`COMPONENTS.md:50`** specifies a "| Verified" badge on review cards. With the current data that
    line cannot be followed; should the component spec be amended to make the badge conditional?

