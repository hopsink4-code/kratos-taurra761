# CRO mechanics + advertising compliance — The Polish PDP redesign

Research date: 2026-11-28. Status: COMPLETE (all parts written 2026-11-28). Source log with what was and was not confirmed live: Appendix A.
Convention: anything not confirmed against a real source today is marked "not verified".
Not legal advice — a research brief to steer design decisions.

## Part 1 — CRO mechanics

Labels used below: [V] = confirmed against the cited page today. [S] = seen today only as a search-result summary of the cited source (primary page not opened). [PC] = general practitioner consensus, not verified against a study today. Treat [PC] items as hypotheses to A/B test, not facts.

Working numbers (arithmetic, checked): single CA$24.99. Two for CA$37.49 = CA$18.75 each (18.745 rounded). Two singles would be CA$49.98, so the real saving is CA$12.49, which is 25%. The live page's "$69.98" two-pack anchor is 2 x the $34.99 compare-at, i.e. a 46% claim built on an unproven former price.

### 1.1 Buy-box anatomy and order

Recommended order, top to bottom (mobile first):
1. Product name + function subtitle ("The Polish | Silicone Body Scrubber").
2. Star rating + review count, only if the reviews are real and the link scrolls to them. With unconfirmed reviews: omit this row entirely (see 2.2).
3. Price, in the currency charged, with the bundle saving expressed against two singles.
4. One-line value proposition (what it does, in cosmetic language).
5. Variant picker (colour), then the quantity/bundle selector.
6. Add-to-cart button (single primary action; express-pay buttons below it, visually secondary).
7. One quiet reassurance line directly under the button: delivery window + returns. One line, not a stack.
8. Collapsed details (materials, care, shipping, returns) as vertically collapsed sections.

Evidence:
- [S] Baymard: 64% of users in its product-page study looked for shipping cost on the product page before adding to cart, and 43% of sites showed none (search summary of https://baymard.com/research-articles/show-shipping-costs-on-product-pages ). "Free tracked shipping" therefore belongs beside the price/button, not in the footer.
- [V] Baymard cart-abandonment reasons (excluding "just browsing"): extra costs too high 40%, delivery too slow 20%, didn't trust site with card info 19%, returns policy unsatisfactory 13%, couldn't see total cost up front 12%. Average documented abandonment 70.22% across 50 studies. https://baymard.com/blog/cart-abandonment-rate-statistics — the three answers a buy box can pre-empt are cost, delivery time, returns.
- [S] Baymard describes the "Buy" section as one of the lowest-performing areas of product pages in its benchmark; horizontal tabs perform poorly (still used by 29% of sites), while "vertically collapsed sections" and "one long page with a sticky TOC" perform well. https://baymard.com/blog/avoid-horizontal-tabs and https://baymard.com/blog/current-state-ecommerce-product-page-ux
- [PC] What hurts: more than one badge competing with the price; urgency widgets between price and button; multiple accent colours; trust-icon rows; payment-logo strips above the button; a "pay over time" line on a CA$25 item. Each extra element between price and button is a reason to pause. This matches the standing project decision (no under-ATC trust stacks — Nadil called them clutter).
- [PC] One badge maximum, and only if literally true and specific ("Free tracked shipping", "30-day returns"). "BEST SELLER" on a one-product store with few orders is both clutter and a misleading claim.

### 1.2 Bundle / quantity-break presentation

- [PC] Two visible option cards (One / Two), not a dropdown. Each card shows total price and per-unit price. The Two card states the saving against two singles: "Two — CA$37.49 (CA$18.75 each). Save CA$12.49 vs buying two singles."
- [PC] Show both the dollar saving and the percentage only if both are computed from the single price (25%). Never compute from compare-at.
- Default selection: [PC] pre-selecting the higher-priced option lifts AOV in many tests, but it is the pattern most likely to be read as a nudge/dark pattern and to generate "I only wanted one" returns. For a new brand with long shipping and no order history, default to One and give Two a plain "Most chosen" label only once that is true from order data. If Two is pre-selected, the button must restate quantity and price ("Add two to cart — CA$37.49") so nothing is added that the shopper did not see.
- [PC] Give the bundle a reason, not just a price: "One for you, one to give" or "one per shower". A reason converts better than a bare discount and fits the quiet-premium voice.
- [PC] Do not add a third tier just to anchor. Decoy tiers work in tests, but a three-pack nobody wants is clutter on a single-SKU page.
- Compliance cross-reference: a struck-through bundle price is an ordinary-selling-price representation (2.1.2). "CA$49.98" struck through beside "CA$37.49" is defensible only because two singles really do cost CA$49.98 today; label it "two singles" so the comparison basis is explicit.

### 1.3 Delivery estimate and long lead time

- [V] Baymard: show a delivery date, not a shipping speed. Speed labels make users calculate the arrival date themselves, which caused hesitation and abandonment in testing; 41% of benchmarked sites show no date. Date ranges ("Arrives April 3 to April 9") tested better than speed ranges ("3-7 business days"). Users treat the displayed date "as a promise". Some users hesitated when the window was wider than about 5-7 days. Too much safety margin makes delivery look slow; too little causes disappointment when it arrives late. https://baymard.com/blog/shipping-speed-vs-delivery-date
- Implication for 10-20 business days (CA) / 8-15 (US): the honest window is far wider than the 5-7 day comfort zone, so it will cost some conversions. [V] "delivery too slow" is already 20% of abandonment reasons. Hiding it does not recover those buyers; it converts them into support tickets, "item not received" disputes and refund requests. [PC] The disclosure near the button filters out the buyers who would have disputed, which matters more for a new Shopify Payments account than a marginal conversion gain (chargeback ratios are watched closely on new accounts — not verified against a Shopify source today).
- Recommended treatment: compute real calendar dates per country from the visitor's location and state them as a range, with the reason and the tracking promise: "Arrives 14 Dec - 30 Dec. Free tracked shipping from our maker." Put it in the single line under the button, and repeat it in cart and at checkout.
- [PC] Narrow the stated window as soon as real delivery data exists (quote the range that covers roughly 90% of delivered orders). A tight honest range beats a wide safe one.
- [PC] Around gifting seasons, state the cut-off plainly ("Will not arrive before 25 Dec"). This loses holiday orders and prevents the worst category of complaint.
- Legal cross-reference: a stated shipping time is a representation that needs a reasonable basis (US Mail, Internet, or Telephone Order Merchandise Rule, 16 CFR Part 435; Canadian provincial internet-sales rules on delivery dates) — not verified today, see 2.6.

### 1.4 Guarantee / returns placement and wording

- [V] 13% of abandoners cite an unsatisfactory returns policy; 19% cite trust with card details (Baymard, link above). For an unknown brand, the return terms are the cheapest trust signal available.
- Placement: [PC] (a) short form in the one line under the button; (b) full terms in a collapsed "Shipping and returns" section; (c) once more near the final CTA at the bottom of the page. Not as a seal graphic or "100% money-back" badge.
- Wording: state the actual terms, concretely. "30-day returns. Full refund, no restocking fee." Then say who pays return shipping, in the collapsed section — an unstated return-shipping cost is the usual source of "misleading guarantee" complaints.
- Do not use "risk-free", "no questions asked" or "lifetime" unless literally true in every case. [V] Competition Act s.74.01(1)(c) makes a materially misleading warranty or guarantee, or one with no reasonable prospect of being carried out, reviewable conduct (Justice Laws link in Appendix A).
- [PC] A hygiene product returned after use is a real cost. Decide the policy on used returns first, then write the line; do not let the copy promise more than operations will honour.

### 1.5 Reviews when volume is tiny (12)

- [S] Spiegel Research Center (Northwestern): purchase likelihood for a product with five reviews is 270% greater than with none; the first handful of reviews carry most of the effect; purchase likelihood peaks at an average of about 4.2-4.5 stars and falls as it approaches 5.0; reviews matter more for higher-priced items than cheap ones. https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales — so a small, imperfect, real set is worth more than a large perfect-looking one, and a 5.0 average reads as "too good to be true".
- [V] FTC Endorsement Guides FAQ: soliciting only from customers likely to be happy is misleading; not publishing negative reviews is misleading; a default sort that buries negatives can be deceptive; free-product reviews need a disclosure, including next to the summary star rating. https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking
- Patterns that work with a small real set [PC]:
  - Show the exact count and the distribution bars ("12 reviews": 9 / 2 / 0 / 1 / 0). Never round up, never "100s of reviews".
  - Show every review, newest first by default. Keep the critical review visible, with a short, non-defensive brand reply underneath (what was done about it).
  - Skip topic filters, search and "most helpful" sorting at 12 reviews — they advertise emptiness. Use them from roughly 50+. Instead, hand-order nothing and let each review show the reviewer's first name, date, variant bought and a "Verified buyer" tag only where the review app has matched it to an order.
  - Pull one or two short quotes up the page only if the full review is shown unedited below.
  - Replace the star row in the buy box with nothing until the set is real; a missing star row costs less than a fake one.
- What NOT to claim: "Verified" on unverified reviews; "5,000+ happy customers"; "rated 4.9 by thousands"; "word for word" on edited bodies; any aggregate ("98% would recommend") computed from 12 unverified entries; invented names, avatars or locations.
- The current 12 reviews specifically: their origin is unconfirmed and they are not matched to orders. Until origin is confirmed they should not be displayed as customer reviews at all (see 2.2). The compliant route to social proof is a post-purchase email to every buyer (a "generalized solicitation", which the FTC rule expressly protects), with no incentive conditioned on sentiment.

### 1.6 Comparison table, FAQ, sticky add-to-cart

Comparison table (The Polish vs loofah vs washcloth):
- [PC] Compare against a generic category ("a natural loofah"), never a named competitor, and keep to 5-7 rows that a shopper can verify by looking at the product (material, drying time, how to clean it, lather, replacement habit, price).
- Include at least one or two rows where the alternative wins. Honest candidates: lather (a loofah or pouf builds more foam from less body wash); scrub intensity (a loofah is rougher, some people prefer that); upfront price; biodegradability (a natural loofah composts, silicone does not). Two-sided messages are generally found more credible than one-sided ones in the advertising literature (not verified against a specific study today).
- Every row is a performance claim. A tick under "hygienic" is the same legal claim as the sentence "more hygienic" and needs the same support (2.4).
- [PC] On mobile, a two-column table (us vs one alternative) with a segmented switch beats a four-column table that scrolls sideways. The live versus section already follows this pattern.

FAQ:
- [PC] Place it late (after reviews, before the final CTA) as vertically collapsed rows, and answer the real objections in the order they block purchase: Why does delivery take this long? Does it lather? Is it too firm / too soft? How do I clean it? What is it made of? What if I do not like it? Does it replace my loofah?
- [S] Avoid horizontal tabs (Baymard, above). Do not hide shipping time or return cost only in the FAQ; the FAQ repeats them, it does not replace the buy-box line.

Sticky add-to-cart bar:
- [PC] Useful on long mobile pages, which this will be. Evidence is practitioner A/B reports rather than a public study (not verified today), and results are mixed when the bar is tall or covers content.
- Rules: appears only after the main button scrolls out of view; one row, under about 64px; shows product name, selected option and the same price as the buy box; no countdown, no stock bar, no second message; does not cover the cookie banner or chat; reflects the current bundle choice (the live page already guards this in Two mode).

### 1.7 Recommended section order (CA$20-40 personal care, cold paid-social traffic)

1. Gallery + buy box (first viewport on mobile shows: product in hand, name, price, button or its top edge). Reason: low-price purchases are decided fast; price and action must not sit below a brand film.
2. Three-benefit strip in cosmetic language (what it does / what it is made of / how it dries). Reason: confirms the click was right before the scroll.
3. How it is used — a short ritual, three steps, real product imagery. Reason: answers "what is this like in my shower", which a silicone scrubber's shape does not make obvious.
4. Material and design detail (the feature diagram). Reason: justifies CA$24.99 against a CA$5 loofah.
5. Honest comparison vs loofah / washcloth, with the rows where they win. Reason: this is the actual purchase decision.
6. Brand-world / identity section (editorial imagery, short manifesto). Reason: placed after the rational case so it deepens intent rather than delaying it; see 1.8.
7. Reviews — real, complete, with distribution. If there are no confirmed reviews yet, this slot becomes a plain "New. Be among the first to review" block or is removed.
8. Delivery and returns explained in two or three sentences, with the date range. Reason: the main objection for this store deserves its own honest section, not just fine print.
9. FAQ (collapsed).
10. Final CTA repeating the bundle choice, price and the one reassurance line.
Sticky add-to-cart bar throughout on mobile after the first button leaves view.

[PC] This order is a synthesis; the only parts tied to confirmed research today are: shipping cost and delivery date near the price/button, returns visible, collapsed sections rather than tabs.

### 1.8 Lifestyle / identity-led pages: what the evidence supports

- No public study confirmed today compares "brand-world first" against "product first" PDPs for low-price personal care. Anything stated as proven here would be invented. What follows is [PC] plus adjacent research.
- [PC, not verified today] Eyetracking work from NN/g ("Photos as Web Content") found users look at images that carry information (the real product, real people) and ignore decorative, stock-like imagery. Baymard's product-page research consistently finds shoppers want in-scale and in-use images alongside clean product shots. Both point the same way: editorial imagery works when it also shows the product at scale, in hand, in use.
- [PC] For a CA$25 impulse-adjacent item, time-to-price matters. A full-screen brand film above the buy box delays the answer to "what is it and how much", which is the question paid-social visitors arrive with. Identity content performs as reassurance after the facts, or as the visual language of the gallery itself.
- Practical resolution: make the brand world the art direction of the product content rather than a separate layer on top of it. First gallery image = editorial, product clearly in hand; buy box unchanged; a dedicated brand section mid-page (slot 6).
- Compliance cross-reference: editorial images of people using the product are advertising, not customer content. AI-generated people must not be presented as customers (2.5).

## Part 2 — Compliance

Same labels as Part 1: [V] confirmed on the cited page today; [S] search-result summary only; "not verified" = written from general knowledge, check before relying on it. Source URLs are in Appendix A unless given inline. Canada first, then US. Both apply: the store sells into both countries, and each regulator looks at representations made to its own consumers.

### 2.1 Canada — Competition Act (deceptive marketing)

2.1.1 General rule and drip pricing
- [V] s.74.01(1)(a): a representation to the public that is "false or misleading in a material respect" is reviewable conduct. [S] The test looks at the general impression conveyed as well as the literal meaning, so a technically true line inside a misleading layout does not help.
- [V] s.74.01(1.1) drip pricing: advertising a price that is unattainable because of "fixed obligatory charges or fees" is a false or misleading representation, except for amounts imposed by law on the purchaser (sales tax). [V] The Bureau's guide to the June 2024 amendments confirms only government-imposed charges on purchasers are exempt: https://competition-bureau.canada.ca/en/how-we-foster-competition/education-and-outreach/guide-june-2024-amendments-competition-act
- For this page: CA$24.99 with free tracked shipping is clean provided nothing mandatory is added at checkout (handling fee, pre-ticked "shipping protection", currency-conversion surcharge). Open question to settle before launch, not verified: if parcels cross a border to reach the buyer, who pays duties or brokerage on delivery? A "free shipping" page followed by a charge at the door creates a misleading general impression.

2.1.2 Ordinary selling price (the "$34.99 SAVE 28%" and "$69.98" strike-throughs)
- [V] s.74.01(3): a representation about the supplier's own ordinary price is reviewable unless the supplier sold "a substantial volume of the product" at that price or higher within a reasonable period, or offered it at that price or higher "in good faith for a substantial period of time" recently before or immediately after. [V] s.74.01(5) saves a claim only if it is shown not to be misleading in a material respect.
- [V] Competition Bureau guidance: volume test = more than 50% of sales at that price or higher; time test = offered in good faith for a substantial period (usually assessed within a year before or after); good faith = the retailer "honestly believes the price is fair and expects that customers will actually pay it". [V] After June 2024, businesses "must be able to show their discount claims are genuine" (Bureau guide above). The widely quoted "more than 50% of the preceding six months" time threshold: not verified today.
- Why the live elements are risky: with very few orders and no period of genuine selling at CA$34.99, neither test can be met. $34.99 is a compare-at field, not a price anyone was expected to pay. "SAVE 28%" is then a false saving. The two-pack's "$69.98" doubles the same unproven price and so overstates the bundle saving (46% claimed; the true saving against two singles is 25%).
- Compliant alternative: no strike-through on the single. For the pair, compare only against the current price of two singles (CA$49.98), labelled as such.
- A forward-looking introductory price is possible in principle ([V] s.74.01(4) lets the reference period fall after the representation), but only if the price really rises on the stated date and is then genuinely offered at the higher price. Do not use it unless that commitment is real.

2.1.3 False urgency and scarcity (countdown, "98% SOLD", "Selling out fast")
- [V] Competition Bureau, "Fake urgency cues": urgency cues are time limits ("sales end dates or countdown clocks") and scarcity ("claims about low stock or high demand"); they are a problem when untrue. Its listed examples of fake cues match the live page closely: a deal still available after the stated deadline; a countdown timer that expires or resets while the offer continues; a static low-stock message that never changes. Its advice: advertise a sale price only when the price has truly dropped from the ordinary selling price; avoid long-running or constantly repeated sales; end promotions on the advertised date; keep stock and other-shopper claims accurate. https://competition-bureau.canada.ca/en/node/918
- [S] Enforcement precedent: The Dufresne Group paid a CA$3.25M penalty plus CA$100k costs in 2023; the conduct included a countdown timer after which the deal remained available. [S] In Nov 2024 the Bureau announced an investigation into urgency cues at Leon's and The Brick (no finding of wrongdoing stated).
- Live "BLACK FRIDAY SALE" countdown: risky on two independent grounds. (a) It is only truthful if the price actually goes up when it reaches zero and it does not reset per visitor or per day. (b) "Sale" itself is an ordinary-price representation, which fails for the reasons in 2.1.2 regardless of the timer.
- Live "98% SOLD" bar and "Selling out fast": scarcity and high-demand claims. A fixed percentage not driven by real inventory is false on its face; "selling out fast" is false for a store with very few orders.

2.1.4 "5,000+ Happy Customers", "BEST SELLER", and reviews
- "5,000+ Happy Customers" is a statement of fact. If the order records do not show it, it is a false representation under s.74.01(1)(a), and material because social proof is exactly what a shopper relies on for an unknown brand. Knowingly or recklessly made false representations can also be pursued criminally under s.52 (not verified today). "BEST SELLER" has the same problem (best-selling among what, measured how).
- Reviews: [S] the Bureau's position is that anyone who writes, or permits, reviews that give a false or misleading impression can be liable, including undisclosed employee reviews (Jan 2024 notice) and commissioned fake reviews ("Five-star fake out", 2022). [S] s.74.02 separately covers unauthorized or distorted use of tests and testimonials; its exact application to online reviews was not confirmed today.
- Correction to the brief's assumption: [V] the Bureau's guide to the June 2024 amendments does not mention reviews or testimonials. No review-specific Canadian amendment was found today. Fake or unverifiable reviews are caught by the general provisions, not a new 2024 rule.

2.1.5 Performance, product-life and environmental claims
- [V] s.74.01(1)(b): a statement, warranty or guarantee of "performance, efficacy or length of life" must be "based on an adequate and proper test", and the burden of proof is on the person making the claim. This reaches "lasts for years", "never needs replacing", "dries in X minutes", "antibacterial", "more hygienic than a loofah" and every tick in a comparison table.
- [V] s.74.01(1)(b.1) and (b.2), added June 2024: product-level environmental benefit claims need an adequate and proper test; business-level environmental claims need adequate and proper substantiation, which the Bureau guide ties to an "internationally recognized methodology". "Eco-friendly", "sustainable", "zero waste", "better for the planet" are therefore out unless substantiated. Silicone does not biodegrade, so the comparison with a natural loofah is not obviously favourable.
- [V] Private parties can bring deceptive-marketing cases to the Competition Tribunal directly from 20 June 2025 (Bureau guide). Penalty ceilings (up to the greater of CA$10M / 3x benefit / 3% of global revenue for corporations): not verified today.

### 2.2 United States — FTC

2.2.1 Consumer Reviews and Testimonials Rule (16 CFR Part 465)
- [V] FTC announcement of the final rule, 14 Aug 2024; effective 60 days after Federal Register publication (21 Oct 2024 — calendar date not verified today). It prohibits: fake or false reviews and testimonials, including AI-generated ones and ones attributed to people who do not exist; buying reviews conditioned on a particular sentiment; insider reviews without clear disclosure; company-controlled sites posing as independent; review suppression, including representing that displayed reviews are all or most reviews when negatives were suppressed; buying fake social-media indicators. Civil penalties are available against knowing violators (per-violation amount not verified today).
- [V] 16 CFR 465.2: (a) unlawful to "write, create, or sell" a review or testimonial that materially misrepresents that the reviewer exists, that they used the product, or what their experience was; (b) unlawful to purchase a review, or disseminate a testimonial, that the business "knew or should have known" did so. Exceptions: reviews resulting from "generalized solicitations to purchasers", and reviews that appear merely because the business is "engaging in consumer review hosting". The hosting exception does not cover paragraph (a).
- Application to the 12 imported reviews: they did not arrive through hosting or a solicitation to purchasers; they were loaded by the business, are not tied to orders, and appear to have been edited. That is outside the safe harbours, and "should have known" is hard to resist when the origin is unknown. If any were written or rewritten in-house, paragraph (a) applies directly. Whether reviews taken from another seller's listing for a similar product are caught by the Rule itself is uncertain (a proposed "review repurposing" provision is understood not to have been finalised — not verified today), but presenting them as reviews of The Polish is deceptive under s.5 of the FTC Act in any case.
- Practical rule: do not display the 12 as customer reviews until their origin is confirmed. Do not add a "Verified" tag, an aggregate star rating, or a count built from them. Do not edit review bodies (trimming for length with an ellipsis and a link to the full text is the limit).

2.2.2 Endorsement Guides (16 CFR Part 255) and the FTC's FAQ
- [V] FAQ, https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking : endorsements must reflect the endorser's actual experience; asking only likely-happy customers for reviews is misleading; withholding submitted negative reviews is misleading; default sorting that buries negatives can be deceptive; material connections (employee, family, friend, free product) must be disclosed in the review itself, and free-product programmes should be disclosed next to the summary star rating; an atypical result needs a clear statement of generally expected results; a brand-supplied picture is a problem when it "conveys something that isn't true".
- So: founder, family and friends may not seed the review section without a visible disclosure. Gifted-product reviews need "Received free" on each review and near the average.

2.2.3 False urgency and scarcity as dark patterns
- [V] FTC staff report "Bringing Dark Patterns to Light" (Sept 2022), per the FTC's own release: deceptive countdown timers are named — timers suggesting a limited window when "the offer is not actually time-limited" — alongside disguised ads and junk fees revealed late in checkout. https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers
- The report body is understood to also list false low-stock and false activity messages ("only 2 left", "12 people are viewing") — not verified today (PDF not read).
- These are enforced as deception under s.5 of the FTC Act; there is no separate "dark patterns" statute.

2.2.4 Former-price comparisons (16 CFR Part 233)
- [V] 16 CFR 233.1: a former price may be advertised only if it is the "actual, bona fide price" at which the article was "offered to the public on a regular basis for a reasonably substantial period of time". An "artificial, inflated price" set up to enable a later reduction makes the bargain false. A former price that was offered but produced few sales must still have been offered openly and in good faith, and must not be implied to be a selling price.
- The $34.99 compare-at fails this in the same way it fails the Canadian test. State laws add exposure: California's former-price statute (roughly, the prevailing price in the previous three months) drives frequent class actions against strike-through pricing — not verified today.

### 2.3 Cosmetic-type claims versus drug / medical-device claims

- [V] FDA: classification follows intended use, which is inferred from label claims, advertising, consumer perception. Cosmetic = "cleansing, beautifying, promoting attractiveness, or altering the appearance". Drug = "diagnosis, cure, mitigation, treatment, or prevention of disease" or affecting the structure or function of the body. FDA's own drug-claim examples include reducing cellulite, regenerating cells, treating acne and antibacterial cleansers.
- [V] Health Canada: therapeutic claims are those that "indicate or suggest to modify body functions" or to prevent or treat a disease or condition; they are reserved for products with a DIN or NPN. Subjective appearance claims are tolerated. Terms such as hypoallergenic and dermatologist-tested are not regulated by Health Canada as such; if false or misleading they fall to the Competition Bureau. https://www.canada.ca/en/health-canada/services/cosmetics/cosmetic-advertising-labelling-ingredients.html
- [V, parsed locally from the PDF today] Health Canada / Ad Standards "Guidelines for the Nonprescription and Cosmetic Industry Regarding Non-therapeutic Advertising and Labelling Claims" ([S] released 2016), https://adstandards.ca/wp-content/uploads/2020/02/Guidelines-for-Nonprescription-and-Cosmetic-Industry-EN.pdf . Column assignment below was read from the PDF's layout coordinates, so re-check the table by eye before quoting it externally.

| Non-therapeutic (acceptable for a cosmetic) | Therapeutic / health (not acceptable without authorisation) |
|---|---|
| "Sloughs off dead skin cells" | "Any reference to action at a cellular level (living) / circulation" |
| "Reduces ingrown hair/razor bumps (via exfoliation)" | "Reference to action on tissue/body/cells" |
| "Improves the texture of skin/retextures"; "Deep cleans pores" | "Heals/Prevents/Stops/Treats acne"; "Clears skin (acne)" |
| "Firms/Tightens/Tones/Conditions/Smoothes/Softens skin" | "Reduces/Removes/Treats cellulite"; "Reference to lipodraining" |
| "Reduces the look of cellulite" | "Reduces/Controls swelling/edema" |
| "Cleanser for acne-prone skin"; "Covers blemishes/acne"; "Improves the look of acne scars" | "Kills pathogens/germs/bacteria (other than odour causing bacteria)"; "Antibacterial action"; "Antiseptic (Cleanser)/Disinfectant/Sanitizer" |
| "Relieves redness/itching due to dryness"; "Protects/Relieves/Soothes dry skin" | "Reduces redness due to rosacea"; "Any impression or reference to disease prevention"; "Any impression or reference to pain or irritation" |
| "Dermatologist tested" (only if a test exists) | |

- Eczema and keratosis pilaris do not appear by name in the table text extracted today. Both are skin conditions, so "helps", "treats", "improves", "for" or "safe for" eczema or KP falls under the general therapeutic rule (prevent or treat a condition). Treat as not allowed.
- The scrubber is a tool, not a substance. It is probably not itself a "cosmetic" in either country's definition, which makes the stakes higher rather than lower: therapeutic claims about an implement point toward medical-device regulation (Canada: Food and Drugs Act device definition and Medical Devices Regulations; US: FD&C Act s.201(h)) — not verified today. The cosmetic claims vocabulary above is still the right benchmark for wording.
- Wording that keeps it a cosmetic tool: "exfoliates"; "sloughs away dead skin"; "skin feels smoother and softer"; "leaves skin looking brighter"; "works body wash into a lather"; "helps reduce ingrown hairs through regular exfoliation" (Canada lists this as non-therapeutic; US position not verified).
- Wording that crosses the line: treats / prevents / clears / fights acne, bacne or breakouts; helps eczema, KP, psoriasis, dermatitis, folliculitis; antibacterial, antimicrobial, kills germs; boosts circulation; lymphatic drainage; detoxifies; reduces cellulite; stimulates collagen or cell renewal; heals; relieves irritation or itching (other than from dryness).
- Substantiation claims that are not therapeutic but still need proof ([V] Competition Act s.74.01(1)(b); FTC substantiation doctrine — not verified today): "hypoallergenic", "safe for sensitive skin", "dermatologist tested/approved", "gentle enough for daily use", "medical-grade / food-grade / BPA-free silicone". Use only with a document from the manufacturer or a test in hand.

### 2.4 Hygiene and material claims (silicone vs loofah)

- Citation, confirmed via PMC / Mount Sinai Scholars index entries [S]: Bottone EJ, Perez AA 2nd, Oeser JL. "Loofah sponges as reservoirs and vehicles in the transmission of potentially pathogenic bacterial species to human skin." Journal of Clinical Microbiology, 1994 Feb; 32(2): 469-472. PMID 8150959, PMC263056. Abstract-level findings [S]: prompted by a case of Pseudomonas aeruginosa folliculitis traced to a contaminated loofah; sterile loofah fragments supported growth of gram-negative (Pseudomonas, Xanthomonas, Klebsiella) and gram-positive (Enterococcus, group B Streptococcus) species; used loofahs shifted toward a mostly gram-negative flora; the authors recommend regular decontamination (hypochlorite bleach). Full text was not read today (PubMed/PMC blocked automated access).
- What the study does and does not support: it is about natural loofah sponges. As summarised, it does not test silicone. It supports a statement about loofahs; it does not support any statement about The Polish. Using it beside the product creates an implied comparative claim ("ours does not do this"), which then needs its own test.
- Defensible, if the supplier's material specification is on file: "Made from non-porous silicone." "Rinses clean." "Dries quickly between uses" (back this with a simple documented in-house drying comparison, dated, with photos). "No fibres to trap residue." "Hang to dry after each shower."
- Defensible with exact attribution and no gloss: "A 1994 study in the Journal of Clinical Microbiology found natural loofahs can support bacterial growth when they stay damp." Keep it in the comparison or FAQ section, state it about loofahs only, and follow it with a material fact about silicone rather than a hygiene conclusion.
- Not claimable without product testing: "antibacterial", "antimicrobial", "bacteria can't grow", "bacteria-free", "germ-free", "mold-free", "mildew-proof", "99.9%", "self-cleaning", "the most hygienic", "more hygienic than a loofah" (as a bare claim), "odour-free". Silicone surfaces can still carry biofilm if left dirty and wet; none of these absolutes is safe.
- Antimicrobial claims carry a second problem beyond advertising law: they can bring an article within pesticide regulation (US EPA/FIFRA treated-article rules; Canada's Pest Control Products Act) — not verified today.
- Lifespan: "lasts for years", "the last scrubber you will buy", "replaces 10 loofahs" are length-of-life claims that need "an adequate and proper test" ([V] s.74.01(1)(b)). Replace with care guidance, or a guarantee the business will actually honour ("Replace it free if it tears within 12 months" — only if that is real policy).

### 2.5 AI-generated imagery and video

- [V] The FTC rule covers AI-generated fake reviews and testimonials, and testimonials attributed to people who do not exist. A generated face with a first name and a quote is a fake testimonial whatever tool made it.
- [V via law-firm summary] Ad Standards Canada's Influencer Marketing Disclosure Guidelines (Oct 2025 update): content generated or significantly altered with AI should be disclosed; a virtual persona's status should be disclosed; an AI persona "cannot provide a testimonial about a good or service that it cannot experience itself". https://www.bennettjones.com/Insights/Blogs/Canadian-Code-of-Advertising-Standards-for-Influencer-Marketing (Ad Standards' own text not opened today.)
- No general federal requirement in Canada or the US to label AI-made brand imagery was confirmed today (some US state rules on synthetic performers in ads were mentioned in search results without detail — not verified). The governing test is the ordinary one: does the image convey something untrue.
- Working rules for this page:
  - AI-generated lifestyle imagery is acceptable as brand art direction (hero, mood, editorial sections) when it is not presented as a customer, a result, or a real event.
  - Never place AI-generated people or video in a reviews block, a "customer stories" / UGC-style carousel, a testimonial with a name, or a before/after. The format itself says "real customer".
  - The product in any generated image must match the real product (shape, scale, colour, lather). A render that flatters the product misrepresents it.
  - Where a section could be read as customer content, add a plain caption ("Brand imagery") or change the format so it cannot be misread. A footer note ("Lifestyle imagery on this site is created by Taurra and may be digitally produced") is a reasonable, low-cost addition.
  - Ad platforms have their own AI-content labelling rules — not verified today.

### 2.6 Delivery-time promises (brief)

- A stated delivery window is a representation of fact in both countries and must have a reasonable basis. US: Mail, Internet, or Telephone Order Merchandise Rule (16 CFR Part 435) — ship within the stated time, or within 30 days if none is stated, otherwise notify and offer a refund. Canada: provincial consumer-protection statutes on internet agreements (delivery date disclosure; cancellation right on late delivery). Both not verified today.
- Consequence for design: quote the window real parcels achieve, keep the tracking promise only if every parcel is tracked end to end, and show the same window on the PDP, in cart, at checkout and in the confirmation email.

### 2.7 Out of scope, flagged
- Quebec French-language requirements for commercial pages; provincial consumer-protection price rules; US state automatic-renewal and pricing laws; GST/HST and US sales-tax display. Not researched.

## Safe pattern list

Each is usable on the redesigned page as long as the stated condition holds. Wording examples follow brand voice (no exclamation marks). Dates and figures are illustrative.

1. Plain price, no strike-through on the single. "CA$24.99"
2. Bundle saving computed against two singles, basis stated. "Two for CA$37.49 — CA$18.75 each. Save CA$12.49 compared with two singles."
3. Button that restates what is being added. "Add two to cart — CA$37.49"
4. Free shipping stated beside the price (condition: no mandatory fee appears later). "Free tracked shipping to Canada and the US."
5. Delivery as a calculated date range near the button, with the honest lead time explained once lower down (condition: matches real parcel data). "Arrives 14 Dec - 30 Dec." / "Each order ships tracked from our maker. Canada: 10-20 business days. United States: 8-15."
6. Returns terms stated concretely, under the button and in the collapsed section. "30-day returns. Full refund, no restocking fee."
7. One literal badge at most (condition: literally true). "Free tracked shipping" or "30-day returns"
8. Cosmetic-language benefits. "Exfoliates and works body wash into a lather. Skin feels smoother after the first week."
9. Material facts (condition: supplier specification on file). "Non-porous silicone. Rinses clean and dries quickly between uses."
10. Attributed loofah fact, about loofahs only, in comparison or FAQ. "A 1994 study in the Journal of Clinical Microbiology found natural loofahs can support bacterial growth when they stay damp."
11. Comparison table with rows where the alternative wins. "Lather: a loofah builds more foam from less wash. Composting: a natural loofah breaks down, silicone does not."
12. Real reviews only, exact count, full distribution, critical review visible with a reply (condition: collected from actual buyers by a post-purchase email sent to everyone); an honest empty state until then. "12 reviews — 9 five-star, 2 four-star, 1 two-star." / "New this season. Reviews will appear here as first orders arrive."
13. A genuine time-limited offer stated as a date in text, not a timer (condition: the price really changes on that date and the reference price is genuine). "Two-pack pricing ends 31 Dec."
14. Brand imagery clearly in an editorial role; a site-level note. "Lifestyle imagery is created by Taurra."

## Never list

Banned for this page. Each line names the rule it breaks; section numbers refer to Part 2.

1. Strike-through "$34.99" / "SAVE 28%" on the single, and the two-pack compared with "$69.98" — ordinary-selling-price representations with no substantial volume or good-faith offer period behind them; the pair saving is overstated (46% vs a true 25%): Competition Act s.74.01(3); 16 CFR 233.1 "actual, bona fide price". (2.1.2, 2.2.4)
2. Countdown timer that resets, loops, or expires with the price unchanged, and any "SALE" / "BLACK FRIDAY SALE" framing while CA$24.99 is the everyday price — fake time-limit cue plus an unsupported ordinary-price representation: Competition Bureau "Fake urgency cues" under s.74.01(1)(a); s.74.01(3); FTC dark-patterns report / FTC Act s.5. (2.1.3, 2.2.3)
3. "98% SOLD" bar, "Selling out fast", "Only N left", "X people viewing", recent-purchase pop-ups — scarcity and high-demand cues not driven by live data: s.74.01(1)(a); FTC Act s.5.
4. "5,000+ Happy Customers", "BEST SELLER", "#1", "Award-winning", "As seen in" without records to prove them — false statements of material fact: s.74.01(1)(a) (and s.52 if knowing or reckless, not verified); FTC Act s.5.
5. Displaying imported, unverifiable or edited reviews as customer reviews; "Verified" tags not matched to orders; star averages built from them — 16 CFR 465.2 (misrepresenting that a reviewer exists, used the product, or what their experience was; "knew or should have known"); s.74.01(1)(a).
6. Hiding, delaying or down-sorting negative reviews; asking only happy buyers; rewards conditioned on a positive review; reviews from the founder, staff, family or gifted recipients without a visible disclosure — 16 CFR Part 465 (suppression, sentiment-conditioned incentives, insider reviews); Endorsement Guides FAQ; Competition Bureau Jan 2024 notice.
7. AI-generated people or video shown as customers, UGC, testimonials or before/after — fake testimonial by a person who does not exist: 16 CFR 465.2(a); Ad Standards AI guidance; s.74.01(1)(a).
8. Therapeutic claims: treats / clears / prevents acne or bacne; helps eczema, keratosis pilaris, psoriasis, folliculitis; boosts circulation; lymphatic drainage; reduces cellulite; detox — drug / medical-device territory: Health Canada non-therapeutic claims guidelines (Column II); FDA intended-use doctrine. (2.3)
9. "Antibacterial", "antimicrobial", "kills germs", "bacteria can't grow", "mold-free", "self-cleaning", "the most hygienic" — therapeutic/antimicrobial claim in Health Canada's Column II and an untested performance claim: s.74.01(1)(b). (2.4)
10. "Lasts for years", "the last scrubber you will buy", "replaces N loofahs" — length-of-life claim without "an adequate and proper test": s.74.01(1)(b).
11. "Hypoallergenic", "dermatologist approved", "safe for sensitive skin", "medical-grade silicone" without documents — unsubstantiated performance claims: s.74.01(1)(b); FTC substantiation.
12. "Eco-friendly", "sustainable", "zero waste", "planet-friendly" — environmental claims without testing/substantiation: s.74.01(1)(b.1)-(b.2).
13. "Risk-free", "no questions asked", "100% money-back guarantee" where conditions apply (return shipping cost, used-item limits) — misleading guarantee: s.74.01(1)(c).
14. Any mandatory charge first shown at checkout (handling, pre-ticked protection, duties not disclosed) — drip pricing: s.74.01(1.1).

## Verdict on the current live buy box

| Live element | Risk | Why | Compliant replacement |
|---|---|---|---|
| "BEST SELLER" badge | High | False/unsupportable statement of fact on a store with one hero product and very few orders (s.74.01(1)(a); FTC Act s.5). Also competes with the price. | Remove. If a badge is wanted: "Free tracked shipping". |
| "5,000+ Happy Customers" | Very high | Specific numeric claim contradicted by order records; fake social proof (s.74.01(1)(a), possibly s.52; FTC Act s.5; fake social-proof conduct targeted by 16 CFR Part 465). | Remove. No customer count until it is true; later, an exact figure from order data. |
| "BLACK FRIDAY SALE" countdown | High | Fake time-limit cue if it resets or the price holds after zero (Competition Bureau urgency guidance; Dufresne precedent; FTC dark-patterns report). "Sale" also fails the ordinary-price test. | Remove the timer and the sale framing. If a real offer exists, one text line with a fixed end date that is honoured. |
| "98% SOLD" bar | Very high | Scarcity claim not tied to inventory; false on its face (s.74.01(1)(a); FTC Act s.5). | Remove. Replace with the delivery date range line. |
| "Selling out fast" | High | False high-demand cue for a store with few orders (same provisions). | Remove. No replacement needed. |
| "$34.99" strike-through + "SAVE 28%" | Very high | Former price never genuinely charged; fails both the volume and time tests (s.74.01(3); 16 CFR 233.1). | "CA$24.99" alone. |
| Two-pack "$69.98" strike-through | Very high | Doubles the unproven former price; overstates saving (46% claimed, 25% real). | "Two for CA$37.49 — CA$18.75 each. Save CA$12.49 compared with two singles." |
| Star rating / review count from the 12 imported reviews | High | Origin unconfirmed, not matched to orders, bodies appear edited (16 CFR 465.2 "knew or should have known"; s.74.01(1)(a)). | Remove from the buy box and review section until origin is confirmed; show the honest empty state; start post-purchase review requests to every buyer. |
| No delivery time near the button (currently) | Medium | Not illegal by itself, but the 10-20 business-day lead time is material; omission drives disputes and refund requests. | "Arrives [date] - [date]. Free tracked shipping. 30-day returns." as the single line under the button. |

Net: every urgency, scarcity, social-proof and discount element on the live buy box needs to go. What replaces them is quieter and true: one price, an honest two-pack saving, a delivery date range, and the return terms.

## Appendix A — Source log (confirmed live 2026-11-28; checkpoint written mid-run)

- Competition Act s.74.01 (Justice Laws): https://laws-lois.justice.gc.ca/eng/acts/c-34/section-74.01.html — confirmed: (1)(a) "false or misleading in a material respect"; (1)(b) performance/efficacy/product-life claims need "an adequate and proper test", onus on the advertiser; (1)(b.1)/(b.2) environmental claims; (1.1) drip pricing — price unattainable due to "fixed obligatory charges or fees" is misleading unless charges are government-imposed; (2)/(3) ordinary price — "substantial volume" at that price or higher OR offered "in good faith for a substantial period of time"; (5) saving provision.
- Competition Bureau, Ordinary selling price: https://competition-bureau.canada.ca/en/deceptive-marketing-practices/types-deceptive-marketing-practices/ordinary-selling-price — confirmed: volume test = more than 50% of sales at that price or higher; time test = offered in good faith for a substantial period, usually looked at within a year before/after; good faith = retailer "honestly believes the price is fair and expects that customers will actually pay it". (The often-quoted "more than 50% of the 6 months" time threshold was NOT on this page today — not verified.)
- Competition Bureau, Fake urgency cues: https://competition-bureau.canada.ca/en/node/918 — confirmed: time-limit cues ("sales end dates or countdown clocks") and scarcity cues ("claims about low stock or high demand") are a problem when untrue; listed examples: deal still available after deadline, countdown timer that expires or resets while the offer stays, static "Only 2 left in stock" messages. Advice: sale price only when truly below ordinary selling price; no long-running or weekly-repeating sales; promotions end on the advertised date; stock/other-shopper claims accurate.
- Competition Bureau news, "The urgency is fake, but the deception is real" (Nov 2024): https://www.canada.ca/en/competition-bureau/news/2024/11/the-urgency-is-fake-but-the-deception-is-real.html (seen in search results, not opened).
- Dufresne Group consent agreement (Sept 2023), $3.25M penalty + $100k costs, included a countdown timer after which the deal remained: https://www.canada.ca/en/competition-bureau/news/2023/09/the-dufresne-group-to-pay-325-million-penalty-to-settle-competition-bureau-concerns-over-marketing-claims.html (search-result summary, page not opened).
- Competition Bureau on reviews: employee reviews without disclosed connection can create liability (Jan 2024) https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html ; "Five-star fake out" (2022) https://www.canada.ca/en/competition-bureau/news/2022/03/five-star-fake-out.html (search-result summaries, pages not opened).
- FTC press release, final rule banning fake reviews (14 Aug 2024): https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials — confirmed: covers AI-generated fake reviews; sentiment-conditioned incentives; undisclosed insider reviews; company-controlled "independent" review sites; review suppression incl. claiming displayed reviews represent all/most when negatives were suppressed; fake social-media indicators; civil penalties for knowing violations; effective 60 days after Federal Register publication (calendar date 21 Oct 2024 — not verified today).
- 16 CFR 465.2 (Cornell LII): https://www.law.cornell.edu/cfr/text/16/465.2 — confirmed: unlawful to "write, create, or sell" a review/testimonial that materially misrepresents that the reviewer exists, used the product, or what their experience was; unlawful to purchase a review or disseminate a testimonial the business "knew or should have known" was such; exceptions for "generalized solicitations to purchasers" and mere "consumer review hosting" (hosting exception does not cover paragraph (a)).
- 16 CFR 233.1 (Cornell LII): https://www.law.cornell.edu/cfr/text/16/233.1 — confirmed: former price must be the "actual, bona fide price" "offered to the public on a regular basis for a reasonably substantial period of time"; an "artificial, inflated price" set to enable a later reduction is deceptive.
- FDA, "Is It a Cosmetic, a Drug, or Both? (Or Is It Soap?)": https://www.fda.gov/cosmetics/cosmetics-laws-regulations/it-cosmetic-drug-or-both-or-it-soap — confirmed: classification by intended use, inferred from claims, advertising, consumer perception; cosmetic = "cleansing, beautifying, promoting attractiveness, or altering the appearance"; drug = "diagnosis, cure, mitigation, treatment, or prevention of disease" or affecting structure/function; drug-claim examples include reducing cellulite, regenerating cells, treating acne, antibacterial cleansers. Page does not discuss devices.
- Bottone EJ, Perez AA 2nd, Oeser JL. "Loofah sponges as reservoirs and vehicles in the transmission of potentially pathogenic bacterial species to human skin." J Clin Microbiol. 1994 Feb;32(2):469-472. PMID 8150959; PMC263056 https://pmc.ncbi.nlm.nih.gov/articles/PMC263056 — citation confirmed via search index (PMC/Mount Sinai Scholars); abstract-level findings only, full text not read.
- eCFR (ecfr.gov) and PubMed blocked automated fetch today; FTC dark-patterns landing page loaded but the PDF text was not read.

Added after the checkpoint (same date):
- Competition Bureau, Guide to the June 2024 amendments: https://competition-bureau.canada.ca/en/how-we-foster-competition/education-and-outreach/guide-june-2024-amendments-competition-act — opened; confirmed environmental-claim substantiation ("internationally recognized methodology" for business-level claims), drip-pricing exemption limited to government-imposed charges, discount claims must be shown genuine, private access from 20 June 2025. Does not mention reviews or testimonials.
- FTC press release on the dark-patterns report (Sept 2022): https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers — opened; confirms deceptive countdown timers and late-disclosed junk fees. Report PDF itself not read.
- FTC Endorsement Guides FAQ: https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking — opened (first 100k of 108k characters read).
- Health Canada, Cosmetic advertising, labelling and ingredients: https://www.canada.ca/en/health-canada/services/cosmetics/cosmetic-advertising-labelling-ingredients.html — opened.
- Ad Standards / Health Canada non-therapeutic claims Guidelines (PDF): https://adstandards.ca/wp-content/uploads/2020/02/Guidelines-for-Nonprescription-and-Cosmetic-Industry-EN.pdf — downloaded; claim rows extracted by local text parsing and assigned to columns by x-coordinate. Publication year (2016) from a search summary only. Eczema and keratosis pilaris are not named in the extracted text.
- Bennett Jones summary of Ad Standards' Oct 2025 Influencer Marketing Disclosure Guidelines (AI content): https://www.bennettjones.com/Insights/Blogs/Canadian-Code-of-Advertising-Standards-for-Influencer-Marketing — opened; Ad Standards' own document not opened.
- Baymard, delivery date vs shipping speed: https://baymard.com/blog/shipping-speed-vs-delivery-date — opened.
- Baymard, cart abandonment statistics: https://baymard.com/blog/cart-abandonment-rate-statistics — opened; survey year and sample base not stated on the page.
- Baymard product-page layout and shipping-cost findings; Spiegel Research Center review findings — search-result summaries only, primary pages not opened.
- Not fetched at all, written from general knowledge and marked "not verified" in the text: NN/g imagery research, sticky add-to-cart evidence, two-sided messaging research, 16 CFR Part 435, provincial internet-sales rules, Competition Act penalty ceilings and s.52, medical-device definitions, EPA/FIFRA and Pest Control Products Act, California former-price law, the final text of 16 CFR 465.4-465.8, the Federal Register effective date.
