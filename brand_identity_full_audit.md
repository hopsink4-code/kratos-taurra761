# Taurra brand identity: full research and gap audit

Date: 2026-11-29. Model: Opus 5.5 (claude-opus-5-5). Read-only audit. No marks, palettes or mockups were generated, no audited file was edited, and nothing below picks a winner. That decision is Nadil's.

**Short answer (details in the final section):** the main gap is **pick one and commit**. Taurra has at least five unreconciled identity threads, four mark candidates and five palettes. None of them has been tested on a single stranger, and none has shipped. Making something more unique is secondary. It applies only to the mark, and only after a direction is chosen. Taurra does not need more documents built on top of unconfirmed ones.

---

## Part 1: what a complete brand identity system contains (research)

### 1.1 Strategic and verbal foundation
- **Purpose, vision, mission and values** come first, and everything else derives from them. Neumeier's test is the "onlyness statement": *"(company) is the only (type) that…"*. In his words: "If you can't say why your brand is both different and compelling in a few words… fix your company." [S5] A brand is "a customer's gut feeling" and is "built by customers", not declared by the company. [S6]
- **Positioning.** Moore's template is: *For [target] who [need], the [product] is a [category] that [benefit]. Unlike [alternative]…* Dunford reverses the order of work: competitive alternatives, then unique attributes, then value and proof, then target market. Category comes **last**. [S9] Taurra's research already found the real alternatives: Konsilee owns the warm design-object scrubber position, and generic silicone scrubbers own price.
- **Archetype and personality.** Mark & Pearson: "Every strong brand has an identifiable archetypal core", and "every archetype has a shadow". The 12 archetypes sit in four drives: Independence (Innocent, Sage, Explorer), Mastery (Hero, Outlaw, Magician), Belonging (Everyman, Lover, Jester) and Stability (Caregiver, Creator, Ruler). [S8] An archetype is a tool for keeping voice consistent, not a requirement. Choosing one deliberately, or deliberately not choosing, is better than having one by accident.
- **Brand promise and messaging hierarchy.** The usual stack is promise → three or four message pillars → proof points per pillar → tagline. A voice guide supplies the rules: do/don't pairs and words used/never used. [S13]
- **Naming system.** Neumeier gives seven criteria for a name: distinctiveness, brevity, appropriateness, easy spelling, likability, extendibility and protectability. [S6] The trademark spectrum below applies to product names as well.

### 1.2 Visual identity system
- **Full checklist** [S13]:
  - **Logo set:** primary, horizontal lockup, mono, reversed, favicon or app-icon crop, minimum sizes, clear space, misuse examples.
  - **Colour:** roles (ground, ink, accent, support), values in hex, RGB and CMYK, WCAG contrast pairs, dark mode.
  - **Type:** families and the job each does, a scale, licensing.
  - **Photography:** art direction plus a stock-photo policy.
  - **Iconography:** grid, stroke, filled or outlined.
  - **Layout and pattern:** grid and pattern rules.
  - **Motion:** easing and durations.
  - **Implementation:** design tokens and data-visualisation rules.
- **Ownability of a mark (USPTO spectrum)** [S7], from strongest to weakest:
  - **Fanciful:** an invented form.
  - **Arbitrary:** a real form with no link to the product.
  - **Suggestive:** hints at the product.
  - **Descriptive:** weak.
  - **Generic:** cannot be a trademark at all.

  A dune or mountain mark for an earth-toned brand is suggestive at best, and mountain silhouettes are among the most crowded territories in logo design. A wordmark set in a stock typeface is weakly protected unless the letterforms are modified.
- **Visual equity** is memory built through repeated, consistent exposure. Romaniuk: "The natural state of memory is to decay". Assets refreshed too often turn "a long-term investment similar to a classic suit… into a single season fashion item." [S2]

### 1.3 Brand architecture (reused from `full_brand_and_pdp_redesign_research.md`, not re-researched)
- That research already covered Glossier, Rhode, Fellow and Our Place. Its conclusion holds: for a one-SKU brand growing into a catalogue, use a **branded house**, where the master brand carries everything and products get short, consistent sub-names.
- Aaker's spectrum also makes the branded house the default. It stays the default unless a product needs its own associations, faces a channel conflict, or would put the master brand at risk. [S10]
- Taurra currently has three naming schemes competing for that sub-name job:
  - TR-01 part numbers (Bench),
  - "The + earth word" (CLAUDE.md, and the landform rebuild),
  - a weft per collection (Run B).

### 1.4 Distinctiveness (Ehrenberg-Bass)
- **Distinctive brand assets** are sensory cues (colour, shape, character, sound, pattern) that trigger the brand name *without the name being present*. Their job is identification, not meaning. Romaniuk lists using assets to convey meaning instead of to identify as a common mistake. [S3, S4]
- **Measurement grid** [S1]. Fame is the share of category buyers who name the brand when shown the unbranded asset. Uniqueness is the share naming *this* brand among everyone who named any brand.
  - **Use or lose:** high fame, high uniqueness.
  - **Investment potential:** low fame, high uniqueness. This is where every new Taurra asset would start.
  - **Avoid solo use:** high fame, low uniqueness.
  - **Ignore or test:** low on both.
- **How to test:** show the asset with no brand and no list of brands, set cut-offs in advance, and repeat every 1–2 years. [S1]
- **Hard numbers:** only about **4% of brand colours** and **6% of taglines** tested were uniquely linked to the right brand. Characters and logos score highest, and shapes score well. [S4] **Colour alone almost never becomes ownable.** It only works when paired with a shape, character or pattern.
- **Preference polls are invalid** for choosing assets, because people "undervalue consistent assets, and over value the new and novel". [S2] This is directly relevant: "I don't like it, it's basic" is a preference reaction, not a distinctiveness test.
- **Too many assets** makes each one "vulnerable to erosion". [S2] Pick a short menu and execute it "for contrast against the visual and audio environment". [S3]
- **Why identities read as templates ("blanding"):** the brain files a look under "generic" when it matches the category default (beige, a serif display face, soft rose, a sans body face). Distinctiveness predicts recall. [S12] The redesign research already found this on the live site, along with eight persuasion devices in the buy box and six tells it shares with the Ghar Soaps anti-pattern.

### 1.5 Governance
- The common failure is the "Final_Final_v7" PDF. The standard answer is **one centralised, version-controlled source of truth** with an owner, a changelog and explicit status labels (proposed / approved / deprecated). [S11] The same source reports that 95% of companies have guidelines and 81% still struggle with off-brand output. Having the document is not enough without a single source of truth and enforcement. (S11 is a vendor source, so treat the statistic as directional.)

### Sources (all fetched and read this session)
| # | Source | What it contributed |
|---|---|---|
| S1 | wepushers.com/frameworks/distinctive-brand-assets | Romaniuk's fame × uniqueness grid, the unbranded test method, re-survey cadence |
| S2 | marketingscience.info, "Q&A: seven costly sins of brand identity" (Romaniuk, Ehrenberg-Bass) | Refresh risk, invalidity of preference polls, memory decay, too-many-assets erosion |
| S3 | marketingscience.info, "Brands need distinctive assets" | Assets as a menu of sensory cues, contrast against the category environment |
| S4 | tianpan.co summary of Romaniuk, *Building Distinctive Brand Assets* (2018) | 4% colour / 6% tagline uniqueness rates, ranking of asset types, identification vs meaning |
| S5 | condensed.io, "The onlyness statement" (Neumeier) | The onlyness template and test |
| S6 | valchanova.me summary of *The Brand Gap* / *Zag*; peachpit.com article p=2437847 | Brand as gut feeling, seven name criteria |
| S7 | uspto.gov/trademarks/basics/strong-trademarks | Fanciful → generic distinctiveness spectrum |
| S8 | thebrandarchetypes.com, Mark & Pearson (2001) | Archetypal core, shadow, four drives (site's own quadrant labels corrected) |
| S9 | pmmkb.com (Moore template); nateliason.com notes on Dunford, *Obviously Awesome* | Positioning template and the order of positioning work |
| S10 | brandingstrategyinsider.com (2024, Aaker spectrum); Wikipedia "Brand architecture" | Branded house as default, conditions for departing from it |
| S11 | frontify.com, "The future of brand governance is machine-readable" (vendor) | Single versioned source of truth; 95% / 81% statistic |
| S12 | milkshake.agency, "Blanding pandemic"; designandpaper.com sans-serif backlash piece | Why identities read as templates |
| S13 | michaelbell.co.uk, "What is a visual identity system"; columnfivemedia.com visual identity checklist | Full visual-identity component checklist |

Limits:
- **Unreadable:** two PDFs could not be extracted (contagious.cz Romaniuk PDF, HubSpot architecture chapter).
- **Not fetched:** Pentagram, Landor and Wolff Olins case studies.
- **"Glance test":** there is no academic source for it. The unbranded recognition test in S1 is the supported proxy, and it is what this audit uses.
- **Secondary sources:** several Ehrenberg-Bass points come via summaries of Romaniuk (S1, S4) rather than the book itself.

---

## Part 2: what Taurra actually has (honest inventory)

### 2.1 The threads (all opened and read)
| # | Thread | File(s) | Status in its own words | Mark | Palette | Type |
|---|---|---|---|---|---|---|
| T0 | **Desert Rose (live)** | `DESIGN.md` (+ `MOTION.md`, `COMPONENTS.md`) | Law for the live theme | Clay wordmark only | #1F1410 / #9E7B6E / #D97B5A accent / #F5E6D8 / #FBF1E5 / #F2BFA6 | Libre Caslon Display + Inter |
| T1 | **Bench** (Concept A r2) | vault `BRAND-IDENTITY-2026.md` | "PROPOSED LAW, pending confirmation". Nadil: "competent but NOT unique" | Existing wordmark, **no symbol** | Bench/Plate/Scribe/Graphite/Carbon + **Signal #1C3FD1** + Mist | Archivo + Geist Mono |
| T1b | **Cove** | `mockups/identity-showcase/` | Proposed after Bench. Not in the spec's list | Cove mark | Earth neutrals, no blue | Newsreader + Hanken |
| T2 | **Run A, Lull Tile** | `run-a/run-a-notes.md`, guide-a | Nadil: palette and type "absolutely amazing", mark "basic" | r·a gap mirrored 4 ways, tessellating (zellige prior art admitted) | Chalk/Oat/Pumice/Sage/**Bay**/Carbon/Umber/Clay | Newsreader + Hanken Grotesk + DM Mono |
| T3 | **Run B, The Draft** | `run-b/run-b-notes.md`, guide-b | Pending verdict | 4-shaft weaving draft, a weft per collection | Raw/Ash/Woad/Weld/Clay/Madder/Indigo/Carbon | Bodoni Moda + Instrument Sans + Fragment Mono |
| T4 | **Basin window** | `logo-only/logo-notes.md`, taurra-mark-final | Picked in the logo-only run | Basin window A1, Bay home colour | Run A | Run A |
| T5 | **Earth landforms / dune** | `the-lull-earth-rebuild(.html, -notes.md)` | Awaiting verdict | **Oat dune = brand mark**, plus 7 more landforms | Run A hexes | Run A |
| T6 | **Mission doc** | `brand-mission-identity.md` | Claims to be built on "Desert Rose palette… and the 8-landform device… locked" | (assumes dune) | (claims Desert Rose; the landforms are actually Run A) | — |
| R | Research track | `full_brand_and_pdp_redesign_research.md`, continuation spec, `research-notes/cross-category-findings.md`, `cro-compliance.md` | Research, not identity | — | — | — |

Plus `CLAUDE.md` describes a sixth palette by name only (Bone/Sand/Clay/Mist/Onyx) and an outdated product line (hero "The Ledge", with Grip/Pool/Sheen/Dune/Reel), while the live hero product is The Polish scrubber.

### 2.2 Inventory
Key: **(a)** nothing written, **(b)** one settled version, **(c)** competing versions, **(d)** partial.

| Element | Grade | Where, and how the versions differ |
|---|---|---|
| **Purpose** | **(d)** | Only in T6: "the ten minutes a woman spends alone in her bathroom". Unconfirmed, and T6 lists 7 open confirmations. |
| **Vision** | **(d)** | Only in T6 (a room filled with 8 objects). It is tied to the 8-landform device, so it falls if T5 is not chosen. |
| **Mission** | **(d)** | Only in T6. Unconfirmed. |
| **Values** | **(d)** | T6 has five values (Unhurried; Exact, not impressive; One quiet system; Honest about limits; Hers). They match the T1 voice and the cro-compliance never list, but nobody has confirmed them. |
| **Positioning** | **(c)** | T1: for women, "a maker who catalogues instead of sells", neutral grounds with warmth from the product. T6: a ritual and "one quiet system" positioning. R: the real competitive frame (Konsilee owns warm design-object; dropshipping tells). No Moore or Dunford statement exists in any file, and no onlyness statement. T6 openly notes its conflict with T1's neutral-ground rule. |
| **Archetype / personality** | **(a)** | No thread names an archetype. Personality is implied by voice lines only. |
| **Voice** | **(c)**, mostly consistent | CLAUDE.md: "premium, minimal, quiet-premium, no exclamation marks". T1: "exact and unhurried, with warmth in the spaces between the facts" plus house rules. T6 values. cro-compliance never list. These mostly agree. Missing: a single doc with do/don't pairs and a word list. |
| **Naming system** | **(c)** | CLAUDE.md: "The + earth word \| function" (Ledge, Grip, Pool…). T1: TR-01 part numbers plus "The + word". T3: a weft per collection. T5: a landform per product ("the dune for the sand scrubber"). Live variant names: Pink/Gray/Black. Proposals use rose/stone/ink. |
| **Logo / mark** | **(c)** for the symbol; **(b)** de facto for the wordmark | The clay **#B98B6F wordmark** is the only element that is the same in every thread, and it is live. Symbol candidates: Lull Tile (T2), Draft (T3), basin window (T4), dune (T5), cove (T1b). T1 has no symbol. None are confirmed or trademark-searched. T4 itself recommends a WIPO/USPTO visual search before filing. |
| **Colour palette** | **(c)** | Desert Rose (T0, live) vs Bench + Signal blue (T1) vs Run A earths with Bay (T2/T4/T5) vs Run B "Eight dyes" (T3) vs the CLAUDE.md token names. T6 cites Desert Rose while depending on Run A colours. Of these, only T2 has a positive verdict from Nadil. |
| **Type system** | **(c)** | Caslon + Inter (live) vs Archivo + Geist Mono vs Newsreader + Hanken + DM Mono (T2, plus Newsreader + Hanken in the cove) vs Bodoni Moda + Instrument Sans + Fragment Mono. Four systems. |
| **Photography rules** | **(d)** | T1 only: the plate, dry/wet pairs, lifestyle kept separate. R adds a dry/wet device idea. Missing: lighting, casting, skin-tone range, retouching and AI-image policy. AI imagery is already used heavily, and there is a known moderation recipe in memory, but no written policy. |
| **Motion rules** | **(c)**, minor | `MOTION.md` (law): 150/250/400/300 ms, springs, bezier(0.16,1,0.3,1), accent #D97B5A, plus a sound palette for ads. T1: 150 ms, 250–300 ms, the same bezier. They are close, but MOTION.md's colour rules are tied to Desert Rose. |
| **Governance / version of truth** | **(c)**, the root problem | Three things each act as "the truth": `DESIGN.md` is law for the live site, `BRAND-IDENTITY-2026.md` is "PROPOSED LAW", and T6 claims "locked". On top of that, the vault note `2026-11-28-identity-v2-continuation-complete.md` wrongly calls Bench "the only confirmed identity for the live site", and `CLAUDE.md` names a palette and product line that exist nowhere else. There is no owner, no changelog and no status register. |

### 2.3 What is live (quick check, 2026-11-29)
- **What I fetched:** meks3s-ff.myshopify.com redirected to taurra.store/en-ca (HTTP 200). Live theme: "shrine-theme-pro", id 193475608946.
- **Desert Rose is live:**
  - #D97B5A appears 19 times, #F5E6D8 4 times, #FBF1E5 3 times.
  - "Libre Caslon" appears 6 times.
  - The header logo is `taurra-wordmark-vector-clay-correct.png`.
- **Nothing from the other threads is live.** Signal blue #1C3FD1, Oat #E8E0D4, Bay #4E5A4B and Indigo #26324A each appear 0 times, as do Archivo, Newsreader and Bodoni. The local theme also contains none of these hex codes.
- **Persuasion strings are gone.** "BEST SELLER", "SOLD" and "Happy Customers" each appear 0 times on the homepage, so those dropshipping tells are no longer on that page. I did not re-check the PDP.
- **Verdict: T1–T6 are all mockup-only.**

---

## Part 3: do we need more uniqueness?

### 3.1 Glance-test reading of each candidate
- **No candidate has been tested on a single stranger.** The grades below are a desk judgment against the S1–S4 criteria: a fanciful or arbitrary form, contrast against the category, and survival at 16px. They are hypotheses for a real unbranded test, not results.

| Candidate | Desk read | Why |
|---|---|---|
| **Lull Tile** (mark) | Likely **generic** | Geometric tessellation with admitted zellige prior art. T4's own notes rejected it as an "anonymous geometric block". |
| **Basin window** (mark) | **Borderline** | Simple and arbitrary for the category, but its own notes admit it reads as a "T" or "I" at 16px and is only "a window" at 12px. A rectangle silhouette has low uniqueness. |
| **The Draft** (system) | **Most novel on paper** | Weaving notation is fanciful for bath care, with no prior art found as a brand. Its risks are clogging at small sizes and reading as too technical. It is a pattern system more than a mark. |
| **Dune / landforms** (device) | **Mark generic; the system has potential** | Its own notes: "The silhouettes alone are not ownable; the rule… pairings are". Mountains and dunes are the most crowded logo territory, and the dune is weak at 16/32px. The ownable idea is the *rule* (one landform per colour per product), which is a system asset, not a mark. |
| **Cove** (mark) | **Untested** | Nadil moved past it. Not graded further. |
| **Desert Rose** (palette) | **Generic** | Beige, rose and Caslon is the category default ("blanding"). R already flags it as part of the dropshipping read. |
| **Bench + Signal blue** (palette) | **Distinct in category, wrong-feeling to Nadil** | A cobalt accent is unusual in bath care, but Nadil ruled the whole direction "not unique". |
| **Run A earths** (palette) | **Liked, not ownable alone** | Muted sage, oat and bay overlap Skims-style earth palettes. Per S4, about 4% of colours become uniquely linked to a brand. It can only become an asset paired with a shape or pattern. |
| **Run B Eight dyes** (palette) | **Somewhat distinct** | Woad, Weld and Madder are richer and less "beige". The story is ownable. The colours alone, as with every palette, mostly are not. |

### 3.2 The plain answer
- **It is both, but mostly pick and commit.**
  - The palette and type are effectively solved in Nadil's own words (Run A: "absolutely amazing"). They are just not confirmed or written into the one doc that governs.
  - Colour cannot carry uniqueness on its own (S4), so more palette exploration will not fix the "not unique" feeling.
- **More uniqueness is needed in exactly one place: the symbol or device.**
  - None of the four marks is strong at small sizes.
  - The most ownable ideas found so far are *systems*: the Draft weave and the landform-per-colour rule. A lone glyph has not been.
- **Continuing to make new marks without a test repeats the S2 trap.** Each new round is judged by preference ("basic", "not unique"), which Romaniuk shows is the wrong instrument.
- **What should settle it:**
  1. One direction, confirmed.
  2. An unbranded test with 15–30 people in the target audience.
  3. A trademark knockout search.

### 3.3 What no thread has covered at all
1. **Unbranded distinctiveness testing.** No candidate has been shown to anyone outside the build loop.
2. **Trademark clearance.** There is no search on "Taurra" in classes 21 and 3, and no visual search on any mark. T4 recommends one; it has not been done.
3. **Customer research.** Purpose, values and positioning were written from desk research. There are no interviews or review mining with real buyers, and the 12 PDP reviews are an unverified CSV import (see memory).
4. **A written positioning statement** in Moore or Dunford form, or an onlyness statement.
5. **A brand promise and messaging hierarchy.** Approved-claims exists as a list, but there is no pillar → proof structure.
6. **An archetype decision**, even a deliberate "none".
7. **A packaging and unboxing system**: box, insert and label. The care-label idea in R is the nearest thing.
8. **Full logo-set specs**: clear space, minimum sizes, misuse, favicon, social avatar.
9. **A photography and AI-image policy**: casting, skin-tone range, retouching limits, disclosure.
10. **A governance file**: one source-of-truth register with owner, status and changelog.

Sonic identity is partly started: `MOTION.md` has an ads sound palette. That is enough for now.

---

## What Taurra needs, in priority order

1. **One governance file that says which version is the truth.** This is a single register (for example `BRAND.md`) that lists every element above as live, proposed or retired, has one owner (Nadil) and keeps a changelog. Today three files each claim to be law or "locked", one vault note misstates what is confirmed, and every new document builds on a different base.

2. **Nadil confirms one palette and type system.** He chooses between keeping Desert Rose, Run A (which he already praised), Run B or Bench, and the choice is recorded in the register. Colour and type sit under every other asset, and his existing praise of Run A means this may be a confirmation rather than new work.

3. **Nadil chooses which kind of distinctive asset Taurra will own.** The choice is between a standalone symbol (basin window or a successor), a pattern or notation system (the Draft), or a rule system (one landform per colour per product). The research shows systems and shapes beat colour, and every candidate so far has been judged as a lone glyph by preference, which is why each round ends in "basic".

4. **An unbranded glance test of the two or three finalists.** Show each finalist without the name to 15–30 women in the target audience, with no list of brands, and set the pass mark in advance (S1 method). This replaces taste rounds with evidence and is the only real way to answer "is it unique enough".

5. **A trademark knockout on the name and the chosen mark.** Run a USPTO/CIPO/WIPO word search for "Taurra" (classes 21 and 3) and a visual search on the finalist mark. Owning a distinctive asset is pointless if it cannot be protected, and nobody has checked yet.

6. **Rewrite positioning, purpose and values against the confirmed direction.** Produce one Dunford-order positioning statement and an onlyness line, then re-confirm or revise T6's purpose, vision, mission and values. T6 currently rests on a false premise ("Desert Rose + landforms locked"), and the vision depends on a device that may not be chosen.

7. **Lock the naming system.** Pick one of "The + earth word", TR-01 part numbers, weft per collection or landform per product, and align variant names (Pink/Gray/Black vs rose/stone/ink). Every future product, URL and SKU inherits this, and CLAUDE.md still names a product line that does not exist.

8. **A short voice and messaging page.** One page with do/don't pairs, a word list, three or four message pillars each with approved proof (from approved-claims and the never list), and an archetype decision. The voice is already mostly consistent across files, so this is fast, and it stops claim drift like the 2026-11-22 sweep and revert.

9. **Photography, AI-image and packaging rules.** Define plate and dry/wet rules, casting and skin-tone range, retouching and AI disclosure limits, and the box and insert. These are the most visible brand touchpoints after the PDP, and none has a written standard.

10. **Then update `DESIGN.md`, `MOTION.md` and `CLAUDE.md` to match, retire the losing threads with a status label (archive, don't delete), and roll out.** The live theme should change only after items 1–5. Changing it sooner repeats the S2 "single season fashion item" cost on a brand with almost no visual equity built yet.

---

### Self-check
- **Part 2 files:** every file in the spec's Part 2 table was opened and read in this session: DESIGN.md, BRAND-IDENTITY-2026.md, the Run A, Run B, logo-only and earth-rebuild notes plus their HTML text, brand-mission-identity.md, the research doc, the continuation spec, cross-category-findings.md and cro-compliance.md. MOTION.md was added as extra context.
  - cross-category-findings and cro-compliance were read by headings and key sections (synthesis A–C; safe list, never list, live verdict), not every per-brand paragraph.
- **Part 1 citations:** every source S1–S13 was actually fetched. The PDFs that could not be read are listed as limits and are not cited.
- **Priority list:** it answers "what do we need in total" (items 1–10), and items 3–4 plus Part 3.2 answer "do we need more uniqueness": only in the mark or device, and decided by a test, not another round.
- **No winner chosen.** Part 3 desk reads are hypotheses for the item 4 test, not picks.
