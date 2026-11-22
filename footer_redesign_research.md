# Taurra footer redesign — research and proposal

Spec: `footer_redesign_research_spec.md` · Date: 2026-11-18 · Status: research and mockup only, no theme files touched.

Mockup: `mockups/footer-redesign-proposal.html` · Screenshots: `mockups/footer-redesign-shots/`

Sections are appended as each one is finished. The recommendation is in section 8.

---

## 1. Ground truth: the live footer today

Measured with Playwright against `https://taurra.store` on 2026-11-18 (computed styles, 1440px viewport). Screenshots: `mockups/footer-redesign-shots/live-footer-desktop.png`, `live-footer-mobile.png`, `live-header-desktop.png`.

### Structure (4 blocks, each 3/12 columns on desktop, stacked on mobile)

| # | Block | Live copy |
|---|---|---|
| 1 | Text | Heading "Taurra". Body: "No-drill bathroom storage that holds 40 lbs and leaves zero trace. Built for renters, by engineers." |
| 2 | Link list "Shop" | Home · The Polish · Catalog · About · Contact |
| 3 | Link list "Help" | Catalog · About Taurra · Contact · Shipping · Returns · Privacy Policy |
| 4 | Newsletter "Join the list" | "Get exclusive offers and updates. No spam." · field "Email" · button "Sign up" |
| — | Bottom bar | Language selector (English / Français) · "© 2026, taurra" |

Not rendered: social icons (`show_social: false`, and every `social_*_link` in `config/settings_data.json` is blank), payment icons (`payment_enable: false`), policy links (`show_policy: false`), country selector.

### Computed styles

| Element | Live value |
|---|---|
| Footer background | `rgb(38, 36, 31)` = #26241F |
| Footer text | `rgba(250, 247, 242, 0.9)` = #FAF7F2 at 90% |
| Column headings | DM Sans 700, 23.4px, letter-spacing 0.78px |
| Blurb text | Inter 400, 16px / 28.8px, letter-spacing 0.96px |
| Links | Inter 400, 14px / 25.2px |
| Email field | 16px, radius 6px, 1px outline |
| Sign up button | background `rgb(185, 139, 111)` = #B98B6F, text #FAF7F2, Inter 700 16px, radius 8px |
| Copyright | Inter 11px |
| Padding | 48px top, 24px bottom; total height 565px at 1440 wide |

### Three things the measurement turned up

1. **The footer is the last surface not on Desert Rose.** Every content section above it now renders Libre Caslon Display headings in ink #1F1410 on sandstone #F5E6D8 or surface #FBF1E5 (home, PDP, catalog, about and contact all confirmed). The footer still uses the older scheme: DM Sans headings, #26241F background, #B98B6F button. Part of why it reads as quiet is that it reads as a different site. Moving it onto the tokens is the largest single upgrade available, before any structural change.
2. **The brand blurb does not match what the store sells.** The blurb describes no-drill storage that holds 40 lbs. The only live product is The Polish, a silicone body scrubber ($24.99). There is no storage product in the catalog. See section 5 for what this means for the anchor copy.
3. **The local `sections/footer-group.json` is stale.** The repo copy holds three default blocks (image, "Heading" text, "Quick links"); live has the four blocks above. A sync-back is needed before any build spec is written against this file.

### Link audit

- "Shop" and "Help" overlap: Catalog, About and Contact each appear in both columns. Eleven links, eight unique destinations.
- "Home" is a footer link, which duplicates the wordmark link.
- Live pages that exist but are not linked from the footer: `/policies/refund-policy`, `/policies/terms-of-service`, `/policies/shipping-policy`, `/policies/contact-information` (all return 200).
- `/pages/faq` and `/pages/track-order` return 404 even though templates exist in the repo, so the mockup does not link to them.

### Keep / change / add

| Keep | Change | Add |
|---|---|---|
| Newsletter block and its position as a top-row element | Colors and type onto Desert Rose tokens | Social icon row (placeholder `#` hrefs until handles arrive) |
| "Join the list" heading; "No spam." promise | De-duplicate links into non-overlapping groups | Brand anchor (oversized wordmark) |
| Language selector | Brand blurb copy (stale claim, see section 5) | Service-promise block (see section 6) |
| Shipping, Returns and Privacy links (Baymard, section 2) | Copyright line: add the policy links beside it | Terms and Refund policy links |
| Four-group desktop rhythm | Button to the Desert Rose CTA spec (#D97B5A, ink label) | |

---

## 2. Design system constraints (DESIGN.md, COMPONENTS.md, MOTION.md)

Read from the repo files; these are law for the proposal.

| Token | Value | Footer use |
|---|---|---|
| primary / ink | #1F1410 | Text on light; background on the dark option |
| neutral / sandstone | #F5E6D8 | Page foundation; text on the dark option |
| surface | #FBF1E5 | Card and band surface |
| tertiary / dusty rose | #D97B5A | The newsletter button only. One accent action per screen |
| secondary | #9E7B6E | Borders, and text at 24px and above only (3.12:1 on sand fails AA at caption size) |
| captions | rgba(31,20,16,.78) | Small text on light surfaces |
| illustration-accent | #F2BFA6 | Icon-illustration only. Not used in this footer |
| display font | Libre Caslon Display 400, letter-spacing -0.015em | Section headings |
| body font | Inter, 1rem / 1.65 | Links, body |
| label | Inter 0.72rem, letter-spacing 0.1em, uppercase | Column labels |
| radius | 4 / 10 / 20px | Button 10px, cards 20px |

Rules that shape the footer directly:

- **Button text on rose is ink, not bone.** DESIGN.md measures ink on rose at 5.95:1 and bone on rose at 2.71:1 (fails). COMPONENTS.md section 1 still lists the CTA text as #FBF1E5; DESIGN.md is the later and stricter statement, so the mockup uses ink. Worth reconciling the two files.
- **Inputs are borderless** with a 1px bottom border in #9E7B6E that turns accent on focus, and no 3px focus ring (COMPONENTS.md section 2).
- **Text links** get a 1.5px accent underline that grows from the left on hover, 200ms.
- **No gradients, no glow, single accent.** #C86848 is reserved for the highlighted headline phrase and is not used here.
- **Motion** is transform and opacity only; micro 150 to 250ms; reduced-motion disables it. The footer proposal has no entrance animation on the wordmark.
- **Touch targets** at least 44px, which sets the minimum social icon size.
- Shrine margins in steps of 3: every vertical margin in the mockup is a multiple of 3.

### The wordmark

The header wordmark is not live text. It is an image, `taurra-wordmark-traced-clay.png` (3316 × 776 source, lowercase geometric sans, traced), rendered 130px wide in the header. So "the existing wordmark, scaled up" means this same asset, not Libre Caslon and not a new typographic treatment. The mockup uses the real file as a CSS mask so it can take a token color. For production it should be exported as an SVG; the PNG is sharp to roughly 1650 CSS px at 2x, which covers a 1440 container but not an ultrawide full-bleed.

---

## 3. What the research says about footers (2026)

Source quality varies, so each claim is marked. **Primary** means usability research with a stated method. **Vendor** means a platform publishing its own aggregate data. Blog-only claims that could not be traced to a source were left out, including one widely repeated "March 2026 Baymard study of 1,200 sessions" that does not appear on Baymard's site.

### What people use a footer for

- People scroll to the footer for two reasons: as "a second chance to be convinced" and as "a last resort for hard-to-find content". Others go there on purpose for contact details, company information and social links. The same article warns against tiny, low-contrast or collapsed footers: "people expect it to be there". **Primary.** [NN/g, Footers 101](https://www.nngroup.com/articles/footers/)
- A subgroup of shoppers consistently goes to the footer for shipping and returns information, on mobile and desktop, sometimes scrolling past the same information on the product page. 20% of benchmarked sites lack a plain footer link to it. Baymard recommends stand-alone "Shipping" and "Returns" links using those conventional words, not a generic "Help". **Primary.** [Baymard, footer needs return and shipping links](https://baymard.com/blog/footer-needs-return-shipping-links)
- Footer links should be grouped into sections that are visually separated and semantically distinct, each with a clear heading, with no overlap between groups: "Clear semantic differentiation between footer sections is as important as visual separation." 13% of large sites get this wrong. **Primary.** [Baymard, footer links](https://www.baymard.com/blog/footer-links-ecommerce)
- On mobile, collapsing groups into accordions helps when there are many links, but sites with few links can skip it (Baymard's example is a seven-link mobile footer). Taurra has eight unique destinations, so the mockup keeps every link visible on mobile. **Primary**, same Baymard article.

**What this means for Taurra:** the live footer breaks the grouping rule (three links appear in both columns) and passes the shipping and returns rule. Both options fix the first and keep the second.

### What raises newsletter signups, and what a footer form can realistically do

- Footer and other embedded forms are the lowest-converting placement. Omnisend reports average signup rates of 6.47% for landing pages, 3.77% for popups, 3.24% for flyouts and 1.28% for embedded forms. **Vendor.** [Omnisend, signup form conversions](https://www.omnisend.com/blog/best-signup-forms-conversions/)
- Klaviyo reports the same order (full-page, then popup, then flyout, then embedded), with a 3.54% median for full-screen forms and a general 3% submit-rate benchmark. Klaviyo publishes no benchmark for embedded forms. **Vendor.** [Klaviyo, sign-up form best practices](https://www.klaviyo.com/blog/sign-up-form-best-practices) · [Klaviyo help, form analytics](https://help.klaviyo.com/hc/en-us/articles/360015960712)
- A discount does not rescue an embedded form. In the same Omnisend data, incentive forms convert at 2.36% as popups and 0.19% embedded; the page's own conclusion is that incentives need strong presentation to work. Claspo's figure for forms with a promo code (5.76% against 2.48% for email-only) bundles the code with exit-intent timing, so it does not isolate the discount. **Vendor.** [Claspo, opt-in benchmarks](https://claspo.io/blog/ecommerce-email-opt-in-benchmarks/)

**What this means for Taurra:** a better footer form is worth doing for clarity and trust, but it is not the list-growth lever. The lever is the popup, which is currently switched off (section 7). So the footer does not need an invented discount to justify itself, and the proposal does not add one.

### The "closing moment" and the oversized wordmark

- The oversized footer wordmark is a real and current pattern. The evidence for it is component libraries and galleries that sell it as "a footer that doubles as a brand moment", not conversion data. [Framer marketplace, Footer Futer](https://www.framer.com/marketplace/components/footer-futer/) · [21st.dev, wordmark footer](https://21st.dev/@vilqor/components/wordmark-footer)
- 2026 trend roundups list oversized, expressive type as a general direction, alongside "dopamine color" and "maximalist layering". [Line25, web design trends 2026](https://line25.com/articles/web-design-trends-2026/)
- No source found ties an oversized footer wordmark to a measured lift in anything. It is a brand decision, and section 5 treats it as one.

---

## 4. Peer footers: quiet-premium home, bath and body

Thirteen brand footers were loaded in Playwright at 1440px on 2026-11-18, screenshotted and measured (largest type, social link size, form fields). Screenshots are in `mockups/footer-redesign-shots/refs/`. Several captures have a promo popup or cookie banner over part of the footer, noted below; the measurements come from the DOM and are unaffected.

| Brand | Category | Largest footer type | Newsletter | Social | Set-apart block | Screenshot |
|---|---|---|---|---|---|---|
| [Parachute](https://www.parachutehome.com/) | Bedding, bath | 24px serif "Cozy updates"; wordmark about 165px wide | Top-left. "Plus a discount on your first order." (no number). One-line consent under the field | Text links in a "Social." column | Lifestyle photo | `parachute-footer-desktop.png` (clean) |
| [Aesop](https://www.aesop.com/us/) | Skin and body care | 18px column headings | Right column, no incentive, long consent text | Four 24px icons | Three-item service row above the footer: "Secure checkout", "Complimentary samples", "Complimentary gift wrapping" | `aesop-footer-desktop.png` (clean) |
| [Nécessaire](https://necessaire.com/) | Body care | 16px throughout | Top-left, no incentive, single field with arrow | Text links in a "Community" column | Four-item values row: "We Design The Necessary", "We Are B Corp Certified", "We Give 1% Back", "We Guarantee Everything We Make" | `necessaire-footer-desktop.png` (sticky header overlaps the values row) |
| [Yamazaki Home](https://theyamazakihome.com/) | Home and bathroom storage | 20px serif | Top, no number in the footer ("updates on product launches, inspiration, and special offers"); the 10% offer lives in the popup | Text links in a "Social" column | None | `yamazaki-footer-desktop.png` (popup covers the right side) |
| [Caraway](https://www.carawayhome.com/) | Cookware, storage | Serif column headings | Top-left. Incentive is free shipping, with its terms in a footnote line | Five 18px icons | Asterisked shipping-terms line above the policy links | `caraway-footer-desktop.png` (sticky nav at top) |
| [Blueland](https://www.blueland.com/) | Home cleaning | 26px "Even our emails are cleaner" | Top-left, no discount: "No spam ever, just exclusive offers, cleaner cleaning tips, and new product launches." One-line consent | Five 44px icons directly under the form | Certification badges | `blueland-footer-desktop.png` (clean) |

Also captured, for contrast: Fellow ("Get 10% off…", cookie banner over the lower half), Public Goods ("Subscribe for 10% off your first order", 16px social icons), Quiet Town (single centered "Quick links" row and five 44px icons; a 15% popup covers it), Design Within Reach (very tall footer with a "We're here to help" tile row; the Hay US URL redirects here), Material Kitchen (split layout with a full-height photo), Brooklinen and Open Spaces.

### What is well designed, and what is only loud

**Well designed, worth borrowing structurally**

- *Newsletter top-left with a one-line consent sentence under the field* (Parachute, Blueland). It reads as considered, not legalistic.
- *Blueland's social row*: 44px icons placed directly under the form. Real weight, zero decoration. This is the model for option A.
- *Social as a labelled column of text links* (Parachute, Nécessaire, Yamazaki). Three of the six quiet-premium peers do this. It gives social the same standing as "Shop" or "Help". This is the model for option B, with icons added.
- *A set-apart service row* (Aesop's three-item row, Nécessaire's four-item row). In this category the set-apart block is a short list of promises, not legal text. See section 6.
- *Hairline rules under column headings* (Aesop, Nécessaire): structure from one line, no boxes.

**Loud without being better**

- Design Within Reach: 1,660px tall, a tile row and a catalog promo. Size without hierarchy.
- Fellow and Public Goods: the discount number is the headline. It works for them, but it only makes sense where the code exists.
- Aesop's consent block: about 130 words of legal text beside the form. Correct, and heavy.

### The finding that matters most

**None of the thirteen peers uses an oversized wordmark in its footer.** The largest footer type measured across the six quiet-premium brands is 26px. The oversized-wordmark footer in the owner's references comes from supplements and high-energy DTC, a different register. That does not rule it out for Taurra, but it changes the question from "how big" to "how to do it without borrowing that register". Section 5 answers that.

---

## 5. The anchor: what should the big element say

### Decision: the wordmark alone, with no tagline at display size

Four reasons, in order of weight.

1. **There is no approved brand-level line to scale up.** Every strong line on the live site is about one product, The Polish. A footer is sitewide and outlives any single product page.
2. **The brand's product story is mid-change, and oversized copy would freeze it.** The live footer blurb and the About page still describe no-drill storage that holds 40 lbs, and the store sells only a silicone body scrubber. Any benefit phrase set at 200px either repeats a claim that is no longer true of the catalog, or ties the brand to the scrubber just as storage products are planned. The name is the one string that is true either way.
3. **For a quiet-premium voice, the name is the quietest thing that can be made large.** A big tagline is a big claim. A big name claims nothing. It is the difference between raising your voice and signing your work.
4. **The store is bilingual.** The footer carries an English and Français selector. A wordmark needs no translation; a display-size tagline needs an approved French version that fits the same space.

### The three tagline candidates, considered and set aside as the anchor

All three are live, approved strings. None is new copy.

| # | Candidate | Where it is live | Verdict |
|---|---|---|---|
| 1 | "Built for the modern bathroom" | Catalog hero subhead | The best of the three. Brand-level, no measurable claim, true for a scrubber and for storage. Too mild to carry 200px, but right as a small supporting line, which is how both options use it. |
| 2 | "Stays clean. Never smells. Exfoliates gently." | Homepage hero | Strong rhythm, but it describes The Polish only, and "never smells" at display size on every page reads as a hard claim. |
| 3 | "Rinse it, hang it, done." | PDP problem section and comparison table | The most quotable line on the site, and the most product-specific. Belongs on the PDP. |

Rejected outright: "Built on engineering, not marketing" (About page). The page it sits on currently says The Polish has an adhesive that holds 40 lbs, so the line's surroundings need correcting before it is promoted anywhere.

### Replacing the stale blurb

The live blurb ("No-drill bathroom storage that holds 40 lbs and leaves zero trace. Built for renters, by engineers.") makes a load claim about a product the store does not sell. The mockup replaces it with two live catalog strings joined: **"Premium silicone essentials, built for the modern bathroom."** The words are approved; the join is new and needs the owner's sign-off. If the storage line is close to launch and the owner would rather keep the original blurb, it drops into the same slot with no layout change.

### How the wordmark is used

Option A sets the real header wordmark asset across the full container width (1200px on desktop), in sandstone on ink, with nothing competing beside it. No animation, no crop, no outline effect, no accent color. Option B argues the other side: it keeps the wordmark at 168px in the brand column and gets its weight from structure. The case for each is in section 8.

---

## 6. The set-apart block: promises, not a disclaimer

The reference footers box a legal disclaimer because they sell supplements and are required to carry one. Taurra sells a silicone scrubber and has no equivalent required text. Writing a disclaimer to fill the box would be inventing legal copy, so the proposal does not.

The structural idea still has a use. In the quiet-premium peer set the set-apart block is a short service row (Aesop, Nécessaire). Taurra has four such promises already live and approved:

| Promise | Where it is live |
|---|---|
| 30-day money-back guarantee | Home hero, PDP buy box, contact page |
| Free shipping on every order | PDP shipping accordion, contact page; also the rule in COMPONENTS.md section 7 |
| Quality-inspected before shipping | Home marquee, PDP shipping accordion, catalog |
| We reply within 1 business day | Contact page |

Option B sets these in a bordered box. Option A leaves them out to keep the wordmark uncrowded.

One open point for the owner, not decided here: the PDP says the scrubber is "gentle enough for sensitive skin, eczema, keratosis pilaris and bacne". If the owner or counsel ever wants a sitewide skin-results note, this box is where it would go. The only such wording live today is the before-and-after caption ("Skin differs from person to person, and so will the result."), and it stays where it is.

---

## 7. Newsletter: there is no live discount to reuse

Checked the live homepage, PDP, catalog, about and contact pages, and the theme config.

- **No newsletter discount is offered anywhere on the live site.** The live footer copy is "Get exclusive offers and updates. No spam."
- The promo popup in `config/settings_data.json` is `mode: disabled`. Its contents are Shrine's stock demo ("GET 10% OFF", code `EXAMPLE10`). That is placeholder content, not a Taurra offer.
- The percentages that are live are price mechanics, not signup incentives: "SAVE 28%" (compare-at price) and "Second one 50% off" (the two-scrubber set).
- `templates/page.advertorial-2.json` contains "30% OFF" and "Get 40% OFF Today" in what looks like leftover template content. Not an approved offer.

**So both options ship with no percentage.** They keep the live heading and line and add a consent sentence. Section 3 shows why this costs little: a discount on an embedded form converts at a fraction of the same discount in a popup.

If the owner wants an incentive later, the order of work is: create the real discount code, turn on the popup with it (the high-converting placement), then change one line in the footer to match. The layout has room for it.

### The consent line

Taurra is based in Calgary, so Canada's anti-spam law applies to the list. A request for express consent should state the purpose, name who is asking, give contact information, and say that consent can be withdrawn; pre-checked boxes do not count. The regulator's own page blocked automated access, so this is drawn from a law-firm summary and should be confirmed before launch. [Substance Law, CASL compliance](https://substancelaw.ca/casl-compliance/) · regulator page: [CRTC guidance](https://crtc.gc.ca/eng/com500/guide.htm)

Proposed line, used in both options: **"By signing up you agree to receive emails from Taurra. Unsubscribe at any time. Privacy Policy"** with the last two words linked. It names the sender and the withdrawal right, links to contact information, and matches the one-line pattern Parachute and Blueland use. It is new copy and needs sign-off. It is not legal advice.

---

## 8. The two options and the recommendation

Mockup: `mockups/footer-redesign-proposal.html`. Open it directly for the comparison sheet, or add `?solo=a` or `?solo=b` to see one option full-bleed at the browser's real width.

### What both options share

- Desert Rose tokens only. Dusty rose #D97B5A appears once per option, on the Sign up button, with an ink label. #C86848 is not used. No gradients. Illustration blush #F2BFA6 is not used.
- Libre Caslon Display for the newsletter heading (44px desktop, 36px mobile, matching the live section headings) and Inter for everything else.
- Live newsletter copy kept word for word, plus the consent line. No discount.
- Eight unique link destinations, grouped with no overlap: Shop (The Polish, Catalog), Company (About Taurra, Contact), Help (Shipping, Returns, Refund policy), and Privacy Policy and Terms of Service on the legal line. "Home" is dropped; the wordmark does that job.
- Three social links (Instagram, TikTok, Facebook) with `#` hrefs, each at least 44px.
- Language selector kept. Payment icons stay off, as they are today.
- Every link visible on mobile, no accordions (section 3).

### Option A: closing wordmark

Ink ground. Newsletter top-left, three link groups top-right. Below a hairline, a row with three 48px social buttons on the left and the brand line in Libre Caslon on the right. Then the wordmark across the full container, 1200 × 281px on desktop and 342 × 80px on mobile. Then the legal line.

- The wordmark is the only large element, so it reads as a signature and not as a headline.
- It keeps the dark footer the site already has, moved from #26241F to the system ink.
- No promise block. The guarantee and shipping lines already appear in the hero, the buy box and the marquee, and adding them here would crowd the one thing this option is for.

### Option B: full service, no oversized wordmark

Sandstone ground with a hairline top rule. An ink newsletter card spans the top. Below it, a brand column (wordmark at 168px, brand line, city) and four ruled columns: Shop, Help, Company, and Follow, where each social link is a 44px icon with its name beside it. Then a bordered box with the four live service promises in Libre Caslon. Then the legal line.

- The case for leaving the big wordmark out: none of the quiet-premium peers uses one, and this option gets its weight from structure and the ink card instead.
- It answers the "second chance to be convinced" job best, because the promises sit where a doubtful visitor ends up.
- It is the larger change from today: a light footer, five columns, more copy to keep current and to translate.

### Measured comparison

| | Live today | Option A | Option B |
|---|---|---|---|
| Height at 1440 | 565px | 930px | 784px |
| Height at 390 | about 1,200px | 1,215px | 1,427px |
| Largest element | 23px column heading | 1200px wordmark | 44px heading on an ink card |
| Words of body copy to maintain and translate | about 30 | about 35 | about 55 |
| Accent uses | 1 | 1 | 1 |

### Recommendation: ship option A

1. **It is what "bigger and bolder" was asking for, done in the quietest available way.** The only thing made large is the name. Nothing is claimed, nothing is shouted, and the one accent stays on the button.
2. **It survives the product line changing.** The footer's biggest element is true whether the store sells a scrubber, storage, or both. Option B's promise box and brand column carry more copy that has to track those changes.
3. **It costs nothing on mobile.** Option A is 15px taller than the live footer at 390 wide. Option B adds about 225px to every page.
4. **It is the smaller change.** The site keeps a dark footer, so the page rhythm above it is untouched.

What option A gives up is the promise row. If the owner misses it, the right-hand line in the middle row can carry "30-day money-back guarantee · Free shipping on every order" in place of the brand line with no layout change. That is the one hybrid worth considering; anything more starts to crowd the wordmark.

**One condition on shipping A: the wordmark needs a clean vector first.** The live asset is a raster trace. At header size it is fine. At 1200px its curves show facets and small notches at the joins, and the round letters are cropped flat where they overshoot the baseline. For the mockup the trace edge was smoothed (`mockups/footer-redesign-assets/taurra-wordmark-sand.png`), so the mockup looks slightly cleaner than the raw asset would. A redrawn SVG fixes this properly and also covers screens wider than the PNG can.

Choose option B instead if the priority is reassurance for first-time visitors over brand presence, or if the owner would rather not commission the vector.

### Self-check of the mockup

Rendered with Playwright at device scale factor 2 and checked by eye, then by measurement.

Found by eye and fixed:

| Issue | Fix | Verified by |
|---|---|---|
| Option B desktop: social names dropped under their icons | Selector specificity; rule now targets `.follow li a` | Each row measures 44px high with the name's box inside the icon's vertical range, at 1280 and 360 |
| "Privacy Policy" split across two lines in the consent text | `white-space: nowrap` on the link | Re-render |
| Option B mobile: lede left one orphan word | `text-wrap: balance` | Re-render |
| Comparison sheet: option frames started at different heights | Descriptor moved to its own line | Frame tops measure equal (284 and 284; 855 and 855) |

Found by measurement and fixed:

| Issue | Fix | Verified by |
|---|---|---|
| Mobile legal links 17px high, language button 42px | Legal links 44px, button 45px | Zero touch-target failures at 390 |
| Option B at 320 wide: social names overflowed by 6 to 7px | Icon 36px and gap 9px below 360 | Zero overflow at 320 |

Final automated pass at 320, 360, 390, 768, 1024, 1280, 1440 and 1920 wide, both options: no horizontal page overflow, no element outside its container, no overlapping boxes, no zero-size elements, both fonts confirmed loaded.

Contrast (WCAG ratio): sandstone on ink 14.75; muted sandstone (72%) on ink 8.07; ink on the rose button 5.95; ink at 78% on sandstone 7.91. Taupe rules on sandstone are 3.12, used for borders only, which is what DESIGN.md allows.

Vertical margins in the mockup are all multiples of 3.

---

## 9. Decisions needed, and things noticed along the way

### Decisions before a build spec is written

1. **Option A or B**, or A with the promise line in the middle row.
2. **Wordmark vector** (only for A): who redraws it.
3. **Brand line**: approve "Premium silicone essentials, built for the modern bathroom.", or keep the current storage blurb.
4. **Consent line**: approve the wording, ideally after a quick check against the anti-spam rules.
5. **Social handles**: the three real URLs. Until then the icons link nowhere and should not go live.
6. **Newsletter incentive**: stay with none, or create a real code and switch the popup on first.

### Placeholders in the mockup

- Social hrefs are `#`.
- The three social glyphs are simple stand-ins; the theme already has `icon-instagram`, `icon-tiktok` and `icon-facebook` snippets for the build.
- The wordmark is the recoloured, edge-smoothed raster, not a vector.
- All links in the mockup are `#`; real destinations are listed in section 1.

### Build notes for whoever writes the spec

- Shrine's footer section has blocks for text, link lists, newsletter and image. The full-width wordmark row and option A's middle row are not expressible as existing blocks, so they need Liquid added to `sections/footer.liquid` or a small custom section in the footer group.
- Sync `sections/footer-group.json` back from live first; the repo copy is stale.
- The live floating scroll-to-top button sits over the bottom-right corner. The mockup keeps the right 72px of the mobile legal block clear for it.
- On ink surfaces the focus ring has to be sandstone, since the 2px ink ring in COMPONENTS.md would be invisible there.

### Outside this task, worth a look

Not touched, listed because they affect what the footer can truthfully say.

- **About page**: says "we engineered The Polish … with an aerospace-grade adhesive that holds 40 lbs" and ends "Shop The Polish — $29". The Polish is a scrubber priced at $24.99.
- **Catalog page**: trust row says "Free Ship $50+", "Same-day dispatch", "Zero Damage" and "Renter-Safe". The PDP says free shipping on every order and 1 to 3 business days processing.
- **Contact page**: the public address is `estystore25@gmail.com`. Neither option surfaces it in the footer.
- **DESIGN.md and COMPONENTS.md disagree** on primary button text: ink in one, #FBF1E5 in the other. DESIGN.md's contrast figures favour ink.
- **`templates/page.advertorial-2.json`** contains "30% OFF" and "Get 40% OFF Today! ➻", with an exclamation mark, in what looks like unused template content.

---

## Sources

Research and benchmarks

- NN/g, Footers 101: https://www.nngroup.com/articles/footers/
- Baymard, footer links: https://www.baymard.com/blog/footer-links-ecommerce
- Baymard, return and shipping links in the footer: https://baymard.com/blog/footer-needs-return-shipping-links
- Omnisend, signup form conversion rates: https://www.omnisend.com/blog/best-signup-forms-conversions/
- Klaviyo, sign-up form best practices: https://www.klaviyo.com/blog/sign-up-form-best-practices
- Klaviyo help, signup form analytics: https://help.klaviyo.com/hc/en-us/articles/360015960712
- Claspo, ecommerce opt-in benchmarks: https://claspo.io/blog/ecommerce-email-opt-in-benchmarks/
- Framer marketplace, Footer Futer: https://www.framer.com/marketplace/components/footer-futer/
- 21st.dev, wordmark footer: https://21st.dev/@vilqor/components/wordmark-footer
- Line25, web design trends 2026: https://line25.com/articles/web-design-trends-2026/
- Substance Law, CASL compliance: https://substancelaw.ca/casl-compliance/
- CRTC, CASL guidance (blocked automated access; not read directly): https://crtc.gc.ca/eng/com500/guide.htm

Peer footers, loaded and measured 2026-11-18

- https://www.parachutehome.com/ · https://www.aesop.com/us/ · https://necessaire.com/ · https://theyamazakihome.com/ · https://www.carawayhome.com/ · https://www.blueland.com/
- Also: https://fellowproducts.com/ · https://www.publicgoods.com/ · https://quiettownhome.com/ · https://www.dwr.com/brands-hay (where us.hay.com redirects) · https://materialkitchen.com/ · https://www.brooklinen.com/ · https://getopenspaces.com/

Taurra ground truth

- https://taurra.store (home, PDP, catalog, about, contact, policy URLs), measured 2026-11-18
- Repo: `DESIGN.md`, `COMPONENTS.md`, `MOTION.md`, `config/settings_data.json` (read only), `sections/footer-group.json` (read only)
