# Taurra — Full Brand Identity + Product Page Redesign: Research and Ranked Concepts

Owner: Nadil · Started 2026-11-27, completed 2026-11-28 · Spec: `full_brand_and_pdp_redesign_spec.md` + `full_brand_and_pdp_redesign_continuation_spec.md`
Status: COMPLETE. All three concepts, the research and the ranking are on disk.

Nothing in the live theme was modified. Nothing was pushed. Deliverables:

| File | What it is |
|---|---|
| `mockups/redesign_concept_a.html` | Concept A "Bench", exactly as Nadil reviewed it on 2026-11-27. Untouched. |
| `mockups/redesign_concept_a_r2.html` | Concept A with Nadil's six feedback items applied. A copy, so the reviewed file stays intact. |
| `mockups/redesign_concept_b.html` | Concept B "Almanac". New. |
| `mockups/redesign_concept_c.html` | Concept C "Tone". New. |
| `mockups/research-notes/cross-category-findings.md` | Primary research track, 14 brands, written by the subagent as it went. |
| `mockups/research-notes/category-context.md` | Six body-scrubber pages, Ghar Soaps anti-pattern checklist. |
| `mockups/research-notes/cro-compliance.md` | CRO mechanics, Canada/US advertising rules, safe list, never list. |
| `~/Kratos files/Kratos Brain/1-Projects/Taurra/BRAND-IDENTITY-2026.md` | The permanent brand reference distilled from the winning direction. |

Evidence convention used throughout: **[LIVE]** means read from the page's HTML or CSS on 2026-11-28. **[KNOWN]** means general knowledge of the brand, not re-read. Aesop and Manscaped blocked automated fetches, so everything said about them is [KNOWN] or unverified.

---

## 0. Ground truth: what is live today (rendered in Chrome, 2026-11-27)

Both pages sit behind a Cloudflare check, so they were rendered in a real browser rather than fetched as text. Captures are in `/tmp/taurra-live/` (not part of the deliverable).

**PDP section order as rendered:** header → main (gallery + buy box, 1,738px tall) → video stories → problem ("Your loofah is alive.") → orbit "A reset for your skin" → versus → face reviews → footer. Total page height 7,871px at 1440 wide.

**Homepage section order as rendered:** hero → ticker → UGC marquee → shades → testimonial teaser → ritual teaser → trustbar → meet → reasons → FAQ → versus → before/after → moneyback → footer. 9,375px.

**What the buy box says right now, top to bottom:** "BEST SELLER" · "5,000+ Happy Customers" · three stacked avatars · "4.8/5 — 12 reviews" · title "The Polish | Silicone Body Scrubber" · four checkmark bullets · "EARLY SALE / BLACK FRIDAY SALE" countdown · "98% SOLD" bar · "Selling out fast — quantities are limited." · $24.99 ~~$34.99~~ SAVE 28% · set picker (Two scrubbers $37.49 ~~$69.98~~, "BEST VALUE") · colour swatches · Add to cart · Buy it now · Buy with Shop · "30-day money-back guarantee · Free shipping" · three-icon delivery timeline (ordered Nov 27, delivered Dec 7–9) · four icon accordions. A sticky add-to-cart bar repeats title, price, colour and button.

---

## 1. Executive summary

### Why the current page reads as a dropshipping store

Your friend's reaction has a specific cause, and it is mostly the buy box. Between the title and the Add to cart button the live page stacks eight persuasion devices: a "BEST SELLER" badge, "5,000+ Happy Customers", stacked avatars, a countdown, a "98% SOLD" bar, "Selling out fast", a struck-through $34.99 with "SAVE 28%", and a "BEST VALUE" flag on a two-pack struck through from $69.98. Each is a recognised pattern from templated stores, and the Ghar Soaps page we were told to treat as the anti-pattern uses the same set (17 such devices confirmed on that page).

The research makes the contrast concrete. Across 14 well-designed product pages in skincare, apparel, kitchenware, furniture and supplements, **not one buy box contained an icon trust row, a payment-logo strip, a guarantee seal, a countdown or a stock bar.** Where assurance appears it is one plain sentence. The premium signal is what is absent.

Three further causes, in order of weight:

1. **The page argues before it has an identity.** Video stories, "Your loofah is alive", an orbit explainer and a versus table are all persuasion sections. Nothing on the page says who Taurra is or what world the object belongs to.
2. **The visual system is the template default.** Warm beige ground, a Caslon-style serif, a rose button and icon accordions describe most Shopify beauty themes in 2026. The palette is pleasant and it is not ownable. The research also found that Skims' own colour tokens are named onyx, sienna, clay, sand and bone, and Fellow sells a "Desert Rose" colourway, so the names carry no distinction either.
3. **Several statements cannot be supported**, which a careful shopper senses even without checking: a customer count that order records contradict, a sale price that was never the selling price, and a delivery timeline showing Dec 7–9 when the published policy gives 10–20 business days.

### The three concepts

**Concept A, "Bench" (recommended).** The catalogued object. Cool neutral gallery ground, Archivo with Geist Mono, one signal blue. Every object has a part number (TR-01), a plate, a drawing and a specification, and the page is as plain about its weaknesses as its strengths. Revised with your feedback in `redesign_concept_a_r2.html`: real logo, a plain image strip, no fact strip under the button, no hanging story, no usage steps, a review section built like the live one, and the blue promoted from link colour to one full surface.

**Concept B, "Almanac".** The brand as printed matter. Warm paper, Newsreader serif with Hanken Grotesk, one bottle green. It opens with a lifestyle idea ("The room with the lock"), shows benefits in three lines, and replaces every icon row and spec table with a stitched care label. It closes with four house rules and a notes section where every superscript resolves.

**Concept C, "Tone".** The page takes the colour of the object. One hue per tone, no greys, Fraunces with Figtree, soft radii, lowercase voice. Choosing rose, stone or ink re-grounds the whole page, the swatches are the outline of the scrubber, and the hero image looks through that same outline.

**Cross-category brands that shaped the direction most:** Fellow, Allbirds and Le Labo's name-plus-number grammar for A; Aesop's label, Ritual's footnotes and Necessaire's creed for B; Gielly Green's single-hue ramp, Skims' tonal shade system and Rhode's fixed-label fact strip for C. No body-scrubber site supplied a design idea to any of the three.

**Ranking: A, then C, then B.** Reasoning is in section 5. The short version: A is the furthest from both the category and the beige DTC default, its neutral ground is the only one of the three that stays correct for every future earth-toned product without new design work, and you have already seen it and asked to keep the direction. What A lacks is warmth and a stated world, and B and C each supply a piece of that.

---

## 2. Cross-category design inspiration findings

Full notes with palettes, fonts and section orders for each brand are in `mockups/research-notes/cross-category-findings.md`. This section is the distilled version. Pages were fetched in Black Friday week, so sale flags are more frequent than usual.

| # | Brand, product | What makes it excellent | Signature device | Fed into |
|---|---|---|---|---|
| 1 | **Skims**, Fits Everybody bra [LIVE] | Shades are a named, grouped catalogue ("Classic Shades", "Limited Edition") with the selected shade written out. UI ground is the lightest step of the product's own family. Saturated colour is reserved for function. No stars or badges in the buy box. | The tonal shade system | C (tone rooms, tone named in words); A blend (ground lighter than any product tone) |
| 2 | **Rhode**, Peptide Lip Treatment [LIVE] | One warm-grey ink for everything, so product colour is the only colour on screen. Price sits inside the button. A fixed-label fact strip: "GOOD FOR / FEELS LIKE / SMELLS LIKE / FYI". | The sensory fact strip, all lowercase | C (four-row fact strip, lowercase voice, price in button) |
| 3 | **Aesop**, hand wash [KNOWN] | No reviews, no stars, no discounts. Pack shot on a flat tinted panel. A three-row definition list in place of benefit icons. | The label, repeated on the web as definition rows | B (the care label) |
| 4 | **Necessaire**, The Body Lotion [LIVE] | "The + plain noun" naming with a one-phrase functional subtitle in the same place on every product. A four-line creed in the footer. One text line for shipping and returns. | Naming discipline plus creed | B (house rules); all three keep "The Polish" |
| 5 | **Salt & Stone**, body wash set [LIVE] | Only four content sections below the buy box, nearly all full-bleed photography. | Scent written as a place | B (image-led spread directly after the buy box) |
| 6 | **Glossier**, Boy Brow [LIVE] | One typeface does everything. One loud colour reserved for badges. Price inside the button. | Nickname product names | C (single-ink discipline) |
| 7 | **Our Place**, Always Pan [LIVE, buy box unread] | A three-step warm neutral ramp (ground, card, rule) does the job of a grey scale. One section pulls the object apart into named parts. | The exploded pan | A (anatomy drawing); B (three-step paper ramp) |
| 8 | **Graza**, Sizzle [LIVE, buy box partly read] | No black, no white, no grey anywhere. Two products defined against each other, one hard number per column. | The paired product | C (no-grey rule); A (comparison with a stated fact per row) |
| 9 | **Fellow**, Stagg EKG [LIVE] | A compare table against real alternatives with the current product flagged. One assurance row of three items. Colourways named as material pairs. | "+" as punctuation, object as counter sculpture | A (honest comparison table, single assurance sentence) |
| 10 | **Ritual**, Essential for Women [LIVE] | Every claim carries an asterisk that resolves in a dedicated footnotes section. One-star reviews stay visible with brand replies. | Traceability as layout | B (the Notes section); A (the "where the alternative wins" rows) |
| 11 | **Allbirds**, Tree Runner [LIVE] | A "Best for" row plus measured specs in small mono labels (weight, drop, country of origin). A fit sentence in plain words. | Materials as the hero | A (specification table, measured values) |
| 12 | **Le Labo**, Santal 33 [LIVE nav and intro] | No reviews, no ratings, no discounts. Name plus a number that means something. | NAME + NUMBER in typewriter type | A (TR-01 numbering) |
| 13 | **Floyd**, The Floyd Bed [LIVE] | The buy box is a numbered build sequence. Warm paper, warm black and a single signal orange-red. | Numbered decisions | C ("1 tone, 2 how many"); A (one signal accent on neutrals) |
| 14 | **Gielly Green**, One for Shine, Awwwards E-commerce Honors Jan 2026 [LIVE] | One hue in eight steps from paper to ink (`#f2f0ed` to `#300000`), with no grey and no black. Proof is carried by attributed lab numbers. | The single-hue ramp | C (the rose ramp, blush paper to oxblood ink) |

### Ten patterns that separate premium from dropshipping

1. Ink is a tinted near-black on a tinted paper. Pure black on pure white appears only where type and photography carry the whole identity.
2. Two type families at most, never the theme default, with a strict case rule and a large jump between display and body.
3. No icon trust row in the buy box. Assurance is one sentence.
4. The price often lives inside the button.
5. The selected variant is named in words.
6. Reviews are restrained: absent, or one number near the title with the widget far down the page.
7. A fixed-label fact block replaces benefit icons.
8. One section takes the object apart.
9. A naming grammar is applied without exception.
10. Numbers are attributed. Discounts are plain numerals with no timers.

All three concepts follow all ten. Where they differ is which one they turn into a signature.

---

## 3. Body-scrubber category context

Secondary track, for pricing and expectations only. Full notes in `mockups/research-notes/category-context.md`. Five of six pages were read live. Manscaped blocked the fetch and is unverified.

**Pricing.** Singles run US$10.99 (Boie), US$22.99 (Tooletries), US$29.99 (Sud Scrub) and CA$34.00 (Konsilee). CA$24.99 sits inside the range and needs no defence. None of the four puts a multi-pack on the product page, so the two for CA$37.49 offer is already more generous than the norm and only needs one plain line of explanation.

**What the category claims.** Material (silicone, BPA-free), a hygiene argument against the loofah, lather, gentle exfoliation, fast drying, and a lifespan. The first and the last two are where the trouble is: the hygiene and lifespan lines are the ones Taurra cannot repeat.

**What a shopper expects on the page.** The price once, plainly. The material and the size. A reason to leave the loofah. Colour swatches. A star count and a readable feed that includes lukewarm reviews. Shipping time and returns stated where the decision is made. Review counts in this tier are small and honest (10, 42, 65), so a modest real count is normal.

**Konsilee** is the closest analogue: design-object positioning, interiors colour names, CA$34, and the same "The Name | Function" title pattern. Its page palette is warm charcoal `#4A4745`, taupe `#8E8780` and sand `#F0D9BF` on white. The oxblood `#44121A` you sampled was not found in its page HTML or inline CSS, so it lives in photography or an external stylesheet. Konsilee is the reason a warm, earthy, design-object look cannot be Taurra's point of difference: that position in this category is taken.

**Boie** markets to eczema, psoriasis and keratosis pilaris by name. That framing is off limits for The Polish, which is a cosmetic tool. Structure and tone were recorded, the claims were not carried over.

**Sud Scrub** words its antimicrobial claim narrowly ("infused with antimicrobial silver and zinc to resist odor-causing bacteria") and cites ISO-22196. It can, because it has an additive and a test. Taurra has neither and makes no such claim.

### ANTI-PATTERN: Ghar Soaps

This page is the reference for what not to do. Seventeen tells were confirmed with quoted text:

- Hard-coded scarcity: "Only 57 Left!!!" is static text in the page, not inventory.
- Rotating scarcity and velocity labels across the catalogue: "Hurry up Only Few Left!", "1067 Sold Last Week!", "1.2K+ Sold Every Hour".
- Percentages with no method: "93% Said their skin became smoother" and "91% Agreed it has removed Body Acne", on a product showing 22 reviews.
- "Trusted By 40M+ Users!"
- Permanent strike-through pricing on every variant and every cross-sell.
- Medical claims on a wash tool: acne, "strawberry legs", stretch marks, circulation, collagen.
- Borrowed authority with no named source ("Dermatologists acknowledge...").
- A gamified freebie cart, three stacked upsell modules, badge spam on every card, "!!!" and emoji, an SEO filler block, and reviews that describe a different product.
- Countdown code ships on the page, switched off on the day it was read.

The uncomfortable finding is that the live Taurra buy box currently shares six of these: the hard-coded scarcity bar, the velocity line, the mass-customer claim, the permanent strike-through, the countdown and the badge stack. None of the three concepts contains any of them.

### What the compliance track adds

Full detail and sources in `mockups/research-notes/cro-compliance.md`. This is a research brief, not legal advice. The points that shaped the mockups:

- **Strike-through prices** are ordinary-selling-price representations under Canada's Competition Act s.74.01(3) and the FTC's 16 CFR 233.1. A former price that was never genuinely charged fails both. The two-pack saving is real only against two singles: CA$12.49, which is 25%, not the 46% the live page implies.
- **Countdowns, stock bars and "selling fast"** are named by the Competition Bureau as false urgency cues when not driven by live data.
- **Delivery dates** work better stated as a date range near the button (Baymard), and a 10–20 business day lead time hidden from the buy box turns into disputes rather than sales.
- **Loofah study.** Bottone, Perez and Oeser, *Journal of Clinical Microbiology*, 1994;32(2):469–472. It is about loofahs. It supports a sentence about loofahs and nothing about The Polish. All three mockups cite it that way.
- **AI imagery** is acceptable as brand art direction and must never sit in a reviews block, a customer-stories carousel or a before/after. The one AI-generated image in the mockups is tagged as a placeholder.

---

## 4. The three concepts

Shared by all three, because the research and your feedback agree on them:

- Price shown once, with no strike-through. Two for CA$37.49, CA$18.75 each, saving CA$12.49 against two singles. Default selection is One.
- One sentence under the button with a delivery date range and the return terms. No icon row, no badge, no star row in the buy box.
- A plain sideways image strip in place of a labelled thumbnail row.
- Benefits shown, not usage taught. No step-by-step instructions anywhere.
- No hanging story and no hang-hole feature.
- A review section built like the live one: pull quote, distribution bars, "Pick your question" chips, dated cards, "Show all twelve".
- A closing built like the live footer: "Join the list", then the real wordmark large on a dark ground.
- The real Taurra logo, unchanged, in its current colour (`#B98B6F`) on light grounds and light on dark.

### Concept A — "Bench"

Mockups: `mockups/redesign_concept_a.html` (as reviewed) and `mockups/redesign_concept_a_r2.html` (feedback applied).

**Idea.** The catalogued object. Taurra describes a bath object the way a good hardware maker describes a part: numbered, drawn, measured and compared without flattery.

**Palette**

| Name | Hex | Role |
|---|---|---|
| Bench | `#EEEEEB` | Page ground |
| Plate | `#FAFAF8` | Cards, tables, the photographic plate |
| Scribe | `#CDCDC8` | Hairlines |
| Graphite | `#5C5C58` | Secondary text (5.8:1 on Bench) |
| Carbon | `#151514` | Text, primary button, footer (15.7:1 on Bench) |
| Signal | `#1C3FD1` | The one colour. Links, focus, drawing dimensions, and one full band per page (Plate on Signal 7.5:1) |
| Mist | `#C6D2D8` | One quiet panel ("What to expect") |

**Typography.** Archivo (variable width, set 110–122% wide for display, weights 500–600) with Geist Mono for labels, prices and part numbers. One family plus a mono.

**Logo.** The real wordmark, unchanged. The generated wordmark in the first mockup was exploratory and is not used in revision 2.

**Voice.** Exact and unhurried. It says what the thing is, where a loofah beats it, and how long the parcel takes.

**Inspired by.** Fellow (compare table with real alternatives, one assurance sentence), Allbirds (measured specs in small mono labels), Le Labo (name plus number), Floyd (one signal accent on neutrals), Our Place (the section that takes the object apart).

**Page structure, revision 2**

| # | Section | Contents | Why it is there |
|---|---|---|---|
| 1 | Utility line + header | Shipping, lead time, returns as three plain facts. Real logo. Nav uses the part number. | Lead time is disclosed before the product is seen. |
| 2 | Hero | Product on a neutral plate with corner marks, dimension and scale bar. Buy column: name and price on one line, part number, one sentence, finish, quantity, button with price inside, one assurance sentence. Below the plate, a plain image strip. | Time to price is zero. The plate is the art direction rule for every future object. |
| 3 | Statement band | "One part. Nothing to soak in." on a full band of Signal blue. | The single identity statement, and the one place the blue is a surface. |
| 4 | Drawing | Line drawing of back and face with dimensions, three named parts. | The "take it apart" section. Justifies CA$24.99 against a CA$5 loofah. |
| 5 | Proof rows | Bristle face and grip pad, one macro each, one short paragraph each. | Benefits shown with the object itself. |
| 6 | What you are getting | Four plain expectations, including the ones that cost sales ("If you need it this week, this is not the one"). | Filters out the buyers who would have returned it. |
| 7 | Comparison table | Loofah, pouf, washcloth, The Polish. Rows marked ↓ where the alternative is better. | The real purchase decision, stated honestly. Better than Fellow's because it concedes. |
| 8 | Specification | Full table, with unmeasured values marked. | Carries the size, material and face facts removed from under the button. |
| 9 | Order to door | Dispatch, delivery, returns as four timed cells. | The main objection gets its own section. |
| 10 | Reviews | Pull quote, distribution, question chips, six dated cards, show all twelve. | Rebuilt to match the live section you prefer. |
| 11 | Questions | Six, answered plainly. | Catches what is left. |
| 12 | Footer | Join the list, catalogue links, the wordmark at full width on Carbon. | Follows the live closing. |

**How your six feedback items were handled**

1. **The rich colour: the signal blue is the answer, and it needed to be used as a colour.** In the first mockup the blue appeared only as hairlines and links, so it read as hyperlink blue and not as richness. No second accent was added. Three reasons. First, you asked for one colour for contrast, and blue is the only hue opposite the entire earth family, so it will contrast with pink today and with sand, clay and sienna later; an oxblood sits in the same family as those products and would blend with them. Second, Konsilee already holds the warm-neutral-plus-oxblood position in this category. Third, a restrained system has one accent, and adding oxblood beside blue would make two. What changed in revision 2: the statement band is now a full surface of `#1C3FD1` with Plate type (7.5:1), which is where the page gets its one moment of saturated colour. The hex is unchanged. The rule going forward: one blue surface per page, blue carries words and never sits behind a product.
2. **Logo.** Real wordmark restored, header and footer.
3. **Thumbnail row.** Replaced with a plain sideways strip, no labels. The plate label now reads "Plate 01" with no anatomical name.
4. **Size / material / face strip under the button.** Removed. The specification table carries it.
5. **Hanging story.** Removed everywhere: the tagline, the statement, the drawing callout, the proof row, the comparison row, the spec row and the care answer.
6. **Photos.** Unchanged.

Taste items 7 and 8 were also applied: the three usage steps are gone, and the reviews follow the live structure.

**One place I kept something you might expect gone.** The "What you are getting" list stays. It is four expectations, not instructions, and it is the most distinctive honest thing on the page. If it reads as over-explaining to you, it is one block to delete.

**Compliance check: pass.** No strike-through, no countdown, no stock or sales claims, no customer count, no badge. Two-pack saving computed against two singles. Delivery range computed from the published policy and labelled as such. No medical, antibacterial, hypoallergenic or lifespan claim; the lifespan question is answered "we have not tested it". The loofah study is cited as a study of loofahs. Reviews are the twelve CSV rows, unedited, with no "Verified" label and no faces (their display is your standing call; see section 7). One AI-generated image, tagged. Unmeasured spec values are marked as placeholders.

### Concept B — "Almanac"

Mockup: `mockups/redesign_concept_b.html`

**Idea.** The brand as printed matter. Each object is an issue of a small periodical about the long shower. The page sells a room and a habit first, and the scrubber as the thing you hold in it.

**Palette**

| Name | Hex | Role |
|---|---|---|
| Paper | `#F6F2EA` | Page ground |
| Oat | `#ECE5D8` | Panels |
| Label | `#FBF8F2` | Cards, the care label, review ground |
| Rule | `#D8CEBD` | Hairlines |
| Bark | `#6B5D52` | Secondary text (5.7:1 on Paper) |
| Espresso | `#2A2320` | Text, dark closing (13.8:1 on Paper) |
| Bottle | `#21402F` | The one colour. Button, links, italic emphasis, the house-rules band (Label on Bottle 10.8:1) |

A three-step warm ramp in place of greys, after Our Place. The bottle green is taken from the tile in the in-hand photograph, and green is the complement of the pink product.

**Typography.** Newsreader (light, large, with italic reserved for one role: the emphasised phrase in a headline and the brand's asides) with Hanken Grotesk for labels in tracked small caps.

**Logo.** The real wordmark, centred as a masthead, with a double rule and a folio line beneath it ("No. 01 · Objects for the long shower · The Polish").

**Voice.** A note left on the bathroom shelf: short, warm, a little dry.

**Inspired by.** Aesop (the label), Ritual (footnotes that resolve), Necessaire (the creed), Salt & Stone (image-led page), Our Place (warm ramp, serif over sans).

**Page structure**

| # | Section | Contents | Why it is there |
|---|---|---|---|
| 1 | Utility line, masthead, folio | Three plain facts, centred logo, double rule, issue line. | Sets the printed-matter world in the first 100 pixels. |
| 2 | Hero | A sideways reel of four images with two arrows and a progress line, no labels. Buy column: issue number, "The Polish" at 104px, one italic sentence, price, tone as words with a dot, One or Two, bottle-green button with price inside, one assurance sentence. | Price and button are above the fold even though the page is lifestyle-led. |
| 3 | The idea | Full-height photograph beside "The room with the lock." and three sentences. | The identity statement, placed second so the world comes before the argument. This is where the page speaks to women without saying so: the one room and the ten minutes that are hers. |
| 4 | Three lines | Feel, Material, Hold. One staggered photograph, one headline, one sentence each. | Benefits shown. "You know how a scrubber works" is the stated premise. |
| 5 | The care label | A stitched label, slightly rotated: material, feel, size, use with, care, tones, returns. Ends "Do not iron." | The signature device. Replaces the spec table and every icon row, and ties a bath object to the apparel world the earth-tone line borrows from. |
| 6 | Dry / Wet | The same object twice. The wet frame is a marked placeholder. | The photographic rule, shown once so you can judge it. |
| 7 | Against the loofah | Five rows. Two are set in green italic: "The loofah wins this one." | Honest comparison in the brand's voice. |
| 8 | Reviews | Same structure as live, set in the serif. | Per your feedback. |
| 9 | The slow part | "It takes a while to reach you." with dispatch, transit, cost and returns as a ruled list. | The lead time becomes part of the voice and stops being fine print. |
| 10 | Questions | Five. | |
| 11 | House rules | Four lines on a full bottle-green band: describe exactly, do not count down, say how long shipping takes, take it back for thirty days. | The creed. Each line is a factual commitment, and together they answer the dropshipping complaint directly. |
| 12 | Notes | Three numbered notes resolving every superscript. | Ritual's convention at small scale. |
| 13 | Footer | Join the list on Oat, then the wordmark on Espresso. | Follows the live closing. |

**Compliance check: pass.** Same pricing, delivery and review treatment as A. "BPA-free", "non-porous", "rinses clean" and "dries quickly" are in the approved-claims registry; no drying time is stated because that claim is still pending a first-party test. "Stays damp for a while" is said of loofahs only and footnoted. "Firmer than a pouf, softer than a brush" is a description of feel, not a performance claim. The house rules commit the business to four behaviours; rule two ("We do not count down") is only true once the live countdown is removed. The wet photograph does not exist and is drawn as a placeholder. One AI-generated image, tagged, used twice.

### Concept C — "Tone"

Mockup: `mockups/redesign_concept_c.html`. Click a swatch or a tone room and the whole page changes ground. A mockup-only control under the tone rooms previews a sand ramp.

**Idea.** Colour is the brand. Every object comes in tones, every tone is a room, and the page moves into the room of whichever one you pick.

**Palette.** Not one palette but a ramp per tone, each mixed from the colour of the object, with no grey and no black in the brand ramp.

| Tone | Paper | Card | Rule | Ink | Sub text | Button |
|---|---|---|---|---|---|---|
| rose | `#F7EDE9` | `#F0DDD7` | `#E3C6BE` | `#3B1118` | `#7A4A50` | `#5A1622` |
| stone | `#F1EFEB` | `#E5E2DC` | `#D0CCC4` | `#292725` | `#66625D` | `#292725` |
| ink | `#1D1918` | `#292322` | `#463D3A` | `#F4EAE5` | `#B9ABA4` | `#F4EAE5` |
| sand (demonstration) | `#F6F0E5` | `#ECE1CF` | `#DCCDB4` | `#33261A` | `#75614C` | `#4E3824` |

Contrast holds in every room: ink on paper 14.3:1 in rose, sub text 6.2:1, button text 12.0:1. There is no accent colour. The object is the accent.

**Typography.** Fraunces, light, very large, lowercase, with italic for the second half of a headline. Figtree for everything small.

**Logo.** The real wordmark, unchanged. The lowercase voice of the whole page is taken from it.

**Voice.** Soft-spoken and certain. Lowercase headings, two or three words at a time, full stops.

**Inspired by.** Gielly Green (single-hue ramp from blush to burgundy, the cleanest way found to make a pink product look adult), Skims (tones as a named catalogue), Rhode (fixed-label fact strip, lowercase), Floyd (numbered decisions), Graza (no black, no white, no grey).

**Page structure**

| # | Section | Contents | Why it is there |
|---|---|---|---|
| 1 | Utility line + header | One lowercase line, centred logo. | |
| 2 | Hero | The object on a rounded tonal stage with "the polish" set behind it at 168px. The buy column opens with "in rose." and runs as two numbered decisions: 1 tone (swatches in the outline of the scrubber), 2 how many. Pill button with price inside, one assurance sentence. A plain sideways image roll follows. | The name and the tone read as one phrase: the polish, in rose. |
| 3 | Fact strip | Four fixed labels: good for, feels like, made of, fyi. The fyi is the lead time. | Rhode's device, used honestly. The same four labels would appear on every Taurra object. |
| 4 | The world | "a softer hour." with the in-hand photograph seen through the outline of the scrubber. | The identity statement. It names the audience plainly: "For women who take the long shower and mean it." |
| 5 | Three numbers | 1 piece of silicone. 0 fibre, mesh or sponge. 30 days to change your mind. | Three true facts set at 180px. |
| 6 | Three words | polished. rinsed. held. One macro each. | Benefits as single words, echoing single-word product names. |
| 7 | The tones | Three rooms, each in its own ramp. Selecting one re-grounds the page. | The signature device, shown as a section. |
| 8 | Instead of a loofah | Two cards. The Polish card includes "what you give up" and "what it costs". | Honest comparison in two columns. |
| 9 | Reviews | Same structure as live, in rounded tonal cards. | Per your feedback. |
| 10 | Delivery and returns | "slow to arrive. easy to return." as two large cards. | |
| 11 | Questions | Five. | |
| 12 | Last call | "the polish, in rose." with the button. | The only repeated call to action. |
| 13 | Footer | Join the list, then the wordmark on the darkest step of the current ramp. | Follows the live closing. |

**Compliance check: pass, with two items to confirm.** Same pricing, delivery and review treatment as A. The fact strip states only registry-approved material facts and the published lead time. "0 fibre, mesh or sponge" is true of a silicone object by definition; "1 piece of silicone" assumes a single moulding and should be confirmed with the supplier. The tone names rose, stone and ink are a naming proposal for the live Pink, Gray and Black and are marked as such. Stone and ink product images are CSS-tinted stand-ins, labelled. The sand preview is a mockup control outside the page design and states that no sand product exists. One AI-generated image, tagged.

---

## 5. Ranked recommendation

### 1st: Concept A "Bench", revision 2

- **It is the furthest from the category and from the template default.** Konsilee already sells the warm design-object scrubber, and warm beige with a serif is what most Shopify beauty themes look like. A cool gallery neutral with one ultramarine and a mono is not something a shopper has seen on a bath product. Your friend's comment was about resemblance, and A removes the resemblance most completely.
- **Its ground is the only one that needs no new design when the earth-toned line arrives.** A neutral plate is how museums show objects of every colour. Sand, clay and sienna will sit on Bench grey exactly as pink does, and the blue will contrast with all of them. B's oat ground is a mid-warm tone that a sand product would dissolve into, which is the specific risk the Skims research flagged. C handles new colours beautifully, but each new tone needs its own designed ramp and its own photography.
- **Its devices are engineered, not decorative.** The part number, the plate with its scale bar, the drawing, the table that marks where it loses. These are the kind of system you described wanting: recognisable at a glance, with a point of view.
- **You have seen it and asked to keep it.** That is real evidence about your own brand, and I found no design reason to overrule it.

**Its weakness is warmth.** As first drawn, A is precise and slightly cold, it does not say who it is for, and it could be a brand for anyone. For a brand aimed at women and built on the belief that people buy the world and not the product, that gap has to be closed. The blend below closes it.

### 2nd: Concept C "Tone"

The most beautiful of the three in a screenshot, and the one that speaks most directly to the Skims reference. Its tone system is a real idea. It ranks second for three reasons: a blush page with burgundy type sits close to Rhode, Glossier and Gielly Green, so it is distinctive in the scrubber category and familiar in beauty; it is the costliest to run, since every colourway needs a ramp and a shoot; and a pink object on a pink page is the direction most likely to be read as conventionally feminine, which you said you did not want forced.

### 3rd: Concept B "Almanac"

The best writing and the strongest single device (the care label). As a visual system it is the closest to what is live today and to Aesop, Our Place and Konsilee, so it gives the least separation. I would not build the page in it. I would take three things from it.

### The blend I recommend

Build A. Add:

| From | What | Where it goes in A |
|---|---|---|
| B | **The care label.** | As a printed card in the box and as the format of the specification section. A catalogued object with a label is more coherent than one with a table, and it carries the apparel link for the earth-toned line. |
| B | **"The room with the lock."** The idea and its three sentences, with a real photograph of a woman's hand and the object. | As a second statement directly after the hero, before the drawing. This is the warmth and the audience that A is missing. |
| B | **House rules.** Four lines. | Before the footer, on Carbon. |
| B | **Dry / wet.** | As Plate 01a and 01b in the image strip. |
| C | **The plate follows the tone.** Only the photographic plate takes a faint tint of the selected finish; the page stays neutral. | Hero plate. Gives each colour its own room at almost no cost. |
| C | **Tone named in words**, and the "in [tone]" phrasing in the sticky bar and cart. | Buy column and cart. |
| C | **The fyi row.** Lead time stated as a fact among facts. | In the specification label. |

What I would not blend: C's ramp-per-tone page ground and B's oat ground. Either would undo the reason A wins.

---

## 6. Uniqueness and separation

Your question: can Taurra be made more unique and further separated from the competition, and how?

Yes. The honest state of things first. A silicone scrubber is a commodity, and every claim Taurra is allowed to make (silicone, non-porous, rinses clean, BPA-free) is also made by Tooletries, Boie, Sud Scrub and Konsilee. The palette names are shared with Skims. Nothing about the product or the colours can be owned. What can be owned is a **system**: a small set of rules applied to every object, every page and every box without exception, until the set is recognisable with the logo covered. Every brand in the research that is recognisable at a glance has one such rule and keeps it rigidly. Most new brands have none.

The mistake to avoid is collecting devices. Seven clever ideas used once each make a page that looks designed. One idea used everywhere makes a brand. So the recommendation is one primary device per concept, and for the winner, one system made of four parts that reinforce each other.

### The system I recommend for Taurra (built on A)

**1. Every object is a numbered part.** TR-01 The Polish. TR-02 whatever comes next. The number is moulded or printed on the object, on the box end, in the URL, in the navigation and on the packing slip. It turns a shop with one product into the first entry in a catalogue, makes "collect the set" a natural idea without ever saying it, and costs nothing. It is engineered labelling and not decoration, because the number is the actual identifier used in the order confirmation and the returns form.
*Build:* product titles become "TR-01 The Polish"; a `part_number` metafield; the mono type carries it everywhere.

**2. Every object is shown on a plate.** One photographic rule: neutral ground, object centred, corner marks, real dimension, a scale bar. No props, no hands, no bathroom. Then, separately and clearly a different kind of image, the lifestyle photograph. The plate is how the catalogue grows, and a grid of ten Taurra objects on ten identical plates is recognisable from across a room. The dry and wet pair (Plate a, Plate b) is the bathroom-specific twist no other category can use.
*Build:* a shooting spec of one page. The grey-ground product images already in `redesign-assets` are the first plates.

**3. One pigment.** `#1C3FD1`, used as a surface once per page and carrying only words. Then take it off the screen: the inside of the box is that blue. A grey box that opens blue around a pink or sand object is a physical signature people photograph, and it is the opposite of every beige mailer in the category. Blue was chosen for a structural reason and that reason is the ownership: it is the one hue that contrasts with the whole earth-toned family, so it will still be right when the product line is twelve objects in nine tones.
*Build:* on the page today. On packaging when the next print run is ordered.

**4. The table that admits where it loses.** Every Taurra comparison has rows marked ↓ where the alternative is better, and every lead time is printed beside the button. This is a voice device, and it is the hardest one for a competitor to copy because it costs them sales they are not willing to lose. For a brand accused of looking like a dropshipper, it is also the direct answer: dropshippers never concede a row. The house rules make it explicit.
*Build:* a rule in the brand document that every comparison includes at least one conceded row.

These four are not separate ideas. A numbered part, shown on a plate, in a box of one pigment, described by a table that tells the truth: that is one stance, a maker who catalogues instead of sells. The audience and the warmth then come from what surrounds the system. The lifestyle photography is of women, in real bathrooms, unposed. The copy between the tables is the B voice. The care label in the box is the object a customer keeps.

**On being for women without saying "for her".** The category's way of signalling a women's product is pink, script type and the word "glow". Taurra's better route is specificity: a woman's hand in every in-use photograph, reviews from women first once real ones exist, copy about the ten minutes that are hers, and gift framing in the two-pack ("one to keep, one to give"). The system stays ungendered and the world around it is plainly hers. That combination is rarer than either a "unisex" brand or a pink one, and it leaves room for the earth-toned line to read as considered and not as a pivot.

### If B were built

Primary device: **the care label**, on every object, page and box, words only. Secondary: issue numbering ("No. 01"), the house rules, the notes section. The dry and wet photographic rule. This would be a strong, literary brand. Its risk is that the look around the devices is familiar.

### If C were built

Primary device: **ground follows tone**, with the outline of each object used as its swatch and its image window. Secondary: the "in [tone]" grammar, the four fixed fact labels, the lowercase voice taken from the logo. As the product line grows, the outlines of the objects become the brand's icon set, drawn from the products themselves. Its risk is cost per colourway.

### What I would not do

- Rename the palette or the products again to seem distinctive. The names are common property; the usage rule is what is owned.
- Add a mascot, a pattern or an illustration style. None of the fourteen references needed one, and each is one more thing to keep consistent.
- Use any device once. If the numbered part is not on the box, it is a web gimmick.

---

## 7. Open questions for Nadil

Decisions I made without you, and what needs your call before anything is built.

**Decisions made, for you to confirm or overrule**

1. **Ranking: A, C, B, with the blend in section 5.** The vault brand document is written on that basis and marked as pending your confirmation.
2. **Signal blue is the rich colour.** No oxblood added. The statement band is now blue in revision 2. If it is too much blue when you see it, the fallback is to keep the band Carbon and use blue only inside the box.
3. **I applied your Concept A feedback in a copy** (`redesign_concept_a_r2.html`) and left the file you reviewed untouched. The continuation brief said to keep A; your feedback file said to apply the changes going forward. A copy satisfies both.
4. **Hanging story removed from B and C as well**, though your note listed it under Concept A. It read as taste, not a one-file correction.
5. **Review section keeps the "Pick your question" chips**, against the CRO research, which says to skip topic filters below about fifty reviews. You said the live section is better, and it is: the chips turn twelve reviews into answers to six objections.
6. **Per-unit price shown as CA$18.75.** CA$37.49 divided by two is CA$18.745. The first mockup said $18.74. Rounding up is the conservative choice.
7. **"What you are getting" stays in A.** It is expectations, not instructions. One block to delete if you disagree.

**Needs your call**

8. **The live buy box.** All three concepts assume the countdown, the "98% SOLD" bar, "Selling out fast", "BEST SELLER", "5,000+ Happy Customers" and both strike-through prices are gone. The registry records that these are live by your choice after the 2026-11-22 revert. No redesign will stop the page reading as a dropshipping store while they remain; they are the main cause of that reading and the highest legal exposure on the site (section 3 and `cro-compliance.md`).
9. **The twelve reviews.** The mockups show the CSV rows unedited, with no "Verified" label and no faces, as the live section does. Whether and how they are displayed is recorded as your call and I have not changed that. The one design consequence: if they are ever removed, each concept needs an honest empty state in that slot, which is a small build.
10. **Photography.** Needed for any concept: a real in-hand photograph with a woman's hand (the current one is AI-generated and tagged as a placeholder), the dry and wet pair, and the Grey and Black finishes on their own plates. Do you have these or do they need shooting?
11. **Supplier facts.** Weight, thickness, whether the object is a single moulding with no seam, whether it is dishwasher safe, and the BPA-free document. The spec table marks the unmeasured values.
12. **Tone names.** Keep Pink, Gray, Black, or move to rose, stone, ink? Only matters if the "in [tone]" phrasing is adopted.
13. **TR numbering and the blue box interior.** Both are cheap on screen and real decisions in packaging. Is a packaging change possible on the next order?
14. **Delivery date range.** The mockups print Dec 14 to Dec 30 for an order placed today. Live, this should be computed per country from the visitor's location. That is a small script in the build phase. Are the published 1–3 and 10–20 business day figures what parcels actually achieve?
15. **Two-pack default.** Mockups default to One. Pre-selecting Two raises order value and is the pattern most likely to be read as a nudge. Your call.
16. **When does the new brand document take effect?** `DESIGN.md` (Desert Rose) is still the law for the live theme. `BRAND-IDENTITY-2026.md` is written as its replacement and says it governs only once you confirm.
17. **"Calgary".** The live footer closing still says "designed in Calgary, Alberta", which the registry flags as unapproved. None of the mockups use it.

---

## Appendix: how this run was done

- Three research subagents ran in parallel and each wrote its own notes file as it went, so nothing depended on this document being finished. The first run's section 0 was reused, and the live site was not re-audited.
- The real logo was downloaded from the store's public CDN into `mockups/redesign-assets/logo-real.png`. It is used as an image, with a CSS filter for the light version on dark, because CSS masks do not load from `file://` in Chrome. That also means the wordmark in the original Concept A file may not appear when it is opened directly from disk; revision 2 does not have that problem.
- All four mockups were rendered in headless Chrome at 1440 wide and checked by eye. Concept C was also rendered in the ink tone. Mobile widths were not checked; the brief asked for desktop.
- Not done: no Liquid, no theme check (no theme files were touched), no commit.
