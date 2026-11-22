# Before/after "see the difference" section — research report

Date: 2026-11-17. Research only: no Liquid/CSS/JS written, no sections or templates touched, no theme
check run, nothing committed. Written incrementally; sections are appended as they finish.

Brief: `before_after_research_spec.md`. Decisions treated as settled, not re-opened:
(1) real customer before/after photos exist and Nadil will supply them; (2) the claim is
**texture/buildup only** ("smoother, less rough") — no skin-condition wording anywhere.

Method: three parallel research subagents (competitor scan, compliance copy, component mechanics); I
read the repo, ran the contrast math, and am the only writer to this file. Where a subagent could not
open a page directly, the finding is marked as secondhand.

Status of this file: sections 1-7 were written in a first run that was cut off (host machine slept).
A second run on the same day checked that sections 1-7 were complete and not truncated, corrected one
fact in 2.4 (the PDP section order), and added sections 8-10. No research track was re-run in the
second run; sections 8-10 are built only from sections 1-7 and the repo.

---

## 1. Accent contrast — the real math (brief point 5)

Computed in this session, not copied. Formula: WCAG relative luminance
`L = 0.2126 R + 0.7152 G + 0.0722 B` on linearised sRGB channels (channel ≤ 0.04045 → c/12.92, else
((c+0.055)/1.055)^2.4), contrast ratio `(L1 + 0.05) / (L2 + 0.05)`. Source:
https://www.w3.org/TR/WCAG22/#dfn-relative-luminance and https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio.
Hex values from `DESIGN.md:6-10`. My numbers reproduce the house figures in `DESIGN.md:58-59`
(secondary on Sand 3.12, ink on rose 5.95, bone on rose 2.71) and the table in
`testimonial_spotlight_research.md:40-46`, so the method matches.

### 1.1 Underline / accent stroke on our grounds

| Stroke colour | on `neutral` #F5E6D8 | on `surface` #FBF1E5 | on `primary` ink #1F1410 |
|---|---|---|---|
| `tertiary` rose #D97B5A | **2.48:1 — fails 3:1** | **2.71:1 — fails 3:1** | 5.95:1 passes |
| #C86848 (live as `--tvid-rose-text`, NOT a `DESIGN.md` token) | 3.11:1 passes, thin | 3.40:1 passes | 4.74:1 |
| `secondary` #9E7B6E | 3.12:1 passes, thin | 3.41:1 passes | 4.73:1 |
| `primary` ink #1F1410 | 14.75:1 | 16.14:1 | — |

Rose has luminance 0.2966; a stroke needs 0.2365 or lower to reach 3:1 on `neutral` (0.2636 on
`surface`). **Rose under a heading word on a light ground does not pass 3:1.** It passes only on an ink
ground. Same result as the testimonial spotlight research; it holds here too.

### 1.2 New for this section: text and controls that sit ON a photo

The reference prints "Day 1" / "Day 29" in white directly on the photo. Skin is the background here,
and skin tone is unknown until the photos arrive, so I ran the label and handle colours against a
range of illustrative skin-tone hexes (my own sample values, lightest to darkest — not measured from
any real photo):

| Sample ground | white text | `surface` text | ink text |
|---|---|---|---|
| #F1D3BF (very light) | **1.42** | **1.27** | 12.70 |
| #D9A98B | **2.10** | **1.88** | 8.58 |
| #B07A5A | 3.63 | 3.26 | 4.96 |
| #7A4E36 | 7.07 | 6.33 | **2.55** |
| #3E2A20 (deep) | 13.49 | 12.09 | **1.34** |

**No single text colour placed directly on skin passes 4.5:1 across the range** — white fails on
light skin (1.42-2.10), ink fails on deep skin (1.34-2.55). The reference's bare white label is only
legible because of whatever its particular photo happens to be. The fix that is independent of the
photo is a solid label chip: `surface` text on an `primary` ink chip is **16.14:1** (or ink on a
`surface` chip, same ratio), whatever is behind it. A gradient scrim is not available — `DESIGN.md:74`
bans gradients.

The same applies to a slider handle or divider line (WCAG 1.4.11, 3:1 for UI components): a `surface`
handle measures 1.27-1.88 on light skin; an ink handle 1.34-2.55 on deep skin; a rose handle 1.20-2.33
across most of the range. A handle must therefore be two-tone — `surface` fill with a 2px ink ring (or
the reverse) — so one of the two always clears 3:1 against the photo. Rose alone is never a safe
handle colour.

### 1.3 CTA button

Ink text on rose: 5.95:1 passes. Bone/`surface` text on rose: 2.71:1 fails AA. `DESIGN.md:59` already
says so ("Button text on the rose primary is ink, not bone"), but `COMPONENTS.md:8` still says
"bg accent #D97B5A, text #FBF1E5". The two law files disagree; `DESIGN.md` is the later edit
(2026-10-22 vs 2026-10-15) and is the one the math supports. Listed under open questions.

---

## 2. Repo facts that bind this section

### 2.1 What may go in a banner (brief point 4)

Re-checked today against the templates, not carried over on trust.

| Fact | Where it is already stated | Usable |
|---|---|---|
| Free shipping on every order | `templates/product.json:628` ("Free shipping on every order."), `snippets/taurra-buybox.liquid:146`, `templates/index.json:35,92,477`, `COMPONENTS.md:64` ("Free shipping on all orders", no threshold) | **Yes** |
| 30-day money-back guarantee | `templates/index.json:350` ("30-Day Money-Back Guarantee. If you don't love it, email us and we'll refund every penny. No restocking fee, no questions asked."), `:407`, `:531-533`; `templates/product.json:1006-1008` | **Yes, as an offer.** Not in its live headline form "Cleaner Skin In 30 Days Or Your Money Back" (`product.json:1007`) — that ties the guarantee to a skin outcome, which `pdp_conversion_audit.md:65` already flags |
| "5,000+ Happy Customers", "BEST SELLER", "Most popular" | `templates/product.json` gallery/variant badges | **No.** `pdp_conversion_audit.md:17,35`: Admin API showed 1 order in total on 2026-10-27; "therefore false, not merely unsubstantiated" |
| "4.8/5 — 12 reviews" | buy box | **No, not here.** Provenance unresolved (`what_customers_say_research.md:13`), and it is not this customer's rating (brief point 6) |

Not checked: the live `/pages/returns` policy text is not in the repo, so the "30-day" wording should
be confirmed against it once. I did not re-query the order count (research-only, no store calls).

Reference banner structure: the chevrons imply rotating announcements. We have two true lines at most,
`COMPONENTS.md:43` says "no autoplay anywhere", and chevrons that go nowhere are a false affordance. No
proposal keeps the chevrons. The store's own announcement bar and ticker are both `disabled: true` in
`sections/header-group.json`.

### 2.2 Review data and this customer (brief points 1 and 6)

- `~/Taurra/Products/judgeme-import.csv` has 12 reviews, all imported, ten dated before the product
  existed in the store (`what_customers_say_research.md:13`). None may be labelled "Verified".
- Four CSV reviews carry photos, but they are product shots (e.g. scrubber on a sink edge), not
  before/after skin photos (`what_customers_say_research.md:196`). So the before/after customer is,
  on the evidence in the repo, **not one of the 12** — unless Nadil says otherwise.
- Consequence: no CSV star count, no "4.8", and no CSV quote may sit beside this customer's photos.
  Stars appear only if this customer personally gave a rating, and then it is their rating alone.
- Three CSV bodies do use texture language ("My skin feels smoother after a week of use", "My skin
  texture is noticeably better after two weeks", "Noticeably smoother skin after the first week").
  They show the vocabulary real customers reach for, but they belong to other people and cannot be
  attached to these photos.
- The store has had 1 order (as of 2026-10-27). Whether the photographed customer bought from
  taurra.store, received a free unit, or used the product from an earlier listing decides both the
  "Verified" question and whether a material-connection disclosure is needed. Open question.

### 2.3 Tokens available, and gaps

Available (`DESIGN.md`): colours `primary` #1F1410, `secondary` #9E7B6E (24px+ text and borders only),
`tertiary` #D97B5A, `neutral` #F5E6D8, `surface` #FBF1E5, caption ink rgba(31,20,16,.78); type
`display` (Libre Caslon Display 4.75rem), `h1` (Libre Caslon Display 2.75rem), `body` (Inter 1rem /
1.65), `label` (Inter 0.72rem, 0.1em tracking); `rounded.sm/md/lg` 4/10/20px; `spacing.sm/md/lg`
8/16/32px. Motion (`COMPONENTS.md:2-4`): MICRO 150-250ms ease-out-quart, ENTRANCE 400ms rise+fade 12px,
REVEAL 300-400ms stagger 70ms, transform/opacity only, reduced-motion respected.

Missing — flagged, not invented:

1. **No type size between `body` (16px) and `h1` (44px)** for the quote. The live theme has an
   undocumented h3 rule, `clamp(22px, 18px + 0.8vw, 28px)` / 1.2 (`assets/taurra-desert-pages.css:27`).
2. **No mobile size for `h1`.** Live h2 rule is `clamp(28px, 20px + 1.8vw, 40px)` / 1.12 (`:26`).
3. **No italic.** Libre Caslon Display ships no italic, and headings force `font-style: normal`
   (`testimonial_spotlight_research.md` §5.5, `taurra-desert-pages.css:23,29`). The reference's italic
   serif quote cannot be copied; the quote is roman.
4. **No star colour token.** Gold #E5A84B is a per-section default and measures 1.71:1 on `neutral`.
5. **No image-comparison / slider-handle component** in `COMPONENTS.md`. Nearest specs: §3 swatch ring
   ("2px ink ring offset 2px"), §4 slider arrows ("circle 44px surface bg"), §11 focus ring.
6. **No photo-label / chip spec.** Nearest: `label` type token plus `rounded.sm`.
7. **No banner component spec** (only the ticker, `COMPONENTS.md:74`).
8. **#C86848** is live but not a token.

### 2.4 Theme facts for the future build spec (flag only)

- **Shrine already ships a "Before & After slider" section**, `sections/comparison-slider.liquid`
  (1051 lines, vendored). It drives the reveal with a native `<input type="range" min="0" max="100"
  value="50">` — the right primitive — but as shipped the input has no accessible name (no
  `aria-label`), the Before/After labels are `<h3>` elements, and images are fixed at
  `image_url: width: 1000 | image_tag: loading: 'lazy', width: 450` (no responsive `sizes`, 1000px
  source cap). Using it as-is would not meet the bar set in section 5; editing it means touching
  vendored Shrine code and its theme-check baseline. A build spec should decide between a new
  `taurra-*` section and this one deliberately.
- Theme root font-size is 62.5%, so `DESIGN.md` rem values must be written in px (h1 = 44px, label =
  11.52px, body = 16px).
- Heading spans are forced to ink with `!important` (`taurra-desert-pages.css:29`); an underline drawn
  as a pseudo-element or `text-decoration` is unaffected.
- Taurra section padding settings are `range`, step 3, and are multiplied by 0.75 on mobile. Values
  that satisfy both step-of-3 and the 8/16/32 scale are **48 and 96**.
- Block names ≤ 25 characters; margins in steps of 3; badge block absolute-positioned only. No
  proposal uses a Shrine badge block — the photo labels are plain positioned elements inside the
  section's own markup.
- Current PDP order (`templates/product.json:1467-1481`, re-read in the second run; the first run's
  list had left out `taurra_hotspot` and `related-products`): `main` → `taurra_video_stories` →
  `ugc_marquee` → `taurra_problem` → `taurra_statsbar` → `taurra_hotspot` → `taurra_orbit` →
  `taurra_orbit_skinreset` → `taurra_ritual` → `taurra_versus` → `taurra_moneyback` →
  `related-products` → `taurra_face_reviews`. `taurra_orbit_skinreset` (commit 7796959) already set the
  precedent this section follows: "surface-level only, no pore/follicle assertions".
- Never touch `config/settings_data.json` → `current.animations_type`.
- A sliding-thumb segmented control is already live in `sections/taurra-versus.liquid:520-567`
  (`role="tablist"` / `role="tab"` / `aria-selected` / `role="tabpanel"`). A toggle-style comparison
  can copy that pattern instead of inventing one.
- The store runs a French (fr-CA) storefront (`fr_ca_spec.md`, `locales/fr.json`). Every string in
  this section — labels, heading, context line, quote — needs a French version, and the customer's
  quote in French is a translation, which should be marked as one.
- The testimonial spotlight from `testimonial_spotlight_research.md` is not built (no such section in
  `sections/`). If both get built, they share ingredients (band, underlined heading, single quote).

---

## 3. Competitor / pattern scan (research task 1)

Web research by a subagent using a text-only fetcher. **Limits, stated up front:** the fetcher returns
page text, not images, so what each page "shows" is read from visible text and alt text; several brand
sites returned HTTP 429. `[F]` = the page was fetched and read. `[S]` = search snippet or secondary
source only. The brief asked for at least four real examples: four pages were fetched and read, but
only three of them carry a before/after visual, and one of those three is thin. A fifth example is
secondhand. I am reporting that as it is rather than padding the count.

| # | Brand / product | URL | Mechanic | Captions | Claim wording | Compliant vs risky |
|---|---|---|---|---|---|---|
| 1 | **Blissal** (the reference) `[F]` | https://blissal.com (homepage; the product page returned 429) | Five body-area tabs (Back, Face, Arms, Heels, Hair), each with a before and an after state | Plain "Before" / "After". No "Day 1 / Day 29", no disclaimer in the fetched text. Alt text suggests illustrations rather than photos | Alt text: "Dull, rough facial skin with visible pores before, and brighter, smoother skin after exfoliating." Testimonial: "In less than a month, my face felt smoother. All those rough, built-up, scaly spots are gone," — "P. Hawthorne · Blissal customer"; heading "The rough patches she'd lived with, gone in a month." | Mostly texture vocabulary, which is the lane we are in. Risky parts: "visible pores"; "gone in a month" is an absolute outcome with a time promise; no typicality context. The fetched homepage did **not** contain the screenshot's "Day 1 / Day 29", "acne-free" quote or "Jenay North, 39" — the screenshot is presumably a different landing page or an earlier version, which I could not reach |
| 2 | **Bushbalm** `[F]` | https://www.bushbalm.com and https://www.bushbalm.com/pages/before-and-after | Static side-by-side pairs, plus a full library page of customer pairs | No per-photo captions in the text; alt text like "Skin side by side: bumps and irritation on the left, smoother skin on the right." Page-level lines: "All Photos are from actual bushbalm customers" and "Results may vary." No dates | "Meet your new go-to routine for ingrowns, irritation and razor burn", "say goodbye to ingrown hairs, dark spots"; testimonials "I haven't had an ingrown since", "My scars have lightened tremendously"; "Gyno + Derm Approved" badges | **Copy the provenance line** (photos are from actual customers). **Do not copy the claims** — ingrowns, scars, dark spots and approval badges are exactly the territory we are staying out of. "Results may vary" on its own does not cure an outlier result (section 4) |
| 3 | **Soft Services** — Buffing Bar `[F]` | https://softservices.com/products/buffing-bar | **No before/after image.** A self-reported survey stands in for it | "In a 2-month study of 28 participants: 93% said skin felt softer and smoother in 1 week; 86% said skin was less rough and bumpy in 1 week." No methodology shown | "Formulated for persistent and stubborn texture concerns such as rough patches, bumps, KP, ingrown hair"; "keratosis pilaris" under "Good For" | The "felt softer and smoother" / "less rough" phrasing is the compliant-looking pattern, and it shows a premium brand choosing *not* to use photos for a texture claim. Naming KP and ingrown hair is the drift |
| 4 | **Dermasuri** (exfoliating mitt brand) `[F, thin]` | https://www.dermasuri.com/ (mitt product page returned 429) | "Before" / "After" headings on a homepage block; could not tell static from slider | "Before" / "After" only; no disclaimer in the text | "Scrub away layers of dry skin, instantly," "serious skin transformation that you can see instantly" | Cosmetic-level, but "instantly" and "serious transformation" are absolute and unsupported on the page |
| 5 | **First Aid Beauty** — KP Bump Eraser `[S]` | https://firstaidbeauty.com/products/kp-bump-eraser-body-scrub-jumbo (429; snippet only) | Before/after arm photo plus percentage stats (per snippet) | Not verified | Snippet: "95% said their skin felt softer than it had ever been"; "visible improvement after just one use" | The product name itself is a condition claim (keratosis pilaris). The drift example; captions and footnotes unverified |

Checked and found nothing usable: Scrub Daddy homepage `[F]` (no before/after); Baiden Mitten `[S]`
(none found). Returned 429 / 404 / SSL errors, so nothing is claimed about them: Frank Body, Hismile,
Necessaire, Act+Acre, Megababe, Jolie.

**Patterns across what was read**

1. Every example that shows a pair labels it plain **"Before" / "After"**. None of the fetched pages
   uses a day count. The reference's "Day 1 / Day 29" is the outlier, not the norm.
2. Nobody states real dates, and nobody states "unretouched". Only Bushbalm says the photos are from
   actual customers. Dated, attributed, unretouched photos would be a real differentiator — nobody in
   this scan does it.
3. Static pairs dominate. No interactive drag slider was confirmed on any page (the text fetcher
   cannot see one, so this is weak evidence, not proof of absence).
4. The risk in this category is never the layout. It is condition nouns (ingrowns, KP, scars, pores)
   and absolute verbs ("gone", "instantly"). The texture-only lane ("softer", "smoother", "less
   rough") is where the cleaner copy already sits.
5. One premium brand (Soft Services) makes the texture claim with no photo at all.

---

## 4. Compliance findings for the copy (research task 3 groundwork)

Web research by a subagent; `[F]` / `[S]` as above. This is research, not legal advice.

### 4.1 Cosmetic vs drug / therapeutic

- **FDA**, "Is It a Cosmetic, a Drug, or Both? (Or Is It Soap?)" `[F, read through a summariser]` —
  https://www.fda.gov/cosmetics/cosmetics-laws-regulations/it-cosmetic-drug-or-both-or-it-soap.
  Drugs are "articles intended for use in the diagnosis, cure, mitigation, treatment, or prevention of
  disease" and articles "intended to affect the structure or any function of the body"; cosmetics are
  for "cleansing, beautifying, promoting attractiveness, or altering the appearance". Intended use is
  shown by "Claims stated on the product labeling, in advertising, on the Internet, or in other
  promotional materials." Cleansers "also intended to treat acne" are regulated as drugs.
- **Ad Standards / Health Canada**, Guidelines for the Nonprescription and Cosmetic Industry Regarding
  Non-therapeutic Advertising and Labelling Claims `[F — PDF text extracted locally]` —
  https://adstandards.ca/wp-content/uploads/2020/02/Guidelines-for-Nonprescription-and-Cosmetic-Industry-EN.pdf.
  Principle: "It is the representation of a benefit to human health that determines the difference
  between a therapeutic claim and a non-therapeutic/cosmetic claim." The document says it does not
  have the force of law and that "net impression will be taken into account."
  - Non-therapeutic (Column I) rows include: "Firms/Tightens/Tones/Conditions/Smoothes/Softens skin",
    "Sloughs off dead skin cells", "Improves the texture of skin/retextures", "Cleans/Cleanses skin".
  - Therapeutic (Column II) rows include: "Clears skin (acne)", "Heals/Prevents/Stops/Treats acne",
    "Kills pathogens/germs/bacteria", "Antibacterial action", "Any impression or reference to disease
    prevention", "Clinical (unqualified)". Footnote: "Acne = blemishes, zits, spots, blackheads,
    comedones, pimples, breakouts, etc".
  - **Two caveats.** The row text is verbatim, but the column each row belongs to was inferred from
    text position in the extracted PDF and should be confirmed by eye before anyone relies on it. And
    the PDF is a 2020 upload; whether it has been superseded was not checked.
  - The Guidelines also list some pore and ingrown lines as non-therapeutic. That does not change
    anything here: Nadil's scope is stricter (texture only), and the US test is intended use.

So "smoother", "softer", "less rough", "improves the texture of skin" and "sloughs off dead skin
cells" sit on the cosmetic side in both countries' guidance. That confirms the reframe is the right
lane; it does not need re-arguing.

### 4.2 Testimonials and customer photos

- **FTC Endorsement Guides, 16 CFR 255.2** `[F]` — https://www.law.cornell.edu/cfr/text/16/255.2.
  The advertiser "must possess and rely upon adequate substantiation"; "Consumer endorsements
  themselves are not competent and reliable scientific evidence." An endorsement is read as showing
  that "the endorser's experience is representative of what consumers will generally achieve"; if it
  is not, the ad "should clearly and conspicuously disclose the generally expected performance." The
  guides' own example says "Results not typical" is "insufficient to prevent this ad from being
  deceptive." Ads presenting "actual consumers" should use actual consumers.
- **16 CFR 255.5** `[F]` — https://www.law.cornell.edu/cfr/text/16/255.5. Material connections must
  be disclosed "clearly and conspicuously", including "provision of free or discounted products...
  regardless of whether the advertiser requires an endorsement in return".
- **FTC FAQ**, "Endorsement Guides: What People Are Asking" `[F]` —
  https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking.
  "Your company is ultimately responsible for what others do on your behalf." It does not address
  before/after imagery specifically.
- **FTC Rule on Consumer Reviews and Testimonials, 16 CFR 465.2** `[F]` —
  https://www.law.cornell.edu/cfr/text/16/465.2. Unlawful to create or disseminate a testimonial that
  materially misrepresents "That the reviewer or testimonialist used or otherwise had experience with
  the product."
- **Competition Act (Canada) s. 74.02** `[F, excerpts]` —
  https://laws-lois.justice.gc.ca/eng/acts/C-34/section-74.02.html. A testimonial may be published
  where it was previously made or published by the person, or was "approved and permission to make or
  publish it was given in writing", and the published version must accord with what was made or
  approved. In plain terms: written permission, and no rewording.
- **Competition Bureau**, general impression test `[S]` —
  https://competition-bureau.canada.ca/en/deceptive-marketing-practices/general-impression-test. A
  claim is judged on the general impression it gives, even if literally true.
- **UK ASA / CAP**, before-and-after photos `[F]` (not binding in Canada or the US, but the clearest
  written standard found) — https://www.asa.org.uk/advice-online/before-and-after-photos.html.
  Advertisers "should hold signed and dated proof that the photos are genuine and have not been
  manipulated"; images must be "representative of the effect consumers could likely expect";
  "advertising claims (including visual claims) should not mislead by exaggerating the effect the
  product is capable of achieving." ASA rulings against better lighting, pose or colour in the "after"
  image are reported secondhand `[S]`:
  https://www.pinsentmasons.com/out-law/news/preferential-lighting-rendered-ad-misleading-rules-asa.
- **Privacy Commissioner of Canada**, meaningful consent under PIPEDA `[F]` —
  https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/principles/p_consent/.
  Consent must let the person understand "the nature, purpose and consequences"; it can be withdrawn
  "at any time".

Not reached: the FTC Health Products Compliance Guidance (2022) primary text (law-firm summaries only:
https://www.cooley.com/news/insight/2023/2023-03-02-ftc-revises-health-products-compliance-guidance);
the Ad Standards Code clause 7 text; any clinical photography standard.

### 4.3 What those rules mean for this section — four consequences

1. **The photo is itself a claim.** Both the Ad Standards guidelines ("net impression") and the
   Competition Bureau (general impression) judge the whole, and the ASA text names "visual claims"
   outright. If the customer's photos show breakouts, bumps, redness or any visible skin condition
   fading, a "smoother" caption does not turn that into a texture claim — the picture says "this
   clears skin" on its own. The reframe therefore has to be applied to **which photo pair is
   selected**, not only to the words. This is the single biggest unknown in the project and it
   cannot be resolved until the photos are seen.
2. **One customer's result is read as typical.** Under 255.2 a lone before/after implies "this is
   what you will generally get", "results may vary" does not fix that, and the store has no data on
   typical results (one order as of 2026-10-27). The honest handling is to keep the claim small
   (feel and texture, no numbers, no time promise), say plainly that it is one customer's experience,
   and never let the heading promise the outcome.
3. **A material connection must be shown beside the testimonial.** If this customer received the
   product free, at a discount, or is a friend or relative of the business, that goes in a visible
   line next to the quote — not in a footer.
4. **Words and photos need written sign-off and intact originals.** Written permission for the exact
   displayed quote, the name form, and the photos (and age, if ever shown); the unedited original
   files kept on record with their dates.

### 4.4 Vocabulary (my synthesis from 4.1, plus the brief's stricter scope)

| Use | Never |
|---|---|
| smooth, smoother, soft, softer, less rough, feel, feels, to the touch, texture, buildup, dead surface skin, dry (as in dry skin feel) | acne, breakout, blemish, spot, pimple, clear / clears, heal, treat, prevent, cure, eczema, psoriasis, KP, bumps, ingrown, pores, bacteria, antibacterial, germs, hygienic, sanitise, dermatologist, clinical, clinically, "results", "transformation", "gone", "instantly", any day-count that is not documented |

---

## 5. Before/after visual mechanics (research task 2)

Web research by a subagent. **No usability study of image-comparison sliders was found** (Baymard and
NN/g searches returned nothing citable), so the pros and cons below rest on accessibility standards
and practitioner guidance, not on test data. Marked where a point is my own reasoning.

### 5.1 Three mechanics compared

| | Static pair (two images side by side) | Toggle (one frame, tap to switch) | Drag slider (wipe reveal) |
|---|---|---|---|
| Both states visible at once | Yes | No | Partly |
| JavaScript | None | Small (the pattern exists in `taurra-versus`) | Yes |
| Keyboard / screen reader | Nothing to operate; two images with alt text | Tabs or a button; simple | Needs a labelled slider with arrow / Home / End keys |
| WCAG 2.5.7 Dragging Movements | Not applicable | Met by construction (single tap) | Needs a non-drag alternative (tap on the track) |
| Touch scroll conflict | None | None | Yes unless `touch-action: pan-y` is set |
| Tolerance for photos that do not line up | High — two separate frames | Medium — a mismatch shows as a jump | **Low — the wipe line exposes every misalignment** (my reasoning) |
| Photo size on a 412px phone | About 186px per photo | Full width, about 380px | Full width, about 380px |
| Discoverability | Nothing to discover | A visible labelled control | The handle must be noticed |

Sources for the table:

- The City of Calgary design system recommends a static or side-by-side view when it conveys the
  same information as a slider, with descriptive alt text `[S]` —
  https://summit-prd-cdn.calgary.ca/components/marketing-and-storytelling/before-and-after-slider.html.
- A practitioner article ranks the fixes for drag-only sliders, strongest first: two labelled images;
  a keyboard-operable slider with click-to-position; a toggle button; descriptive alt text at
  minimum `[F, opinion piece]` —
  https://dev.to/agentkit/before-and-after-image-sliders-the-drag-only-widget-that-fails-wcag-22-1759.
- Vendor advice on mobile: vertical scroll should win unless the user clearly grabs the handle; a
  tap toggle avoids the conflict `[S]` — https://www.poper.ai/blog/before-after-slider-mobile/.
- The photo widths are my arithmetic: 412px viewport, 16px side padding, 8px gutter.

### 5.2 If a slider is used — what it must have

- **Slider semantics.** WAI-ARIA Authoring Practices, slider pattern `[F]` —
  https://www.w3.org/WAI/ARIA/apg/patterns/slider/: "The element serving as the focusable slider
  control has role slider"; `aria-valuenow`, `aria-valuemin`, `aria-valuemax`; `aria-valuetext` when
  the number alone is not meaningful; "Right Arrow and Up Arrow: Increase the value of the slider by
  one step", Left / Down decrease, Home / End jump to the ends. A native `<input type="range">` gives
  role, keys and value without custom code — which is what Shrine's `comparison-slider` already uses
  (section 2.4), minus the accessible name.
- **A non-drag alternative.** WCAG 2.5.7 (AA, new in 2.2) `[F]` —
  https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html: "All functionality that uses a
  dragging movement for operation can be achieved by a single pointer without dragging." The
  Understanding document's own slider example is satisfied by tapping a point on the track.
- **Target size.** WCAG 2.5.8 `[F]` —
  https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html: "at least 24 by 24 CSS
  pixels". House rule is stricter: "Touch targets ≥44px" (`COMPONENTS.md:83`).
- **Handle contrast.** WCAG 1.4.11, 3:1 for UI components — two-tone handle per section 1.2.
- **Focus.** "focus-visible ring (2px ink, offset 3px) — a11y non-negotiable" (`COMPONENTS.md:82`).
- **Vertical scroll.** `touch-action: pan-y` lets "single-finger vertical panning gestures" through
  `[F]` — https://developer.mozilla.org/en-US/docs/Web/CSS/touch-action.
- **No auto-sweep.** A handle that animates by itself to hint at the interaction is non-essential
  motion; `COMPONENTS.md:4` requires it off under `prefers-reduced-motion`, and `COMPONENTS.md:43`
  says "no autoplay anywhere". Simplest compliant answer: no auto-sweep at all.
- **Text alternative.** Both images need alt text that says what is shown, so the comparison does
  not depend on operating the control (WCAG 1.1.1). The Understanding-document URLs for 1.1.1,
  1.4.11, 2.1.1 and 2.4.7 were not fetched in this session; the criteria numbers are standard.

### 5.3 Loading and layout shift

- web.dev, "Optimize Cumulative Layout Shift" `[F]` — https://web.dev/articles/optimize-cls: "Always
  include `width` and `height` size attributes on your images and video elements", or "reserve the
  required space with CSS `aspect-ratio`"; with `srcset`, "each image should use the same aspect
  ratio." This is the same rule as `COMPONENTS.md:84` ("Images: explicit width/height (no CLS); lazy
  below fold").
- Shopify `image_tag` `[F]` — https://shopify.dev/docs/api/liquid/filters/image_tag: outputs width
  and height from the image, generates a `srcset` by default, and sets `loading` to `lazy`
  "for images in sections further down the page". `sizes` must be passed by the section.
- Shopify upload limits `[F]` —
  https://help.shopify.com/en/manual/products/product-media/product-media-types: "up to 5000 x 5000
  px, or 25 megapixels", under 20 MB.
- Both photos must share one aspect ratio in the layout, or the pair's height is set by whichever
  loads last. The section should fix the frame ratio in CSS and crop with `object-fit: cover`, so two
  photos of different native ratios still produce a stable, matched pair.

### 5.4 Fair-comparison requirement (a capture issue, not a build issue)

The layout cannot repair an unfair pair. If the "after" has better light, a different angle, a
different distance or a filter, the comparison is misleading however it is displayed (section 4.2,
ASA). Texture is especially sensitive: light raking across skin exaggerates roughness and flat
frontal light hides it, so a lighting change alone can manufacture a "smoother" result (my reasoning,
not a sourced standard — no clinical photography standard was reached). Capture guidance is in
section 7.

---

## 6. Copy drafts (research task 3)

All copy below is texture/feel only, has no exclamation marks, and contains no word from the "never"
column in section 4.4. Square brackets mark a slot to be filled from real data; nothing in brackets
is a draft of a fact.

### 6.1 Headings (one word underlined)

| # | Heading | Underlined word | What it claims | Note |
|---|---|---|---|---|
| H1 | Feel the difference for yourself. | Feel | Nothing about an outcome. It is an invitation, and it becomes a real offer when the 30-day guarantee sits next to it | Parallel to the reference, with "see" changed to "feel" — texture is felt before it is seen, and "feel" keeps the claim in the sensory lane. Safest of the three under the typicality rule |
| H2 | Same skin, smoother. | smoother | That the person shown has smoother skin. A cosmetic claim, about one person | Shortest; sets well at display size on a phone. Must sit beside the "one customer" context line (6.5) |
| H3 | Smoother, in one customer's own photos. | Smoother | The same, with the "one customer" limit built into the heading itself | Longest (two lines at 412px). "Own photos" must be literally true |

Each underlined word is chosen to have no descenders (no g, j, p, q, y), because the recommended
underline technique cannot skip them (`testimonial_spotlight_research.md` §5.2-5.3). That is why H1
underlines "Feel" and not "yourself", which is where the reference puts its stroke.

Not offered: anything with "see the results", "transformation", "in N days", "rough patches … gone".

### 6.2 Image labels

| # | Pair | When it can be used |
|---|---|---|
| L1 | `Before` / `After` | Always, provided the photos are genuine. This is what every brand in the scan uses |
| L2 | `[12 September]` / `[10 October]` — the real capture dates | Only when the dates are documented (original files with capture metadata, or the customer's dated messages). The strongest label found: nobody in the scan shows dates |
| L3 | `Before` / `After [N] weeks` | Only when both dates are documented **and** the customer confirms they used The Polish through that period. N is computed from the dates, never rounded up |

Not offered: "Day 1 / Day 29" or any day count until the dates exist. If dates are known but the
customer prefers not to show them, L1 is the fallback, not an estimate.

### 6.3 Quote — voice guidance and attribution patterns (no quote is drafted)

There is no real quote yet, so none is written here. When the customer's words arrive:

- **Their words only.** Use whole sentences exactly as they wrote or said them. Trimming to one or
  two whole sentences is fine; rewording is not (s. 74.02, 255.2). If a sentence is cut from the
  middle, mark it with an ellipsis.
- **Texture and feel only.** Pick the sentence about how their skin feels or how the tool feels.
  If the only usable sentences contain a "never" word (section 4.4), do not edit the word out —
  choose a different whole sentence, or run the section without a quote.
- **If their whole story is about a skin condition, stop.** A quote and photos that are about
  breakouts cannot be reframed by trimming. That is a decision for Nadil, not a copy fix.
- **Length.** Up to about 25 words. The shortest candidate in the earlier spotlight research was 15
  words and the longest 24; over that, the quote size has to drop on mobile.
- **No time promise from us.** If the customer says "after two weeks", that stays as their words
  inside the quote marks; it is not repeated in the heading, labels or banner unless documented.
- **Approval.** The exact displayed text, in each language, approved by the customer in writing.

Attribution patterns, least to most detail:

| # | Pattern | Needs |
|---|---|---|
| P1 | `— [First name]` | Consent to the first name |
| P2 | `— [First name] [Last initial]., [Month Year of the After photo]` | Consent to that name form; a documented date |
| P3 | `— [First name], using The Polish since [Month Year]` | Consent; the customer's confirmation of when they started |

Slots that stay empty unless Nadil supplies the fact and the customer's written consent: age, city,
profession, and any "Verified buyer" label (which additionally needs a real taurra.store order).
My recommendation is to leave age out even if it is available — it adds nothing to a texture claim
and it is the detail the reference invented.

### 6.4 Banner (true, already-stated facts only — sources in section 2.1)

| # | Banner text | Source in repo |
|---|---|---|
| B1 | `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER` | `templates/index.json:350,407`; `templates/product.json:628`; `snippets/taurra-buybox.liquid:146` |
| B2 | `TRY IT FOR 30 DAYS · MONEY BACK IF YOU DON'T LOVE IT` | `templates/index.json:350` ("If you don't love it, email us and we'll refund every penny"), `:533` ("Try The Polish for 30 days") |
| B3 | `FREE SHIPPING ON EVERY ORDER` | `templates/product.json:628` — closest to the reference's shipping banner, with no threshold because we have none |

Not offered: any customer count, "best seller", "most loved", review averages, or "today's offer"
(the automatic second-unit discount has no end date — `pdp_conversion_audit.md:22` — so "today"
would be false urgency). Free shipping is true but slow (8-15 business days to the US, 10-20 to
Canada, `product.json:628`); the banner must not imply speed.

### 6.5 Lines the reference does not have

| Line | Text | Condition |
|---|---|---|
| Context line (always on) | `One customer's own photos. Skin differs from person to person, and so will the result.` | "Own photos" must be true |
| Unretouched line | `Unretouched.` (appended to the context line) | Only if the originals are on file and the displayed images are crops of them, nothing else |
| Connection line | `[First name] received The Polish free from Taurra.` or `[First name] is a friend of the founder.` | Whenever either is true — mandatory then, omitted otherwise |
| Translation line (French storefront) | `Traduit de l'anglais.` | When the French quote is a translation of English words |

### 6.6 CTA

`Shop The Polish` — one of the three primary-CTA labels named in `COMPONENTS.md:7`. On the PDP it
scrolls to the buy box; on the homepage it links to the product. Not "Claim today's offer".

---

## 7. Image spec for the real photos (research task 4)

Guidance for Nadil and the customer, separate from the build. The first three items are requirements;
without them the section should not ship with that pair.

**What the pair must be**

1. **The same person and the same patch of skin**, close enough that skin surface fills most of the
   frame. Texture does not read from a half-body shot at phone width.
2. **A texture pair, not a condition pair.** Choose skin where the difference is dryness, roughness
   or flaky buildup versus smoother surface. If either photo shows breakouts, bumps, redness or
   scarring that then fades, do not use that pair (section 4.3, point 1).
3. **Genuine and unretouched.** No filters, beauty mode, skin smoothing, or editing other than a
   crop. No lotion, oil, tan or wet skin in one photo and not the other — moisturised skin looks
   smoother regardless of the scrubber.

**Fair-comparison conditions** (ASA text for the principle; the checklist is my synthesis — no
clinical photography standard was reached)

4. Same light: same room, same light source and direction, same time of day if daylight. No flash
   in one and not the other.
5. Same distance and angle, same orientation, same background.
6. Same phone and lens (the 1x main camera; no portrait mode, no ultra-wide).
7. If the existing photos do not meet 4-6, say so before the build. A static pair tolerates small
   differences; a slider or toggle does not; a lighting difference rules the pair out for a texture
   claim under any mechanic.

**Files**

8. **Send the original files**, not screenshots and not copies forwarded through a messaging app —
   those are usually recompressed and lose the capture date. AirDrop, email "actual size", or a
   shared album keep it. (General practice, not sourced.)
9. **Orientation and ratio:** portrait. The layout frame is 4:5; a phone's native 3:4 portrait crops
   to 4:5 with about 6% lost from the height. Both photos get the same crop.
10. **Resolution:** at least **1200 × 1500 px after cropping**; 1600 × 2000 px or more preferred.
    Reasoning: the largest rendered photo is about 472 CSS px wide on desktop (two-up in a 960px
    container) and about 380 CSS px on a phone when shown singly; at 3x pixel density that is 1140
    px. An uncropped phone photo (about 3000 × 4000 px) is far above this, which leaves room to
    crop in on the skin.
11. **Shopify limits:** up to 5000 × 5000 px or 25 megapixels, under 20 MB (source in 5.3). A
    48-megapixel phone original must be exported smaller. JPEG or PNG; HEIC is accepted.
12. **Naming:** clean, final file names with no generated suffix — `polish-ba-before.jpg`,
    `polish-ba-after.jpg` (the names are a suggestion). Earlier work in this repo found
    suffixed variants of uploaded file names returning 404.

**Records to keep (not displayed)**

13. The originals with their dates; the customer's written release covering the two photos, the
    exact quote, the name form, where it will appear (site, ads, social), for how long, and how to
    withdraw (PIPEDA, section 4.2); a note of how they got the product.

**Data that should arrive with the photos** — this is the list the build spec will need:
capture date of each photo; body area; which colour of The Polish; how often it was used and with
what (body wash or bar soap); whether anything else changed in their routine; how they got the
product; the name form they consent to; their own words; their own star rating, if they gave one.

---

## 8. Three ranked proposals

The three differ mainly in the **visual mechanic**: A is a static pair, B a tap toggle, C a drag
slider. Shell (band, heading, quote, CTA) and mechanic are separable, and so is the copy: any heading
from 6.1 can sit in any proposal. Each is shown with the pairing that suits it. Nothing here is built.

### 8.0 Decisions shared by all three

- **Two gates before any of this ships.** (1) The photo pair is a texture pair, not a condition pair
  (section 4.3 point 1, section 7 item 2). (2) Light, distance and angle match well enough to be a fair
  comparison (section 5.4). Neither can be judged until the photos are seen. If gate 1 fails, no
  layout below fixes it.
- **Placement (my recommendation, open question):** PDP, between `taurra_orbit_skinreset` and
  `taurra_ritual`. The page then reads: how it lifts dead surface skin → one customer's photos → how
  to use it. **Flag:** `taurra_moneyback` still carries the headline "Cleaner Skin In 30 Days Or Your
  Money Back" (`templates/product.json:1007`, already flagged at `pdp_conversion_audit.md:65`). With a
  before/after pair on the same page, that headline reads closer to "the result shown, in 30 days".
  It should be reworded before this section goes live; that is outside this brief.
- **Markup intent (for the build spec):** heading `<h2>`; each photo a `<figure>` with a real-text
  `<figcaption>` label (never text baked into the image — it must translate for fr-CA); the
  testimonial as `<figure><blockquote>…</blockquote><figcaption>…</figcaption></figure>`.
- **Photo frame:** 4:5 portrait, fixed in CSS with `aspect-ratio` and `object-fit: cover`, explicit
  `width` / `height` on each `<img>`, lazy-loaded (below the fold), radius `rounded.lg` 20px. Both
  photos get the same crop (sections 5.3 and 7).
- **Photo label = a solid chip, not bare text.** `surface` #FBF1E5 text on a `primary` #1F1410 chip,
  16.14:1 whatever the skin tone behind it (section 1.2). `label` token, uppercase, padding 8px
  (`spacing.sm`), radius `rounded.sm` 4px, inset 16px from the bottom-left corner on desktop and 8px
  on mobile — the reference's position. Chip text is `Before` / `After` (L1). Dates do not go in the
  chip: "BEFORE · 12 SEP 2026" does not fit a 186px photo at this type size (my arithmetic), so
  documented dates go in the record line below.
- **Record line under the photos** (the line the reference does not have). `body` token, ink at 78%,
  centred, measure capped at 640px. Assembled from 6.5, each clause only if true:
  `One customer's own photos, taken [12 September] and [10 October 2026]. Unretouched. Skin differs
  from person to person, and so will the result.` If the connection line applies (free product,
  friend or relative), it follows here as its own sentence and is not optional.
- **Alt text pattern** (written after the photos are seen; same vocabulary rules as visible copy):
  `[First name]'s [forearm] before using The Polish, photographed [12 September 2026].` /
  `The same [forearm] after [N] weeks of using The Polish, photographed [10 October 2026].`
- **Heading:** `h1` token = 44px on desktop, `primary` ink. **Mobile size is not in `DESIGN.md`** —
  proposed: the live h2 rule `clamp(28px, 20px + 1.8vw, 40px)` / 1.12
  (`assets/taurra-desert-pages.css:26`), which gives 28px at 412px. Open question.
- **Stroke under one word:** a pseudo-element exactly the width of the word (technique (d),
  `testimonial_spotlight_research.md` §5.2), thickness `max(2px, 0.07em)`, 0.08em below the baseline,
  square ends. Colour **`secondary` #9E7B6E: 3.41:1 on `surface`, 3.12:1 on `neutral`** — passes 3:1
  on either ground with an existing token. Not rose (2.71 / 2.48, fails — section 1.1). Draws in left
  to right, 400ms, ease-out-quart, one 70ms step after the heading lands, once; rendered complete
  under `prefers-reduced-motion`.
- **Quote:** Libre Caslon Display, roman (no italic exists — section 2.3), weight 400, `primary` ink,
  typographic quotation marks, `text-wrap: balance`, measure capped at 640px. **Size is not in
  `DESIGN.md`** — proposed: the live h3 rule `clamp(22px, 18px + 0.8vw, 28px)`
  (`taurra-desert-pages.css:27`) at line-height 1.3. Open question. The words are the customer's,
  chosen by the rules in 6.3; none is drafted here.
- **Attribution:** `label` token, uppercase, ink at 78% (`DESIGN.md:58`). Pattern P1 by default; P2
  when the date is documented. No age, no city, no "Verified".
- **Stars: absent by default.** They appear only if this customer personally gave a rating, and then
  as that rating alone: 16px solid stars, 8px apart, `primary` ink (not gold — 1.71:1 and a second
  accent; not rose), under the attribution, with the text alternative
  `Rated [N] out of 5 by [First name]`. No CSV rating or average appears in this section.
- **CTA:** label `Shop The Polish` (6.6). On the PDP it scrolls to the buy box. **Style — open
  question.** The PDP has a sticky add-to-cart block (`templates/product.json:478`); a rose button
  here would put two `tertiary` actions on one screen, against `DESIGN.md:72` and `COMPONENTS.md:14`.
  Proposed: the Secondary button (`COMPONENTS.md:17` — `surface` ground, 1px `secondary` border, ink
  text) on the PDP, and the Primary only if the section is ever placed on the homepage. I did not
  check the sticky bar's rendered colour.
- **Section ground:** `surface` #FBF1E5 if the neighbouring sections sit on `neutral`, otherwise
  `neutral` — so the section reads as its own block. I did not confirm the neighbours' grounds.
- **Section padding:** 96px desktop / 48px mobile (the two values that satisfy both the 8/16/32 scale
  and Shrine's step-of-3 settings — section 2.4).
- **Section entrance:** fade + 12px rise, once (`COMPONENTS.md:71`); children staggered 70ms in
  reading order, Before photo ahead of After; transform/opacity only; final state under reduced
  motion.
- **Never present:** a day count that is not documented, an age, a customer count, "Verified",
  "results", any word from the "never" column in 4.4, chevrons, a mascot.

---

### 8.1 Proposal A — "The dated pair" (static, TOP PICK)

Two photos side by side at every width, each labelled, with the record line directly beneath. Nothing
to operate.

**Layout, top to bottom**

| # | Element | Spec |
|---|---|---|
| 1 | **Band — present, at the top.** | Full-width strip, ground `primary`, text `surface` (16.14:1), `label` token, uppercase, centred, block padding 16px (`spacing.md`). One line on desktop; below 750px it breaks at the interpunct into two centred lines and the interpunct is dropped. **No chevrons, no rotation, not a link** (section 2.1). Why present: there are two true offers to state, and the guarantee is what turns the heading's invitation into something the reader can act on. Same band as the testimonial spotlight proposal, so it would be built once. |
| 2 | Gap | 96px / 48px (section top padding). |
| 3 | **Heading** | Per 8.0, centred. |
| 4 | Gap | 32px (`spacing.lg`). |
| 5 | **Photo pair — static** | Two 4:5 frames side by side, never stacked. Desktop: 960px container, 16px gutter, **472 × 590px each**. At 412px: 16px side padding, 8px gutter, **186 × 232px each**. Chip on each per 8.0. Not links, no hover state. |
| 6 | Gap | 16px (`spacing.md`). |
| 7 | **Record line** | Per 8.0. |
| 8 | Gap | 32px. |
| 9 | **Quote** | Per 8.0, centred. |
| 10 | Gap | 16px. |
| 11 | **Attribution** (then stars, 8px below, only if the customer rated) | Per 8.0. |
| 12 | Gap | 32px. |
| 13 | **CTA** | Per 8.0, centred. |
| 14 | Bottom padding | 96px / 48px. |

Accessibility: no interactive element except the CTA, so nothing in WCAG 2.1.1, 2.5.7 or 2.5.8 is in
play for the comparison itself. Two images, two alt texts, two text labels.

**Typography assignment**

| Element | Token | Rendered |
|---|---|---|
| Band text | `label` | Inter 11.52px, 0.1em, uppercase, `surface` on `primary` |
| Heading | `h1` | Libre Caslon Display 44px, 400 (mobile: open question) |
| Photo chips | `label` | Inter 11.52px, 0.1em, uppercase, `surface` on `primary` |
| Record line | `body` | Inter 16px / 1.65, ink 78% |
| Quote | none — open question (live h3 rule proposed) | Libre Caslon Display 22-28px, 400, roman |
| Attribution | `label` | Inter 11.52px, 0.1em, uppercase, ink 78% |
| CTA | `button-primary` / Secondary button — open question | per `COMPONENTS.md:8,17` |

Flag carried from the spotlight research: live eyebrows on this site run at 13.6px, larger than the
`label` token. Which wins is Nadil's call; at 11.52px the chip is small on a phone.

**Exact copy**

- Band: `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER` (B1). True per
  `templates/index.json:350,407` and `templates/product.json:628`, `snippets/taurra-buybox.liquid:146`.
  To confirm once against the live returns page (section 2.1).
- Heading: `[Feel] the difference for yourself.` — stroke under "Feel" (H1).
- Chips: `Before` / `After`.
- Record line: as in 8.0, clauses included only when true.
- Quote: the customer's own whole sentence about feel or texture, up to about 25 words (6.3).
- Attribution: `— [First name]` (P1), or `— [First name] [Last initial]., [Month Year]` (P2).
- CTA: `Shop The Polish`.

**Better than the reference — tied to findings**

1. **The claim is one the product can make.** Texture and feel, on the cosmetic side of both the FDA
   and the Ad Standards / Health Canada lines (4.1). The reference's "acne-free" is on the drug side.
2. **The reframe covers the picture, not just the words.** The pair is selected as a texture pair
   (4.3 point 1). A "smoother" caption over a photo of fading breakouts would still be the old claim.
3. **No invented time span.** Plain "Before" / "After" — what every brand in the scan uses (section 3,
   pattern 1) — and real dates only when documented. No "Day 29".
4. **Dated, attributed, unretouched.** No brand in the scan states dates or "unretouched"; only one
   states that the photos are from customers (section 3, pattern 2). The record line does all three
   when true.
5. **It says it is one person.** A lone before/after is read as typical and "results may vary" does
   not cure that (16 CFR 255.2). The record line says whose photos these are and that skin differs;
   the heading invites and does not promise.
6. **Labels are legible on any skin.** Chip 16.14:1. The reference's bare white text measures
   1.42-2.10 on light skin (section 1.2).
7. **The underline's contrast is measured:** 3.41 / 3.12 with `secondary`. Rose would have been
   2.71 / 2.48 and failed (section 1.1). The accent stays unspent, which keeps the single-accent rule
   intact beside the PDP's add-to-cart.
8. **No invented age or identity.** Name form as consented; nothing else.
9. **Stars only if they are hers.** No borrowed 4.8 and no CSV stars beside an unrelated customer's
   photos (section 2.2).
10. **The banner is true and connected to the heading.** Guarantee plus free shipping, stated in the
    templates; no dead chevrons; no "today's offer" (the discount has no end date — 6.4).
11. **Two real images instead of one baked split.** Labels are live text (translatable for fr-CA),
    each photo has its own alt text, the crop is enforced identically by CSS, and the frames reserve
    their space so nothing shifts on load (5.3).
12. **Tolerant of real customer photos.** A static pair is the only mechanic that forgives small
    framing differences (5.1) — and these are existing photos taken without a brief.
13. **Nothing to break.** No JavaScript, no gesture, no keyboard trap, no scroll conflict.

**Weakness, stated plainly.** On a phone each photo is 186px wide. Fine texture may not read at that
size. The mitigation is in the crop (section 7 item 1: skin fills the frame), and the test is a
mockup with the real photos at 412px. If the difference is not visible there, use B's toggle below
750px and keep the pair on desktop — at the cost of building and checking two mechanics.

**Shrine Pro flags for the build spec**

- New `taurra-*` section; not Shrine's `comparison-slider` and not a badge block (chips are plain
  positioned elements in the section's own markup).
- Ink band and `surface` ground need the `custom-solid` scheme path, or scheme tokens override them.
- Padding settings are `range` step 3 and are multiplied by 0.75 on mobile in the existing Taurra
  sections: 96 × 0.75 = 72, so a separate mobile setting is needed to land on 48.
- Schema and block names ≤ 25 characters ("Before and after" = 16; "Before photo", "After photo").
- Two `image_picker` settings; `image_tag` with explicit width/height and a `sizes` value matching
  the layout (about 472px on desktop, half the viewport minus 20px on mobile). Source widths up to
  about 1500px — Shrine's own slider caps at 1000px, under the 1140px a 3x phone needs (section 7).
- `DESIGN.md` rem values written as px (root font-size is 62.5%).
- The heading span lock (`taurra-desert-pages.css:29`) does not affect a pseudo-element stroke.
- Every string needs a French value; a translated quote carries the translation line (6.5).

---

### 8.2 Proposal B — "Tap to compare" (toggle)

One photo frame at full size, with a two-option control that switches it between Before and After.
Built for the phone, where A's photos are small.

**Layout**

Desktop (990px and up): two columns in the 960px container, 32px gutter (`spacing.lg`), 464px each,
vertically centred. Photo and control on the left, copy on the right, left-aligned. Mobile: one
column, in the order below, centred.

| # | Element | Spec |
|---|---|---|
| 1 | **Band — absent.** | Why: a two-column layout has no natural seat for a full-width strip, and placed mid-PDP the strip would repeat the buy-box guarantee line and sit two sections above `taurra_moneyback`. The same true facts appear instead as one quiet line under the CTA (row 10). |
| 2 | Top padding | 96px / 48px. |
| 3 | **Heading** | Per 8.0. Left-aligned in the copy column on desktop; centred above the photo on mobile. |
| 4 | **Photo frame — toggle** | One 4:5 frame: **464 × 580px** desktop, **380 × 475px** at 412px. Both images are in the page, stacked in the same frame; the selected one is shown. Switch is a 250ms crossfade (opacity only — the house value for image changes, `COMPONENTS.md:37`); instant under reduced motion. The chip (per 8.0) names the photo currently shown. Opens on **Before**. |
| 5 | Gap | 16px. |
| 6 | **Control** | A two-option segmented control, `Before` / `After`, directly under the photo — not on it, so no control has to contrast against skin. Reuse the live sliding-thumb control from `sections/taurra-versus.liquid:520-567` as shipped (`role="tablist"`, `role="tab"`, `aria-selected`, `role="tabpanel"`; styles from line 96, script from line 712), not a new design. Each option at least 44px tall (`COMPONENTS.md:83`); focus ring per `COMPONENTS.md:82`. |
| 7 | **Record line** | Per 8.0. Under the heading in the copy column on desktop; under the control on mobile. |
| 8 | **Quote**, then **attribution** (16px apart; stars only if the customer rated) | Per 8.0. 32px above the quote. |
| 9 | **CTA** | Per 8.0. 32px above. |
| 10 | **Offer line** | `body` token, ink 78%, 8px (`spacing.sm`) under the CTA. |
| 11 | Bottom padding | 96px / 48px. |

Accessibility: a single tap or click switches the photo, so WCAG 2.5.7 is met by construction; the
tab pattern gives arrow-key movement between the two options and a selected state that screen readers
announce. Both images carry alt text. The control never relies on colour alone: thumb position, the
chip on the photo and `aria-selected` all say which photo is showing. (The ARIA tabs pattern page,
https://www.w3.org/WAI/ARIA/apg/patterns/tabs/, was not fetched in this session; the claim rests on
the pattern already live in `taurra-versus`.)

**Typography assignment**

| Element | Token | Rendered |
|---|---|---|
| Heading | `h1` | Libre Caslon Display 44px, 400 (mobile: open question) |
| Photo chip | `label` | Inter 11.52px, 0.1em, uppercase, `surface` on `primary` |
| Control labels | none stated here — inherit the live `taurra-versus` control | as shipped |
| Record line, offer line | `body` | Inter 16px / 1.65, ink 78% |
| Quote | none — open question (live h3 rule proposed) | Libre Caslon Display 22-28px, 400, roman |
| Attribution | `label` | Inter 11.52px, 0.1em, uppercase, ink 78% |

**Exact copy**

- Band: none.
- Heading: `Same skin, [smoother].` — stroke under "smoother" (H2). This heading makes a claim about
  the person shown, so the record line must be the next thing the eye meets.
- Control and chip: `Before` / `After`. Control's accessible name: `Choose which photo to show`.
- Record line: as in 8.0.
- Quote and attribution: as in A.
- CTA: `Shop The Polish`.
- Offer line: `30-day money-back guarantee. Free shipping on every order.` (same sources as B1.)

**Better than the reference — tied to findings**

1. Items 1-9 of Proposal A apply unchanged (honest claim, photo selection, no invented day count,
   record line, measured chip and underline contrast, no invented age, stars only if hers).
2. **The photo is twice as wide on a phone:** 380px against the 186px of a split image — about four
   times the area. For a texture claim, size is what makes the difference visible.
3. **Accessible by construction.** One tap; no drag; a control pattern that is already live and
   tested on this PDP (5.1).
4. **The control is never on the photo,** so the skin-tone contrast problem (section 1.2) does not
   arise for it.
5. **No false urgency and no borrowed superlative:** the offer is a plain sentence.

**Weaknesses, stated plainly.**

- The two photos are never seen together. A reader who does not tap sees only "Before" under a
  heading that says "smoother". (My reasoning; no usability data on this pattern was found — 5.)
- Flipping in place exposes framing differences as a jump (5.1). It needs a better-matched pair
  than A does.
- It needs JavaScript; without it both photos must fall back to showing one under the other.

**Shrine Pro flags for the build spec**

- All of A's flags except the band's scheme note.
- The `taurra-versus` control is scoped to that section's class prefix; the build spec must say
  whether it is copied into the new section or lifted into a shared snippet. Copying is the smaller
  change.
- Both images must reserve the one frame (same `aspect-ratio`), and the hidden image must still be
  fetched before the first tap, or the switch shows an empty frame.
- `sizes`: about 464px on desktop, viewport minus 32px on mobile.

---

### 8.3 Proposal C — "Drag to reveal" (slider)

Proposal A's shell with the pair replaced by one frame and a wipe handle. The most engaging of the
three and the most demanding — of the build, and of the photos.

**Layout:** identical to Proposal A (band present at the top, same reason; same heading, record
line, quote, attribution, CTA, gaps and padding) except row 5:

| Element | Spec |
|---|---|
| **Photo frame — slider** | One centred 4:5 frame: **472 × 590px** desktop, **380 × 475px** at 412px. The After photo fills the frame; the Before photo sits on top, clipped at the handle position. Opens at 50%. |
| Control | A native `<input type="range" min="0" max="100" value="50">` laid over the frame — the primitive Shrine's own section uses (section 2.4), which supplies the slider role, arrow / Home / End keys and value for free (5.2). It gets what Shrine's lacks: an accessible name and a meaningful `aria-valuetext`. |
| Handle | 44px circle (`COMPONENTS.md:83`), **two-tone**: `surface` fill with a 2px `primary` ring, on a divider line that is 2px `primary` with 1px `surface` either side. One of the two tones always clears 3:1 against the photo (section 1.2). Not rose. |
| Chips | `Before` bottom-left, `After` bottom-right, each belonging to its own photo layer, so a chip is wiped away with its photo and never labels the wrong one. |
| Non-drag use | Tapping or clicking anywhere on the frame moves the handle there (WCAG 2.5.7). |
| Scrolling | `touch-action: pan-y` on the control so a vertical swipe scrolls the page (5.2). |
| Hint | One `label`-token line 8px under the frame, ink 78%. **No auto-sweep** (`COMPONENTS.md:4,43`). |
| Focus | Visible ring on the handle. **Flag:** the house ring is 2px ink (`COMPONENTS.md:82`), which measures 1.34-2.55 on deep skin; over a photo it needs a `surface` outer ring as well. A small departure from the component law — open question. |

Motion: none of its own. The handle follows the pointer directly; there is nothing to disable under
reduced motion.

**Typography assignment:** as Proposal A, plus the hint line (`label` token, ink 78%).

**Exact copy**

- Band, heading (H1, stroke under "Feel"), chips, record line, quote, attribution, CTA: as A.
- Hint: `Drag or tap the photo to compare`.
- Control's accessible name: `Compare the before and after photos`.
- `aria-valuetext`, updated as the handle moves: `[N] percent before, [100 − N] percent after`.

**Better than the reference — tied to findings**

1. Items 1-10 of Proposal A apply unchanged.
2. **An accessible slider, where the usual one is drag-only.** Keyboard, tap-to-position, a labelled
   control and a 44px target (5.2). The slider that ships with this theme has no accessible name
   (section 2.4).
3. **A handle that is visible on any skin tone** — measured, two-tone (section 1.2).
4. **No animated hint** competing for attention; a plain instruction instead.
5. **Full-width photo on a phone** (380px), as in B.

**Weaknesses, stated plainly.**

- **It depends on photos we have not seen.** The wipe line exposes every difference in framing
  (5.1). Two customer photos taken weeks apart without a brief are unlikely to line up; if they do
  not, the slider makes the comparison look worse, and less fair, than a static pair.
- At 50% the reader sees half of each photo — two different halves of the skin, not the same area
  twice. The comparison only works once they drag.
- No brand in the scan was confirmed to use one (weak evidence — the fetcher could not see
  interactivity), and no usability study of comparison sliders was found (5).
- Most JavaScript, most states to check, and a no-JS fallback is needed (A's static pair).

**Shrine Pro flags for the build spec**

- All of A's flags.
- **Decide the build path deliberately:** a new `taurra-*` section (recommended) or an edit to
  vendored `sections/comparison-slider.liquid`. Editing Shrine's file puts its existing theme-check
  offenses in a file we touched, and its 1000px image cap and `<h3>` labels would need changing too.
- Keyboard step: one arrow press moves a native range by 1 of 100, which is slow; whether to handle
  arrows as 5-point steps is a build decision (it adds script).
- Tap-to-position is the native behaviour of a range input in the browsers I know of, but I did not
  test it; the build must verify it on iOS Safari and Chrome for Android.
- `sizes`: about 472px on desktop, viewport minus 32px on mobile.

---

### 8.4 Side by side

| | A — dated pair | B — tap to compare | C — drag to reveal |
|---|---|---|---|
| Mechanic | Static, two-up | Toggle | Slider |
| Band | Present, top | Absent (offer line under CTA) | Present, top |
| Heading | Feel the difference for yourself. | Same skin, smoother. | Feel the difference for yourself. |
| Photo width, desktop / 412px | 472 / 186px | 464 / 380px | 472 / 380px |
| Both photos visible without acting | Yes | No | Half of each |
| JavaScript | None | Small, pattern already live | Most |
| Works with loosely matched photos | Yes | Partly | No |
| Accessibility work | None beyond alt text | Low (reused tabs) | Highest (slider, handle, focus on photo) |
| New component-law questions | Chip, band | Chip | Chip, band, handle, focus ring on photo |
| Build and QA effort (my estimate) | Lowest | Middle | Highest |

---

## 9. Recommendation

Build **Proposal A, the static dated pair.** The deciding fact is that the photos already exist and
were taken by a customer without a brief: a static pair is the only mechanic that tolerates small
differences in framing, it shows both states at once with nothing to operate, it needs no
JavaScript, and it is what every brand in the scan does. What makes it better than the reference is
not the mechanic but what surrounds it — a texture claim the product can make, plain "Before" /
"After" with real dates only if documented, a record line saying these are one customer's own
unretouched photos, labels and an underline whose contrast was measured, and a banner that states a
true offer. Its one real weakness is photo size on a phone (186px); test that in a mockup with the
real photos at 412px, and if the texture does not read, use B's toggle below 750px while keeping the
pair on desktop. Hold the slider (C) unless the photos turn out to be closely matched in framing and
Nadil wants the interaction for its own sake. None of this should be specced for build until the two
gates in 8.0 are passed: the pair shows texture, not a skin condition, and the two shots are a fair
comparison.

---

## 10. Open questions for Nadil

**Must be answered before a build spec**

1. **What data comes with the real photos?** Capture date of each (documented how?); body area;
   which colour of The Polish; how often and with what it was used; whether anything else in the
   routine changed; the name form the customer consents to; whether an age was offered (my
   recommendation: leave it out either way); their own words; their own star rating, if any;
   whether the original files are available, unedited.
2. **What do the photos actually show?** If either one shows breakouts, bumps, redness or scarring,
   the pair makes a skin-condition claim whatever the caption says (4.3). Can I see them before
   anything is specced?
3. **Are the two shots a fair comparison** — same light, distance, angle, no lotion or wet skin in
   one only (section 7)? This also decides the mechanic.
4. **Static, toggle or slider?** Recommendation: static (A), with B's toggle on mobile as the
   fallback if texture does not read at 186px. Confirm, or choose otherwise.
5. **Banner claim.** Is `30-DAY MONEY-BACK GUARANTEE · FREE SHIPPING ON EVERY ORDER` approved, and
   does the live returns page say 30 days in those terms? (Not in the repo; not checked.) Or no band
   at all, as in B?
6. **How did this customer get the product?** A taurra.store order, a free unit, an earlier listing,
   or a friend or relative? This decides whether a connection line is mandatory (16 CFR 255.5) and
   whether "Verified" could ever apply. Until answered: no "Verified", and assume a connection line
   may be needed.
7. **Written permission.** Is there, or can there be, a written release covering the two photos, the
   exact quote, the name form, where it appears and how to withdraw (Competition Act s. 74.02,
   PIPEDA)?
8. **Is the photographed customer one of the 12 CSV reviewers?** On the repo evidence, no (section
   2.2). If yes, say which, and their CSV rating becomes usable as their own.

**Design-law gaps (flagged, not invented)**

9. Quote type size — nothing between `body` 16px and `h1` 44px. Accept the live h3 rule
   (22-28px, line-height 1.3)?
10. Mobile heading size — accept the live h2 rule (28px at 412px)?
11. `label` at 11.52px or the live 13.6px eyebrow size, for chips, band and attribution?
12. Photo-label chip (`surface` on `primary`, `rounded.sm`, 8px padding) and the ink band — neither
    is in `COMPONENTS.md`. Approve as specified, and add to the file?
13. Underline in `secondary` #9E7B6E (passes 3:1) rather than rose (fails) — confirm. #C86848 is
    live but is not a token; not used here.
14. Stars in ink rather than the site's gold, if stars appear at all — confirm.
15. CTA style on the PDP: Secondary button, to avoid a second rose action beside the sticky
    add-to-cart — confirm. And which file is right about primary-button text colour:
    `DESIGN.md:59` (ink, 5.95:1) or `COMPONENTS.md:8` (#FBF1E5, 2.71:1, fails)?
16. If C is ever chosen: two-tone handle and a two-tone focus ring on the photo, departing from the
    single ink ring in `COMPONENTS.md:82` — approve?

**Placement and neighbours**

17. Where does the section go? Recommendation: PDP, between `taurra_orbit_skinreset` and
    `taurra_ritual`. Homepage as well?
18. `taurra_moneyback` headline "Cleaner Skin In 30 Days Or Your Money Back" — reword before this
    section ships? Beside a before/after pair it reads as a promised result.
19. Is the testimonial spotlight section also being built? If so, the two share the band and the
    underlined heading, and should not both carry the same band on one page.
20. French storefront: who translates the quote, and does the customer approve the French wording?

**Not verified in this research**

21. The Ad Standards / Health Canada table columns were inferred from extracted PDF text, and the
    2020 PDF may have been superseded (4.1). Worth one check by eye before relying on it.
22. The reference's "Day 1 / Day 29" landing page could not be reached; the scan reached only four
    pages directly and several brand sites refused the fetcher (section 3).
23. No usability study of comparison sliders or toggles was found (section 5); the ranking of
    mechanics rests on accessibility standards, the scan and my reasoning.
24. Not rendered: every pixel size in section 8 is arithmetic, not a measured mockup.
