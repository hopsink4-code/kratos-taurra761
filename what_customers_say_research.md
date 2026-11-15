# "What customers say" — research and ranked design proposals

Owner: Nadil (via `@taurra-shop`) · Researched 2026-11-15 · Research only, no theme files touched.

**Status of this document:** complete. Sections 1 to 6 and the DECISION NEEDED block are all written.

---

## Read this first: three findings that change the brief

The brief assumes our 12 reviews are verified buyers quoted word for word. What is on disk and on the live page does not support that yet. None of this blocks a strong section, but it decides which labels the section can carry.

1. **"Verified buyer" is not supportable for these 12 reviews as they stand.** The product was created in the store on 2026-09-13 (from the live page's product JSON). Ten of the 12 reviews in `~/Taurra/Products/judgeme-import.csv` are dated before that day, the oldest 2023-03-01, and one reviewer is named "Amazon Customer". They are imported reviews, not purchases from taurra.store. Judge.me's own help centre says CSV-imported reviews are not marked verified ([Judge.me help](https://judge.me/help/en/articles/8223181-importing-reviews-using-judge-me-template)), and its Amazon import is likewise unverified ([Judge.me help](https://judge.me/help/en/articles/9813299-importing-reviews-from-amazon)). The live cards currently print "Verified" on all six because the fallback markup hardcodes it.
2. **"Copied word for word" cannot be confirmed, and the file suggests the bodies were edited.** Two of the 12 review titles carry exclamation marks; none of the 12 bodies do. One title is misspelt ("hygenic") and its body repeats the same sentence spelt correctly. Several bodies open by restating their title in tidier form. I cannot see the original source text, so I cannot say how far the bodies differ, only that they do not look untouched.
3. **The live section pairs reviewer names with faces that are not theirs.** `taurra-face-reviews.liquid` assigns six fixed headshots by card position. Slot 1 is a photo of a woman and renders beside "Brad". `face_reviews_spec.md` itself said "NO fabricated people. NO AI faces". All three proposals drop these avatars.

Also worth knowing: `reviews_wall_spec.md` lists 12 reviews, but its numbers 7 to 12 (Maya R., Priya S., Jess M., Lauren K., Hannah B., Sofía D.) are not in the import. The spec describes them as "six new" written in "natural voice". They are not live (checked today) and none are used anywhere below.

**What this means for the design:** every proposal below is written so it is truthful today, with stronger labels that switch on only when the data supports them (section 3.4).

---

## 1. Competitive teardown

**Coverage, stated plainly.** I read the raw HTML of five product pages on 2026-11-15: Bleue Bébé (the owner's "Blue Bebe" reference), Fatty15, Bathing Culture, Blueland and OLIPOP. Three gave usable review markup. Blueland and OLIPOP render their reviews with JavaScript, so only the star row was readable. Hers blocked the request and my Magic Spoon URL was a 404, so neither is analysed. Where I describe something I could not see, it is marked.

### 1.1 Bleue Bébé (the reference), read from the live page

Source: [bleuebebe.com/products/bleue-bebe-baby-bath-shell](https://bleuebebe.com/products/bleue-bebe-baby-bath-shell). The owner's screenshot description is accurate. The page text adds detail the screenshot does not show.

**The section, verbatim:**

- Aggregate: "★ 4.9 / 5 · 650+ reviews"
- Headline: "Best purchase, makes bath time so easy."
- Attribution: "Caitlin H., bathing on her own after a C-section"
- Chip prompt: "Tap your worry. See what mums who felt the same say now."
- Chips (8): All · C-section · Back pain · Calm baby · No slipping · Fits my sink · Easy to dry · Worth it
- Credibility line: "Every review is from a verified buyer, copied word for word."
- Cards: 19 in the page source. Each is five stars, a short title, the quote, a name, "✓ Verified buyer".
- Card titles are editorial hooks: "Lifesaver after a C-section", "Cried every bath, until this", "Even a tiny old sink", "No mildew, even when humid".

**Where it sits.** Buy box → video stories ("30K+ happy customers. Watch a real bath, standing up.") → problem → expert quote → founder story → features → three steps → **this section** → offer recap with price. It is the last piece of persuasion before the price is restated.

**What it does well:**

1. **The chips are audience segments, not product features.** "C-section" and "Back pain" let a visitor pick who she is, then read someone like her. The same angles headline the page ("Made for postpartum & C-section recovery"), so the chips continue the ad's promise.
2. **The headline is a person, not a slogan.** The attribution line carries the situation ("bathing on her own after a C-section"), which does the targeting.
3. **Card titles make the carousel scannable.** A reader can skim titles without reading a single quote.
4. **Proof is threaded through the whole page, not parked in one place.** Between most sections sits a single five-star quote matched to the claim just made. After the "three easy steps" block comes a review about hanging it to dry. The source has 37 "Verified buyer" labels in total.
5. **Counts are consistent.** "650+ reviews" appears four times and always matches.
6. **Competitors' bad reviews are used as the objection list.** "We read 728 one-to-three-star reviews of the most popular baby tubs" feeds a comparison table. This is a strong idea for our versus section later, though outside this brief.

**Where it is weak, and where we can beat it:**

1. **Every one of the 19 cards is five stars.** No distribution, no critical review, and no visible way to reach the other 630-odd. Baymard's DTC testing found exactly this reads as censorship (section 2, row 3). I could not see whether a full review widget loads further down by script; Loox's script is on the page.
2. **"Copied word for word" is not quite true of its own headline.** Caitlin H.'s card reads "Best purchase, makes bath time so easy, especially when I am on my own and post c section." The headline cuts the sentence and adds a full stop. One card titled "Well worth the money" shows a quote that never mentions money, so that quote has likely been excerpted too.
3. **No dates in the cards.** I could not check whether cards carry photos, since I read text only.
4. **The setting is loud.** Countdown timers, "98% Sold", emoji bullets. The review section inherits that pressure. Ours can be calmer and still more convincing.
5. **Chips with no counts.** A visitor cannot tell whether "Fits my sink" has two reviews or two hundred behind it.

One observation for context: our PDP already follows this template closely. Our video stories headline ("5K+ happy customers. Watch it in real hands. Tap play to watch real customers use The Polish.") mirrors theirs line for line.

### 1.2 Fatty15, read from the live page

Source: [fatty15.com/products/your-essential-fatty-acid](https://fatty15.com/products/your-essential-fatty-acid) and [fatty15.com](https://fatty15.com/).

- Star row beside the title: "4.8 | (8814 reviews)", followed by a "Review Summary" label.
- Homepage proof block: "130,000+ active fatty15 subscribers", "6,000+ 5 star reviews", and "70% of fatty15 customers report seeing or feeling benefits within 16 weeks" with the footnote "Based on a survey with 6,243 fatty customers."
- Full widget near the bottom, titled "What the fatty15 community is saying": 4.8, "Based on 8,814 reviews", distribution of 7.5k / 835 / 341 / 100 / 67, "94% would recommend these products".
- **Filters:** review search, star rating, product format, and a keyword set: Energy · Sleep · Mood · Appetite · Cognitive Function · Physical Appearance.
- Labels: "Verified Buyer" and "Verified Reviewer".
- Disclosure: "Some of the users featured above were compensated for sharing their experience with fatty15."

**Takeaway.** This is filter-by-outcome at scale. The keywords are the benefits a sceptic wants confirmed, the low-star counts are printed in full, and paid testimonials are disclosed. It is the transparent counterpart to Bleue Bébé's curated carousel.

### 1.3 Bathing Culture, read from the live page

Source: [bathingculture.com/products/16oz-refillable-rainbow-glass-mind-and-body-wash](https://bathingculture.com/products/16oz-refillable-rainbow-glass-mind-and-body-wash).

- Star row directly under the title: "Rated 4.7 out of 5 · 554 Reviews".
- No curated testimonial section anywhere on the page.
- One widget at the very bottom, after FAQ and related products: 4.7, distribution 477 / 24 / 20 / 13 / 20, "90% of reviewers would recommend this product to a friend", a customer photo and video strip, filters, and seven sort options including "Lowest Rating".
- Among the first reviews in the source is a three-star titled "wrong bottle".

**Takeaway.** This is the closest brand to ours in tone, and it does the least. It prints twenty one-star reviews and lets a three-star sit near the top. For a quiet-premium brand, plain disclosure is the persuasion.

### 1.4 Blueland and OLIPOP, partial

- Blueland ([hand soap starter set](https://www.blueland.com/products/hand-soap-starter-set)): "4.8 (40,769)" directly under the title, and a "Reviews" entry in the in-page anchor nav. The review block itself did not render without JavaScript.
- OLIPOP ([vintage cola](https://drinkolipop.com/products/vintage-cola)): no review content in the static HTML. Nothing to report.

### 1.5 Patterns that recur

| Pattern | Bleue Bébé | Fatty15 | Bathing Culture | Blueland |
|---|---|---|---|---|
| Star row and count directly under the product title | yes | yes | yes | yes |
| Curated quotes mid-page | yes, heavily | expert quotes | no | not visible |
| Full review list reachable | not visible | yes | yes | anchor link present |
| Star distribution bars | no | yes | yes | not visible |
| Critical reviews visible | no | yes | yes | not visible |
| Filter by topic or worry | hand-curated worries | mined keywords | generic filters | not visible |
| "Verified" labels | every card | yes | yes | not visible |
| Customer photos | not checked | not checked | dedicated strip | not visible |

Two tiers show up. An **editorial tier** (quote headline, worry chips, titled cards) sells. A **disclosure tier** (distribution, filters, low-star reviews) earns belief. Bleue Bébé has only the first. Bathing Culture has only the second. Fatty15 has both, in separate places.

**The opening for us.** A brand with 650 or 8,814 reviews cannot put both tiers in one section. We have 12, so we can. Every review, the distribution, and the three-star fit in a single screen-and-a-half, under a quote headline and worry chips. Bleue Bébé says "every review is from a verified buyer" and shows 19 of 650. We can say "all twelve are here" and have it be visibly true. Our small number, shown in full, is the one thing the reference cannot copy.

---

## 2. Conversion findings

Each claim is graded. **Independent** means an academic or non-vendor research body. **Vendor** means a review-platform company reporting on its own customers, which is almost always "shoppers who clicked X converted more than shoppers who did not", a comparison inflated by self-selection. **Unverified** means I did not retrieve a source for it in this session.

| # | Question | What the evidence says | Grade | What it means for 12 reviews |
|---|---|---|---|---|
| 1 | Does review volume matter? | A product with five reviews is 270% more likely to be bought than one with none; nearly all of the gain arrives within the first 10 reviews ([Spiegel Research Center, Northwestern](https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales); the "first 10" detail via [Amazon Buy with Prime summary](https://buywithprime.amazon.com/blog/turn-customer-reviews-into-sales)). | Independent, single-retailer data, 2017 | Twelve clears the threshold. Our problem is credibility and presentation, not count. There is no reason to make 12 look like more. |
| 2 | Is a near-perfect score best? | Spiegel, as reported by secondary sources, finds purchase likelihood peaks around 4.2 to 4.7 and falls as ratings approach 5.0 ([MarketingProfs summary](https://www.marketingprofs.com/charts/2017/32629/the-measurable-impact-that-reviews-and-ratings-have-on-sales)). A PowerReviews benchmark instead puts the peak at 4.75 to 4.99 ([PowerReviews](https://www.powerreviews.com/category/benchmarks/page/2/)). | Independent vs vendor, conflicting | Our true average is 4.75 (57 ÷ 12). It is fine under either reading. Display "4.8" and never round further. |
| 3 | Do shoppers want to see negative reviews? | 53% of test users actively sought out negative reviews; 95% relied on reviews at all ([Baymard](https://baymard.com/blog/user-ratings-distribution-summary)). On DTC sites, "the inability to find critical reviews can lead users to believe that the site is censoring user-generated reviews" ([Baymard](https://baymard.com/blog/user-reviews-dtc)). | Independent, usability testing | Our one 3-star (Jack Harvey) is an asset. It should be visible without effort, not sorted to the end of a carousel. |
| 4 | Star distribution display | "Users rely on ratings distribution summaries even more than the content of individual reviews"; 90% of users who wanted specific ratings tried to click the bars; the summary should be a bar chart, clickable, expanded by default, mutually exclusive, and hidden only at five or fewer ratings ([Baymard](https://baymard.com/blog/user-ratings-distribution-summary)). | Independent | Show the 10 / 1 / 1 / 0 / 0 bars and make them filters. Blue Bebe's section, as described, has no distribution. |
| 5 | How much do on-site reviews move DTC buyers? | Less than on marketplaces. 62% of DTC users said they would look for third-party reviews; 29% left the site to do so during testing; "no users were observed to be swayed by review content" on DTC sites. Baymard's advice: if you show reviews, add authenticity signals "such as star-rating filters and user-generated photos" and make negatives findable ([Baymard, 2022](https://baymard.com/blog/user-reviews-dtc)). | Independent, qualitative | Temper expectations. This section's job is to remove the suspicion of curation, not to persuade through volume. |
| 6 | Verified-buyer labels | Purchase likelihood rises about 15% when reviews are from verified buyers rather than anonymous reviewers (Spiegel, via [Lipscore summary](https://lipscore.com/blog/product-reviews-increase-your-online-sales-by-270/)). | Independent, secondary citation | The label is worth having, which is exactly why it must be true. See section 3.4. |
| 7 | Photos vs text only | Shoppers who interact with visual UGC convert 114.4% higher on average; 72% to 85% say they are more likely to buy when reviews include photos ([PowerReviews](https://www.powerreviews.com/visual-ugc-interactor-impression-conversion/), [PowerReviews](https://www.powerreviews.com/how-visual-ugc-became-fundamental/)). Baymard independently recommends user photos as an authenticity signal ([Baymard](https://baymard.com/blog/user-reviews-dtc)). | Vendor for the size of the effect; independent for the direction | Four of our 12 reviews have customer photos, all live on the CDN. Use them. Do not use stock faces. |
| 8 | Filtering by topic or worry | Shoppers who click filter tags convert 78.6% higher, star filters 89.3%, review search 260.7% ([PowerReviews](https://powerreviews.com/?p=28666)). Yotpo only shows a topic filter when the term appears in at least six published reviews ([Yotpo support](https://support.yotpo.com/reviews-widget-smart-filters)). I found no independent or controlled test. | Vendor, correlational | Treat the lift numbers as folklore. The pattern is still useful as an index of objections. Detail in section 2.1. |
| 9 | Review-count honesty | US: it is an unfair or deceptive practice to create or disseminate a review or testimonial that materially misrepresents that the reviewer exists, used the product, or what their experience was ([16 CFR 465.2, via Cornell LII](https://www.law.cornell.edu/cfr/text/16/465.2)); the FTC also warns that organising reviews so negatives are hard to find "could be problematic" ([summary](https://www.consumerfinancemonitor.com/2024/08/20/ftc-issues-final-rule-to-fight-fake-product-reviews/)). Canada: "anyone who writes or permits writing reviews that give a false or misleading impression to consumers could be liable under the Competition Act" ([Competition Bureau](https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html)); FlightHub paid $5M over fake reviews ([Norton Rose Fulbright](https://www.nortonrosefulbright.com/en-ca/knowledge/publications/41049288/fake-reviews-competition-bureau-warns-businesses-of-stiff-penalties-associated-with-online-reviews)). | Regulatory | This is not legal advice. It is the reason the labels in section 3.4 are conditional. |
| 10 | Specific quotes beat generic praise | Widely repeated in CRO writing. I did not retrieve a study for it in this session. | Unverified [ASSUMPTION] | Reasonable on its face and consistent with rows 3 and 5. It guides the headline choice but I am not claiming a measured lift. |
| 11 | Where reviews sit in the scroll | No independent source retrieved. | Unverified [ASSUMPTION] | Placement advice in section 4 is reasoning, not evidence. |

### 2.1 Filter-by-worry, specifically

**How stores implement it.** Three approaches recur:

- **Generated topics.** The review platform mines frequent terms and shows them as chips. Yotpo's Smart Filters do this and reorder chips daily by click count ([Yotpo support](https://support.yotpo.com/reviews-widget-smart-filters)). This needs volume. Yotpo's floor is six reviews mentioning a term.
- **Reviewer attributes.** The review form asks structured questions and the widget filters on the answers. [ASSUMPTION: this is how Okendo-style attribute filters work; I found no Okendo source in this session.]
- **Hand-curated worry chips.** The brand tags reviews against objections it already knows from support and ads. Blue Bebe's "Tap your worry" is this approach, judging by labels like "C-section mumma" that read as editorial rather than mined. [ASSUMPTION: inferred from the owner's screenshot description; I could not load their page.]

**Does it measurably help.** The only numbers I found are vendor reports of clickers versus non-clickers (row 8). Someone who taps a "lather" chip was already a more serious shopper. Nobody has shown the chip caused the purchase. The honest position is that worry chips are a low-cost navigation aid with a plausible mechanism and no proven lift.

**How to do it without faking data.** Five rules, all followed in section 4:

1. A review appears under a chip only if it contains a literal phrase about that worry. Section 3.3 lists the phrase for every assignment.
2. Each chip shows its real count. With 12 reviews the counts are 4 to 7.
3. A chip never hides a critical review that matches it. The 3-star is about lather, so it appears under the lather chip.
4. No chip for a worry that no review addresses. For example, no review mentions sensitive skin, so there is no sensitive-skin chip.
5. An "All 12" state is always one tap away and is the default.

At 12 reviews, a chip does not really filter a database. It answers "did anyone like me have this doubt", which is what Blue Bebe's framing is selling. That works at our size as long as the counts are shown.

---

## 3. Our constraints and data

### 3.1 Why the live section says "0.0 average · 0 reviews"

Confirmed against the live PDP today (`https://taurra.store/products/silicone-body-scrubber-taurra`):

- The subline renders `0.0 average · 0 reviews`.
- The six cards are the hardcoded fallback (Brad, Amazon Customer, Sascha T., Y. Edwards, Sophie, Rocky Tkalcic), not live data.
- The Judge.me widget at the bottom of the page renders `data-average-rating='0.00'` and "Be the first to write a review".
- The buy box separately prints `4.8/5 — 12 reviews`, so the page currently contradicts itself in three places.

**Cause.** Judge.me holds zero reviews for this product (the import is gone, as `reviews_wall_spec.md` also notes). The `judgeme.review_widget_data` metafield still exists but now carries a zero aggregate and no reviews. The section handles "metafield missing" but not "metafield present and empty":

```liquid
{%- comment -%} sections/taurra-face-reviews.liquid, lines 30-40 {%- endcomment -%}
if tfr_data != blank and tfr_data.reviews != blank        <- reviews empty, so cards fall back (correct)
...
if tfr_data != blank and tfr_data.average_rating != blank  <- "0.00" is not blank, so this branch runs
  assign tfr_avg = tfr_data.average_rating | plus: 0 | round: 1   <- 0.0
  assign tfr_count = tfr_data.number_of_reviews                   <- 0
```

So the cards and the subline disagree: cards take the fallback, the subline takes the empty live data. I inferred the metafield's contents from the rendered output and did not read it through the Admin API; the rendered values match this explanation exactly.

**Fix.** Section 5.0 has both the two-line hotfix and the structural fix.

### 3.2 The 12 reviews (source: `~/Taurra/Products/judgeme-import.csv`)

Ratings: ten 5-star, one 4-star, one 3-star. Sum 57, average 4.75, displayed as 4.8. Four have customer photos, all returning HTTP 200 on the Shopify CDN today.

| ID | Name | ★ | Date | Photo | Review body (as in the import) |
|---|---|---|---|---|---|
| R1 | W.S | 5 | 2024-02-10 | yes | Switched from a loofah and I'm never going back. It lathers up great with just a little body wash, rinses clean in seconds, and hangs on the hook to dry. My skin feels smoother after a week of use. Worth every penny. |
| R2 | Brad | 5 | 2026-09-16 | yes | Honestly a really solid scrubber. The silicone feels premium, the bristles are firm but not scratchy, and it doesn't get that gross slimy feeling like my old loofah did. Highly recommend. |
| R3 | Mayco | 4 | 2024-08-20 | yes | Wasn't expecting much but this thing is great. The texture is gentle enough for daily use but you can still feel it exfoliating. Rinses off instantly and dries on the hook. My skin texture is noticeably better after two weeks. |
| R4 | Amazon Customer | 5 | 2026-09-13 | yes | Makes for a noticeably better shower. The bristles create a good lather with any body wash and it's way more hygienic than a pouf. Easy to clean and it looks good hanging in the shower. |
| R5 | Videogamefan | 5 | 2026-04-25 | no | Stop using your hands — buy this instead. Your body will thank you. The exfoliation is real but gentle, and it works with any body wash. Cleaning it takes five seconds. Should have bought one sooner. |
| R6 | G. M. | 5 | 2023-03-01 | no | A really nice and hygienic body scrubber. Non-porous silicone means no bacteria buildup like a regular loofah. It feels well made and the hanging hook is smart. Very happy with it. |
| R7 | Jack Harvey | 3 | 2026-08-25 | no | Works fine but the lather is a bit limited with bar soap. Way better with liquid body wash. Still cleaner and more hygienic than my old loofah, so I'm keeping it. |
| R8 | Y. Edwards | 5 | 2026-08-22 | no | Buy it. Simple as that. Feels great, cleans easily, and the quality is obvious the moment you pick it up. |
| R9 | Sascha T. | 5 | 2026-09-05 | no | A bit pricey compared to a basic loofah, but the quality is clearly better. Feels well made, easy to keep clean, and it dries fast. Happy with it. |
| R10 | Rocky Tkalcic | 5 | 2026-04-28 | no | Noticeably smoother skin after the first week. The exfoliation level is spot on — enough to make a difference without being harsh. Excellent quality silicone. |
| R11 | Joshua | 5 | 2025-09-01 | no | Good product. Feels well made and works exactly as described. Very happy with it. |
| R12 | Sophie | 5 | 2026-08-16 | no | 5/5 durable product. Survived a month of daily showers with zero wear. The silicone is thick and the texture hasn't softened at all. Will buy again as a gift. |

Photo files: `polish-review-photo-1.jpg` (R1), `-3.jpg` (R2), `-4.jpg` (R3), `-2.jpg` (R4), all under `cdn.shopify.com/s/files/1/0996/9267/5442/files/`. I opened photo 1: it is a plain customer-style shot of a grey scrubber on a sink edge, which is the kind of unpolished image that reads as genuine.

One content caution: R6 says "no bacteria buildup". `reviews_wall_spec.md` bans bacteria and lab claims in our own copy. R6 stays in the full set, because removing it would be filtering, but it is never used as a headline, pull-quote or highlighted phrase. [ASSUMPTION: a featured customer quote making an objective hygiene claim can be treated as the brand's own claim; I did not retrieve the endorsement guidance in this session.]

### 3.3 Worry chips derived from the actual text

Every assignment is backed by a phrase in the review. Every review appears under at least one chip.

| Chip label | Count | Reviews and the phrase that qualifies each |
|---|---|---|
| Leaving the loofah | 6 | R1 "Switched from a loofah and I'm never going back" · R2 "doesn't get that gross slimy feeling like my old loofah did" · R4 "way more hygienic than a pouf" · R6 "like a regular loofah" · R7 "cleaner and more hygienic than my old loofah" · R9 "compared to a basic loofah" |
| Does it lather | 4 | R1 "lathers up great with just a little body wash" · R4 "a good lather with any body wash" · R5 "works with any body wash" · **R7 (3★)** "the lather is a bit limited with bar soap. Way better with liquid body wash" |
| Rough on skin | 4 | R2 "firm but not scratchy" · R3 "gentle enough for daily use but you can still feel it exfoliating" · R5 "real but gentle" · R10 "enough to make a difference without being harsh" |
| Keeping it clean | 7 | R1 "rinses clean in seconds, and hangs on the hook to dry" · R3 "Rinses off instantly and dries on the hook" · R4 "Easy to clean" · R5 "Cleaning it takes five seconds" · R6 "the hanging hook is smart" · R8 "cleans easily" · R9 "easy to keep clean, and it dries fast" |
| Worth the price | 4 | R1 "Worth every penny" · R5 "Should have bought one sooner" · R8 "the quality is obvious the moment you pick it up" · R9 "A bit pricey compared to a basic loofah, but the quality is clearly better" |
| Built to last | 5 | R2 "The silicone feels premium" · R6 "It feels well made" · R10 "Excellent quality silicone" · R11 "Feels well made and works exactly as described" · R12 "Survived a month of daily showers with zero wear" |

Worries I looked for and did not find in any review, so no chip: sensitive skin, back reach or size, smell, suction or hook strength, shipping.

### 3.4 Honesty framing: what the section may say today, and what unlocks more

| Element | Truthful today | Unlocks when |
|---|---|---|
| Aggregate | "4.8 out of 5 · 12 reviews" plus the 10 / 1 / 1 / 0 / 0 bars | Always computed from the reviews actually rendered, so it cannot drift |
| Credibility line | "All twelve reviews are here. Nothing filtered out, the three-star included." | This is checkable by the reader on the page, which is why it is stronger than a claim they must take on trust |
| "Word for word" | Not yet | Owner confirms the import bodies match the original customer text, or supplies the originals to replace them |
| "Verified buyer" per card | Not shown | A review is collected by Judge.me from a fulfilled taurra.store order. The data model carries a per-review flag, off by default |
| Review dates | Owner decision, see below | — |
| Reviewer faces | Removed | Never, unless a customer supplies their own photo |
| Customer product photos | Shown on R1 to R4 | Owner confirms the four photos came with these reviews |

**Dates.** Ten reviews predate the product's creation in the store. Showing "March 2023" on a store that opened this product in September 2026 is honest but invites the question. Hiding dates is not a false statement, but pairing hidden dates with a "verified buyer" label would be. My recommendation: show month and year, and if these reviews came from an earlier marketplace listing of the same product, say so in one quiet line under the aggregate ("Reviews include purchases from our earlier marketplace listing"). [ASSUMPTION: I do not know the reviews' true origin. Only the owner does.]

**The durable fix** is outside this section's scope but decides its future: switch on Judge.me review requests for real taurra.store orders. The page claims 5,000+ customers. Even a small response rate would replace this imported set with verified reviews, at which point every stronger label above becomes true and the same section renders them without a rebuild.

### 3.5 Brand law that binds the design

From `DESIGN.md`, `COMPONENTS.md`, `MOTION.md` and the brief:

- Type: Libre Caslon Display for the headline, Inter for everything else. The current section imports **DM Sans** from Google Fonts, which breaks this and adds a render-blocking request. The rebuild removes it.
- Colour: ink `#1F1410`, surface `#FBF1E5`, neutral `#F5E6D8`, rose `#D97B5A`. No gradients.
- **Conflict to flag: the rose highlight.** The brief asks for a rose highlight on the headline phrase. `DESIGN.md` rose `#D97B5A` as text measures 2.71:1 on surface and 3.03:1 on white (computed), so it fails or barely scrapes the 3:1 floor for large text, and `DESIGN.md` reserves rose as "the sole driver for interaction". The page already has an answer: the video stories headline uses a darker text-only rose, `--tvid-rose-text: #C86848`, which measures 3.40:1 on surface and 3.80:1 on white. That passes for large text only. All proposals reuse that token, on the headline only, never at body size. Build note: a store-wide rule forces heading spans to ink with `!important`; `sections/taurra-video-stories.liquid` lines 64 to 67 hold the ID-selector override to copy.
- **Conflict to flag: gold stars.** The page uses gold `#E5A84B` stars (Phase B commit). `DESIGN.md` says not to mix other accents with rose, and gold measures 1.88:1 on surface, below the 3:1 expected of meaningful graphics. I keep gold for consistency with the rest of the page on one condition: the rating is always printed as a number beside the stars, so nothing depends on the star colour. Ink stars would satisfy both rules outright. Owner's call, one CSS variable either way.
- Cards: surface background, 20px radius, 24px padding, reveal with stagger. Hover lift of 4px is allowed by `COMPONENTS.md`.
- Sliders: scroll-snap, no autoplay anywhere, arrows 44px, edge fades.
- Motion: 150 / 250 / 400ms, fade plus 12px rise on entry, once. `prefers-reduced-motion` respected.
- Header: no pills or bubbles. The current "Real customers" clay pill goes. A plain Inter label replaces it.
- Captions and metadata: ink at 78%, never the secondary colour below 24px.
- Voice: quiet-premium, no exclamation marks. Our 12 review bodies contain none.
- Shrine: margins in steps of 3, block names 25 characters or fewer.
- The "5K+ happy customers" claim stays where it is (video stories headline). This section adds no customer-count claim of its own.

---

## 4. Three ranked design proposals

Ranking: **A (recommended) → B → C.** All three use the same content decisions, set out once in 4.0.

### 4.0 Decisions shared by all three

**Headline quote.** The first sentence of R1, complete and unaltered:

> "Switched from a loofah and I'm **never going back**."
> W.S · five stars · switched from a loofah

Highlighted phrase: "never going back", in the page's text rose `#C86848`.

Why this one, against the alternatives:

| Candidate | For | Against |
|---|---|---|
| **R1 "Switched from a loofah and I'm never going back."** | Names the thing every visitor currently owns, so it meets them where they are. States a decision, not an adjective. A whole sentence, so nothing is trimmed (Bleue Bébé's headline is trimmed). R1 has a customer photo. Nine words: two lines on desktop, three on mobile. Echoes the problem section higher on the page. | Reviewer name is initials only. Dated 2024, before the store listed the product. |
| R9 "A bit pricey compared to a basic loofah, but the quality is clearly better." | The best objection-handler we have. | Leading the section with "pricey" plants the worry in people who did not have it. Better as the third card. |
| R2 "…it doesn't get that gross slimy feeling like my old loofah did." | Most vivid sensory detail in the set. | It is a fragment from mid-sentence, and "gross slimy" at display size is off-register for a quiet-premium serif headline. |
| R8 "Buy it. Simple as that." | Confident, short. | Says nothing a sceptic can use. |
| R5 "Should have bought one sooner." | Clean regret-reversal line. | Reviewer name is "Videogamefan". |

The attribution uses only what the review itself says. Bleue Bébé's "bathing on her own after a C-section" comes from Caitlin's own words, and ours follows the same rule: "switched from a loofah" is R1's opening clause.

**Card titles.** Bleue Bébé's titles are editorial. Ours are a verbatim fragment of each review, so no word in a card is ours:

| ID | Card title (verbatim fragment) | Chips it sits under |
|---|---|---|
| R1 | Never going back | loofah, lather, clean, price |
| R2 | Firm but not scratchy | loofah, skin, last |
| R3 | Gentle enough for daily use | skin, clean |
| R4 | A good lather with any body wash | loofah, lather, clean |
| R5 | Real but gentle | lather, skin, clean, price |
| R6 | The hanging hook is smart | loofah, clean, last |
| R7 | A bit limited with bar soap | loofah, lather |
| R8 | Simple as that | clean, price |
| R9 | The quality is clearly better | loofah, clean, price |
| R10 | Smoother skin after the first week | skin, last |
| R11 | Works exactly as described | last |
| R12 | A month of daily showers with zero wear | last |

**Display order (all proposals).** R1, R2, R9, R7, R3, R12, R4, R10, R5, R8, R6, R11.

This order is deliberate and worth stating to the owner. It is not "best first". The first four are the headline review with its photo (R1), the most recent photo review (R2), the price objection (R9) and the three-star (R7). Whatever a visitor sees first, on any device, includes the critical review. The current section sorts by rating, which pushes the three-star and four-star to the end where the fallback never shows them.

**Section copy** (quiet-premium, no exclamation marks):

- Eyebrow: `What customers say`
- Aggregate: `4.8 out of 5 · 12 reviews`
- Chip prompt: `Pick your question. Read what customers said about it.`
- Credibility line: `All twelve reviews are here. Nothing filtered out, the three-star included.`
- Stronger credibility line, only once section 3.4 is satisfied: `Every review is from a verified buyer, shown word for word.`
- Expand control: `Show all twelve`
- Filter status, announced to screen readers: `Showing 4 of 12`

**Reply under the three-star (proposed, needs owner sign-off).** Baymard recommends answering negative reviews and reports most sites do not ([Baymard](https://baymard.com/blog/respond-to-negative-user-reviews)). Under R7:

> Taurra: Silicone holds less lather from a bar than mesh does. A liquid wash works best.

[ASSUMPTION: this is product-true. The owner should confirm before it ships.] It turns our only critical review into usage guidance, which is the most useful thing a three-star can do.

**Component rules, all proposals:**

- No reviewer faces. Customer product photos on R1 to R4 only, 64px, radius 10px, tap to enlarge.
- Chips are squared buttons (radius 10px, hairline border), not pills, each with its real count. Selected state: ink fill, bone text. Rose is not used on chips, because rose is reserved for the page's one action.
- "Verified buyer" renders only when a review's flag is on. Today, none.
- Stars always accompanied by the number.
- Section anchor `#reviews`. The buy-box rating row ("4.8/5 — 12 reviews") should link to it, matching the star-row pattern in section 1.5.
- Entry: fade plus 12px rise, 400ms, 70ms stagger, once. Filter change: 250ms opacity. No autoplay. All motion off under `prefers-reduced-motion`.

---

### 4.1 Proposal A — "All twelve" (RECOMMENDED)

A full-disclosure wall. Quote headline on the left, rating and clickable distribution on the right, worry chips, then a grid of every review.

**Desktop (1440)**

```
 WHAT CUSTOMERS SAY

 "Switched from a loofah and I'm           4.8  ★★★★★
  never going back."                       out of 5 · 12 reviews
  ───────────────── (rose text)
                                            5 ★  ████████████████████  10
 W.S · five stars · switched from a loofah  4 ★  ██                     1
                                            3 ★  ██                     1
                                            2 ★                         0
                                            1 ★                         0

 Pick your question. Read what customers said about it.
 [All 12] [Leaving the loofah 6] [Does it lather 4] [Rough on skin 4]
 [Keeping it clean 7] [Worth the price 4] [Built to last 5]

 All twelve reviews are here. Nothing filtered out, the three-star included.

 ┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐
 │ R1  ★★★★★  photo  │ │ R2  ★★★★★  photo  │ │ R9  ★★★★★         │
 └───────────────────┘ └───────────────────┘ └───────────────────┘
 ┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐
 │ R7  ★★★  + reply  │ │ R3  ★★★★   photo  │ │ R12 ★★★★★         │
 └───────────────────┘ └───────────────────┘ └───────────────────┘

                        [ Show all twelve ]
```

- Header: two columns, 7 / 5. Headline in Libre Caslon Display, about 48px, two lines. Rating panel right-aligned to the grid edge.
- Distribution: five rows, bars in ink at 78%, track in neutral `#F5E6D8`. Each row is a button that filters to that rating. Zero-count rows are shown but not clickable.
- Grid: three columns, 24px gap, cards top-aligned. Six cards shown, "Show all twelve" reveals the rest in place.
- When a chip or a bar is active, every match is shown (at most seven) and the expand control hides.

**Mobile (412)**

```
 WHAT CUSTOMERS SAY

 "Switched from a loofah
  and I'm never going
  back."
 W.S · five stars · switched
 from a loofah

 4.8 ★★★★★ · 12 reviews
 5 ★ ██████████████  10
 4 ★ █                1
 3 ★ █                1
 2 ★                  0
 1 ★                  0

 Pick your question.
 [All 12][Leaving the loofah 6][Does it l…  → scrolls sideways, edge fade

 All twelve reviews are here. Nothing
 filtered out, the three-star included.

 ┌ R1 ───────────────────┐
 ┌ R2 ───────────────────┐
 ┌ R9 ───────────────────┐
 ┌ R7 (three-star) ──────┐

      [ Show all twelve ]
```

- Headline about 30px. Distribution stays visible; Baymard found filtering collapses when the bars are hidden (7% used it).
- Chips in one horizontally scrolling row, 44px tall, with the 48px edge fade from `COMPONENTS.md`.
- Cards in one column, four shown, then the expand control. No horizontal card scrolling, so no overflow risk.

**Card anatomy**

```
 ★★★★★  5                              Sep 2026
 Firm but not scratchy
 "Honestly a really solid scrubber. The silicone feels
 premium, the bristles are firm but not scratchy, and it
 doesn't get that gross slimy feeling like my old loofah
 did. Highly recommend."
 [photo]  Brad
```

Full review text, never truncated. The longest body is 226 characters, so no "read more" is needed.

**Slot map**

| Slot | Desktop | Mobile | Review |
|---|---|---|---|
| Headline | — | — | R1, first sentence |
| 1 | row 1 | visible | R1 W.S (photo) |
| 2 | row 1 | visible | R2 Brad (photo) |
| 3 | row 1 | visible | R9 Sascha T. (price) |
| 4 | row 2 | visible | R7 Jack Harvey (three-star, with reply) |
| 5 | row 2 | after expand | R3 Mayco (four-star, photo) |
| 6 | row 2 | after expand | R12 Sophie (durability) |
| 7 to 12 | after expand | after expand | R4 (photo), R10, R5, R8, R6, R11 |

**Interaction**

- Chips and distribution bars are one mutually exclusive group, as Baymard recommends for rating filters. Tap one, the grid filters in place with a 250ms fade. Tap "All 12" to reset.
- Card hover on desktop: 4px lift with the `COMPONENTS.md` shadow. No tap-to-expand, since nothing is truncated.
- Photo tap opens the full-size image. Version one is a plain link, which needs no script. A native dialog is an optional refinement; the theme has no dialog component to reuse today.
- Keyboard: chips and bars are real buttons with `aria-pressed`. The result count is announced.
- Without JavaScript, all twelve cards render and the chips are hidden.

**Why it converts**

- It answers the suspicion Baymard found on DTC sites, that only flattering reviews are shown, in a way the visitor can verify by counting (section 2, rows 3 and 5).
- It has the distribution summary users rely on more than individual reviews (row 4), which the reference lacks.
- The three-star is in the first four cards with a helpful reply. Negative reviews are what 53% of users go looking for.
- It keeps what the reference does well: a human headline, worry chips, titled cards.
- It uses the four customer photos, the authenticity signal Baymard names (row 7).
- It stays honest as the data changes. Add a review and every number updates.

**Tradeoffs**

- Tallest collapsed footprint of the three on desktop, roughly 1,000px. [ASSUMPTION: estimate from the wireframe, not a render.]
- Less like the reference at first glance. It is a grid, not a carousel.
- The distribution makes "12" unmissable. I think that is the point, but it sits two sections above "5K+ happy customers" (see open questions).

---

### 4.2 Proposal B — "The reference, done honestly"

The Bleue Bébé structure nearly beat for beat: quote headline, aggregate top right, chips, credibility line, horizontal carousel. With honest counts on the chips, the three-star in view, and verbatim titles.

**Desktop (1440)**

```
 WHAT CUSTOMERS SAY                                  ★ 4.8 out of 5 · 12 reviews
                                                     10 five-star · 1 four · 1 three
 "Switched from a loofah and I'm
  never going back."
 W.S · five stars · switched from a loofah

 Pick your question. Read what customers said about it.
 [All 12] [Leaving the loofah 6] [Does it lather 4] [Rough on skin 4] …

 All twelve reviews are here. Nothing filtered out, the three-star included.

 ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌─────
 │ R1       │ │ R2       │ │ R9       │ │ R7  →         ( ‹ ) ( › )
 └──────────┘ └──────────┘ └──────────┘ └─────
```

- Three cards and a peek of the fourth, 360px cards, 24px gap. Arrows per `COMPONENTS.md`: 44px circles, fading in on section hover.
- The peeking fourth card is R7, so the three-star is partly visible before any interaction.
- Distribution as one line of text rather than bars, to stay close to the reference. Baymard found text-only breakdowns weaker than bars.

**Mobile (412)**

```
 WHAT CUSTOMERS SAY
 ★ 4.8 out of 5 · 12 reviews

 "Switched from a loofah
  and I'm never going back."
 W.S · five stars · switched from a loofah

 [All 12][Leaving the loofah 6][Does …  →

 All twelve reviews are here…

 ┌ R1 ──────────────┐ ┌ R2
 │                  │ │        → swipe, 85% card width
 └──────────────────┘ └──
```

**Slot map.** Carousel positions 1 to 12 follow the shared order: R1, R2, R9, R7, R3, R12, R4, R10, R5, R8, R6, R11. Card anatomy as in A.

**Interaction.** Native scroll-snap, no autoplay. A chip filters the track and scrolls it back to the start. Arrows disable at either end.

**Why it converts.** It is the pattern the owner liked, with the weaknesses in 1.1 fixed: counts on chips, mixed ratings, verbatim titles, a headline that really is word for word. It is also the shortest section, about 560px on desktop [ASSUMPTION: estimate], and the smallest build because the existing section already has the scroll-snap track.

**Tradeoffs**

- A carousel hides most of its content. On mobile the three-star is three swipes away, so the "nothing filtered out" line asks for trust that A simply demonstrates. [ASSUMPTION: that most visitors do not swipe past the first cards. I did not retrieve carousel-engagement research in this session.]
- No clickable distribution, so it gives up the best-evidenced element in section 2.
- A filtered carousel of four cards looks thin on desktop.
- Horizontal tracks are where this theme has had overflow bugs before (the Testimonials Pro 1237px issue).

---

### 4.3 Proposal C — "One doubt at a time"

An editorial layout with no filter interaction. Each worry becomes a short serif question with the reviews that answer it set beside it. Then a plain list of all twelve.

**Desktop (1440)**

```
 WHAT CUSTOMERS SAY                                   4.8 out of 5 · 12 reviews

 "Switched from a loofah and I'm never going back."
 W.S · five stars · switched from a loofah

 ─────────────────────────────────────────────────────────────────────────────
 Better than a loofah?      │ R2 Brad (photo)        │ R4 Amazon Customer (photo)
 ─────────────────────────────────────────────────────────────────────────────
 Does it lather?            │ R1 W.S (photo)         │ R7 Jack Harvey ★★★ + reply
 ─────────────────────────────────────────────────────────────────────────────
 Too rough for every day?   │ R3 Mayco ★★★★ (photo)  │ R10 Rocky Tkalcic
 ─────────────────────────────────────────────────────────────────────────────
 Worth paying more?         │ R9 Sascha T.           │ R12 Sophie
 ─────────────────────────────────────────────────────────────────────────────

 ▸ Read all twelve reviews        (opens: distribution bars + R5, R6, R8, R11
                                   and the eight above, as a plain list)
```

- Four rows, each a 4 / 4 / 4 grid: the question in Libre Caslon Display at about 28px, then two full reviews. Hairline rules between rows, no card backgrounds.
- "Read all twelve reviews" is a native disclosure element. Inside: the distribution bars and all twelve in the shared order.

**Mobile (412).** Each row stacks: question, then its two reviews. Roughly 2,200px tall before the disclosure. [ASSUMPTION: estimate.]

**Slot map**

| Row | Question | Left | Right |
|---|---|---|---|
| 1 | Better than a loofah? | R2 | R4 |
| 2 | Does it lather? | R1 | R7 (three-star, with reply) |
| 3 | Too rough for every day? | R3 (four-star) | R10 |
| 4 | Worth paying more? | R9 | R12 |
| Disclosure | All twelve | R5, R6, R8, R11 appear only here | |

**Interaction.** None beyond the disclosure and photo enlarge. No JavaScript is required.

**Why it converts.** It is the purest objection handling: the doubt is named, then answered by two customers, one of them often with a photo. The lather row pairs a five-star with the three-star, which reads as fair. It suits a small review set, because it never pretends to be a database. It is the most on-brand of the three.

**Tradeoffs**

- The brand chooses the pairings, so it is the most curated layout. A third of the reviews sit behind a disclosure, which is the pattern Baymard warns about. The always-visible aggregate and the "all twelve" link reduce this but do not remove it.
- The tallest on mobile.
- The questions are our words. The other proposals put only the customers' words on screen, apart from chip labels.
- It does not scale. Review 13 needs a human to decide where it goes.
- Furthest from what the owner showed.

---

### 4.4 Side by side

| | A — All twelve | B — Reference, done honestly | C — One doubt at a time |
|---|---|---|---|
| Rank | **1** | 2 | 3 |
| Quote headline with rose phrase | yes | yes | yes |
| Worry chips | yes, with counts | yes, with counts | replaced by question rows |
| Clickable star distribution | yes | text line only | inside disclosure |
| Three-star visible without interaction | yes, on both breakpoints | partly on desktop, no on mobile | yes |
| All twelve visible | one tap | swipe | one tap |
| Closeness to the reference | medium | high | low |
| Collapsed height, desktop / mobile | ~1,000 / ~1,500px | ~560 / ~640px | ~900 / ~2,200px |
| JavaScript | ~30 lines | ~30 lines | none |
| Overflow risk on mobile | low | medium | low |
| Copes as reviews grow | yes, add pagination past ~24 | yes | no |

Heights are estimates from the wireframes. [ASSUMPTION]

**Placement, all proposals.** Keep the section in its current slot (seventh, after the orbit film, before the UGC gallery) and give it the `#reviews` anchor. That mirrors the reference, where reviews follow the "how it works" content. It also needs no template reordering. [ASSUMPTION: placement reasoning, not evidence; see section 2, row 11.]

---

## 5. Implementation plan

This document is research, not a build spec. Under the repo's routing rule, any of this ships only through a spec `.md` from `@taurra-shop`. Nothing below has been built or tested.

### 5.0 Shared groundwork (needed whichever proposal is chosen)

**Step 1. Hotfix for "0.0 average · 0 reviews".** This can ship today, ahead of any redesign. Replace lines 34 to 40 of `sections/taurra-face-reviews.liquid`:

```liquid
assign tfr_count = tfr_data.number_of_reviews | plus: 0
if tfr_count > 0 and tfr_data.average_rating != blank
  assign tfr_avg = tfr_data.average_rating | plus: 0 | round: 1
  assign tfr_subline = tfr_avg | append: ' average · ' | append: tfr_count | append: ' reviews'
else
  assign tfr_subline = section.settings.subheading
endif
```

A zero or missing count now falls back to the section setting, which the live template already holds as "4.8 average · 12 reviews". Untested; verify on a preview theme.

There is nothing to repair in the metafield itself. Judge.me owns it, and it is correctly reporting that Judge.me holds no reviews for this product. The two real remedies are to re-import the CSV in the Judge.me admin (an owner action, which also revives the bottom widget, with reviews shown as unverified), or to stop reading the metafield, which step 2 does.

**Step 2. Structural fix: one source of truth, with computed numbers.** Rebuild the section so reviews are section blocks and every number is derived from the blocks that render.

Why blocks:

- The count, average, distribution and chip counts are calculated in Liquid from what is on screen. They cannot disagree with the cards, which is today's bug.
- `@taurra-shop` can add review 13 in the theme editor with no code change.
- It removes the dependency on a metafield whose shape I could not confirm. The current code reads `tfr_data.reviews`, and with Judge.me empty there is no way to check that array ever existed. [ASSUMPTION: unverified either way.]
- The inline-JSON approach in `reviews_wall_spec.md` needs a code edit per review and had its totals typed by hand.

Not building now: a Judge.me read path. Add it when Judge.me holds real verified reviews.

Schema sketch (block names within Shrine's 25-character limit):

```
section "Customer reviews"
  settings: eyebrow, headline_quote, headline_highlight, headline_attribution,
            chip_prompt, credibility_line, source_line (optional), show_dates,
            topics (one "key|Label" per line), section_bg,
            padding_top / padding_bottom (step 3)
  block "Review"
            name, rating (1-5), date, title (verbatim fragment), quote,
            photo (image_picker), topics (space-separated keys),
            verified (checkbox, default off), reply (optional)
```

Aggregate, computed once:

```liquid
assign r_count = section.blocks.size
assign r_sum = 0
for block in section.blocks
  assign r_sum = r_sum | plus: block.settings.rating
endfor
if r_count > 0
  assign r_avg = r_sum | times: 1.0 | divided_by: r_count | round: 1
endif
```

57 ÷ 12 is 4.75, which should print as 4.8. Confirm in the render.

**Step 3. A guard that keeps the headline honest.** Render the quote headline only if some review block contains it:

```liquid
assign headline_ok = false
for block in section.blocks
  if block.settings.quote contains section.settings.headline_quote
    assign headline_ok = true
  endif
endfor
```

If anyone edits the headline into something no customer wrote, it falls back to the plain "What customers say" heading. This is the check Bleue Bébé's headline would fail.

**Step 4. Clear the contradictions elsewhere on the page, in the same push.**

| Item | Where | Action |
|---|---|---|
| "Be the first to write a review" widget | `judgeme_reviews` in `templates/product.json` | Disable the section until Judge.me holds reviews again |
| "4.8/5 — 12 reviews" in the buy box | `templates/product.json` line 130, hardcoded | Keep in step by hand; link it to `#reviews` |
| "4.8/5 — 12 reviews" on the homepage | `templates/index.json` line 405, `pro_rating` | Keep in step by hand |
| DM Sans import | `taurra-face-reviews.liquid` line 46 | Remove; use Libre Caslon Display and Inter, already loaded by `assets/taurra-desert.css` |
| Six positional headshots | `tfr_avatars`, line 18 | Remove from the section; leave the files in Shopify Files |
| "Verified" hardcoded on fallback cards | lines 298 onward | Gone with the rebuild; label becomes per-review data |
| `reviews_wall_spec.md` | repo root | Do not build as written; reviews 7 to 12 are not in the import |

**Step 5. House rules for the build.**

- Pull live `templates/product.json` first. The local copy is modified and known to be stale.
- Never touch `config/settings_data.json`.
- Margins in steps of 3. No new branch.
- `shopify theme check` before commit, zero new offences against the baseline.
- Do not emit review structured data from hand-entered blocks. [ASSUMPTION: search engines expect review markup to come from a genuine collection system; I did not check current policy.]

**Step 6. Verification, all proposals.**

- Aggregate prints 4.8 and 12; bars read 10 / 1 / 1 / 0 / 0.
- Chip counts read 6 / 4 / 4 / 7 / 4 / 5, matching section 3.3.
- The three-star is where the chosen proposal says it is, at 1440 and 412.
- `scrollWidth === innerWidth` at 1440 and 412.
- Keyboard reaches every chip and bar; the result count is announced.
- Reduced motion: no transitions. JavaScript off: all twelve cards visible.
- Change one character of the headline setting: the headline falls back.
- No reviewer faces, no "Verified" text, no DM Sans request in the network panel.

### 5.1 Proposal A — "All twelve"

- **Files:** rewrite `sections/taurra-face-reviews.liquid` in place, which keeps the template key and page position. Update that section's settings and add 12 blocks in `templates/product.json`.
- **Liquid:** one pass over the blocks for the count, sum, per-star counts and per-topic counts. Header, distribution rows as buttons, chips, grid.
- **Collapse without per-breakpoint script:** hide cards with `:nth-child(n+7)` on desktop and `:nth-child(n+5)` on mobile, lifted by a single `data-expanded` attribute on the grid.
- **Script, about 30 lines, scoped to the section, no dependencies:** one click handler for chips and bars that sets `aria-pressed`, toggles `hidden` on cards by topic or rating, and updates the status text. One handler for "Show all twelve".
- **Reveal:** follow the per-section IntersectionObserver pattern already in `taurra-versus.liquid` rather than adding a new mechanism.
- **Size:** roughly 350 to 400 lines in one file. [ASSUMPTION: estimate.]
- **Risks:** section height on desktop; the distribution making the small count prominent.

### 5.2 Proposal B — "The reference, done honestly"

- **Files:** as A.
- **Reuse:** the existing `.tfr__track` scroll-snap rules (lines 110 to 129) and the `.tfr__vh` helper carry over almost unchanged.
- **Add:** arrow buttons per `COMPONENTS.md`; the chip filter, which hides cards and scrolls the track to the start; a one-line text distribution.
- **Watch:** give the track `position: relative`. The Testimonials Pro overflow bug came from screen-reader spans escaping an unpositioned scroll container.
- **Size:** roughly 250 to 300 lines. The smallest build of the three. [ASSUMPTION: estimate.]
- **Risks:** mobile horizontal overflow; the three-star being off screen on mobile.

### 5.3 Proposal C — "One doubt at a time"

- **Files:** as A.
- **Schema additions:** four question settings on the section, and a `row` select on each review block (1 to 4, or none).
- **Markup:** four rows rendered by filtering blocks on `row`; a native `details` element holding the distribution and all twelve.
- **Script:** none.
- **Size:** roughly 300 lines, with more content to enter in the template. [ASSUMPTION: estimate.]
- **Risks:** the questions are brand copy and need owner sign-off; each new review needs a manual placement decision; tallest on mobile.

### 5.4 Open questions for the owner

These do not block choosing a proposal. They decide which labels it carries.

1. **Where did the 12 reviews come from**, and do you hold the original text? If the import bodies were tidied, the originals should replace them before "word for word" is claimed.
2. **Did the four product photos arrive with those four reviews?**
3. **Dates:** show month and year, with a one-line source note if the reviews are from an earlier listing, or leave dates off?
4. **The reply under the three-star:** is "a liquid wash works best" accurate for The Polish?
5. **Stars:** keep gold, or move to ink to satisfy `DESIGN.md` strictly?
6. **"12 reviews" and "5K+ happy customers" will sit two sections apart.** A visitor can do that arithmetic. The reference shows 650 reviews against 30,000 customers. You have accepted the 5K+ line, so I have left it alone, but an honest "12" directly above it makes it more noticeable, not less.
7. **Outside this section, same issue:** the vault's open-items note records a hero speech bubble attributed to "Georgia, verified buyer" that is not in the import. R1's first sentence would be a real replacement.
8. **Turn on Judge.me review requests for real orders.** This is what makes every stronger label in section 3.4 true, and the block-based section will show those reviews as soon as they are entered.

---

## 6. Sources

Research budget: 8 web searches and about 12 page reads. That is over the 8 to 12 target, because the first round of competitor fetches was rate-limited and had to be repeated. All pages were read on 2026-11-15.

**Competitor pages read directly**

- Bleue Bébé PDP — https://bleuebebe.com/products/bleue-bebe-baby-bath-shell
- Bleue Bébé homepage — https://bleuebebe.com/
- Fatty15 PDP — https://fatty15.com/products/your-essential-fatty-acid
- Fatty15 homepage — https://fatty15.com/
- Bathing Culture PDP — https://bathingculture.com/products/16oz-refillable-rainbow-glass-mind-and-body-wash
- Blueland PDP — https://www.blueland.com/products/hand-soap-starter-set
- OLIPOP PDP (no review content readable) — https://drinkolipop.com/products/vintage-cola

**Research**

- Spiegel Research Center, Northwestern, "How Online Reviews Influence Sales" — https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales
- MarketingProfs summary of the Spiegel study — https://www.marketingprofs.com/charts/2017/32629/the-measurable-impact-that-reviews-and-ratings-have-on-sales
- Lipscore summary of the Spiegel study (verified-buyer figure) — https://lipscore.com/blog/product-reviews-increase-your-online-sales-by-270/
- Amazon Buy with Prime summary of the Spiegel study (first-10-reviews detail) — https://buywithprime.amazon.com/blog/turn-customer-reviews-into-sales
- Baymard, "DTC E-Commerce: User Reviews Are Much Less Important for DTC Sites" (2022) — https://baymard.com/blog/user-reviews-dtc
- Baymard, "5 Requirements for the Ratings Distribution Summary" (2017, updated 2025) — https://baymard.com/blog/user-ratings-distribution-summary
- Baymard, responding to negative reviews (title and headline figure only, via search result) — https://baymard.com/blog/respond-to-negative-user-reviews

**Vendor data (correlational, self-reported)**

- PowerReviews, review filter and search interaction lift — https://powerreviews.com/?p=28666
- PowerReviews, visual UGC interaction lift — https://www.powerreviews.com/visual-ugc-interactor-impression-conversion/
- PowerReviews, visual UGC survey figures — https://www.powerreviews.com/how-visual-ugc-became-fundamental/
- PowerReviews benchmarks (rating sweet spot) — https://www.powerreviews.com/category/benchmarks/page/2/
- Yotpo, Smart Filters documentation — https://support.yotpo.com/reviews-widget-smart-filters

**Review platform and regulation**

- Judge.me, importing reviews (imports are not verified) — https://judge.me/help/en/articles/8223181-importing-reviews-using-judge-me-template
- Judge.me, importing reviews from Amazon — https://judge.me/help/en/articles/9813299-importing-reviews-from-amazon
- 16 CFR 465.1 and 465.2, FTC rule on consumer reviews and testimonials, via Cornell LII — https://www.law.cornell.edu/cfr/text/16/465.1 and https://www.law.cornell.edu/cfr/text/16/465.2
- Summary of the FTC rule and its remarks on sorting — https://www.consumerfinancemonitor.com/2024/08/20/ftc-issues-final-rule-to-fight-fake-product-reviews/
- Competition Bureau Canada, online reviews — https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html
- Norton Rose Fulbright on Competition Bureau penalties — https://www.nortonrosefulbright.com/en-ca/knowledge/publications/41049288/fake-reviews-competition-bureau-warns-businesses-of-stiff-penalties-associated-with-online-reviews

**Source caveats**

- Several Spiegel figures are cited through secondary summaries, not the original report.
- The regulation text was read on Cornell LII, a secondary host. The official eCFR page redirected and was not read. The proposed "review repurposing" provision is listed as reserved there, so I have not relied on it.
- The Canadian sources are a Bureau news release and a law-firm note. I assumed Canadian law is relevant from the French-Canadian work in this repo. [ASSUMPTION]
- None of this is legal advice.

**Local files read**

- `~/Taurra/Products/judgeme-import.csv`
- `sections/taurra-face-reviews.liquid`, `sections/taurra-video-stories.liquid`
- `templates/product.json`, `templates/index.json` (rating labels only)
- `DESIGN.md`, `COMPONENTS.md`, `MOTION.md`
- `reviews_wall_spec.md`, `face_reviews_spec.md`
- Live PDP HTML, `https://taurra.store/products/silicone-body-scrubber-taurra`, fetched 2026-11-15

---

## DECISION NEEDED

**Ranked:**

1. **Proposal A — "All twelve".** Quote headline, clickable star distribution, worry chips with counts, every review in a grid with the three-star in the first four.
2. **Proposal B — "The reference, done honestly".** The Bleue Bébé layout with a carousel, honest chip counts and verbatim titles. Smallest build, weakest disclosure.
3. **Proposal C — "One doubt at a time".** Editorial question rows with paired reviews and no script. Most on-brand, most curated, does not scale.

**Recommendation:** Build Proposal A, because showing all twelve reviews with the distribution and the three-star in plain view is the one thing a brand with 650 reviews cannot copy, and it is the pattern the independent evidence supports. Ship it with the "all twelve, nothing filtered out" line and no "verified buyer" or "word for word" labels until the owner confirms where the reviews came from.
