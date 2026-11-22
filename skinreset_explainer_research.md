# Skin Reset "How It Works" explainer — research report

Research only. No theme files touched, no theme check run, nothing committed.
Spec: `skinreset_explainer_research_spec.md`. Date: 2026-11-17.
Status of this file: complete (sections 0 to 8). Section 0 is from the first partial run; 1 to 8 from the second.

---

## 0. Ground truth read from the repo (before any web research)

Read directly from `DESIGN.md`, `COMPONENTS.md`, `MOTION.md`, `templates/product.json`
and `sections/taurra-orbit.liquid`.

### 0.1 Brand law that constrains every proposal

| Token (DESIGN.md) | Value | Use here |
|---|---|---|
| `colors.primary` | #1F1410 ink | all text |
| `colors.tertiary` | #D97B5A dusty rose | the single accent |
| `colors.neutral` | #F5E6D8 sandstone | page |
| `colors.surface` | #FBF1E5 | card |
| `colors.secondary` | #9E7B6E taupe | borders, and text at 24px and up only |
| `typography.h1` | Libre Caslon Display 2.75rem / 400 | section heading |
| `typography.body` | Inter 1rem / 1.65 | checklist |
| `typography.label` | Inter 0.72rem / 0.1em tracking | pill, kicker |
| `rounded.sm / md / lg` | 4 / 10 / 20px | card = lg |
| `spacing.sm / md / lg` | 8 / 16 / 32px | gaps |
| `components.card` | surface bg, ink text, rounded.lg, 24px padding | the video card |

Hard rules: no gradients ("flat on purpose"), one accent, captions use ink at 78% and never taupe.

### 0.2 Contrast numbers computed for this report (WCAG relative luminance)

| Pair | Ratio | Verdict |
|---|---|---|
| rose text on surface | 2.71:1 | fails AA at every size |
| rose text on sandstone | 2.48:1 | fails |
| rose text on a 16% rose tint | 2.35:1 | fails |
| ink on solid rose | 5.95:1 | passes AA |
| ink on 16% rose tint (#F6DECF) | 13.95:1 | passes AAA |
| ink on surface | 16.14:1 | passes AAA |
| ink at 78% on surface | 8.34:1 | passes AAA |

Consequence: the reference's pill (accent-coloured text on an accent tint) cannot be
copied in our palette. Rose text fails AA on every Desert Rose surface at label size.
Our pill has to be ink text, with rose carried by the pill fill or a dot. This is one
of the concrete "better than the reference" axes: the reference pattern is not
accessible in our palette and ours will be.

### 0.3 The asset, and a conflict to know about up front

- Section key `taurra_orbit_skinreset` (type `taurra-orbit`) is live in the PDP order:
  `main, taurra_video_stories, ugc_marquee, taurra_problem, taurra_statsbar, taurra_hotspot,
  taurra_orbit, taurra_orbit_skinreset, taurra_ritual, taurra_versus, taurra_moneyback,
  related-products, taurra_face_reviews`.
- That section's stage is `aspect-ratio: 1 / 1`, video element `1080 x 1080`,
  `muted loop playsinline preload="none"`, autoplay only in view, poster as reduced-motion
  fallback. So the Skin Reset video is square. A card that is not square will crop it.
- **Conflict:** that live section already carries kicker "How it works", heading
  "A reset for your skin, every time", and four feature rows ("Lifts away the old",
  "Reveals what's underneath", "Gentle, not abrasive", "Every shower, reset"). A second
  "How it works" section with the same video would duplicate it on the same page. The
  proposals below assume the new section REPLACES `taurra_orbit_skinreset` rather than
  sitting beside it. See open questions.
- `COMPONENTS.md` says primary CTA text is #FBF1E5; `DESIGN.md` says button text on rose
  is ink because bone on rose fails at 2.71:1. Not in scope (this section has no CTA) but
  the same maths governs the pill, so the pill follows `DESIGN.md`.

---

## 1. The asset itself, measured (orchestrator, not web research)

I pulled the live 720p file and sampled it at 2 frames per second (20 frames over the
10s loop), then measured WCAG contrast for ink text (#1F1410) against the actual pixels
in the two zones where the reference puts overlay text. Scripts and frames are in
`/tmp/skinreset_scripts` and `/tmp/skinreset_probe` (outside the repo, disposable).

### 1.1 What is in the frame

- Cool blue-grey studio backdrop, a tan skin block, a **pink** scrubber, a hand entering
  from the top right. Loose flakes drift down and left in the first 5 seconds.
- The camera pushes in. For roughly the first 5 seconds the picture sits inside a
  **baked-in rounded inner frame** on a paler field. After that the block fills the frame
  and the inner frame is gone.
- No baked-in text or logo.

Three consequences for the design:

1. The backdrop is cool grey-blue, not Desert Rose. Full-bleed, it is the largest block
   of off-palette colour on the page. Contained inside a surface-coloured card it reads
   as a specimen window, which suits it.
2. The scrubber is pink and sits within a few degrees of the rose accent. A solid rose
   pill placed over or touching the video will read as a second pink object. Keep rose
   away from the video edge, or keep it to a small dot.
3. The baked-in inner rounded frame means a `rounded.lg` clip on the video produces
   corners-inside-corners for half the loop. Small inset video with `rounded.md` hides
   this better than a large full-bleed clip.

### 1.2 Ink-text contrast over the moving video

Pill + headline zone (left 65%, top 32% of the frame):

| Measure across the loop | Ink contrast |
|---|---|
| Median pixel | 8.6:1 to 11.7:1 (passes) |
| 5th-percentile pixel | 1.85:1 to 6.9:1 (below 4.5:1 in 17 of 20 samples) |
| 1st-percentile pixel | 1.38:1 to 2.06:1 (fails in every sample) |

Wordmark zone (left 40%, bottom 15%): 1st-percentile pixel stays between 5.0:1 and
6.1:1 for the whole loop. Passes without help.

A 3x3 grid over the whole frame shows the same thing: every one of the top six cells
contains both near-white and near-dark pixels at some point in the loop, so neither ink
nor bone text is safe anywhere in the upper two thirds. Bone text fails everywhere
(the backdrop is light).

Flat-scrim test: to lift the darkest 1% of pixels in the headline zone to 4.5:1 for ink
text, a uniform surface-coloured scrim needs **45% opacity**. At 45% the render is
washed to a flat beige and the "proof" value of the motion is gone.

**Finding:** the top-left of this video cannot carry bare overlay text, and a flat scrim
strong enough to fix it destroys the video. Text over this asset needs either an opaque
plate or its own space outside the picture. The bottom-left corner is the one place a
small bare ink wordmark survives. This is the single most important input to the
proposals.

Limits of this measurement: 2 fps sampling at 360px, so a fast dark frame between
samples could be missed (it can only make the result worse, not better). Poster image
was downloaded but not analysed separately.

---

## 2. Video-in-card legibility patterns (track 2)

Items marked "unverified" could not be confirmed at source by the research agent and
should not be quoted onward.

### 2.1 What WCAG requires

- SC 1.4.3: text needs "a contrast ratio of at least 4.5:1"; large-scale text (18pt, or
  14pt bold) needs 3:1. Ratios are not rounded.
  https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Technique G18 covers varying backgrounds: where the background varies in luminance or
  is patterned, shade the area behind the letters (or halo the text) so it still
  reaches 4.5:1. Its photo example fogs the area behind the text.
  https://www.w3.org/WAI/WCAG22/Techniques/general/G18
- No W3C page retrieved states a "worst-case pixel" or "worst frame" rule in those
  words. Testing the worst frame is our own standard, and matches NN/g's advice to make
  the method work for the "lowest-contrast combination".
  https://www.nngroup.com/articles/text-over-images/
- SC 1.4.11 (3:1) is for UI components and graphics. A decorative pill label does not
  need a 3:1 boundary; its text is governed by 1.4.3.
  https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- **SC 2.2.2 Pause, Stop, Hide:** moving content that starts automatically, lasts more
  than five seconds, and is presented in parallel with other content needs a way to
  pause, stop or hide it. A 10s autoplaying loop beside a checklist meets all three.
  The need for a pause control is the agent's inference from the criterion, and I agree
  with it. https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html
- `prefers-reduced-motion: reduce` should resolve to the poster. MDN describes the
  media query and vestibular triggers but does not mention video; applying it to video
  is a recommendation. The live `taurra-orbit` section already does this.
  https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

### 2.2 Overlay techniques and the numbers sources give

- NN/g (Harley, "Ensure High Contrast for Text Over Images"): overlaying text "need not
  be completely avoided, but special care must be taken". Options listed: semi-transparent
  dark overlay, blur, text shadow or outline, a semitransparent coloured box behind the
  text, placing text in the lower part of the image. In their REI example raising the
  box from 30% to 50% opacity fixed the text. https://www.nngroup.com/articles/text-over-images/
- CSS-Tricks, "Design Considerations: Text on Images": flat tint `rgba(0,0,0,0.5)`;
  text-in-a-box with a "mildly-transparent black rectangle"; floor fade from 0 to 0.6
  alpha; `filter: blur(12px)`; and the caveat that "the image should be dark, and not
  have a lot of contrast-y edges". Our video is light with many edges, the opposite case.
  https://css-tricks.com/design-considerations-text-images/
- A flat-opacity overlay is not a gradient. MDN: gradients are a kind of `<image>` and
  do not work on `background-color`. A uniform `background-color` with alpha is a
  `<color>`, so it does not breach the "no gradients" law. It is still ruled out here on
  the 45% measurement in section 1.2.
  https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/linear-gradient
- Frosted plates: `backdrop-filter` needs a transparent or partly transparent element,
  so the contrast behind the text still moves with the frame. Least predictable option
  over video. https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter
- Not retrieved, do not cite: Material text-over-media opacity, Apple HIG materials,
  Smashing Magazine, web.dev text-over-image guidance. Baymard guideline #290
  ("Legibility of Text that Overlays Images") exists but is paywalled.
  https://baymard.com/guidelines/290-legibility-of-text-that-overlays-images

### 2.3 Should text sit on the video at all

- NN/g's text-over-images article does not address motion. No controlled study was
  found showing that motion behind text reduces reading; treat that as unproven. The
  documented risks are worst-frame contrast and general distraction.
- NN/g on auto-forwarding carousels: users read moving boxes as ads and skip them. This
  is about rotation, not video, but it is the closest evidence on moving content beside
  copy. https://www.nngroup.com/articles/auto-forwarding/

### 2.4 Autoplay behaviour that affects the overlay

- `playsinline` is required for autoplay in Safari; muted media is not blocked; handle
  `NotAllowedError` from `play()` with a play-button fallback.
  https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay
- WebKit: muted video may autoplay without a gesture, and autoplaying video pauses when
  scrolled out of view. https://webkit.org/blog/6784/new-video-policies-for-ios/
- Chrome: "Muted autoplay is always allowed." https://developer.chrome.com/blog/autoplay
- iOS Low Power Mode is reported (community sources only, no Apple statement) to block
  autoplay and show a play button. So the poster frame plus the text must work as a
  static composition. https://developer.apple.com/forums/thread/709821 (search result,
  not fetched)

### 2.5 Pill legibility

- Butterick: always letterspace caps, 5 to 12% extra. `typography.label` is 0.1em (10%),
  inside that range. https://practicaltypography.com/letterspacing.html
- An opaque chip makes the text contrast constant whatever frame is behind it. No source
  tested opaque against translucent chips directly; this follows from G18.

### 2.6 Ranking for this asset

| Rank | Technique | Verdict |
|---|---|---|
| 1 | Text in a dedicated solid band inside the card, video below it, no overlay | Contrast is constant (ink on surface 16.14:1). Poster and Low Power states are unaffected. Costs video area. |
| 2 | Opaque plate or chip over a video corner | Supported by G18. Contrast fixed by the plate. Must stay out of the hand's path (top right) and off the pink scrubber. |
| 3 | Uniform flat scrim over the whole video | Not a gradient, so legal. Needs 45% on this asset (section 1.2), which kills the render. Rejected. |
| 4 | Gradient scrim | The standard technique in the sources. Banned by DESIGN.md. Benchmark only. |

Obligations whichever option is built: a pause/play control (SC 2.2.2), a
reduced-motion path to the poster, `autoplay muted loop playsinline` with a `play()`
rejection fallback, and a poster that works with the text.

Poster check (orchestrator): the uploaded poster is the opening frame, with the baked-in
rounded inner frame, flakes mid-air, and the "taurra" wordmark moulded into the
scrubber's grip clearly readable. That matters for the brand-mark question in the
proposals: the product already signs the picture.

---

## 3. Copy drafts within the compliance lane (track 3)

### 3.1 Product facts the copy may rely on (all read from the repo)

| Fact | Where | Phrase on the page today |
|---|---|---|
| Soft silicone body scrubber, lifts dry skin | `templates/product.json` description block | "a soft silicone body scrubber that lifts away dry skin" |
| Bristles polish without scratching | same | "soft silicone bristles polish without scratching" |
| Non-porous silicone | `product.json` (several blocks) | "Non-porous silicone"; "nothing soaks in" |
| Wet, add wash, gentle circles | `taurra_ritual` steps | "Scrub in gentle circular motions. The bristles do the work." |
| Light pressure | `taurra_ritual` tip 2 | "light circles beat hard scrubbing" |
| Rinses clean quickly, hangs by hook | `taurra_ritual` step 3 | "Rinse clean in seconds and hang it by the hook." |
| Works with any wash | description block | "Works with any wash — body wash, soap, or exfoliating scrubs" |
| Daily use | `taurra_orbit_skinreset` sr4 | "Part of the daily routine, not a once-a-week treatment." |
| Surface-level lift | `taurra_orbit_skinreset` sr1 | "Surface buildup and dead skin, cleared in seconds." |

Not supported by the repo, so not asserted in any proposal: dries fast (only in a
customer review), lifespan in months, food-grade silicone, "hygienic", suitability for
sensitive skin, any timing for the lift itself. The repo also disagrees with itself on
rinse time ("5-second rinse" in a ritual tip, "30 Sec" in the stats bar). "Rinses clean
in seconds" is the wording that is true under both.

### 3.2 Why the lane is where it is

- FTC Health Products Compliance Guidance: health-benefit claims need "competent and
  reliable scientific evidence", and ads are judged on net impression, so imagery that
  implies science counts as part of the claim. A 3D cutaway is exactly that kind of
  imagery, which is why copy beside it must stay descriptive.
  https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- Health Canada: claims that "indicate or suggest to modify body functions or prevent or
  treat a disease or condition" are "only allowed on drugs or natural health products,
  not on cosmetic products". Applies to the fr-CA copy as much as the English.
  https://www.canada.ca/en/health-canada/services/cosmetics/cosmetic-advertising-labelling-ingredients.html
- Meta's ad standards on personal health and appearance bar ads that imply or create
  negative self-perception, and review includes the landing page. This is the reason to
  avoid the reference's problem-agitation headline pattern altogether, not only its
  banned words. (Policy URLs came from search results and were not opened by the agent.)
  https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance
- Not verified: the FDA "Is It a Cosmetic, a Drug, or Both?" page returned 404 to the
  agent, and the Ad Standards Canada guideline text was not read. The cosmetic-versus-drug
  distinction is relied on here from general knowledge only.

Working rule for every line below: surface-only mechanism, sensory outcome ("feels
smooth", never "makes smoother"), no timing or percentage for the result, no fear framing.

### 3.3 Checklist sets (verb-led, parallel)

**Set 1, what the video shows**

| # | Item | Optional second line | Status |
|---|---|---|---|
| 1 | Glides over the surface | Soft silicone moves across the skin in a single pass. | OK |
| 2 | Lifts surface dead skin | Loose, dry skin lifts from the surface as it moves. | OK |
| 3 | Gathers loose buildup | Surface buildup collects on the bristles as they pass. | OK |
| 4 | Clears surface debris | Debris rinses away with water. | OK |
| 5 | Leaves skin feeling smooth | A smooth finish you can feel after rinsing. | Caution: keep it sensory |
| 6 | Works without hard pressure | Light circles are enough. The bristles do the work. | OK |

**Set 2, how it fits the shower**

| # | Item | Optional second line | Status |
|---|---|---|---|
| 1 | Works with your usual wash | Body wash, soap or scrub. Use what you already have. | OK |
| 2 | Fits your daily shower | Part of the routine, not a weekly treatment. | OK |
| 3 | Glides on soft silicone | Non-porous silicone, so nothing soaks in. | OK |
| 4 | Lathers with light pressure | Work up suds on wet skin first. | OK |
| 5 | Rinses clean in seconds | Rinse it under the tap, then hang it up. | OK |
| 6 | Hangs from its own hook | Built-in hook keeps it off the shower floor. | OK |

**Set 3, hybrid (three mechanism, three use)**

| # | Item | Optional second line | Status |
|---|---|---|---|
| 1 | Lifts surface dead skin | Loose, dry skin lifts away as it glides. | OK |
| 2 | Clears loose buildup | Surface buildup rinses away with water. | OK |
| 3 | Leaves skin feeling smooth | A smooth finish you can feel. | Caution: keep it sensory |
| 4 | Works with your usual wash | Body wash, soap or scrub. | OK |
| 5 | Glides on soft silicone | Light circles. The bristles do the work. | OK |
| 6 | Rinses clean in seconds | Then hang it from the built-in hook. | OK |

Orchestrator note on Set 3: items 1 and 2 overlap (both are "removes surface stuff"),
and "Glides on soft silicone" describes the tool gliding on itself. The proposals use
an edited version, given in section 5.

### 3.4 Pill labels, ranked (set uppercase)

1. **Surface view** — accurate, and the direct correction of "inside your skin".
2. **At the surface** — same idea, reads more like a caption.
3. **Up close** — neutral, vaguer.
4. **What it lifts** — fine, names the mechanism.
5. **In motion** — neutral, weak.
6. **Skin reset** — caution. "Reset" implies restoration, and it repeats the live heading.

Avoid: "Inside", "Cross-section", "Beneath", "Under the skin", "Deep". The render is a
cutaway, but the label must not point below the surface.

### 3.5 Callout headlines, ranked (sentence case, 8 words or fewer)

1. Soft silicone glides over the surface — OK
2. Loose buildup lifts away with each pass — OK
3. One pass across the skin's surface — OK
4. A closer look at one pass — OK
5. Lifts surface dead skin, gently — OK
6. What a smooth finish looks like — caution, implies an outcome

No before/after wording on purpose. That is the riskiest framing under both the FTC
net-impression test and Meta's appearance policy.

### 3.6 Section heading and kicker options

| Kicker | Heading | Note |
|---|---|---|
| How it works | What one pass looks like | Describes the video. Does not repeat the live heading. |
| In the shower | How The Polish works | Closest to the reference's "How [Brand] Works". |
| How it works | Made for the surface | Reinforces the surface-only framing. |
| How it works | Wet, glide, rinse | Caution: duplicates `taurra_ritual`. |

### 3.7 Alt text and caption

- Alt text: "Stylised animation of a silicone scrubber gliding across a skin surface,
  lifting loose dead skin and leaving a smooth finish."
- Optional caption under the video: "Illustration. Stylised, not real skin."

### 3.8 fr-CA drafts (need native review before use)

- Pill: VUE DE SURFACE
- Headline: Le silicone doux glisse sur la surface de la peau
- Checklist: Soulève la peau morte en surface / Dégage les résidus de surface / Laisse la
  peau douce au toucher / S'utilise avec votre savon habituel / Glisse sur du silicone
  doux / Se rince en quelques secondes

### 3.9 Found while reading the page: existing copy outside the lane

Not in scope for this section, but it affects it. The copy agent reports that the live
PDP already carries wording that the compliance boundary in this spec bans: "bacteria",
"Anti-mold", "Gentle enough for sensitive skin, eczema, keratosis pilaris and bacne",
"hypoallergenic", "Medical-Grade Silicone", plus review bodies with efficacy and hygiene
claims. I then grepped `templates/product.json` myself and confirmed these verbatim:
"without the bacteria problem of a loofah" and "Anti-mold by design" (line 544),
"Gentle enough for sensitive skin, eczema, keratosis pilaris and bacne" (line 544),
"hypoallergenic. Silicone doesn't trap moisture or bacteria ... so it never smells"
(line 600), "Dishwasher safe for deep cleans", and a review body with "no bacteria
buildup like a regular loofah" (line 1206). "Medical-Grade Silicone" did not match in my
grep, so treat that one as unconfirmed. The `taurra-orbit` schema default also reads
"Non-porous silicone, so nothing gets in and nothing grows". I did not check whether
each block is currently visible on the live page. Meta reviews the landing page as a whole, so a clean new section does not
make the page clean. Also, the live Skin Reset row "Reveals what's underneath / Smoother,
fresher skin under every pass" reads as an objective result and points below the
surface. Replacing that section (see 0.3) removes it.


---

## 4. Competitor and pattern scan (track 1)

How this was gathered: the first pass used a text-only fetcher and failed (most brand
sites returned 403/404/429 and no layout was visible). The second pass rendered pages in
headless Chrome at 1440 x 900 and screenshotted the sections, so everything below marked
"seen" was looked at in a screenshot by a research agent, and the Blissal section by me
as well. Screenshots are in `/tmp/skinreset_shots` (disposable). Screenshots are single
frames, so no one watched a loop play through.

### 4.1 The reference as it is actually built (this corrects the brief)

Page: https://blissal.com/products/blissal-towel (also on `/products/towel`). Seen by me
in `bl_card_0_y4700.jpg` and `bl_towel_0_y4400.jpg`.

- **The card is a video, not an illustration.** The page has a `<video>` at the card's
  exact position: 557 x 557, autoplay, muted, loop, controls off. The spec's vision
  analysis of the screenshot described a static illustration.
- **The pill, the headline, the plate and the wordmark are burned into that video.** In
  the frame caught at the loop point they are semi-transparent and cross-fading with an
  end card that reads "Exfoliate. Unclog. Glow." over the skin block. So the "card" is
  one square ad-style clip dropped into a column, not an HTML composition.
- Inside the clip: a cream rounded plate near the top (about 450 x 70) holding a tiny
  light-blue pill, "INSIDE YOUR SKIN" in navy caps at roughly 10px, above the bold sans
  headline "Dead skin traps dirt in your pores". Below it a 3D skin cutaway on a
  pale-blue backdrop. Wordmark and mascot centred at the bottom.
- Split at 1440px: left column starts at x=132, card spans x=751 to 1308. That is close
  to 50/50, with a 557px square card, not the 40-45 / 55-60 estimated from the
  screenshot. Card radius about 20 to 24px.
- Left column: "How Blissal Works" in a high-contrast serif at about 40px, then a 2 x 3
  grid of bold sans items at about 16px, each with a light-blue outlined circle-check.
  The column is centred against the card with roughly 180px of empty space above and below.
- The six items, verbatim: "Eliminates bacteria", "Opens pores", "Boosts collagen
  production", "Improves circulation", "Removes dry patches", "Gently exfoliates dead
  skin". Four of the six are outside our compliance lane outright (bacteria, pores,
  collagen, circulation).
- No pause control. No product in either captured frame of the clip; the agent's third
  frame (`bl_card_1_y5000.jpg`, not viewed by me) is reported as the skin block panned
  up with the lower third empty apart from the wordmark.
- Of the 21 `<video>` elements on that page, 7 autoplay and none has controls.

What this changes: "use video instead of an illustration" is not an advantage over the
reference, because the reference already does it. The real gaps are different and are
listed in 4.4.

### 4.2 Other examples seen

| # | Brand, page | Section | What it does | Text and visual | Evidence |
|---|---|---|---|---|---|
| 1 | Apple AirPods Pro, https://www.apple.com/airpods-pro/ | "Get the highlights." | Carousel of large rounded cards (radius about 24 to 30px), footage edge to edge | Short dark headline at the top of the card over a calm light area, no scrim. Longer copy in a band below the card. Visible pause button with progress dots under the card | seen, `dev_apple2_0_y1130.jpg` |
| 2 | Oura, https://ouraring.com/how-it-works | "How it works" | Zigzag two-column, photo card about 58%, warm cream page, large radius | Cream pill (icon plus a time) above a serif headline in the text column, not on the image. Text on the image only on a solid near-black plate | seen, `dev_oura2_0_y900.jpg`. Static, no video |
| 3 | WHOOP, https://www.whoop.com/us/en/ | "Built to be worn 24/7" | List about 40% left, square 601px video right, black page | No text on the video. Four list items of 2 to 4 words, active one expanded to a sentence, no icons. Visible 64px pause circle bottom-right | seen, `dev_whoop2_0_y6900.jpg` |
| 4 | Foreo LUNA, https://www.foreo.com/luna-plus-collection | "Why your skin will love it" | Text left, photo right, then alternating grid, sharp corners | Letter-spaced uppercase eyebrow, no pill. White text on a photo only where the photo is already dark. Four titled paragraphs of about 40 words | seen, `dev_foreo3_1_y759.jpg`. Tiles look static |
| 5 | Jolie, https://jolieskinco.com/pages/hair-growth | "Why you need to remove chlorine and other contaminants" | Two columns, text left, tall static photo right, cream page | No text on the image. 2 x 3 grid of six items, 10 to 15 words each, tiny grey x-in-circle icons | seen, `jhair_0_y2770.jpg` |
| 6 | Jolie home, https://jolieskinco.com/ | Product tiles | Two tall tiles, one with a 720 x 900 looping video | Solid white plate bottom-left carrying name, rating, price. No pause control found | seen, `dev_jolie2_0_y1330.jpg` |
| 7 | Soft Services, https://softservices.com/products/buffing-bar | PDP, "Good For" | No mechanism visual at all. Three-column PDP | Six items with plain small black checks. Proof is a study line ("In a 2-month study of 28 participants") | seen, `soft2_0_y100.jpg` |
| 8 | Eight Sleep, https://www.eightsleep.com/product/pod-5/ | "What's the Pod?" and feature tags | Three cards with a small label above each title; a row of four 2 to 4 word tags | Text-only extraction; a promo modal blocked every screenshot | not seen |
| 9 | Ritual, https://www.ritual.com/ | "Our radical idea" | Claim headline plus a click-to-play video thumbnail | Text-only extraction | not seen |

Claims language to stay away from, seen in the wild: Blissal (above); Jolie ("can
irritate skin and potentially lead to eczema", "speeds up the loss of collagen");
Soft Services (keratosis pilaris, ingrown hair); Foreo ("Clinically proven", "Boost
collagen").

Not captured: Necessaire and Tushy (popups covered the page), Solawave, Dyson,
Therabody, Goshi, Act+Acre, Bushbalm, Kitsch (404 on guessed URLs), Hatch (only the
footer rendered). No other silicone body scrubber brand was reached.

### 4.3 What the sample shows

- Nobody in the sample puts a pill and a callout headline as live text on a moving
  video. Blissal burns them into the clip. Apple puts a short headline over a calm area
  and everything longer under the card. WHOOP keeps text off the video entirely. Oura
  and Jolie use solid plates. Every legible overlay used a calm area or a solid plate;
  none used a gradient that could be seen.
- A visible pause control appears on Apple and WHOOP, the two most polished sites with
  moving video. Blissal and Jolie have none.
- Six-item checklists appear three times (Blissal, Jolie, Soft Services). Blissal's 2 to
  4 words per item scans fastest; Jolie's 10 to 15 words is slow. The device brands use
  four items (WHOOP, Eight Sleep).
- Check-in-circle icons appear only on Blissal. Soft Services uses plain checks, WHOOP
  none.
- Large radii (about 24 to 30px) on Apple and Oura; our `rounded.lg` at 20px is in
  family. Foreo and Jolie are square-cornered.
- Serif heading beside sans list on a warm cream page (Oura) is the closest look to
  Desert Rose in the sample.

### 4.4 Where the reference is actually beatable

1. **Its text is pixels.** Burned-in text cannot be translated (we have fr-CA), read by a
   screen reader, selected, restyled, or edited in the theme editor, and it softens with
   video compression. It also fades out at every loop point. Live HTML text fixes all six.
2. **Its tiny pill is about 10px inside a 557px clip** and scales down with the card on
   mobile. Ours stays at `typography.label` size at every width.
3. **Its clip shows the problem, not the product,** in the frames captured. Ours has the
   scrubber in frame for all 20 sampled frames.
4. **It cannot be paused,** and there is no reduced-motion path visible.
5. **Four of its six bullets are claims** (bacteria, pores, collagen, circulation) and
   its headline is problem-agitation. Ours are checkable against the page and the video.
6. **Its accent is spent seven times** in a pale blue that is hard to see (thin checks,
   tiny pill). Ours is spent once.

## 5. Ranked proposals

Revised after the competitor capture. The main correction: the reference card is itself
a looping video with its text burned in (4.1), so "video instead of illustration" is no
longer claimed as an advantage anywhere below.

### 5.0 Decisions shared by all three

These follow from the evidence and are the same in A, B and C.

| Decision | Value | Why |
|---|---|---|
| Video aspect | 1:1, never cropped | The asset is 1080 x 1080 (0.3). |
| Text over moving pixels | None bare | Section 1.2: fails in every sample; a flat scrim needs 45%. |
| Pill | `typography.label`, uppercase, ink text on 16% rose tint (#F6DECF), `rounded.lg` ends | Ink on the tint is 13.95:1. Rose text on any tint fails (0.2). |
| Accent budget | One rose element in the section: the pill | DESIGN.md reserves tertiary; MOTION.md allows one active element per scene. The reference spends its accent seven times (six checks and the pill). |
| Check icons | 24px circle, 1.5px ink stroke, ink check, inline SVG | COMPONENTS.md section 5: static bold line-art in ink. Keeps rose for the pill. |
| Kicker | `typography.label`, ink at 78% | DESIGN.md: captions and metadata use ink at 78%, never taupe. |
| Section heading | `typography.h1` (Libre Caslon Display, 2.75rem, 400), clamped down on mobile as the live sections do | Same as the live `taurra-orbit` heading. |
| Checklist text | `typography.body` (Inter 1rem / 1.65), ink | Serif heading against sans list is the reference's type contrast, kept. |
| Section entrance | Fade plus 12px rise, 400ms, checklist items staggered 70ms, once | COMPONENTS.md section 9. |
| Card hover | None | The card is not clickable. COMPONENTS.md lift is for interactive cards. |
| Video behaviour | `muted loop playsinline preload="none"`, plays only while in view, poster on reduced motion | Already implemented in `sections/taurra-orbit.liquid`; reuse it. |
| Pause control | 44px circle, surface fill, ink icon, bottom-right of the video, 2px ink focus ring | SC 2.2.2 (section 2.1). The live section has none. |
| Brand mark | No separate wordmark | "taurra" is moulded into the scrubber's grip and readable in the poster and loop. A stamp would say it twice. |
| CTA | None | Matches the reference: education, not a conversion push. |
| All card text | Live HTML, editable section settings | The reference burns its pill, headline and wordmark into the clip (4.1). Live text translates to fr-CA, reads in a screen reader, and stays sharp. |
| PDP position | Replaces `taurra_orbit_skinreset` in the same slot | Avoids two "How it works" sections with one video (0.3). |

One gap in brand law to settle before a build: DESIGN.md has no type token between
`body` (1rem) and `h1` (2.75rem), and the callout headline in the card wants to sit
between them. Two ways to stay legal: set the callout in Inter 700 at 17px, which the
live `taurra-orbit` row titles already use, or approve one new sub-heading size. A and B
are specified with the first so nothing new is invented. See open questions.

### 5.A Specimen card (top pick)

Text gets its own band at the top of the card. The video sits below it, inset, uncovered.

**Grid**
- Desktop (990px and up): `45fr 55fr`, gap 48px, items centred vertically, wrap 1200px.
  At a 1200px wrap that is a 518px left column and a 634px card.
- Card: `components.card` (surface fill, `rounded.lg` 20px, 24px padding) plus the 1px
  hairline the live stage uses. Inside, top to bottom: text band, 24px gap, video
  586 x 586 with `rounded.md` 10px, caption. Card is about 634 x 750, roughly 5:6.
  For scale, the reference card is a 557px square at the same viewport.
- The left column will sit centred with open space above and below, as the reference's
  does. If it feels light against a 750px card, switch on the second lines drafted in
  3.3 rather than adding a seventh item.
- Mobile (under 750px): one column in the order heading, card, checklist. Card padding
  16px, video about 348px at a 412px viewport, card about 480px tall, so the whole card
  fits one screen. Checklist drops to one column so body stays at 1rem.
- If 750px is too tall on 13-inch laptops, cap the card at 600px wide (about 716 tall).

**Typography**
- Kicker: `typography.label`. Heading: `typography.h1`.
- Checklist: `typography.body`, 2 columns by 3 rows on desktop, 24px row gap, 12px
  between icon and text.
- Pill: `typography.label`. Callout: Inter 700, 17px, line-height 1.3, ink, 12px under
  the pill.
- Caption under the video: `typography.label` size without caps, ink at 78%.

**How the video replaces the illustration**
It takes the lower part of the card, where the reference's cutaway sits, but the text is
live type in dedicated whitespace above it and nothing overlays the picture except the
pause control. This is Apple's pattern from 4.2 (short text off the busy area, longer
text outside the footage) applied inside one card. Justification: ranked first in 2.6; ink on surface is 16.14:1 and
constant; the poster and Low Power Mode states look identical to the playing state; the
surface-coloured mat separates the cool grey backdrop from the sandstone page; and the
10px inner radius plus mat makes the video's baked-in inner frame read as a deliberate
passe-partout.

**Copy**
- Kicker: How it works
- Heading: What one pass looks like
- Pill: SURFACE VIEW
- Callout: Loose buildup lifts away as it glides
- Checklist:
  1. Lifts surface dead skin
  2. Leaves skin feeling smooth
  3. Works with light pressure
  4. Pairs with your usual wash
  5. Fits your daily shower
  6. Rinses clean in seconds
- Caption: Illustration. Stylised render, not real skin.
- Video alt text: Stylised animation of a silicone scrubber gliding across a skin
  surface, lifting loose dead skin and leaving a smooth finish.

**Better than the reference, specifically**
- The text is type, not pixels. The reference burns its pill and headline into the clip,
  where they fade out at each loop point and cannot be translated, read aloud, or
  edited. Ours is live, always present, and ready for fr-CA.
- The video shows the product working. The reference's captured frames show a skin
  block and no product; the scrubber is in all 20 sampled frames of ours.
- Every word passes AA on every frame because none of it is on the video: pill 13.95:1,
  callout 16.14:1. The reference's pill is about 10px tall inside the clip and shrinks
  with it; ours holds `typography.label` size at every width.
- One accent, pointed at the video. The reference spends its pale blue on seven elements.
- The copy describes what is on screen. Four of the reference's six bullets are claims
  we may not make (bacteria, pores, collagen, circulation) and its headline is
  problem-agitation. Each of ours traces to a line already on the PDP (3.1).
- The video can be paused and respects reduced motion, as on Apple and WHOOP (4.2). The
  reference clip autoplays with controls off.
- The picture is uncovered. The reference's plate and wordmark sit on top of its own
  visual.
- No logo stamp. The product signs the picture.
- An honesty caption on a 3D render, which the FTC net-impression point in 3.2 supports.
- Not claimed: the reference's mobile layout was not captured, so no comparison there.

**Build flags**
- `taurra-orbit` has `max_blocks: 4`. Six checklist items need a new section file
  (suggested name "Taurra How It Works", 19 characters; block name "Checklist item",
  14) rather than a seventh setting bolted onto the shared one.
- Section padding settings must be ranges in steps of 3 (the live schema uses 0 to 120,
  step 3, default 60). Internal gaps of 24 and 48 satisfy both the step-of-3 quirk and
  the 8/16/32 spacing scale; 16 and 32 do not divide by 3, so keep those inside CSS and
  out of theme settings.
- The pill is a plain element in a custom section. Do not use Shrine's badge block for
  it; that block is absolute-positioned only and this pill sits in flow.
- Colours through the `--dr-*` custom properties with fallbacks, as `taurra-orbit`
  does, not Shrine colour schemes.
- The check icon is new. `snippets/taurra-icon.liquid` appears to have only `timer` and
  `infinity` cases, and the Material Symbols subset is baked into `theme.liquid`, so
  inline SVG is the cheap route.
- Video and poster URLs can be copied from the `taurra_orbit_skinreset` settings.

### 5.B Plate on picture

This is the reference's own structure (a square video with a plate on it, 4.1), rebuilt
with live text. Closest to what Nadil saw in the screenshot.

**Grid**
- Desktop: `45fr 55fr`, gap 48px. Card 634 x 634, 1:1, `rounded.lg` 20px, overflow
  hidden, 1px hairline. Video fills the card edge to edge with no crop.
- Plate: opaque surface fill, `rounded.md` 10px, 12px by 16px padding, anchored 16px
  from the top and left, maximum 62% of the card width (about 390 x 100, roughly 10% of
  the picture).
- Mobile: at 380px the same plate would cover about 18% of the picture and the callout
  wraps to three lines. Under 750px the plate leaves the picture and becomes A's band.

**Typography**
- Same tokens as A. Callout Inter 700, 17px, two lines at most inside the plate.

**How the video replaces the illustration**
Full-bleed in the card, with an opaque plate and no scrim. Justification: G18 supports
shading only the area behind the letters, and an opaque plate fixes the contrast at
16.14:1 regardless of the frame. A scrim was measured and rejected (45%). The plate sits
top-left because the hand enters from the top right and the flakes fall bottom-left.

**Copy**
- Kicker: In the shower
- Heading: How The Polish works
- Pill: AT THE SURFACE
- Callout: A closer look at one pass
- Checklist:
  1. Glides over the surface
  2. Lifts surface dead skin
  3. Leaves skin feeling smooth
  4. Works with light pressure
  5. Lathers with your usual wash
  6. Hangs from its own hook
- Alt text as in A. No caption line (no room); the pill carries the framing.

**Better than the reference, specifically**
- Same silhouette, but the plate is live HTML over the video, so the text never fades
  with the loop and can be translated and read aloud.
- Opaque plate, so the text is legible on every frame without a gradient. Oura and Jolie
  do the same (4.2); the standard fix in the literature is a gradient scrim, which our
  system bans.
- Largest video of the three (634px against 586 and 500, and against the reference's 557).
- Product in frame, pause control, reduced-motion path, compliant copy and one accent,
  as in A.

**Where it is weaker than A**
- The plate hides the top-left of the frame, where the hand travels at about 2.5s and
  the back corner of the block sits from 5s on.
- The video's baked-in rounded inner frame shows inside the card's own 20px corners for
  the first half of the loop: corners inside corners.
- 634px square of cool grey-blue is the largest off-palette area on the page.
- The pink scrubber passes close to the rose pill.
- On mobile it turns into A anyway.

**Build flags**
- Everything in A, plus: the plate is absolutely positioned inside a
  `position: relative` card. That is custom CSS, not the Shrine badge block; keep it
  that way so the badge quirk does not apply.
- The pause control and the plate must not overlap at the smallest desktop width (990px).

### 5.C Single panel

One wide card holds everything. The section heading and the callout become one line.

**Grid**
- Desktop: one card across the 1200px wrap, `rounded.lg`, 24px padding, hairline.
  Inside: text column `1fr`, video 500 x 500 (`rounded.md`), gap 48px. Text column is
  about 604px, so the inner split is 55/45 text to video. Card about 1200 x 548, 2.2:1.
- Mobile: video first at full card width, then pill, heading, one-column checklist, all
  inside the card. About 790px tall at a 412px viewport.

**Typography**
- Pill doubles as the kicker: `typography.label`.
- Heading: `typography.h1`, inside the card. This removes the need for a callout size
  that DESIGN.md does not define.
- One supporting sentence: `typography.body`, ink at 78%.
- Checklist: `typography.body`, 2 by 3, cells about 290px.

**How the video replaces the illustration**
It occupies the right part of the card with all text in dedicated whitespace beside it.
No overlay. Same legibility argument as A.

**Copy**
- Pill: HOW IT WORKS
- Heading: Made for the surface
- Supporting line: Loose buildup lifts away with each pass.
- Checklist:
  1. Works with your usual wash
  2. Fits your daily shower
  3. Lifts with soft silicone bristles
  4. Lathers with light pressure
  5. Rinses clean in seconds
  6. Hangs from its own hook
- Alt text as in A.

**Better than the reference, specifically**
- One heading instead of two competing ones (the reference has a section heading and a
  card headline of similar weight).
- Shortest of the three on desktop (about 548px against 750 and 634), on a PDP that
  already has 13 sections.
- The whole section is one object, so it screenshots cleanly for ads or email.
- Video, legibility, accent and copy advantages as in A.

**Where it is weaker than A**
- Smallest video (500px), and the visual is the minor column. That inverts the
  reference's emphasis and undersells the one thing the reference lacks.
- Surface on sandstone is 1.1:1, so a 1200px card depends on its hairline to read as a
  card at all.
- Tallest on mobile.

**Build flags**
- As A. The heading lives inside the card, so the section needs no separate head block.

### 5.1 An embellishment considered and held back

`taurra-orbit` already highlights its list rows in time with its video (`timeupdate`
drives an active row and a 2px progress line). The same could tick the three mechanism
items in step with the Skin Reset loop. Held back for launch on two grounds: highlighting
"Leaves skin feeling smooth" at the moment the render shows a smooth surface turns a
sensory line into an implied result, which is the net-impression risk in 3.2; and the
`taurra_orbit` section directly above already uses the pattern, so repeating it would
read as the same section twice.

---

## 6. Recommendation

Build A, the specimen card. The measurement in 1.2 settles the main structural question:
this video cannot carry bare text in its upper two thirds on any frame, and the only
scrim that fixes it (45%) flattens the render, so the text needs its own ground. A gives
it that ground inside the same card, which keeps the reference's ingredients (serif
heading, six checked items, a labelled card with a pill and a callout above a skin
cutaway) while fixing the things the reference gets wrong: its text is burned into the
clip, it cannot be paused, its accent is spent seven times, and most of its bullets are
claims we may not make. A is also what B turns into on mobile, where most PDP traffic
is, so building B means building A anyway plus a desktop-only plate that covers part of
the proof. C is the fallback if page length matters more than video size. All three
reuse the uploaded video and poster and the in-view playback logic already in
`sections/taurra-orbit.liquid`; the net new work is one section file, one inline check
icon, and a pause button.

## 7. Open questions for Nadil

Compliance
1. Is "Leaves skin feeling smooth" acceptable as a sensory line beside a render that
   shows a smooth surface? It is the one checklist item marked caution.
2. Do you want the caption "Illustration. Stylised render, not real skin." under the
   video? I recommend it; the compliance owner should confirm the wording.
3. The live PDP already carries wording this spec bans (3.9: bacteria, anti-mold,
   eczema, keratosis pilaris, hypoallergenic). Should that get its own cleanup spec? A
   compliant new section does not make the page compliant for Meta review.
4. The page gives two rinse times ("5-second rinse" and "30 Sec"). The checklist says
   "in seconds", which is true under both. Which is right?

Placement
5. Confirm the new section replaces `taurra_orbit_skinreset` in its current slot (after
   `taurra_orbit`, before `taurra_ritual`). If you want both, the live one needs a new
   kicker and heading, because it already says "How it works".
6. "Similar" to the reference: the silhouette (a square video with a plate on it, which
   is B) or the ingredients (which is A)? The reference turned out to be a video with
   burned-in text, not an illustration, so B is the literal match and A is the upgrade.
7. Six items was the brief and matches Blissal. The device brands in the scan use four.
   Keep six?

Brand law gaps
8. DESIGN.md has no type size between `body` and `h1`. A and B set the callout in Inter
   700 at 17px (already used for row titles in `taurra-orbit`). Approve that, or add a
   sub-heading token?
9. Checks are specified in ink with the pill as the only rose element. The reference
   colours its checks. Do you want rose checks? It would break the one-accent reading
   as I understand it.
10. COMPONENTS.md says "no autoplay anywhere" under sliders. I read that as slider
    auto-advance, since the live `taurra-orbit` already plays its video in view. Confirm.
11. MOTION.md says kickers are taupe; DESIGN.md says taupe fails AA at caption size. I
    followed DESIGN.md (ink at 78%), as the live sections do.

Asset reuse and the live section
12. The Skin Reset render has a cool grey-blue backdrop and a baked-in rounded inner
    frame for its first five seconds. A hides both reasonably well. No regrade is
    proposed, per the spec, but say so if you would rather fix it at the source.
13. Two defects in the live `taurra-orbit` section turned up while reading it: the
    video's `aria-label` is hard-coded to "turning slowly on a pedestal", which is wrong
    for the Skin Reset instance, and there is no pause control (SC 2.2.2). Fix in this
    build or separately?
14. fr-CA drafts in 3.8 need a native reviewer, and the build spec needs to say how
    section strings get translated on this store.

## 8. What was not checked

- No loop was watched playing on any competitor site; all observations are single frames.
- The reference's mobile layout was not captured.
- The FDA cosmetic-versus-drug page and the Ad Standards Canada guideline were not
  retrieved; Meta policy URLs came from search results and were not opened.
- Apple HIG, Material, Smashing and Baymard guidance on text over media was not retrieved.
- The contrast sampling is 2 frames per second at 360px.
- Whether each out-of-lane phrase in `product.json` is visible on the live page.
- Nothing was built, so the pixel sizes in section 5 are arithmetic from a 1200px wrap,
  not measurements of a render.
