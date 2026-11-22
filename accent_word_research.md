# Accent colour on one headline word — research report

Status: COMPLETE. Sections 0-8 written incrementally as each research track landed.
Date: 2026-11-17. Research only — no Liquid/CSS/JS written, no theme files touched, no theme check
run, nothing committed. Four tracks run as parallel sonnet subagents (competitor scan, WCAG contrast,
candidate headlines, single-accent rules); this file has a single writer. The contrast numbers, the
live-page measurements and the key quotes were re-checked by the writer before being written down.

Scope: ONLY the narrow technique "rose on one key word inside one headline", inside the existing
Desert Rose palette. The question of adopting a loud three-colour system is closed and not revisited.

## Summary — six findings that shape the proposals

1. **The technique is already live, twice, on the PDP** — in a darker rose (#C86848) that is not a
   `DESIGN.md` token. One instance colours and enlarges "5K+", a customer count the repo's own audit
   shows to be false. Section 0.
2. **Token rose #D97B5A fails as headline text on every light ground:** 2.48:1 on sandstone, 2.71:1 on
   surface. The rule that applies to these headline sizes is the 3:1 large-text minimum, and rose
   misses that too. No exemption applies. Section 1.
3. **Rose passes only on ink (5.95:1), and no headline on the site sits on ink.** Inside the brief's
   constraints there is no compliant place for a rose word. Section 1.6.
4. **"One coloured word, sparingly" was not found on any premium site that loaded.** Premium brands
   mark a word with an italic, which Libre Caslon Display does not have. Loud brands colour phrases,
   prices and stats, several times a page. Section 2.
5. **Clean candidates exist, but not on the PDP.** A rose sticky add-to-cart bar is on screen with
   every PDP headline. The cleanest site is "Three steps. Every shower." on the homepage. Section 3.
6. **A rose word beside a rose CTA breaks the meaning of the rule, not the count.** `DESIGN.md:60`
   makes rose mean "interactive"; Apple's guidelines call the same colour on non-interactive text
   "confusing". Section 4.

**Top pick: Proposal A, "Judge the one that is live; add nothing"** (section 5.1). Recommendation in
section 6; open questions, including the sign-off on changing a locked brand rule, in section 7.

---

## 0. Finding that changes the premise — the technique is already live, twice, on the PDP

The brief treats a coloured headline word as something Taurra does not do today. That is true of
`DESIGN.md` and `COMPONENTS.md`, but not of the live store. Checked directly in this session against
`https://taurra.store/products/silicone-body-scrubber-taurra` (HTTP 200, fetched 2026-11-17):

| # | Section (PDP order) | Live headline | What is coloured | Colour | Since |
|---|---|---|---|---|---|
| 1 | `taurra_video_stories` — 2nd section, directly under the buy box | "5K+ happy customers. Watch it in real hands." | "5K+" (also enlarged to 1.4em) and the whole second sentence "Watch it in real hands." | #C86848 | 2026-11-14 |
| 2 | `taurra_face_reviews` — last section | "Switched from a loofah and I'm never going back." | "never going back" | #C86848 | 2026-11-15 |

Sources: `templates/product.json:1458-1459` and `:1076-1077` (copy);
`sections/taurra-video-stories.liquid:16-18,56-67,338-344` and
`sections/taurra-face-reviews.liquid:55,102-105,596-599` (mechanism); live HTML contains
`<span class="tvid__stat">5K+</span>` and `<span class="tcs__hl">never going back</span>`.

Four things follow, and they shape everything below:

1. **The colour in use is not a Desert Rose token.** #C86848 is a darker rose introduced in section
   CSS because the token rose fails contrast (the code comment at `taurra-video-stories.liquid:16-17`
   says so). `DESIGN.md` defines no such colour. The brief for this research forbids new colours, so
   the two live instances are already outside the brief's own boundary.
2. **The store-wide rule forbids it and the sections override it.**
   `assets/taurra-desert-pages.css:29` locks every `span/em/strong` inside `h1-h3` to ink with
   `!important`. Both sections beat that lock on purpose with an ID-scoped selector. So the system has
   a written lock and two deliberate exceptions, with no record in `DESIGN.md` of the exception.
3. **The exact honesty risk the brief names is live.** "5K+ happy customers" is the brief's own
   example of an unverifiable claim that colour would make worse. It is on the PDP now, coloured and
   40% larger than the rest of the line, directly under the buy box. The repo's earlier research
   (`testimonial_spotlight_research.md:17-19`) records that this figure is contradicted by an
   API-verified audit (one order in total, 2026-10-27). This is a claims problem first and a colour
   problem second; it is raised in the open questions, and no proposal below builds on that headline.
4. **A "controlled" pilot is not controlled while these two exist.** Any new coloured word would be
   the third on the PDP, so it could not be read as a clean test. The proposals account for this.

---

## 1. Contrast — rose as text, the real math (brief point 1)

### 1.1 Formula and worked values

WCAG 2.x relative luminance: for each sRGB channel `c = value / 255`; linear value is `c / 12.92` if
`c <= 0.04045`, otherwise `((c + 0.055) / 1.055) ^ 2.4`; then `L = 0.2126 R + 0.7152 G + 0.0722 B`.
Contrast ratio is `(L1 + 0.05) / (L2 + 0.05)`, lighter colour first.
Sources: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance and
https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio. Same method as
`testimonial_spotlight_research.md` section 1, and the house figures reproduce (`DESIGN.md:59`
ink-on-rose 5.95:1; `DESIGN.md:58` secondary-on-sand 3.12:1).

Rose #D97B5A, step by step:

| Channel | 8-bit | / 255 | Linear |
|---|---|---|---|
| R | 217 | 0.8510 | 0.6939 |
| G | 123 | 0.4824 | 0.1981 |
| B | 90 | 0.3529 | 0.1022 |

`L(rose) = 0.2126 x 0.6939 + 0.7152 x 0.1981 + 0.0722 x 0.1022 = 0.2966`

Backgrounds: `L(sandstone #F5E6D8) = 0.8096`, `L(surface #FBF1E5) = 0.8908`,
`L(ink #1F1410) = 0.0083`.

- Rose on sandstone: `(0.8096 + 0.05) / (0.2966 + 0.05) = 0.8596 / 0.3466 = 2.48`
- Rose on surface: `(0.8908 + 0.05) / 0.3466 = 2.71`
- Rose on ink: `0.3466 / (0.0083 + 0.05) = 5.95`

### 1.2 Matrix — text colour against every ground a headline sits on

| Text colour | sandstone #F5E6D8 (`neutral`) | surface #FBF1E5 | #FAF7F2 (live scheme `background-1`, not a token) | white #FFFFFF | ink #1F1410 |
|---|---|---|---|---|---|
| **rose #D97B5A (`tertiary`)** | **2.48 — fails 3:1 and 4.5:1** | **2.71 — fails 3:1 and 4.5:1** | **2.84 — fails both** | 3.03 — passes 3:1 by 0.03, fails 4.5:1 | **5.95 — passes 4.5:1** |
| #C86848 (live, not a token) | 3.11 — passes 3:1 only | 3.40 — passes 3:1 only | 3.55 — passes 3:1 only | 3.80 | 4.74 |
| taupe #9E7B6E (`secondary`) | 3.12 — passes 3:1 only | 3.41 — passes 3:1 only | 3.57 | 3.81 | 4.73 |
| ink #1F1410 (`primary`) | 14.75 | 16.14 | 16.86 | 18.01 | — |

**Answer to the brief's question: no. Token rose as text does not clear 4.5:1 on sandstone or on
surface, and it does not clear the 3:1 large-text minimum either.** To reach 3:1 on sandstone a colour
needs `L <= 0.2365`; rose is 0.2966. To reach 4.5:1 it needs `L <= 0.1410`. The only Desert Rose
ground on which token rose passes as text is ink (5.95:1, which clears even the 4.5:1 normal-text
minimum).

### 1.3 Which WCAG rule applies to large display type

**SC 1.4.3 Contrast (Minimum), Level AA** (https://www.w3.org/TR/WCAG22/#contrast-minimum): "The
visual presentation of text and images of text has a contrast ratio of at least 4.5:1, except for the
following: Large Text: Large-scale text and images of large-scale text have a contrast ratio of at
least 3:1; Incidental: Text or images of text that are part of an inactive user interface component,
that are pure decoration, that are not visible to anyone, or that are part of a picture that contains
significant other visual content, have no contrast requirement. Logotypes: Text that is part of a
logo or brand name has no contrast requirement."

**Large scale** (https://www.w3.org/TR/WCAG22/#dfn-large-scale) is "at least 18 point or 14 point
bold". The Understanding document
(https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) gives the CSS mapping:
"1pt = 1.333px, therefore 14pt and 18pt are equivalent to approximately 18.5px and 24px".

So yes, there is a 3:1 large-text threshold, and yes, it is the one that applies here — with one
condition. Libre Caslon Display is loaded in a single weight (Regular 400, forced by
`font-weight: 400 !important` at `assets/taurra-desert-pages.css:23,29`), so the "14pt bold" route is
closed. A Taurra headline is large text only when it renders at 24px or more.

Rendered sizes, measured on the live site in this session (headless Chrome, 412px and 1440px wide):

| Headline | 412px | 1440px | Large text |
|---|---|---|---|
| PDP and homepage section headlines (problem, orbit, ritual, moneyback, shades, FAQ title) | 30px | 44px | yes |
| "In the shower, every day" (UGC marquee) | 28px | 40px | yes |
| "Everything in your shower, versus The Polish." | 32.96px | 46px | yes |
| Customer-reviews quote headline | 30px | 48px | yes |
| "Talk to a human." (contact H1) | 40px | 63.44px | yes |
| Video-stories headline "5K+ happy customers. Watch it in real hands." | 24.72px ("5K+" at 34.6px) | 38px ("5K+" at 53.2px) | yes, by 0.72px on mobile |
| Accordion titles inside the buy box and homepage FAQ questions | 15.6px | 15.6px | **no — 4.5:1 applies** |

**Result against the rule that actually applies (3:1):** token rose still fails on every light ground
— 2.48 (sandstone), 2.71 (surface), 2.84 (#FAF7F2). "Large text" lowers the bar; it does not lower it
far enough.

**No exemption rescues it.**

- *Pure decoration* does not apply. The W3C definition: "serving only an aesthetic purpose, providing
  no information… Text is only purely decorative if the words can be rearranged or substituted without
  changing their purpose." A word inside a headline sentence carries meaning. This is the difference
  from the underline in the testimonial research: a stroke could argue decoration; letters cannot.
- *Brand guidelines* are explicitly not an excuse. The Understanding document: "text that has
  insufficient contrast due to corporate identity or brand guidelines is not exempted".
- *Logotype* does not apply; the word is not the brand name.
- *No rounding.* The Understanding document: "4.499:1 would not meet the 4.5:1 threshold". 2.48 is not
  "nearly 3".

**Thin strokes — advisory, but it points the wrong way for us.** Note 1 on the large-scale definition:
"Fonts with extraordinarily thin strokes or unusual features… are harder to read, especially at lower
contrast levels." The Understanding document adds that such fonts may render "with a much fainter
color" and that authors "are encouraged to choose a font with stronger/thicker lines, or to aim for a
foreground/background color combination that exceeds the minimum". There is no normative penalty, but
Libre Caslon Display is a hairline display serif. A colour that only just reaches 3:1 is exactly the
case the note warns about.

### 1.4 How far off is rose, and what already passes

For information only — the brief forbids new colours, so nothing here is a recommendation.

| To reach | on sandstone | on surface |
|---|---|---|
| 3:1 | luminance <= 0.2365 (rose is 0.2966); same-hue example #D3653F | <= 0.2636; example #D66F4C |
| 4.5:1 | luminance <= 0.1410; same-hue example #AD4B28 | <= 0.1591; example #B74F2A |

Two colours already in the repo sit just past the 3:1 line, with near-identical luminance:

- **#C86848** — the non-token "text rose" already live in two sections: 3.11 on sandstone, 3.40 on
  surface, 3.55 on #FAF7F2. Large text only. Margin over 3:1 on sandstone is 0.11.
- **Taupe #9E7B6E** — a real token (`secondary`): 3.12 on sandstone, 3.41 on surface. `DESIGN.md:58`
  already permits it for "text of 24px and larger only". It is the only non-ink colour the law
  currently allows on a headline word, and it spends no accent.

Supplementary, non-normative: APCA (formula 0.0.98G, implemented by the contrast track and checked
against the reference JS) gives rose on sandstone Lc 43.3, rose on surface Lc 49.2, rose on ink
Lc -44.0, ink on sandstone Lc 91.3. APCA's size and weight lookup table was not consulted, so no
pass or fail is claimed from these — but note that rose on ink scores about the same magnitude as
rose on sandstone, so the WCAG "pass" on ink should not be read as comfortable.

### 1.5 Where rose is already text on a light ground today

- `sections/taurra-versus.liquid:273-276` — the score numeral on the "us" card is token rose
  #D97B5A at 54px. Measured live: "7", 54px, on #FBF1E5. **2.71:1 — fails 3:1.** This is an existing
  instance of exactly the failure this section describes.
- The two headline instances in section 0, in #C86848 (pass 3:1, large text only).
- CTA labels on rose fills are ink (5.95:1), per `DESIGN.md:59`. `COMPONENTS.md:8` still says
  "text #FBF1E5" (2.71:1) — the two brand files disagree; the code follows `DESIGN.md`.
- Rose also appears as non-text decoration: details inside the animated icons (stats bar, trust bar,
  ritual, homepage reasons), the active-step ring in the orbit sections, and a 3px progress bar in
  video stories. So "rose is CTAs and links only" describes the written rule, not the live page.

### 1.6 Bottom line for contrast

1. Token rose #D97B5A cannot be a headline word on sandstone, surface or #FAF7F2. It fails the 3:1
   large-text minimum on all three, and no exemption applies.
2. It passes on ink (5.95:1). **No headline on the live site sits on ink** — Desert Rose converted the
   one ink band to a light band on purpose (`assets/taurra-desert.css:96-98`, under the heading
   "Accent discipline: demote every non-CTA colour"). The only ink surface is the homepage ticker,
   which has no headline.
3. So inside the brief's constraints (token colours only, existing headlines, existing grounds) there
   is **no compliant place to put a rose word.** Every route needs one of: a second rose (#C86848), an
   ink band that does not exist, or taupe instead of rose.

---

## 2. Competitor pattern scan (brief point 2)

Method: live pages loaded in headless Chrome on 2026-11-17; for every `h1`/`h2` the computed style of
each child element was compared with its parent heading. Every row is from computed CSS on a loaded
page unless marked otherwise. Desktop width only; hover, scroll states and mobile were not checked.

### 2.1 Loud-colour brands

| Brand, URL | Headline | Coloured part | Colour | Word type | Size vs rest | Frequency / CTA |
|---|---|---|---|---|---|---|
| Grüns — https://gruns.co/ | "We made daily nutrition, like, ridiculously easy." (white on a dark section) | "ridiculously easy." | #FFCC2F yellow, plain | Emotional phrase, end of line | Same (64px) | Several sections on the page do it. "Shop Now" buttons in the first viewport are the same yellow and green. |
| Grüns — same page | "Starting at just $49.99." and "1 MILLION MEMBERS." inside larger statement blocks | The whole line | #007E40 green, plain | Price; customer-count stat | 56px and 88px — the stat is the biggest type in its block | Same page, additional instances. |
| Grüns — https://gruns.co/products/grinch-cherry-lime | "Going Fast. No Restocks Planned." | The entire headline | #00572C green, plain | Urgency phrase | Same (56px) | "Start Now" button is the same green. |
| Grovo+ — https://grovoplus.com/ | "Your routine, timed to you." (white on dark) | "timed to you." | Gradient text, #F7891E to #E0453A | Benefit phrase | Same (68px) | Three headings on the page carry colour or emphasis. |
| Grovo+ — same page | "Black Friday Starts Nov 20. Up to 35% Off + a Free Pouch." (H1) | "Up to 35% Off + a Free Pouch." | #FF7F00 orange, plain | Offer with a number | Same (52px) | "Shop Now" button is white, not the accent. |
| Magic Spoon — https://magicspoon.com/ | "See what our customers are saying"; "Happiness 100% Guaranteed" | "our customers"; "100% Guaranteed" | Outlined (transparent-fill) letters, not a hue | Phrase; guarantee stat | Same (72px / 60px) | Two headlines on one page. |

The lead in the brief — Grüns colouring "21 vitamins and minerals" green mid-headline — **was not
confirmed.** The homepage HTML contains "60+ ingredients. 20+ vitamins and minerals. One convenient
pack." but it was not found as a coloured headline span on the pages loaded (homepage, one seasonal
product page; the main product page was checked for the string only). It may be on a landing page or
ad that was not reached. Olipop, Poppi, Liquid Death and Obvi were loaded and showed no coloured
headline words; AG1 blocked the request.

### 2.2 Premium-minimal brands

**A single accent-coloured word in a neutral headline was not found on any premium site that could be
loaded.** That is the finding. The brief asked for three examples; there are none to report.

Loaded, no coloured headline word: Necessaire, Glossier, Byredo, Le Labo, Parachute, Brooklinen,
Lemme, Ritual (homepage), Harry's (navigation headings only), and five Apple product pages (the only
colour seen was a small orange "New" badge). Could not be loaded, so not evidence either way: Aesop,
Hims, Hers, Whoop, Seed, Typology, Billie, Maude, Flamingo, Open Spaces, Salt & Stone. The rarity
finding rests on the nine brands that loaded.

Nearest things to it:

| Brand, URL | Headline | Differentiated part | Treatment |
|---|---|---|---|
| Oura — https://ouraring.com/product/rings | "Thoughtfully crafted, deeply insightful" | "insightful" | Italic serif with a neutral-to-neutral gradient fill starting at #1E2427. One word, same 80px. Not a brand accent. |
| Linear — https://linear.app | "A new species of product tool. Purpose-built…" | First sentence | Brightness only: #F7F8F8 against #8A8F98. No hue. |

### 2.3 What premium brands do instead — one italic word, same ink

| Brand, URL | Headline | Emphasised | Treatment |
|---|---|---|---|
| Oura — https://ouraring.com/product/rings | "Designed to understand you"; "Smart Sensing for the full picture"; "Incredible comfort for 24/7 wear" | "you"; "full picture"; "comfort" | Italic serif, same ink, same 80px. Every H2 on the page. |
| Huel — https://huel.com | "Food to fuel your goals"; "Shop your way"; "Why Huel works" | "fuel"; "your"; "works" | Italic serif, same ink, same size. Six or more H2s. |
| Loftie — https://loftie.com | "Put the phone down. We've got the rest." | Second sentence | Italic serif, same ink, about 70px against 66px. |
| Ritual — https://ritual.com | "For Skeptics, By Skeptics"; "Black Friday Sale Starts Now" | "By Skeptics"; "Now" | Italic serif, same colour, same 48px. |

### 2.4 What is different about how the two groups do it

| | Loud (Grüns, Grovo+) | Premium (Oura, Huel, Loftie, Ritual) |
|---|---|---|
| Carrier of emphasis | Hue — saturated yellow, green, orange; gradients on Grovo+ | Typeface — roman to italic serif. Ink and size unchanged. |
| How much is marked | A two-to-four word tail, or the entire line | Usually one word |
| What kind of word | Offer, price, stat, urgency ("35% Off", "$49.99", "1 MILLION MEMBERS", "Going Fast") | Benefit or feeling ("you", "comfort", "works", "insightful") |
| Size | Same, or the stat is the largest type in the block | Same |
| Frequency | Several headlines per page | Every section headline — a house rule, not a one-off |
| Same colour as the CTA | Yes on Grüns | Not applicable — there is no colour |

Three things follow for Taurra:

1. **"One coloured word, sparingly" is not a premium pattern that the loud brands overuse. It was
   found on neither side.** Loud brands colour phrases and numbers, often; premium brands change the
   typeface, not the colour. The narrow technique as the brief frames it would be Taurra's own
   invention, not a borrowed convention.
2. **The premium route is closed to Taurra by its typeface.** Libre Caslon Display has no italic
   (`testimonial_spotlight_research.md` section 5.5), and the theme forces `font-style: normal` inside
   headings. So the only ways Taurra can mark a word are hue (rose) or tone (taupe).
3. **The live video-stories headline is the loud pattern, not the narrow one.** "5K+" is a customer
   stat, coloured, and enlarged to 1.4x — the same construction as Grüns' "1 MILLION MEMBERS."
   This is the system the closed decision said not to adopt, already on the PDP in miniature.

---

## 3. Candidate headlines already in the repo (brief point 3)

All copy below is quoted from the template files; none is new. Grounds, sizes and neighbouring rose
elements were measured on the live site in this session at 412x915 and 1440x900, not inferred.

### 3.1 What constrains the choice

- **The PDP has no clean site.** A rose sticky add-to-cart bar ("ADD TO CART · $24.99") is on screen
  at both widths whenever any headline below the buy box is in view. Every PDP headline therefore
  shares a viewport with an interactive rose element. The double-accent question (section 4) cannot
  be avoided on the PDP.
- **Heading spans are locked to ink store-wide** (`assets/taurra-desert.css:264`,
  `assets/taurra-desert-pages.css:29`). Any coloured word needs a deliberate ID-scoped override, as
  the two live instances do.
- **A two-part heading mechanism already exists and is switched off.** Several sections render the
  headline as two spans (`heading_main` + `heading_accent`): ritual, shades, testimonial teaser. The
  accent span was designed to be coloured (clay italic, `sections/taurra-ritual.liquid:71-76`) and
  Desert Rose forces it to plain ink. This matters for reversibility: on these sections the hook is
  already in the markup.
- **All headline settings are plain text** (`| escape`), so nothing can be done by typing markup into
  the theme editor.

### 3.2 Candidates

| # | Headline (verbatim) | Source | Page / section | Ground (measured) | Size 412 / 1440 | Natural word | Rose on screen with it | Honesty |
|---|---|---|---|---|---|---|---|---|
| 1 | "Three steps. Every shower." | `templates/index.json:175-176` | Homepage, `taurra_ritual_teaser` | sandstone #F5E6D8 | 30 / 44px | **Every** | 412px: no rose button at any scroll position. 1440px: none when the heading is mid-screen or lower; the "Meet The Polish" CTA enters only when the heading is at the very top. Small rose details in the trust-bar icons below. No sticky bar on the homepage. | **CLEAN** |
| 2 | "Talk to a human." | `templates/page.contact.json:51` | Contact, `taurra_contact` H1 | sandstone #F5E6D8 | 40 / 63.44px | **human** | 412px: none. 1440px: the rose "Send message" button is on screen beside it. | **CLEAN** |
| 3 | "Three steps. Every shower." | `templates/product.json:978-979` | PDP, `taurra_ritual` | sandstone #F5E6D8 | 30 / 44px | **Every** | Sticky ATC bar at both widths; orbit step ring above. | **CLEAN** on claims; not clean on accent |
| 4 | "Four details, one calm routine" | `templates/product.json:1278` | PDP, `taurra_orbit` | sandstone #F5E6D8 | 30 / 44px | **calm** | Sticky ATC bar; rose active-step ring in the same section. | **CLEAN** on claims; two rose elements already |
| 5 | "Your loofah is alive." | `templates/product.json:991` | PDP, `taurra_problem` | surface #FBF1E5 | 30 / 44px | **alive** | Sticky ATC bar; stats-bar icon details below. | **CAUTION** |

Notes on each:

1. **"Every"** carries the line: the first sentence states a count, the second makes the promise of a
   daily habit. "Three" is the alternative, and it is verifiable (the section shows three steps), but a
   coloured numeral is the loud-brand move (section 2) and Taurra's is a small number, not a proof
   point. The existing accent span wraps "Every shower." as a pair. "Every" sits mid-sentence, so the
   two-span split cannot isolate it on its own; section 5.2 covers what that means for the mechanism.
   No claim is involved either way.
2. **"human"** is the whole point of the line and makes no product claim. The page is off the purchase
   path, which is what makes it cheap to try — and also what makes it a weak test of whether the
   technique helps sell.
3. Same line as candidate 1, on the PDP, with the sticky bar always present.
4. **"calm"** is a tone word, not a claim. The section already spends rose on its active-step ring, so
   a rose word here would be a second accent inside one section before the sticky bar is counted.
5. **"alive"** is the hook, and the repo's audit calls the line a "Strong hook"
   (`pdp_conversion_audit.md:91`). It is figurative, but it implies microbial growth and the body copy
   under it asserts a mechanism. Colour would turn a figure of speech into the loudest word on the
   screen. Usable only if the claim underneath is one Taurra can stand behind.

### 3.3 Headlines that must not be used

| Headline (verbatim) | Source | Why not |
|---|---|---|
| "5K+ happy customers." | `templates/product.json:1458` | **Already coloured and enlarged, live.** Contradicted by the repo's own API-verified audit: "the store has exactly 1 order in total. '5,000+ Happy Customers' and 'BEST SELLER' are therefore false, not merely unsubstantiated" (`pdp_conversion_audit.md:35`). Colour and a 1.4x size bump make a false number the most prominent thing under the buy box. This needs fixing whatever is decided about the technique. |
| "Cleaner Skin In 30 Days Or Your Money Back" | `templates/product.json:1007`, `templates/index.json:532` | "Cleaner Skin In 30 Days" is an outcome claim the audit flags as unsupported. The guarantee half is true; any natural emphasis word ("Cleaner", "30") lands on the unsupported half. Rose CTA in the same section. |
| "What customers say." / "Real showers. Real reviews." | `templates/index.json:130-131` | The reviews are a pre-launch CSV import, not verified purchases. Colouring "Real" would underline the one word that cannot be shown to be true. |
| "A reset for your skin, every time" | `templates/product.json:1326` | Skin-outcome wording; "reset" is the natural target and is the claim. Rose step ring in the same section. |
| "Stays clean. Never smells. Exfoliates gently." | `templates/index.json:399` | Sits on a photograph (contrast is not a single number there), "Never" is an absolute, and the hero CTA is the one rose element the system explicitly protects (`COMPONENTS.md:13`). Also set in the theme heading face, not Libre Caslon Display. |
| "5 Reasons Everyone's Switching to The Polish" | `templates/index.json:234` | "Everyone's" is a popularity claim with one order on record; "5" would repeat the coloured-numeral pattern. |
| "Switched from a loofah and I'm never going back." | `templates/product.json:1076-1077` | Already coloured, live. It is a customer quote from the imported review set, and the colour falls on the most persuasive words. Not a candidate to extend; whether it stays is an open question. |

Not checked: `templates/page.advertorial-*`, `templates/page.json`, and schema defaults in sections
that are not wired into a live template.

---

## 4. Frequency — does a coloured word break the single-accent rule? (brief point 4)

### 4.1 What Taurra's own rule says

- `DESIGN.md:60` — "Tertiary (#D97B5A): The sole driver for interaction. Reserve it."
- `DESIGN.md:72` — "Do use Tertiary for exactly one action per screen."
- `DESIGN.md:75` — "Don't mix Tertiary with alternate accents; the single-accent rule is load-bearing."
- `COMPONENTS.md:14` — "One primary CTA visible per viewport section (single-accent rule)".
- `MOTION.md:10-11` — accent "reserved for ONE active element per scene".
- `assets/taurra-desert.css:3` — "Accent #D97B5A = one primary action per viewport."

Read literally, the rule counts **actions**: one rose action per screen. A static word is not an
action, so it does not break the count. But `DESIGN.md:60` does something stronger than count — it
assigns rose a **meaning**: rose drives interaction. A rose word that does nothing breaks the meaning
even where it does not break the count. Those are two different objections and the second is the
serious one.

One wrinkle the brief's framing misses: `MOTION.md` is the law for films and animations ("scene" is a
film term there). It is evidence of intent, not the rule that governs a static page. The governing
lines for a page are `DESIGN.md:60,72,75` and `COMPONENTS.md:14`.

And one specific to the darker rose: #C86848 is a hex that `DESIGN.md` does not define. Under
`DESIGN.md:75` ("Don't mix Tertiary with alternate accents") a second rose is arguably an alternate
accent. It is a tint of the same hue, so the eye reads one accent, but the law as written has no
category for it.

### 4.2 What other systems say

Quotes marked *confirmed* were re-opened at the source in this session. Material Design 3, Polaris,
Fluent, Spectrum and Refactoring UI could not be loaded and are not cited.

| Source | Quote | What it implies |
|---|---|---|
| Apple Human Interface Guidelines, Color — https://developer.apple.com/design/human-interface-guidelines/color *(confirmed)* | "Avoid using the same color to mean different things. Use color consistently throughout your interface, especially when you use it to help communicate information like status or interactivity. For example, if you use your brand color to indicate that a borderless button is interactive, using the same or similar color to stylize noninteractive text is confusing." | The most direct statement found, and it is against. Its example is a *borderless* (text) button; a filled button is a weaker case. |
| Apple HIG, Color *(confirmed)* | "To emphasize primary actions, apply color to the background rather than to symbols or text." | The action gets a filled shape. This is the distinction that lets a filled CTA and plain coloured text coexist without looking alike. |
| Apple HIG, Branding — https://developer.apple.com/design/human-interface-guidelines/branding | "Using your brand color too broadly can overwhelm your interface and dilute its impact… use it intentionally for primary actions or status indicators." | Dilution: each extra use weakens the main one. |
| Nielsen Norman Group, clickable elements — https://www.nngroup.com/articles/clickable-elements/ *(confirmed)* | "Static items should not have the same color as hyperlinks. Don't use blue text (or underline text) for nonclickable items." | The false-affordance rule. Written about link text in body copy. |
| NN/g, same article *(confirmed)* | "giving headings a background color will make them resemble buttons when they're not." | Headings get mistaken for controls when they borrow a control's *shape*. |
| NN/g, flat UI — https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/ | In testing, users "believed they could click on that subheading." | Evidence that false clicks on headings happen. The case was a heading with weak signifiers, not one coloured word. |
| WCAG 2.2 SC 1.4.1 Use of Color — https://www.w3.org/TR/WCAG22/#use-of-color | "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element." | Covers links told apart by colour alone. Silent on the reverse case (coloured non-link text). Taurra's links are ink with a rose underline on hover (`COMPONENTS.md:19`), not rose text, which helps. |
| Atlassian Design System, accents — https://atlassian.design/foundations/color/accents | "Accents don't communicate any specific meaning to users"; "Don't use accent tokens when the color has a specific meaning in our system." | A system that solves this by keeping decoration and interaction in separate colour families. |
| Laws of UX, Von Restorff effect — https://lawsofux.com/von-restorff-effect/ | "Use restraint when placing emphasis on visual elements to avoid them competing with one another." | Generic support for the dilution concern. |

What the sources do not contain: no system found documents "accent for the CTA and for one headline
word" as a sanctioned pattern with rules, and no study was found that tests a single coloured display
word next to a same-colour button. Nobody counts accent uses in a way that settles the question
(by element, by area or by role). Brief point 4's "how do single-accent systems handle this" has a
short answer: the strict ones forbid it in a sentence, and the rest do not mention it.

### 4.3 Answer

**Under the law as written, a rose word beside a rose CTA is a violation — of the meaning rule
(`DESIGN.md:60`), not the counting rule.** It is not "the same single use" as the button. They are two
separate elements doing two different jobs in one colour, and the only published guidance that
addresses the case directly (Apple) calls that confusing.

It is also not a catastrophe. The following is my inference from the sources, not a cited finding:
the documented false-affordance failures involve body-size link-like text or headings dressed as
buttons. One word at 30-63px inside a serif sentence, never underlined, with no hover state, next to a
filled and shaped button, is a weak link cue. The larger real cost is dilution: on a page where rose
has meant "tap here" every time, the first rose word that does nothing makes the next rose button
slightly less certain.

Conditions under which coexistence is defensible (again inference, assembled from the mitigations the
sources imply):

1. The action is always a filled shape; the word is always bare text. Never a tinted background or
   pill behind the word.
2. The word is never underlined and has no hover, focus or cursor change.
3. One coloured word per page, not per section — the PDP already has two phrases plus a numeral.
4. Never within a text link's distance of a real link, and never a word that names an action
   ("shop", "try", "get").
5. The word never carries a number or a claim.

The cleanest way to avoid the question entirely is the one the brief suggests: pilot where no rose
action shares the viewport. Section 3 shows that place exists on the homepage (ritual teaser) and on
the contact page at mobile width, and does not exist anywhere on the PDP.

---

## 5. Ranked proposals

Three proposals, ranked 1 to 3. Proposal A is the most conservative; each later one changes more.

### 5.0 Facts that hold for all three

- **Token rose #D97B5A is not offered on any light ground.** 2.48 / 2.71 / 2.84:1 — it fails the 3:1
  large-text minimum everywhere a headline currently sits (section 1).
- **"Pilot" here means a verdict by eye, not a measurement.** The store had one order in total at the
  last audit (`pdp_conversion_audit.md:17`, 2026-10-27). No conversion comparison is possible at that
  volume, so no proposal claims the technique can be shown to help or hurt sales.
- **Every proposal changes a locked brand rule** and needs Nadil's explicit sign-off before any code
  is touched (section 7, question 1). Nothing below has been built.
- **"5K+ happy customers." is excluded from all of them** and should lose its colour and enlargement
  regardless of which proposal, if any, goes ahead (section 7, question 2).

### 5.1 Proposal A — "Judge the one that is live; add nothing" (rank 1, most conservative)

The experiment already exists. The cheapest controlled step is to stop it growing, look at it, and
decide — before a third coloured phrase is added to a page that already has two.

| | |
|---|---|
| Section | `taurra_face_reviews` — last section of the PDP (`templates/product.json:1073-1077`) |
| Headline (existing, live) | "Switched from a loofah and I'm never going back." |
| Coloured | "never going back" |
| Colour and ground | #C86848 on #FAF7F2 — **3.55:1**, passes the 3:1 large-text minimum at 30px (mobile) and 48px (desktop); fails 4.5:1. Token rose on the same ground would be 2.84:1 and fail. |
| Rose sharing the viewport | Yes. The sticky add-to-cart bar at both widths, and the money-back "SHOP NOW" button when the headline is near the bottom of the screen. |
| Build cost | None. It is live now. |
| What Nadil does | Opens the live PDP on a phone and on a desktop, scrolls to the reviews, and says yes or no to the look. |
| Revert | Set `headline_highlight` to an empty string at `templates/product.json:1077`. The span is then not emitted at all (`sections/taurra-face-reviews.liquid:596-599`) and the headline renders in plain ink. One JSON value; no CSS, no Liquid. |

What it does and does not test:

- It is three words, not one, and the colour is not a `DESIGN.md` token. It is an honest test of "does
  a warm coloured phrase in a headline look like Taurra", not of the exact rule the brief describes.
- It does not avoid the double-accent question; it answers it by showing the worst case (word plus
  sticky CTA) on a real screen.
- The quote comes from the imported review set, and the colour sits on its most persuasive words
  (section 7, question 7).

If the verdict is **no**: blank the highlight as above, deal with the video-stories headline
(question 2), and the store is back inside the law as written. Proposals B and C fall away.
If the verdict is **yes**: answer question 3 (is #C86848 a sanctioned colour), then Proposal B.

### 5.2 Proposal B — "Clean-room pilot: one word on the homepage ritual teaser" (rank 2)

The pilot the brief describes: one section, one headline, one word, and no rose action on screen
with it. Only worth running after a yes on Proposal A and a decision on the colour.

| | |
|---|---|
| Section | `taurra_ritual_teaser` on the homepage (section type `taurra-ritual`; `templates/index.json:175-176`) |
| Headline (existing, live) | "Three steps. Every shower." |
| Word | **Every** |
| Ground and size | Sandstone #F5E6D8 (measured), 30px at 412px wide, 44px at 1440px |
| Contrast — token rose #D97B5A | **2.48:1 — fails. Not offered.** |
| Contrast — text rose #C86848 | **3.11:1** — passes 3:1 for large text by a margin of 0.11; fails 4.5:1. Not a `DESIGN.md` token. |
| Contrast — taupe #9E7B6E (variant) | **3.12:1** — passes 3:1; already permitted for text of 24px and larger (`DESIGN.md:58`). |
| Rose sharing the viewport | 412px: no rose button at any scroll position. 1440px: none while the headline is mid-screen or lower; the "Meet The Polish" button enters at the bottom of the screen only when the headline is at the very top. Small rose details in the trust-bar icons below are visible. The homepage has no sticky bar. |
| Why this one | No claim in the line. The cleanest viewport on the site. Off the PDP, so it does not add a third instance to the page being judged in Proposal A. |

Why the PDP copy of the same headline (`templates/product.json:978-979`) is not the site: the sticky
add-to-cart bar is always on screen there.

Mechanism, for a future spec to decide (nothing built):

- *Exactly one word ("Every")* sits mid-sentence, so the section's existing two-span split cannot
  isolate it. It needs the phrase-wrap pattern that `taurra-face-reviews` already uses (wrap a phrase
  only if the headline contains it) added to `taurra-ritual`, plus one ID-scoped colour rule to beat
  the store-wide ink lock. **Revert:** blank the new setting in `templates/index.json`; no span is
  emitted and the headline is byte-for-byte what it is today.
- *Lowest-effort alternative:* colour the existing accent span as it stands — "Every shower.", two
  words — with a single ID-scoped CSS rule and no template or Liquid change. **Revert:** delete that
  one rule. This is the cheapest thing to switch on and off, at the cost of marking two words.

Variant B-taupe: the same word in taupe instead of rose. It needs no new colour, spends no accent,
raises no false-affordance question and breaks no rule in `DESIGN.md` — only the ink lock in the
stylesheet. The trade-off is that taupe is lighter than ink, so the word reads as set apart and
softer, not louder. It tests "one word marked" rather than "one word in the accent".

Risks to state plainly: 3.11:1 in a hairline serif is the situation the WCAG thin-stroke note warns
about (section 1.3); it is legal, not comfortable. And the technique has no premium precedent
(section 2.2).

### 5.3 Proposal C — "Token rose on an ink ground" (rank 3, boldest)

The only arrangement in which the actual brand rose, #D97B5A, is a compliant headline word.

| | |
|---|---|
| Section | `taurra_problem` on the PDP (`templates/product.json:991`), with its original ink band restored |
| Headline (existing, live) | "Your loofah is alive." |
| Word | **alive** |
| Contrast | Rose #D97B5A on ink #1F1410 — **5.95:1**. Passes 3:1 and 4.5:1. The rest of the headline in surface #FBF1E5 on ink is 16.14:1. |
| Rose sharing the viewport | Yes — the sticky add-to-cart bar, at both widths. |
| Revert | Remove the override that restores the ink ground; the existing remap at `assets/taurra-desert.css:98` then turns the band light again and the word back to ink. |

Why it ranks last:

- It is not a narrow change. It reverses a deliberate Desert Rose decision ("problem: ink band ->
  light band", `assets/taurra-desert.css:97`) and puts a dark band back into a page built on
  sandstone and surface. The word is the small part of the change.
- "alive" is the CAUTION candidate (section 3.2): colour on ink would make an implied hygiene claim the
  highest-contrast coloured thing on the page.
- The WCAG pass is real but APCA scores rose on ink about the same as rose on sandstone (section 1.4).

A better host, if it is ever built: the "Ink masthead" in `testimonial_spotlight_research.md`
section 8.2 already puts a heading on an ink ground and already budgets exactly one rose element
there (an underline). A rose word could take the underline's place. That depends on a section that
does not exist yet, so it is noted, not proposed.

### 5.4 Side by side

| | A — judge what is live | B — one word, homepage | C — rose on ink |
|---|---|---|---|
| Rank | 1 | 2 | 3 |
| New code | None | Small (one rule, or one rule plus a phrase-wrap) | A band restyle plus the word |
| Colour | #C86848 (non-token) | #C86848 (non-token) or taupe (token) | #D97B5A (token) |
| Contrast | 3.55:1 on #FAF7F2 | 3.11:1 on sandstone (taupe 3.12:1) | 5.95:1 on ink |
| Passes 3:1 large text | Yes | Yes, narrowly | Yes |
| Exactly one word | No (three) | Yes | Yes |
| Rose action in the same viewport | Yes | No at 412px; almost never at 1440px | Yes |
| Claim risk in the coloured words | Imported review quote | None | Implied hygiene claim |
| Revert | One JSON value | One JSON value, or delete one CSS rule | Remove one override block |
| Rule changes needed | Rose-for-interaction; a second rose | Same (taupe variant: neither) | Rose-for-interaction; the light-band decision |

---

## 6. Recommendation

Do not add a new coloured word yet. The research set out to ask whether Taurra should try this, and
found it is already live twice on the PDP, in a darker rose that is not in `DESIGN.md`, with one of
the two instances colouring and enlarging "5K+", a customer count the repo's own audit shows to be
false. Token rose itself cannot be used: as text it measures 2.48:1 on sandstone and 2.71:1 on
surface, below even the 3:1 large-text minimum, and the only ground where it passes is ink, which no
headline sits on. So the real decision is not "may we pilot" but "do we keep what slipped in, and in
which colour". Take Proposal A: remove the emphasis from "5K+" whatever else happens, look at the
reviews headline that is already live, and say yes or no. A no costs one JSON value and returns the
store to the law as written. A yes should be made official before it spreads — name the darker rose
in `DESIGN.md`, cap it at one word per page, never a number or a claim — and only then run Proposal
B on the homepage ritual teaser, where no rose button competes with it. Two cautions against
expecting much from a yes: no premium brand that could be loaded marks a headline word with colour
(they use an italic, which Libre Caslon Display does not have), and the only published guidance that
addresses the case directly, Apple's, calls the interactive colour on non-interactive text
"confusing". Proposal C is not recommended as a pilot.

---

## 7. Open questions for Nadil

1. **Explicit sign-off on changing a locked brand rule.** Colouring any headline word in rose edits
   law: `DESIGN.md:60` says of rose "The sole driver for interaction. Reserve it", and
   `COMPONENTS.md` section 1 gives rose exactly one job, the CTA. The stylesheet enforces this by
   locking heading spans to ink. **No pilot should touch live code until you have said yes to that
   change in so many words.** Related: the two instances already live (2026-11-14 and 2026-11-15)
   override that lock, and neither brand file records an exception. Were they approved as exceptions,
   or did they arrive with the section builds?
2. **"5K+ happy customers."** The audit says the store had one order in total and calls the figure
   false (`pdp_conversion_audit.md:35`). It is live under the buy box, coloured and 1.4x the size of
   the line. Should the emphasis come off now, and should the claim itself be replaced? Note the
   enlargement is automatic: any `heading_main` that begins with a digit is pulled out as the stat
   (`sections/taurra-video-stories.liquid:324-331`), and the second sentence "Watch it in real hands."
   is coloured because it lives in the highlight field — so colour and copy are coupled in that
   section and cannot be separated from the theme editor alone.
3. **Is #C86848 a sanctioned colour?** It is the only rose that passes on light grounds (3.11 to
   3.55:1, large text only) and it is already live in two sections, but it is not in `DESIGN.md`. By
   this brief's own rule it is a new colour, and under `DESIGN.md:75` it is arguably an alternate
   accent. Either name it as a token with a stated job, or remove it. `MOTION.md:10` also lists a
   second accent hex, #C67B5C, for films — it measures 2.69:1 on sandstone and would not solve this.
4. **If a coloured word is allowed, what is the rule?** Suggested starting point from sections 2 and
   4: one per page; one word, not a phrase; never a number, a count or a claim; never underlined;
   never the same viewport as a text link. Do you want it tighter or looser?
5. **Is taupe acceptable as the zero-rule-change version?** `DESIGN.md:58` already allows taupe for
   text of 24px and up (3.12:1 on sandstone). It marks a word without spending rose. It is quieter,
   which may be the point or may defeat it.
6. **The versus score.** The "7" on the comparison card is token rose at 54px on surface: 2.71:1,
   failing 3:1 (`sections/taurra-versus.liquid:273-276`). Fix it (ink, or the darker rose if question
   3 is a yes), or leave it?
7. **The coloured review quote.** "never going back" emphasises a line from the imported review set,
   whose origin is still unconfirmed. Keep the emphasis on a quote of that standing?
8. **Is a verdict by eye enough to call this a pilot?** With order volume where it is, there is no
   data to read. If you want a measured test, it has to wait for traffic.
9. **Which brand file is right about the CTA label?** `COMPONENTS.md:8` says the label on a rose
   button is #FBF1E5 (2.71:1); `DESIGN.md:59` says ink (5.95:1). The code follows `DESIGN.md`. Not
   part of this decision, but the two files should agree before either is cited as law again.
10. **Where did you see the green "21 vitamins and minerals" on Grüns?** It was not on the pages that
    could be loaded. Not blocking — the pattern was confirmed on other Grüns headlines — but if it was
    an ad or a landing page, the URL would let it be checked.

---

## 8. What was not verified

- Competitor pages were read at desktop width only; hover, scroll-triggered states and mobile layouts
  were not checked. Eleven premium sites could not be loaded (listed in section 2.2), so "no premium
  brand colours a headline word" means "none of the nine that loaded".
- Material Design 3, Polaris, Fluent, Spectrum and Refactoring UI could not be loaded for section 4.
  Three quotes in the section 4.2 table (Apple Branding, NN/g flat UI, Atlassian) were reported by the
  research track and not re-opened; the two Apple Color quotes and both NN/g clickable-elements quotes
  were confirmed at the source.
- APCA values are computed from the published formula; APCA's size and weight guidance table was not
  consulted, so no APCA pass or fail is claimed.
- Live measurements were taken once, on 2026-11-17, at 412x915 and 1440x900 in headless Chrome.
  Tablet widths, the cart drawer and logged-in states were not measured.
- `templates/page.advertorial-*`, `templates/page.json` and unwired schema defaults were not
  inventoried for headlines.
- No mock-up was rendered. Every statement about how a coloured word would look is reasoning from the
  numbers and from the two instances already live, not from a render of the proposals.
