# The Polish PDP: what to add next

Date: 2026-11-21. Research only. No theme files touched, no Liquid written, nothing committed or pushed.
Spec: `pdp_next_section_research_spec.md`. PDP: https://taurra.store/en-ca/products/silicone-body-scrubber-taurra

---

## DECISION NEEDED

**Add an objection-handling FAQ to the PDP.** Six of the ten competitor pages surveyed carry one, The
Polish page has none (and `/pages/faq` is a 404), and it is the only candidate that needs no customers,
no new photography and no new code: Shrine's `collapsible-content` section already exists in the theme.
It answers the questions the page currently leaves open, chiefly delivery time (10 to 20 business days
to Canada) and what the return looks like for a used scrubber.

**One thing has to happen first.** The returns page and refund policy are written for The Ledge, and the
About page tells the Ledge story with The Polish's name in it. An FAQ would link straight into them.
Section 1 lists this and six other findings where the live page differs from the brief.

Second and third picks: a first-party "proof on camera" section (three unedited tests Nadil films
himself), and a short founder's note. Detail in section 5.

---

## 1. Read first: where the live page differs from the brief

Checked today against the live page (rendered in Chrome) and `templates/product.json`.

| # | Brief says | What is live | Why it matters here |
|---|---|---|---|
| 1 | `taurra-before-after` is empty and unbuilt | **Live with five photo pairs**, each captioned "One customer's own photos." The five file names (`taurra-tba-woman_5/6/7/beach-…`) match the generated candidates in `~/Taurra/Research/ad-assets-handoff/skin-before-after/`, which the vault note of 2026-11-17 describes as "generated… candidates, not yet wired in" | If these are generated images, the caption is false. This is the most exposed claim on the page. Needs Nadil's confirmation of where the photos came from |
| 2 | Video stories and UGC marquee are social proof | Video stories heading reads "5K+ happy customers. Watch it in real hands. Tap play to watch real customers use The Polish." Gallery badges still read "BEST SELLER" and "5,000+ Happy Customers" | `pdp_conversion_audit.md` (2026-10-27, API-verified) found **one order in the store's history**. I could not re-check the order count today. Unless it has changed a great deal, these lines are not true |
| 3 | `taurra-hotspot` and `related-products` are live | Both are **disabled** in the template and do not render | The "feature by feature" slot is actually open. The page has 11 sections, not 13 |
| 4 | `taurra-versus` is a single image, lightly built | It is a **seven-row interactive comparison** with a three-way switcher (loofah, plastic pouf, washcloth) | A static "old way vs new way" section would duplicate it. Ruled out below |
| 5 | Ships in 1 to 3 days | **Processing** is 1 to 3 business days. Total delivery is 10 to 20 business days to Canada, 8 to 15 to the US (live shipping page and the buy-box accordion) | This is the largest unanswered objection on the page, and it is only stated inside a collapsed accordion |
| 6 | (not mentioned) | `/pages/returns` and the refund policy are written for **The Ledge** ("Try the Ledge risk-free", "30-Day Hold-It Guarantee", adhesive and install language). They also disagree: refund in 3 business days on one, 5 on the other. `/pages/about-taurra` says "So we engineered The Polish… aerospace-grade adhesive that holds 40 lbs" | A Polish buyer who clicks Returns reads about a shower caddy. Any FAQ or founder section would link to or echo these pages |
| 7 | (not mentioned) | On `/en-ca`, the footer links to About, Contact, Shipping and Returns point to `/en-capages/…` (missing slash). `sections/footer.liquid:270-285` joins `routes.root_url` and the path with no separator | Those four links are broken for the Canadian storefront, which is the one the brief links to |

Smaller inconsistencies on the page itself: rinse time is "30 Sec" in the stats bar, "a 5-second rinse" in
the ritual tips and "seconds" elsewhere. The page claims the scrubber is "gentle enough for sensitive
skin, eczema, keratosis pilaris and bacne" and that it lasts "years"; I found no document backing
either. "BPA-free", "hypoallergenic" and "100% premium silicone" likewise have no supplier certificate
on disk that I could find.

None of this was fixed. It is listed because every candidate section below leans on these facts.

---

## 2. Method and limits

- **Taurra:** live PDP rendered in Chrome via Playwright at 1440 px, section by section; policy and About
  pages fetched; `templates/product.json` read. Prior research in the repo was read, not repeated:
  `pdp_conversion_audit.md`, `what_customers_say_research.md`, `testimonial_spotlight_research.md`.
- **Competitors:** ten PDPs captured on 2026-11-21. Boie, Sud Scrub, Tooletries, Crown Affair and
  Binu Binu were rendered in Chrome. Hero, Then I Met You, Esker and Nécessaire were read from
  server-rendered HTML, split by Shopify section id. Dieux was rendered, then each section fetched
  through Shopify's section rendering endpoint, because its text is revealed by script.
- **Not captured:** Aesop returned 403. FOREO is not on Shopify and was not parsed. OUAI and Public
  Goods were not fetched; both sell wide catalogues rather than a hero SKU, so they were a weak fit.
- **Limits:** structure is described from section ids and text. No screenshots were reviewed, so I
  cannot describe layout, imagery or motion. Desktop only. It is Black Friday week, so sale banners
  and prices are atypical. Review counts are as displayed today. Hero's count was not captured.
  Nécessaire's FAQ section exists in the template but its content did not come through.
- **Sources for mechanism claims** were opened and the quoted lines confirmed in the page text
  (section 8). Where I could not confirm something, it is left out.

---

## 3. Survey: ten PDPs

Section order below is top to bottom, after the buy box.

| Brand and product | Reviews shown | Sections below the buy box | What stands beside or instead of reviews |
|---|---|---|---|
| **Boie** Body Scrubber (direct competitor) | 41, avg 3.9 | Attribute marquee → four-benefit block → related products → one video → reviews | **FAQ tab inside the reviews widget** ("Reviews (41) / FAQs (5)"). Send-back recycling. Reviews carry self-reported skin sensitivity and concerns, so 41 reviews read as 41 skin types |
| **Sud Scrub** 2.0 (direct competitor) | 1,524, avg 4.4 | Trust ticker → image tiles → three-pillar benefits → "100k+ happy customers" → collections → reviews → closing banner | **Named test standards** in the footer (ISO 22196, ASTM G21) behind the "resists 99%" claim. No FAQ. Volume does the rest |
| **Tooletries** Body Scrubber 2.0 (direct competitor) | 109, avg 4.62 | Description, then reviews. Nothing else | Nothing. The shortest page surveyed, and the one that leans hardest on its review count |
| **Dieux** Forever Eye Mask (reusable silicone, $37) | 693, avg 4.6 | "Proven to perform" → design hotspots → **packaging and recyclability** → **price transparency** → routine → **FAQ** → reviews | A 43-person consumer perception study with its terms disclosed. A cost breakdown of the retail price. A component-by-component packaging table. Four-question FAQ |
| **Crown Affair** The Brush No. 001 | 188, avg 4.8 | Material slides → three benefit rows → how-to video → **Instagram handles** → **FAQ** → reviews | Four named Instagram accounts under "on you". FAQ opens with provenance: "Where is it made? Handcrafted in Italy", then exact dimensions |
| **Binu Binu** Seshin Scrub Towel ($36 CAD) | **0** ("Be the first to leave a review") | Everything is in the buy box: origin glossary, directions, composition, pairs-well-with | **No social proof at all.** A cultural origin story (the Korean bathhouse scrub), precise directions, "100% Viscose", stated size |
| **Hero** Mighty Patch Original | not captured | How-to, key ingredient, **box contents** → three benefit rows → **FAQ** → related | A market-rank claim with its source and date printed. Six-question FAQ. Box contents by count and size |
| **Then I Met You** Living Cleansing Balm | 2,105, avg 4.8 | Step-in-routine → build-your-routine bundle → ingredient cards → **founder quote** → **FAQ** → reviews | One signed line from the founder. Ingredient deep-dive. Five-question FAQ that includes a defect-looking issue ("my balm has faded in colour, is it okay") |
| **Esker** Body Plane | 336, avg 4.6 | Benefits → ritual steps → set upsell → **press quotes** → reviews → **FAQ** → pairings | "Featured in" press lines. Material provenance (teak, silver plate). FAQ by category |
| **Nécessaire** The Body Brush ($25) | **3, avg 2.3** | Buy-it-with → video → text → banners → FAQ (present, content not captured) → reviews | Shows the low score as it is. Leans on **brand-level proof**: B Corp, FSC-certified beech, "We guarantee everything we make" |

**The three thin-review pages are the useful ones.** Binu Binu (0), Nécessaire (3) and Boie (41) all
sell a body exfoliation tool in Taurra's price range. None of them pads. Binu Binu substitutes
specificity and origin. Nécessaire substitutes certifications and a brand guarantee. Boie puts answers
next to its reviews. None of them runs a testimonial carousel.

---

## 4. Archetypes: who uses them, why they work, and whether Taurra can use them honestly

| Archetype | Seen at | Mechanism | Available to Taurra? |
|---|---|---|---|
| **FAQ / objection handling** | Dieux, Crown Affair, Hero, Then I Met You, Esker, Boie (as a tab); Nécessaire has the section | Removes the specific doubt that stops a ready buyer. Baymard's product-page testing found unaddressed questions were a common cause of abandonment: unsure shoppers left to research elsewhere or gave up | **Yes.** Uses facts already on the site. Needs the returns pages corrected first |
| **Tested or sourced claims** | Sud Scrub (ISO, ASTM), Dieux (43-person study), Hero (market data with source) | Moves a claim from "the brand says" to "someone measured", and prints who and when | **Not as lab tests.** Taurra has none, and commissioning one costs money (needs approval). A first-party filmed demonstration is the honest low-cost form. See pick 2 |
| **Founder voice** | Then I Met You (one signed quote) | Puts a named person behind the product. Accountability stands in where strangers' testimony is missing | **Yes, in a narrow form.** It can say why Taurra chose this scrubber. It cannot say Taurra designed or made it |
| **Material and spec deep-dive** | Crown Affair, Esker, Then I Met You, Binu Binu | Specificity reads as competence. Exact dimensions and composition also cut returns | **Partly.** The page has no measurements at all ("oval, palm-sized"). Real dimensions and weight are a five-minute job with a ruler and scale. Fits inside the FAQ rather than a section of its own |
| **Origin or craft story** | Binu Binu (bathhouse tradition), Crown Affair (Italy), Esker (Greek strigil) | Gives the object a reason to exist beyond its features | **No.** The Polish is sourced through CJ. There is no factory, tradition or designer to point to, and inventing one is out |
| **How it's made / factory** | none surveyed | Process transparency | **No.** Same reason. Flagged as the brief asked |
| **Price transparency** | Dieux | Signals a fair price by showing the cost stack | **No.** It would publish a dropship margin |
| **Certifications and badges** | Nécessaire (B Corp, FSC), Esker ("dermatologist-approved") | Borrowed authority | **No.** Taurra holds none. "BPA-free" itself needs a supplier document before it is leaned on harder |
| **Press strip** | Esker | Borrowed authority | **No.** No press exists |
| **Packaging / sustainability / send-back** | Dieux, Boie, Sud Scrub | Answers "what happens to it after" and signals care | **No.** Packaging is whatever CJ ships, and there is no take-back programme |
| **What's in the box** | Hero, Dieux | Sets expectations, cuts "is that all" returns | **Weak.** The box holds one scrubber. `mockups/whats-included-v1.html` exists from September; a one-item list does not earn a section. One FAQ line covers it |
| **Pairs well with / routine bundle** | Dieux, Binu Binu, Esker, Then I Met You, Nécessaire | Raises order value | **No.** Single SKU. The Two-set offer in the buy box already does this job |
| **Named creator handles** | Crown Affair | Attributed, checkable people rather than an anonymous strip | **Not yet.** Needs real people who have the product. See section 6 |
| **Old way vs new way** | Sud Scrub's closing banner | Contrast | **Already live** as `taurra-versus` and `taurra-problem`. Not proposed |

---

## 5. Top three for Taurra

### 1. FAQ: "Before you order"

**Mechanism.** It closes the doubts that the other eleven sections raise and leave open, at the point
where a buyer who has scrolled the whole page is deciding.

**How it differs from what is live.** The four buy-box accordions (Product Details, How To Use,
Material & Care, Shipping & Delivery) are spec sheets, written from the product's side. The FAQ is
written from the shopper's side, in their words, and sits at the bottom of the page beside the
guarantee. Some facts overlap. The questions do not: nothing on the page today answers "will it arrive
before the holidays", "do I send back a used scrubber" or "does it work with bar soap".

**What it needs.**
- Nothing new to build. `collapsible-content` is already in the theme (`templates/page.faq.json` uses
  it, with four placeholder rows). It is a template edit plus Desert Rose styling.
- **Returns and refund pages rewritten for The Polish first** (finding 6).
- From Nadil: the return rule for a used scrubber. Real dimensions and weight. Whether it is meant
  for the face. A true answer on lifespan, or agreement to give none.
- The published copy can also fill `/pages/faq`, which is a 404 today.

**Placement.** After `taurra-moneyback`, before `taurra-face-reviews`.

**Content sketch.** Answers use only what the site already states. Bracketed items need Nadil.

- **When will it arrive?** "Orders leave within one to three business days. Allow ten to twenty
  business days in total to Canada, eight to fifteen to the United States. Tracking is emailed the
  moment it ships. Shipping is free."
- **What if it is not for me?** "Write to us within thirty days and we refund it in full."
  [Add the used-item rule once decided.]
- **How do I keep it clean?** "Rinse it and hang it by the hook. For a deeper clean, it goes in the
  dishwasher."
- **Does it work with bar soap?** "Yes. It lathers more with liquid body wash."
  [Confirm by use. One of the twelve reviews says the same; see the provenance note in section 6.]
- **How big is it?** "[Length] by [width], [weight]. It fits in one palm." [Measure.]
- **Is it gentle enough for sensitive skin?** "The bristles are soft silicone, made for light
  pressure. If your skin is reactive, begin with a small area." This drops the named conditions
  (eczema, keratosis pilaris) the page uses now, which nothing on disk supports.
- **One or two?** "The second is half price. One each, or one kept for travel."

Six or seven rows. Dieux runs four, Then I Met You five, Hero six.

### 2. Proof on camera: "Three tests. One take each."

**Mechanism.** It swaps testimony for observation. The shopper watches the claim happen and does not
need to trust a reviewer, which is the one form of proof that does not depend on having customers.

**How it differs from what is live.** `taurra-versus` and `taurra-problem` assert that the scrubber
rinses clean, dries fast and holds together. `taurra-video-stories` shows it being used. Neither shows
a claim being tested. This is the first-party form of what Sud Scrub does with test standards and Dieux
with a panel study.

**What it needs.**
- Nadil, the actual product, a loofah, a phone and a tripod. No paid tools.
- New footage, filmed for real, uncut. This cannot be generated: the section's whole value is that it
  is a record.
- **Captions are written after filming.** If a test does not show what the page claims, the claim
  comes off the page. The test is not restaged.
- A decision on the rinse figure, since the page currently gives three.

**Content sketch.**
- Heading: "Three tests. One take each."
- **Rinse.** Lathered, then held under the tap with a timer in frame. "Soap in. Soap out. Timed."
- **Dry.** The Polish and a loofah, soaked and hung side by side, filmed again later the same day.
  [Caption depends on the result.]
- **Bend.** Folded in half, twisted, released. "One piece of silicone. Nothing to come apart."
- Closing line: "Filmed in our own bathroom. No cuts."

This is the stronger conversion idea of the three. It ranks second only because it needs a shoot.

### 3. Founder's note: "Why this one"

**Mechanism.** A named person stating what they chose and why gives the buyer someone accountable,
which carries weight exactly when there is little third-party proof to lean on.

**How it differs from what is live.** Nothing on the PDP is in the first person or signed. Then I Met
You does this with a single signed sentence; it does not need to be long.

**What it needs.**
- Nadil's actual reasons, in his words. I have not written them for him; the lines below are a shape.
- A decision on how plainly to say the scrubber is sourced. The honest version says Taurra chose it.
  It does not say designed, engineered or made.
- **Confirmation of three lines already live**, given CJ fulfilment: "designed in Calgary" (footer),
  "Tracked from Calgary, Alberta" and "quality-inspected before it leaves the building" (shipping
  page). The Calgary business address is documented. The other three I could not verify.
- The About page corrected (finding 6), since this section is its short form.

**Content sketch.**
- Heading: "Why this one."
- "We did not invent the silicone scrubber. We went looking for a good one."
- "We kept the one made from a single piece of silicone, with a hook, and nowhere for water to sit."
- "Taurra is a small shop in Calgary. When you write to us, a person answers."
- Signed: "Nadil, Taurra."

---

## 6. Is there a case for "social proof without reviews"?

**Not for a creator or UGC spotlight today.** The format is sound; Crown Affair's row of four named
Instagram handles is the cleanest example in the survey. What would make it different from the live
`ugc-marquee` is real and structural:

| | `ugc-marquee` (live) | Creator spotlight |
|---|---|---|
| People | Anonymous | Named, with a handle that can be checked |
| Words | None | Their own, quoted |
| Disclosure | None | "Received free. Opinions their own." |
| Behaviour | Looping strip | Still; each card opens the original post |

The obstacle is supply. As of the October audit the store had one order, and I found no record of any
creator holding the product. A spotlight built now would have to be filled with generated people,
which is the problem already present in findings 1 and 2.

**Three things are worth knowing instead.**

1. **Volume is not the constraint.** Northwestern's Spiegel Research Center found that a product with
   five reviews is 270% more likely to be bought than one with none, and that the benefit of each
   further review falls off quickly after the first five. Twelve real reviews would be ample. A
   scrolling carousel solves a problem the page does not have.
2. **Provenance is the constraint.** Per `what_customers_say_research.md`, the twelve reviews are a
   CSV import, ten of them dated before the product existed in the store, and Judge.me holds none.
   Five reviews from actual buyers, collected through Judge.me, would be worth more than the twelve.
3. **The bridge is a seeding round.** Send the product to ten or fifteen people (micro-creators, or
   simply people Nadil knows), ask for an honest post or review, and label every one as gifted. In
   three to six weeks that yields both real Judge.me reviews and the material for the spotlight
   above. **This costs units and postage, so it needs Nadil's approval.** Canada's Competition
   Bureau is explicit that reviews and testimonials must disclose a material connection, and that
   anyone who "writes or permits" reviews giving a false or misleading impression can be liable.

Until that round returns, picks 2 and 3 are the honest stand-ins: evidence the shopper can watch, and
a person who signs their name.

---

## 7. Suggested order

1. Confirm the origin of the before/after photos and the video-story clips, and correct the captions
   and the "5K+" lines if needed (findings 1 and 2).
2. Rewrite returns, refund and About for The Polish. Fix the `/en-ca` footer links (findings 6 and 7).
3. Build the FAQ.
4. Film the three tests.
5. Decide on the seeding round.

Steps 1 and 2 are not part of this research question. They come first because every section proposed
here either links to those pages or sits on the same page as those claims.

---

## 8. Sources

Research on mechanism (each opened today; quoted lines confirmed in the page text):

- Baymard Institute, "Product Page UX: FAQ and Q&A": site FAQs and community Q&A "both proved
  immensely helpful"; unaddressed questions led users to leave or abandon; 55% of benchmarked sites
  lack community Q&A. https://baymard.com/blog/product-page-faq-and-qa
- Spiegel Research Center, Northwestern, "How Online Reviews Influence Sales": the 270% figure and
  the first-five-reviews finding. https://spiegel.medill.northwestern.edu/how-online-reviews-influence-sales/
- Competition Bureau Canada, "Online reviews posted by employees: businesses could be liable"
  (January 2024). https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html

Competitor pages captured 2026-11-21:

- https://boieusa.com/products/body-scrubber
- https://www.sudscrub.com/products/sud-scrub-2-0
- https://tooletries.com/products/the-body-scrubber-2-0-sand
- https://www.dieuxskin.com/products/forever-eye-mask
- https://www.crownaffair.com/products/the-brush-no-001
- https://binu-binu.com/products/seshin-korean-scrub-towel
- https://www.herocosmetics.us/products/mighty-patch-original
- https://thenimetyou.com/products/living-cleansing-balm
- https://eskerbeauty.com/products/body-plane
- https://necessaire.com/products/the-body-brush

Repo and vault files relied on: `templates/product.json`, `templates/page.faq.json`,
`sections/footer.liquid`, `pdp_conversion_audit.md`, `what_customers_say_research.md`,
`testimonial_spotlight_research.md`, and the vault note `2026-11-17-pdp-beforeafter-buybox-footer.md`.
