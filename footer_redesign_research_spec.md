# Research + mockup spec: Taurra footer redesign ("bigger/bolder" treatment)

## Deliverable
Write research findings to `footer_redesign_research.md` in this repo (incremental writes —
append each section as you finish it, don't buffer to the end), AND build a rendered HTML
mockup at `mockups/footer-redesign-proposal.html` showing 2 ranked design options side by
side. This is a MOCKUP-FIRST task per `shrine-theme-ops/references/mockup-first-proposals.md`
— a research doc alone is not an acceptable deliverable, a rendered, screenshotted mockup is
required.

## Context — what's being upgraded and why
Owner was shown 3 competitor footers (Grovo+, Grüns x2) as reference points — NOT to clone,
but as structural/tonal inspiration for making Taurra's current footer "bigger/bolder,
better." Current Taurra footer (`sections/footer.liquid`, live at taurra.store) is
functional but visually quiet: dark charcoal background, 4 columns (brand blurb, product
links, about/support links, newsletter signup), a thin language/copyright bar below. No
social icons currently show (the settings exist — `social_facebook_link`,
`social_instagram_link`, `social_tiktok_link` etc in `config/settings_data.json` — but are
all blank right now; real handles will be supplied separately, don't invent URLs).

Common structural ingredients across all 3 references worth considering (name them for
their STRUCTURE, not to copy their brand/content):
- A large, bold display-type brand name or tagline treatment dominating the lower portion
  of the footer (oversized wordmark or a short brand phrase) — a strong visual "anchor"
  moment, not just small-type navigation
- Newsletter/email capture positioned prominently, often top-left, with a clear incentive
  (a discount %) and a short privacy/consent line
- Nav links organized into clearly labeled categorized columns (not a flat link dump)
- Social icons given real visual weight (not tiny/afterthought)
- A distinct legal/compliance disclaimer block set apart visually (boxed/bordered) from
  general nav links
- Copyright + policy links as a clean, low-visual-weight final line

## Research tasks (cite sources for every claim, this is a research+design task not just a
build task)
1. Web-search for current (2026) DTC/e-commerce footer design best practices — what
   converts, what increases newsletter signup rate, how brands create a strong "closing
   moment" on a page via footer design. Cite real sources.
2. Identify 4-6 more real DTC brand footers (beyond the 3 references already shown) in a
   similar quiet-premium/home-goods/wellness category as Taurra (bathroom storage, home
   organization, premium minimalist brands) for additional structural inspiration — note
   what's genuinely well-designed vs. what's just loud. Cite real URLs/screenshots where
   possible (web_extract or screenshot description).
3. Read the CURRENT live Taurra footer for ground truth: fetch `https://taurra.store` (or
   use `sections/footer.liquid` + `sections/footer-group.json` in this repo) — confirm the
   exact live structure, current copy strings, computed colors/fonts, and what
   `section.blocks` exist already (don't propose rebuilding from scratch if good content
   already exists — note what to KEEP vs what to ADD/CHANGE).
4. Check DESIGN.md / COMPONENTS.md / MOTION.md in this repo (read them) for the Desert Rose
   token system, type scale, radius/spacing rules, and motion rules that the proposal MUST
   respect — this redesign upgrades footer STRUCTURE/IMPACT, it does not invent a new
   palette, swap the brand font, or add gradients. Any "big bold brand text" treatment must
   use the EXISTING Taurra wordmark styling already live elsewhere on the site (check header
   for the current wordmark treatment/font) scaled up, not a new typographic treatment.
5. Decide and justify: what should the big/bold "anchor" element actually SAY for Taurra —
   given the brand is a quiet-premium no-drill bathroom storage brand (not gummies/
   supplements), propose 3 candidate short taglines or just the oversized wordmark alone
   (your call which reads better for this brand — argue it, don't assume loud = right for a
   "quiet-premium" positioning). Do NOT invent product claims — any benefit-style copy must
   be checked against real, already-approved claims elsewhere on the site (grep
   DESIGN.md/COMPONENTS.md or the PDP copy for existing approved language), never fabricated
   new claims.
6. Newsletter signup: what % discount (if any) is Taurra currently offering anywhere on the
   site already (check PDP, check any existing popup/signup) — reuse real existing offers,
   do not invent a new discount percentage that isn't already approved/live somewhere.

## Design proposal requirements (for the 2 ranked mockup options)
- Both options stay Desert Rose: sandstone #F5E6D8, dusty-rose #D97B5A (CTA/accent only),
  ink #1F1410, Libre Caslon (display) + Inter (body). No gradients. No new colors — if you
  genuinely need the icon-only blush #F2BFA6 supporting tone for a decorative touch, that's
  fine (documented in DESIGN.md), nothing else new.
  **IMPORTANT exclusion: #C86848 is the brand's reserved store-wide colored-headline-word
  accent (used for a single highlighted phrase in multiple PDP sections already) — do NOT
  reuse it generically in this footer; if a highlight color is needed, it's #D97B5A
  (dusty-rose, the CTA color) only, to avoid diluting #C86848's distinct meaning elsewhere.**
- Option A and Option B should differ meaningfully in STRUCTURE/emphasis (e.g. one leans
  harder into the oversized wordmark moment, the other leans harder into a richer nav+social
  presence) — not two near-identical variations.
- Both must keep: newsletter capture, categorized nav columns, social icons (styled
  prominently but handles left as placeholder `#` hrefs — real URLs added later), copyright/
  policy line. Both may ADD the oversized brand-text anchor treatment if you judge it fits
  this brand's quiet-premium voice — or argue why NOT to include it for one of the two
  options, if you think restraint reads better for Taurra specifically. Make the case either
  way, this is a real design decision, not a foregone conclusion just because the references
  had it.
- No exclamation marks in any copy (brand voice rule). Keep all copy quiet-premium, no hype
  language.
- Respect margin-in-steps-of-3 rule, Libre Caslon for display type as already used in
  headings elsewhere (verify exact font-family name from DESIGN.md).

## Build + verify (per mockup-first-proposals.md workflow)
1. Build the HTML mockup with real Desert Rose tokens, real copy, side-by-side labeled
   Option A / Option B.
2. Screenshot at desktop width and mobile width (Playwright, deviceScaleFactor 2).
3. Vision-QC your own screenshot for clipping/overlap/misalignment; fix and re-render;
   verify fixes by measuring bounding boxes, not just by eye.
4. Write the research doc with cited sources, the taglines/copy decision reasoning, and a
   clear recommendation of which option (A or B) you'd ship and why.
5. Do NOT touch any live theme file — this is mockup/research only, not a theme-code change.
   Do NOT write to `sections/footer.liquid` or any other live file.

## Output
- `footer_redesign_research.md` (incremental writes, cited sources, tagline reasoning,
  final recommendation)
- `mockups/footer-redesign-proposal.html` (both options, real tokens/copy)
- Screenshot paths reported at the end (desktop + mobile, both options)
