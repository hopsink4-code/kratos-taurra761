# Cross-category PDP + brand-identity research (primary track)

Date: 2026-11-28. Feeds Concept B (Hanken Grotesk + Newsreader) and Concept C (Figtree + Fraunces). Concept A ("Bench") is out of scope. No body-scrubber sites researched here by design.

Evidence legend used on every claim:
- [LIVE] = read from HTML/CSS fetched today (curl with browser UA, or Playwright render).
- [KNOWN] = general knowledge of the brand, not re-verified today. Treat as directional.
- "not verified" = I could not read the value; do not treat as fact.

## References

(appended one by one as each is completed)


### 1. Skims — Fits Everybody T-Shirt Bra (Sienna)
URL: https://skims.com/en-ca/products/fits-everybody-t-shirt-bra-sienna (HTTP 200, headless Hydrogen/Oxygen build, Tailwind; no Shopify section ids). CSS read: typography-*.css, tailwind-*.css, root-*.css.

- Identity
  - Palette [LIVE, CSS custom properties]: onyx `#2d2a26`, sienna `#986b58`, clay `#b69a81`, sand `#e5cdb5`, bone `#fbf9ec`, oxide `#64513d`, marble `#fff`; neutral ramp "brand-25/50/100" `#f7f4f0` / `#f0ebe4` / `#e8e0d5`; lightGray `#faf8f5`, darkGray `#e8e5df`, subdued text `#787572`. Only saturated colours are functional: sale `#b6263d`, error `#cd2d2d`, success `#007963`.
  - Note [LIVE]: Skims' token names (onyx / sienna / clay / sand / bone / oxide) overlap heavily with Taurra's existing Bone / Sand / Clay / Mist / Onyx. The names themselves are not ownable; the usage rule has to be.
  - Fonts [LIVE]: `T-Star` (Bold, Heavy + italics, self-hosted woff2) for display/labels, `Inter` for body. Uppercase product-family name, lowercase style name ("FITS EVERYBODY | t-shirt bra").
  - Wordmark [KNOWN]: wide-tracked uppercase sans, no symbol.
  - Voice [LIVE]: flat, fabric-first, superlative-light. "The t-shirt bra that started it all." / "Natural lift and second-skin comfort, perfected for every size".
- PDP order [LIVE, text order]: gallery with "Model Sizing" caption (model's size, height, size worn) -> buy box -> "WHY WE LOVE IT" one-liner + 4 "Highlights" -> accordions (Details / Fit & Fabric / Shipping & Returns) -> "THE TECHNICAL DETAILS" (3 annotated points) -> Reviews (Okendo) -> breadcrumbs -> "About FITS EVERYBODY" fabric block with four attribute meters (Softness / Stretch / Breathability / Weight) -> shipping policy.
- Buy box [LIVE]: family name, style name, price (was CA$102, now CA$71.40, "30% OFF"), shade swatches grouped under labelled rows ("Classic Shades", "Limited Edition", "Low Stock") with the selected shade named in words and a "Shade Guide" link, band size, cup size, single CTA that reads "Select a Size" until valid. Absent: star rating in the buy box, trust-badge row, payment icons, countdowns, bullet-emoji benefits.
- Social proof / shipping [LIVE]: reviews pushed below the fold; shipping is a plain policy line ("Free standard shipping on orders CAD$115+").
- Signature device: the tonal shade system. Colour is a named, grouped catalogue ("Classic Shades" vs "Limited Edition"), and every swatch name is a material/earth word. Photography ground matches the garment family [KNOWN], so the page reads as one tone.
- Steal for Taurra: group Polish colourways under two labelled rows ("Core tones" / "Limited") with the selected tone spelled out as a word next to the label, plus a 4-bar attribute meter block (Softness / Lather / Dry time / Grip) in place of icon chips. Suits Concept B (warm editorial) for the tonal rows; the meters are neutral enough for C.

### 2. Rhode — Peptide Lip Treatment
URL: https://www.rhodeskin.com/products/peptide-lip-treatment (HTTP 200, Shopify theme, server-rendered).

- Identity
  - Palette [LIVE, most frequent values in page CSS]: warm grey ink `#67645e` (text, buttons, hover states), putty ground `#f1f0ed`, white `#ffffff`, secondary greys `#303030` / `#616161`. No accent colour of its own; colour comes only from product and imagery.
  - Fonts [LIVE]: `Rektorat Heavy` (file `NNRektoratWeb-Heavy`) for display, `Swiss Regular` for body, system fallback. Two weights total.
  - Wordmark [KNOWN]: lowercase "rhode" in a tight grotesque.
  - Voice [LIVE]: all-lowercase product names, short declaratives. "Lip care is skin care." / "Glaze lips day or night."
- PDP order [LIVE, section ids + text]: announcement -> header -> main (gallery + buy box) -> three unnamed blocks -> `highlights` -> `ingredients_educational` -> `tabbed_content` -> `slider_with_navigation` -> three more blocks (reviews via Okendo) -> footer.
- Buy box [LIVE]: lowercase name, one-line role ("The nourishing lip layer"), short paragraph with size, "Scent:" selector as named options, CTA with the price inside the button ("BUY lip treatment - $20.00"), then plain-text Benefits / Application / Key Ingredients (ingredient name in caps, em dash, plain definition). Absent: compare-at price, urgency, trust-icon strip, separate price line.
- Fact panel [LIVE]: a labelled spec strip "GOOD FOR: / FEELS LIKE: / SMELLS LIKE: / FYI:" with one-line answers, plus an award line ("Allure Best of Beauty").
- Social proof / shipping: reviews low on the page [LIVE]; shipping not surfaced in buy box [LIVE, absent from buy-box text].
- Signature device: monochrome warm-grey world plus the sensory fact strip (GOOD FOR / FEELS LIKE / SMELLS LIKE). Everything is lowercase and one ink colour, so product colour is the only colour on screen.
- Steal for Taurra: a four-row sensory fact strip ("GOOD FOR / FEELS LIKE / DRIES IN / FYI") and price inside the button. The row labels are the device; the answers must be facts Nadil can document (none are asserted here). Place the strip as its own band below the buy box, not under the CTA: under-ATC microcopy was already rejected as clutter on this PDP. Suits Concept C (Figtree + Fraunces; soft, lowercase, one-ink world).

### 3. Aesop — Resurrection Aromatique Hand Wash
URL attempted: https://www.aesop.com/ca/p/body-hand/hand/resurrection-aromatique-hand-wash/ -> HTTP 403, Cloudflare "Just a moment..." challenge. Nothing read today. EVERYTHING below is [KNOWN] and directional; hex values are "not verified".

- Identity [KNOWN]
  - Palette: off-white/cream page ground, near-black warm ink, amber-brown from the bottles as the only recurring colour; each product category gets a muted tinted panel behind the pack shot. Exact hex: not verified.
  - Fonts: a proprietary/licensed pairing, Suisse-style grotesque for UI with an old-style serif for long-form; exact families not verified.
  - Wordmark: "Aesop" with the two-dot accent, small, never enlarged.
  - Voice: literary and exact, written like a pharmacist's note; leans on words such as "aroma", "suited to", "dosage". Real copy not quoted because it could not be read today.
- PDP [KNOWN]: pack shot on a flat tinted panel (no lifestyle, no model) -> name + one-line description -> size selector -> price inside or beside a plain "Add to your cart" button -> a three-row definition list ("Suited to", "Aroma", "Key ingredients") -> "How to use" with dosage/texture/aroma -> complementary products -> editorial quote panel.
- Buy box [KNOWN]: no star ratings anywhere on the site, no reviews, no discount pricing, no badges. Shipping is a quiet sitewide line, not a buy-box element.
- Signature device: the label. Dense, two-column typographic label on amber glass, repeated on the web as definition-list rows. Recognisable with the logo covered.
- Steal for Taurra: build the Polish spec block as a hairline-ruled definition list in the serif ("Suited to / Texture / Material / Care") with no icons at all, on a tinted panel that matches the product colourway. Suits Concept B (Newsreader carries the literary label voice).

### 4. Necessaire — The Body Lotion 200 ml (Santal)
URL: https://necessaire.com/products/the-body-lotion-200-ml-santal (HTTP 200, Shopify theme). First guess `/products/the-body-wash` returned 404; handle taken from /products.json.

- Identity
  - Palette [LIVE, most frequent values]: ink `#111111`, white `#ffffff`, mid grey `#878787`, stone `#c4c4bd`, paper `#deddd4`; two rare accents in CSS, olive `#5c5e46` and terracotta `#b2644f` (role not verified, likely scent swatches).
  - Fonts [LIVE]: `Graebenbach` (body/UI), `BC Steiner` (file `BCSteinerRB-Regular`, display), `Graebenbach Mono` Bold (labels). Sans + sans + mono, no serif.
  - Wordmark [KNOWN]: "NÉCESSAIRE" in spaced caps with the accent; packaging is a text-only label on a flat colour.
  - Voice [LIVE]: Title Case manifesto fragments. "We Design The Necessary." / "Fast-absorbing. Non-sticky."
- PDP order [LIVE, section ids]: banner -> header -> `product` -> unnamed block -> `step-by-step` -> `product-features` -> `product-video` -> `product-richtext` -> `product-tout-banners` -> `product-faq` -> `product-banners` -> banner + spacer line -> reviews block -> `product-grid-pdp` -> footer.
- Buy box [LIVE]: "NEW!" flag, name + active ("Multi-Peptide") as a second line, rating "4.7 / 1,739 Reviews" directly under the title, truncated description with "Read more", price, size selector with a price per size ("450 ml $52 / 200 ml $30 / 70 ml $15"), scent, "Add to Cart" with price repeated in the button, then one text line "Free US Shipping $75+ | Free Returns", then KEY INGREDIENTS as "Name: benefit" lines. Absent: icon rows, payment badges, urgency.
- Signature device: every product is "The + plain noun" ("The Body Lotion", "The Hand Tray") with the active or scent as a subtitle; the footer repeats a four-line "We Design / We Are / We Give / We Guarantee" creed [LIVE].
- Steal for Taurra: Taurra already uses "The + noun". Add Necessaire's subtitle discipline (one functional noun phrase, same position, every product) and the four-line creed block before the footer ("We Make / We Test / We Ship / We Guarantee"), set in the serif. Suits Concept B.

### 5. Salt & Stone — Body Wash Discovery Set
URL: https://www.saltandstone.com/en-ca/products/body-wash-discovery-set (HTTP 200, Shopify, Dawn-derived variables). Handle auto-picked from /products.json; the single-scent deodorant PDP was not read.

- Identity
  - Palette [LIVE, theme variables]: text `rgb(18,18,18)`, background-1 `#ffffff`, background-2 `#f3f3f3`, solid buttons `#121212`/`#1c1c1c`. Theme accent-2 `#334fb4` is the Dawn default and looks unused (not verified in use). Effectively black, white and one pale grey.
  - Fonts [LIVE]: `'Oracle', sans-serif` (ABC Oracle, self-hosted) for brand type; `Assistant` present as theme default.
  - Wordmark [KNOWN]: "SALT & STONE" in spaced caps; black packaging with white type.
  - Voice [LIVE]: sensory scene-writing in fragments. "Soft earth shifts underfoot as you move into the heart of the woods. An open fire crackles. Warm. Enveloping. Grounded."
- PDP order [LIVE, section ids]: announcement -> header -> `main` -> `product-fullwidth-image` -> `product-column-images` -> rich text -> `product-reviews` -> footer. Only four content sections below the buy box.
- Buy box [LIVE]: "20% off" + "Best Seller" flags, name, two-sentence description, volume, rating "4.9 / 8,042 Reviews", scent list, size, gift-with-purchase line ("Free Santal Hand Cream (orders $100+)"), sale price ($48, was $59), "Add to bag", then Scent Notes / Key Ingredients / Full Ingredients as accordions with "Name — definition" lines. Absent: trust icons, guarantee seal, bullet benefits.
- Signature device: scent as a place. Every scent is a two-material pair ("Santal & Vetiver", "Bergamot & Hinoki") with a short landscape paragraph, and the page below the fold is nearly all full-bleed photography.
- Steal for Taurra: name each colourway as a two-word pair and give it a two-sentence scene note in the serif, shown when the swatch is selected. Follow the buy box with one full-width image and one two-column image pair before any text section. Suits Concept B.

### 6. Glossier — Boy Brow
URL: https://www.glossier.com/en-ca/products/boy-brow (HTTP 200, Shopify theme, server-rendered).

- Identity
  - Palette [LIVE]: white `#ffffff` ground, ink `#2d2b2a`, pale warm grey `#ebe8e2`; badge tokens `--promo-badge-background-color: #0600ff` (electric blue) and `--value-badge-background-color: #fbd1da` (Glossier pink). Brown/tan values in the CSS (`#3e2e20`, `#7b5a49`, `#a06a4f`, `#d8a683`) are shade swatches, not brand colours.
  - Fonts [LIVE]: `Apercu` only (Light, Regular, Medium, Bold + italics), fallback `Gill Sans`. One family does everything.
  - Wordmark [KNOWN]: "Glossier." with a full stop; the capital "G" as secondary mark.
  - Voice [LIVE]: friendly and specific, origin-story detail. "The original, every-day essential for all brows." / "Inspired by the flexible formula of mustache pomade".
- PDP order [LIVE]: `main` (gallery + buy box + "Save With Sets") -> eleven content sections with opaque ids, including a media-with-text block and pull-quote reviews ("Quick and easy and lasts 8 hours at work.").
- Buy box [LIVE]: name, two-word category ("Grooming pomade"), flags ("Up to 30% Off", "Best Seller"), shade swatches with the shade named in words, "Add to bag" with price inside the button ("$30 CAD"), quantity, one-line promise then expandable description, net weight, four single-word attributes (Thickening / Conditioning / Flexible / Cruelty Free), testing line, then a "Save With Sets" bundle carousel showing original and discounted price. Absent: star count beside the title in the text read, shipping line, guarantee icons.
- Signature device: one typeface and a white page, with the pink and the electric blue reserved for badges only; product names read like nicknames ("Boy Brow", "Balm Dotcom").
- Steal for Taurra: reserve one loud colour exclusively for value/promo badges and never use it elsewhere, and place a "Save with sets" strip (duo with struck-through price) inside the buy column rather than as a lower section. Suits Concept C.

### 7. Our Place — Always Pan
URL: https://fromourplace.com/products/always-essential-cooking-pan (HTTP 200, Shopify with custom "tbsp" sections; the product hero is client-rendered, so buy-box text could not be read).

- Identity
  - Palette [LIVE, theme variables]: base-100 `#ebe5d5` (oat ground), base-200 `#e0dacc`, base-300 `#d3cdbf`, base-content `#494642` (warm charcoal text), primary `#6e625a` (taupe button), accent `#000000`, plus `#fcfaf6` / `#eeebe5` light papers and a terracotta `#d16845`. A three-step warm neutral ramp does the work a grey ramp would do elsewhere.
  - Fonts [LIVE]: `Chelt` (Cheltenham Std Book/Light, serif display) + `Calibre` (Regular/Semibold, sans body).
  - Wordmark [KNOWN]: "Our Place" in a soft serif; colourways named after spices and minerals (Steam, Char, Spice, Sage).
  - Voice [LIVE]: punning Title Case headers over plain explanations. "Put a Lid On It" / "That's So Deep" / "Note the Nonstick".
- PDP order [LIVE, section ids]: announcement -> nav -> `product-hero` -> `exploding_pan` (exploded-view component diagram) -> `highlight_cards` -> Yotpo reviews -> unnamed block -> `faq_accordion` -> `product_carousel` -> footer.
- Buy box: not verified today (client-rendered). [KNOWN]: large colour-swatch row with colour names, size toggle, struck-through compare price, single CTA, small line for shipping/returns/trial.
- Signature device: the exploded pan. A product-anatomy section that pulls the object apart into named layers with a headline per part, on the oat ground.
- Steal for Taurra: a "Polish, up close" anatomy section with three or four pun-free part headers (bristle field, hang loop, grip spine, material) (part names are placeholders; use the real parts of the vertical paddle) each tied to one macro crop, on a warm neutral ramp of three steps (ground / card / rule). Serif display over sans body maps directly onto Concept B (Newsreader + Hanken Grotesk).

### 8. Graza — "Sizzle"
URL: https://www.graza.co/products/sizzle (HTTP 200, Shopify; hero/buy box is a Vue component, so only its JSON props were readable).

- Identity
  - Palette [LIVE, theme variables]: brand `#d1e030` (chartreuse), text `#3c422e` (olive-black), background `#f6e6d9` (peach paper), highlight `#fff4ec`, accent `#9eef80`, secondary `#fbd535`, stroke `#9fcd7a`. No black, no white, no grey.
  - Fonts [LIVE]: `ITC Garamond Condensed` (serif display). Body family not verified.
  - Wordmark [KNOWN]: hand-drawn lowercase "graza" with illustrated characters; squeeze bottle as the icon.
  - Voice [LIVE]: jokey, product names always in quotation marks. "Made for eating, never heating" / "Olives get more chill with age."
- PDP order [LIVE, section ids]: header -> `hero` (buy box) -> `paragraph` -> `why_cans_animation` -> `comparison` ("1 Olive, 2 Very Different Oils", two columns with matching rows: harvest month, yield stat, flavour, best use) -> `cta` ("[GET BOTH]" duo at $37) -> `column-carousel` -> reviews (Okendo, "4.9 ... Based on 4,735 reviews", "99% would recommend") -> featured products -> Instagram -> footer.
- Buy box [LIVE from component props]: title, subtitle ("Extra Virgin Olive Oil"), type ("Cooking Oil"), a collection promo flag, embedded rating. Layout and remaining controls: not verified.
- Signature device: the paired product. Two SKUs defined against each other ("Drizzle" vs "Sizzle") with quotation marks as part of the name and a fact stat per column ("24LBS OLIVES = 1 LITER OF OIL").
- Steal for Taurra: a two-column "same object, two jobs" comparison once a second bath object exists (e.g. The Polish vs The Ledge, or soft side vs firm side), each column with one hard number as its header. The no-black/no-white palette rule (darkest tone is a tinted near-black, lightest is a tinted paper) suits Concept C.

### 9. Fellow — Stagg EKG Electric Kettle
URL: https://fellowproducts.com/products/stagg-ekg-electric-pour-over-kettle (HTTP 200, Shopify theme, server-rendered).

- Identity
  - Palette [LIVE, theme variables]: background `#ffffff`, secondary `#f5f5f5` / `#efefed`, foreground `#1e1e1f`, secondary text `#767474`, borders `#e0e0dd` / `#a7a5a5`, accent-01 `#88acc3` (dusty blue), accent-02 `#9d523a` (rust); dark scheme inverts to `#1e1e1f` ground with `#d0cfcb` secondary text. Sale red `#8a110d` and butter `#edc890` are frequent in the page CSS (promo period).
  - Fonts [LIVE]: `Fellow Solar` (custom, Medium), `Sohne` (soehne-buch), `GT Alpina` Thin (serif accent), `Inter` fallback.
  - Wordmark [KNOWN]: lowercase "fellow" in a rounded geometric sans.
  - Voice [LIVE]: calm, tactile, plus-sign shorthand. "A pleasure to hold" / "Clear at a glance" / "Fast + Free US Shipping".
- PDP order [LIVE]: announcement -> header -> `main` (gallery, buy box, "Bundle + Save", "Highlights") -> "How it works / Precision in every detail" -> `key_features` ("Take a closer look") -> edition explainer -> `compare_products` table ("Compare Kettles", current product flagged) -> reviews block -> FAQ/manuals ("Learn More") -> recommendations -> recently viewed.
- Buy box [LIVE]: category eyebrow ("Kettles"), name, price with "Save $39", one-line promise, Model toggle, "Color:" with compound material names ("Sesame + Maple", "Pebble Grey + Walnut", "Desert Rose + Maple"), stock line ("In Stock + Ready to Ship"), quantity, "Add to Cart", one text row "Fast + Free US Shipping | 30-day Returns | 2+ Year Warranty", then two bundle cards. Absent: star rating in the buy box text, payment icons, countdown.
- Signature device: colourways named as body + handle material pairs ("Matte Black + Walnut"), and the "+" used as punctuation everywhere. Objects are photographed as counter sculpture on flat grounds [KNOWN].
- Steal for Taurra: a compare table against the buyer's real alternatives (loofah, washcloth, bristle brush) with The Polish column flagged "Current", rows as plain attributes; and one assurance text row with exactly three items separated by rules (place it in the sticky bar or below the gallery, since under-ATC microcopy was rejected on this PDP). Suits Concept C. Note: Fellow already sells a "Desert Rose" colourway, so that name is not distinctive on its own.

### 10. Ritual — Essential for Women Multivitamin 18+
URL: https://ritual.com/products/essential-for-women-multivitamin (HTTP 200, Shopify theme, server-rendered).

- Identity
  - Palette [LIVE, theme variables]: foreground and primary button `#142b6f` (indigo), button hover `#ffd600` (yellow), background `#ffffff`, secondary background `#fef6eb` (cream), accent `#ab4824` (rust), secondary text `#717171`, disabled `#eaeef0` / `#a1aac5`. Text is indigo, never black.
  - Fonts [LIVE]: `CircularXX` (Light to Bold) for UI, `Dutch801 Rm BT` (roman, italic, semibold, headline cut) as the serif for claims and footnotes.
  - Wordmark [KNOWN]: "Ritual" in the serif; clear capsule with beadlets as the icon.
  - Voice [LIVE]: evidence-led, footnoted. "Made Traceable" / "We have high standards for emails too."
- PDP order [LIVE]: announcement -> `main` (buy box + Supplement Facts panel) -> marquee of claims ("NON-GMO | VEGAN | THIRD-PARTY TESTED (FOR MICROBES AND HEAVY METALS)") -> `design_tour` -> "Traceable Ingredients" intro -> `ingredients` cards (nutrient, form, "Final Location of Manufacturing: Pisticci, Italy", why it is included) -> delivery-technology explainer -> recommendations -> more content -> reviews (Okendo "4.6 ... 1,252 reviews", "90% would recommend", topic filters, brand replies to 1-star reviews visible) -> `footnotes` section -> footer.
- Buy box [LIVE]: "Bestseller", name, four "Supports" lines each as "Benefit: mechanism.*" with asterisked footnotes, sale/regular price, "Add to Cart", one line "30-day money-back guarantee. Free shipping.", subscribe-vs-buy-once pricing, then proof chips ("Published Clinical Study", "Vegan", "Made Traceable"). Absent: lifestyle claims without a footnote, icon badges without a named standard.
- Signature device: traceability as layout. Every ingredient gets a card with supplier location and form, and every claim carries an asterisk resolved in a dedicated footnotes section.
- Steal for Taurra: a short "What it is made of, and where" card (material grade, cure type, factory country, test standard if one exists) plus a small numbered-footnote convention for any claim on the page, with the notes collected above the footer. Only state what Nadil can document; given the open review-provenance question, this device rewards honesty. Suits Concept B (serif footnotes in Newsreader).

### 11. Allbirds — Women's Tree Runner (Wheat)
URL: https://www.allbirds.com/products/womens-tree-runners-wheat-dark-beige (HTTP 200, Shopify + Tailwind). First guess `/products/womens-tree-runners` redirected to the homepage; handle taken from /products.json.

- Identity
  - Palette [LIVE, most frequent values]: sage-grey `#e0e2dc` (panel ground), ink `#1a1a1a` / `#212121`, greys `#e3e3e3` / `#575757`, tan `#b4a897`, navy `#263144`. Muted natural neutrals; no saturated brand colour.
  - Fonts [LIVE from utility classes]: `font-geograph` (Geograph), `font-sans`, `font-mono` used for spec labels (47 uses), `font-serif` rarely. Exact font files not verified.
  - Wordmark [KNOWN]: lowercase script-like "allbirds".
  - Voice [LIVE]: plain and warm, mild humour. "socks optional" / "Once limited edition colors sell out, they're gone for good. But on the upside, new colors aren't far behind."
- PDP order [LIVE, section ids]: banner -> header -> `main_product` -> `product_details_v2` ("WHY WE LOVE THIS", "Thoughtfully designed", "Best for", spec list) -> `product_comparison` -> `product_material_hero_feature` -> `product_social_proof` -> recommendations -> `product_reviews` -> `brand_message` -> size chart -> footer.
- Buy box [LIVE]: breadcrumb, name, price with "(40% off)", "Color:" swatches split into classics and limited "edition" groups, size grid, a fit sentence in plain words ("tends to run small. We recommend sizing up"), CTA that reads "Select A Size" then "Add to Cart - $60", "Free Shipping on Orders over $100". Absent: star rating in buy-box text, badges, payment icons.
- Spec block [LIVE]: "Best for: Traveling / Walking / Commuting / Everyday", then measured specs ("Weight: 8.6oz", "Heel/Toe Drop: 9.0mm", "Country of Origin: Vietnam"), then materials by part (Upper / Midsole ...).
- Signature device: materials as the hero. Each part of the object is named by its natural source (tree fibre, sugarcane, merino), and a full-width "material hero" section sits where other brands put lifestyle.
- Steal for Taurra: a "Best for" row of four plain use-cases plus a measured spec list in small mono-style labels (weight in grams, length, bristle count, dry time), and one full-width material macro section. Suits Concept C; the spec labels can be set in Figtree caps rather than a mono so it stays distinct from Concept A.

### 12. Le Labo — Santal 33
URL: https://www.lelabofragrances.com/santal-33.html (HTTP 200; custom non-Shopify platform). Navigation, intro line and modal copy were server-rendered and read; the product body (sizes, price, CTA layout) is client-rendered and was NOT readable. CSS read: /css/redesign-style.css and /css/style-new.css.

- Identity
  - Palette [LIVE, CSS]: white `#fff` / `#ffffff`, rule grey `#ebebeb` / `#e9e9e9` / `#e5e5e5`, ink `#333` / `#404040`, panel `#f7f7f5`, mid grey `#595959`. No brand colour at all.
  - Fonts [LIVE, CSS]: `Magda` (typewriter face, the dominant family), `Bell Gothic Std`, `Helvetica` fallback. `text-transform: uppercase` appears 27 times.
  - Wordmark [KNOWN]: "LE LABO" stamped in typewriter caps on a plain label.
  - Voice [LIVE]: elliptical and sensory. "An open fire... The soft drift of smoke... Where sensuality rises after the light has gone." Personalisation modal: "your label will reflect 'For: You.'"
- PDP [LIVE for structure of nav and intro; rest KNOWN]: breadcrumb -> name in caps -> three-fragment scent line -> format tabs ("Fine Fragrance / Fine Body / Refills / Sets") [LIVE] -> size options, price, "Add to Cart", "Add Personalization" [KNOWN layout, button labels LIVE] -> notes/ingredients text -> cross-sell tiles with volume and collection as plain rows ("3 x 7 ml | Classic Collection") [LIVE].
- Buy box: no reviews, no ratings, no discounts, no badges [KNOWN; none appeared in any text read today]. A daily order limit is stated in a modal [LIVE], which is scarcity as policy and not as a countdown.
- Signature device: NAME + NUMBER ("SANTAL 33", "ROSE 31", "BERGAMOTE 22": the lead note plus the ingredient count) [LIVE naming, KNOWN meaning], set in typewriter type, plus the personalised label printed with the buyer's name and date.
- Steal for Taurra: a made-for line on the order (a short dedication printed on the box sleeve or packing card, entered in a quiet text field under the CTA, default "For: You"), and a number suffix that means something real (e.g. bristle count or batch). Suits Concept B if set in Newsreader italic; do not use typewriter/mono type, which belongs to Concept A.

### 13. Floyd — The Floyd Bed In Color
URL: https://floydhome.com/products/the-floyd-bed-in-color (HTTP 200, Shopify theme + Vue islands). Handle auto-picked from /products.json.

- Identity
  - Palette [LIVE, theme variables]: ink `#231e1e`, page `#f8f6ed` ("vintage"/"floyd-background"), tertiary/facet `#d8d4c4`, subdued `#7e7b71` / `#605f5e`, neutral `#9e998f`, one hot accent `#ff5436` (secondary and error), brand red `#ef4123`, green `#386641`. Warm paper plus warm black plus a single signal orange-red.
  - Fonts [LIVE]: `Floyd Gothic` and `Floyd Inktrap` (custom), `GT America`, `GT America Mono`, and an `InstrumentSerif-Regular` file.
  - Wordmark [KNOWN]: "FLOYD" in heavy grotesque caps.
  - Voice [LIVE]: utilitarian, bracket-numbered. "[1] BUILD" / "[2] CUSTOMIZE".
- PDP order [LIVE, section ids]: searchable questions -> announcement -> header -> `main` -> `product_lifestyle_gallery` -> block -> `featured_full_bleed` -> eight content blocks -> custom liquid -> reviews gate -> footer.
- Buy box [LIVE]: breadcrumb, name, two prices side by side ("Starting at $636.30 (Member)" / "Starting at $909 (Regular)"), "NEW COLORS" flag, then the configurator as numbered accordions: "[1] BUILD" (style, size, "Panel & Hardware Color" as pairs: "Sky Blue & Black", "Cream & Almond") and "[2] CUSTOMIZE" (add-ons with bundle saving). Absent: star rating near the title in the text read, trust icons.
- Signature device: the buy box as a numbered build sequence in square brackets, with colour named as a two-part pair (panel & hardware).
- Steal for Taurra: number the buy-box decisions when there is more than one ("1 Tone", "2 How many", "3 Add the hook") so the duo/bundle choice reads as a calm sequence instead of an upsell. Use plain numerals in the sans; avoid the bracket-mono styling, which sits too close to Concept A. Suits Concept C.

### 14. Gielly Green — One for Shine (Awwwards E-commerce Honors, Jan 2026)
URL: https://giellygreen.co.uk/collections/the-one-system/one-for-shine (HTTP 200, headless Nuxt on Shopify, server-rendered text). Award status read today from https://www.awwwards.com/websites/winner_category_ecommerce/ [LIVE via fetch summary]. London salon brand selling a hair-care system.

- Identity
  - Palette [LIVE, CSS custom properties]: off-white `#f2f0ed`, blush-50 `#efe2df`, blush-100 `#e0c6c0`, dark-blush `#cca19d`, burgundy-60 `#9e6f74`, burgundy-80 `#7d3f45`, burgundy-100 `#5d0f17`, dark-burgundy `#300000`. One hue, eight steps, from paper to ink. There is no grey and no black in the brand ramp.
  - Fonts [LIVE]: `GT America`, `GT America Mono`, and `Sagittaire` (display serif). Type scale is large: body 20px/25px, heading 35px/40px.
  - Wordmark [KNOWN]: not verified; a monogram SVG is used in the header [LIVE, asset name].
  - Voice [LIVE]: confident and compact. "Shine On, don't get weighed down." / "We believe in simplicity."
- PDP order [LIVE, text order]: headline -> tabs (Application / Ingredients) -> name as "One for SHINE" + volume -> two short paragraphs -> lab result line -> quantity -> purchase type -> one offer/delivery line -> "Add to cart" -> application text -> "The One Promise" line -> ingredient story ("Sacred Trio") + full INCI -> three large result numbers ("+490% Shine", "-67% less visible split ends", "93% reported soft nongreasy feel") attributed to "Independent ISO-certified Lab testing" -> newsletter -> footer.
- Buy box [LIVE]: no star rating, no review count, no badges, no compare price; delivery is one sentence ("Complimentary UK delivery on all orders."). Proof is carried by the attributed lab numbers, not by reviews.
- Signature device: the single-hue ramp (blush to burgundy) used for ground, cards, type and buttons, plus a naming grammar where every product is "One for [result]".
- Steal for Taurra: build the Polish page on one hue ramp taken from the product itself, running from a near-white blush paper to a deep oxblood ink, with zero greys. This is the cleanest way to make a pink product look intentional and adult. Suits Concept C (Fraunces at large sizes over a blush-to-burgundy ramp); Concept B then takes the oat/bone neutral ramp so the two worlds stay distinct.

## A) Patterns that separate premium from dropshipping

Observed across the 14 references above. Caveat: pages were fetched on 2026-11-28 (Black Friday week), so sale flags are more frequent than in a normal week.

- Ink is a tinted near-black and the ground is a tinted paper. Skims `#2d2a26` on `#fbf9ec`/`#faf8f5`, Rhode `#67645e` on `#f1f0ed`, Our Place `#494642` on `#ebe5d5`, Floyd `#231e1e` on `#f8f6ed`, Graza `#3c422e` on `#f6e6d9`, Ritual indigo `#142b6f`, Gielly Green `#300000` on `#f2f0ed`. The brands that do use plain white (Necessaire, Salt & Stone, Le Labo) carry the identity through type and photography alone.
- Two type families at most, and never the theme default. T-Star + Inter, Rektorat + Swiss, Chelt + Calibre, CircularXX + Dutch 801, Magda + Bell Gothic, Apercu alone. Most are licensed or custom. Concepts B and C use free Google fonts, so the distinction has to come from how they are set: a strict case rule, a big size jump between display and body, and a consistent role for the italic.
- The buy box has no icon trust row. Assurance, where present, is one plain sentence or one ruled text row (Fellow, Necessaire, Ritual, Allbirds, Gielly Green). No payment-logo strips or guarantee seals were found in any buy box read.
- The price often lives inside the button (Rhode, Glossier, Necessaire, Allbirds), which removes a line from the buy box.
- The selected variant is named in words, and variants are grouped under labelled rows (Skims "Classic Shades / Limited Edition", Allbirds classics vs limited editions, Fellow and Floyd two-material pairs).
- Reviews are restrained: absent (Le Labo, Gielly Green; Aesop [KNOWN]), or a single number near the title with the full widget far down the page (Necessaire, Salt & Stone, Graza, Ritual). Ritual leaves 1-star reviews visible with brand replies.
- Every brand has a structured fact block with fixed labels in place of benefit icons: Rhode "GOOD FOR / FEELS LIKE / SMELLS LIKE", Skims attribute meters, Allbirds "Best for" + measured specs, Ritual Supplement Facts, Gielly Green lab numbers.
- One section takes the object apart: Our Place exploded pan, Allbirds material hero, Fellow "Take a closer look", Skims "THE TECHNICAL DETAILS". It replaces the dropshipper's icon-grid of generic benefits.
- A naming grammar is applied without exception: Necessaire "The + noun", Le Labo "NAME + number", Graza names in quotation marks, Gielly Green "One for X", Salt & Stone "Material & Material".
- Numbers are attributed. Ritual footnotes every claim; Gielly Green names the test type; Graza gives a yield stat per oil. Discounts appear as plain numerals with no countdown timers or stock-pressure widgets (Skims' "Low Stock" is a swatch group label, Le Labo's order limit is a policy line).

## B) Ownable-device ideas for a women's bath-object brand

Derived from the patterns above; none is lifted whole from one brand. All product facts are placeholders until Nadil confirms them.

1. Dry / wet diptych. Every object is always shown twice, side by side: dry on the left, wet on the right, same angle, same ground. It is a photographic rule no body-care or homeware reference above uses, it is specific to the bath, and it works for every future object (Ledge, Grip, Pool, Sheen, Dune, Reel). Concept B.
2. The care label. The spec block is styled as a sewn-in garment care label: fixed rows (Material / Feel / Dries / Care / Replace), small caps, hairline rules, words only, no icons. It links a bath object to the apparel world the earth-tone line is borrowing from. Concept B in Newsreader; Concept C in Figtree caps.
3. Ground follows tone. The page ground, card and rule colours are a three-step ramp sampled from the selected colourway, and they cross-fade when the swatch changes. The product is always sitting in its own tonal room. Concept C.
4. Ritual position, in words. Each object carries its place in the shower as a single word in the same spot on the page and the pack: "First", "Then", "Last" (or "Lather / Polish / Rinse / Dry"). It turns single-word product names into a system and gives bundles a natural logic. Avoid numerals and mono so it stays clear of Concept A.
5. Three honest numbers. One band with three measured facts about the object set large in the display serif (for example weight in grams, length, bristle count), each with a small superscript pointing to how it was measured, collected in a notes line above the footer. Either concept; Fraunces numerals are especially characterful for C.
6. One ink, one reserved colour. All type, rules and buttons in a single tinted ink; exactly one loud colour that is used only for value and limited-edition flags and nowhere else. Concept C.
7. "For:" line. A quiet optional dedication field in the cart or on the PDP (default "For: You") printed on the packing card. Low build cost, strongly gift-oriented, and it gives a CA$24.99 object a reason to be given. Concept B, set in serif italic.
8. The four-line creed. A fixed four-line block before the footer on every page, same verbs every time ("We make / We test / We ship / We guarantee" plus one factual clause each). Concept B.

## C) Earth-tone product line readiness

- Skims' system [LIVE tokens] is a set of named neutrals (bone `#fbf9ec`, sand `#e5cdb5`, clay `#b69a81`, sienna `#986b58`, oxide `#64513d`, onyx `#2d2a26`) on a UI ground that is the lightest step of the same family (`#faf8f5`, `#f7f4f0`, `#f0ebe4`, `#e8e0d5`). Saturated colour is reserved for function (sale, error, success).
- Implication for page grounds: keep the UI ground near L 96-97 percent and warm, clearly lighter than the lightest product tone. If the ground is sand or oat (as in a mid-tone "editorial" look), a future sand or clay product will disappear into it. Mid-tones belong in photography, not in the UI ground.
- Implication for photography: tone-on-tone backdrops per colourway [KNOWN for Skims], one or two steps from the product in the same hue, for hero and lifestyle images; plus one shared light neutral backdrop for grid and thumbnail images so a collection page reads as a single family.
- Contrast, computed from the Skims tokens (WCAG ratio): onyx on bone 13.5:1, onyx on sand 9.3:1, onyx on clay 5.4:1; white on clay 2.6:1 and white on sienna 4.6:1 (both fail AA for body text); bone on oxide 7.1:1. So type on mid-tone panels must be dark ink, and light-on-dark only works from oxide downward.
- The current pink Polish inside an earth system: treat pink as the light end of a clay/rose ramp, as Gielly Green does (`#efe2df` -> `#cca19d` -> `#7d3f45` -> `#300000`; dark-burgundy on blush-50 is 14.8:1, white on burgundy-60 is 4.2:1). A rose-clay ramp lets today's pink product and tomorrow's sand/clay products share one page ground.
- Token naming: Taurra's current Bone / Sand / Clay / Mist / Onyx overlaps Skims' own token names almost one for one, and Fellow sells a "Desert Rose" colourway. Names in this family are common property; ownership has to come from a usage rule (ideas 1, 3 and 4 above), not from the names.
- Scope note: DESIGN.md (Desert Rose) remains the governing palette for the live theme. Everything here is input for the Concept B and C mockups only.
