# Large-scale brand identity research + full gap audit — what Taurra actually needs

Model: claude-opus-5-5 (default per D-012, no opt-in needed).

## What this is
This is a RESEARCH AND AUDIT task, not a build task. Deliverable is a single report. Do not
redesign anything, do not generate new marks or palettes, do not edit any HTML/CSS/Liquid file.
Nadil's literal ask: "do large scale research on how to make a proper brand identity like
mission goal etc and come back to me on what we need in total if we need more uniqueness more
identity etc do a lot of research and come back to me on what we need."

Read that as two linked questions to answer, thoroughly:
1. What does a complete, professional brand identity actually consist of end to end (not just
   mission/vision — the full stack)?
2. Measured against that standard, what does Taurra currently have, what's missing, what
   conflicts with itself, and does it need MORE distinctiveness/uniqueness anywhere?

## Part 1: research — what a complete brand identity system needs (go deep, not surface-level)

Do real web research (not recited priors). Cover, at minimum, and cite sources for each:
1. **Strategic/verbal foundation**: purpose, vision, mission, values, positioning statement,
   brand promise, brand personality/archetype (e.g. the 12 Jungian brand archetypes — is Taurra
   using one, should it?), messaging hierarchy, tone of voice rules, naming system/architecture.
2. **Visual identity system**: primary logo + variations/lockups, a signature device/motif (and
   what makes a device genuinely ownable vs. generic — research trademark distinctiveness
   concepts: descriptive vs. suggestive vs. arbitrary vs. fanciful marks, and what "visual
   equity" means), color system (and how many colors, named how, with what role-based rules),
   typography system (how many families, what jobs they do), photography/art direction rules,
   iconography rules, motion/animation principles if applicable.
3. **Brand architecture**: how a product catalogue/naming system should scale (single product
   today, more later) — research examples of single-SKU-to-catalogue brand naming (Glossier,
   Rhode, Fellow, Our Place, etc. — some of this is already in
   `full_brand_and_pdp_redesign_research.md`, read it, don't re-research what's already there).
4. **Differentiation and uniqueness**: what actually makes a brand identity distinctive and
   defensible versus generic/interchangeable in a crowded category — research "visual
   differentiation," "brand distinctiveness assets" (Byron Sharp / Ehrenberg-Bass "distinctive
   brand assets" concept is directly relevant — a specific color, shape, sound, or device that
   becomes uniquely linked to the brand in the category), and what causes a brand identity to
   feel "like a template" (this connects directly to the existing finding in
   `full_brand_and_pdp_redesign_research.md` about why the live site reads as dropshipping).
5. **Governance**: how brand guidelines documents are normally maintained/versioned so a team
   doesn't end up with multiple live, conflicting proposals (directly relevant — see Part 2).

Cite 6-10 real sources total across these five areas, actually fetched and read, with a one-line
note on what each contributed. Do not pad with generic marketing-blog platitudes — prioritize
sources with real frameworks, named concepts, or research findings (Ehrenberg-Bass Institute,
Marty Neumeier, HBS, Interbrand, Landor, Pentagram case studies, or similarly substantive
sources) over listicle content.

## Part 2: full honest audit of what Taurra currently has

This is the harder, more important part. Read EVERY one of these files yourself — don't rely on
any prior summary, including this spec's own descriptions below, which may be incomplete:

| File | What it is (verify this yourself) |
|---|---|
| `/Users/nadilperera/Taurra/Website/shrine-work/DESIGN.md` | Current LIVE theme reference ("Desert Rose") |
| `~/Kratos files/Kratos Brain/1-Projects/Taurra/BRAND-IDENTITY-2026.md` | Separate, unconfirmed proposal ("Bench" / Signal blue), status explicitly "PROPOSED LAW, pending confirmation" |
| `.../mockups/identity-reference-v2/run-a/run-a-notes.md` + `taurra-brand-guide-a.html` | "Lull Tile" mark run, its own palette/type |
| `.../mockups/identity-reference-v2/run-b/run-b-notes.md` + `taurra-brand-guide-b.html` | Fable's "The Draft" weaving-notation system, a THIRD, different palette ("Eight dyes": Raw/Ash/Woad/Weld/Clay/Madder/Indigo/Carbon) |
| `.../mockups/identity-reference-v2/logo-only/logo-notes.md` + `taurra-mark-final.html` | "Basin window" mark, built on Run A's palette |
| `.../mockups/identity-reference-v2/the-lull-earth-rebuild.html` + `the-lull-earth-rebuild-notes.md` | The 8-landform device (dune, scarp, badlands, etc.), built on Run A's exact palette names/hexes, treats the DUNE as the brand mark — a FOURTH mark candidate, not the tile and not the basin window |
| `.../mockups/identity-reference-v2/brand-mission-identity.md` | The mission/vision/values doc just written, built assuming the dune-landform system is settled law |
| `full_brand_and_pdp_redesign_research.md` + `full_brand_and_pdp_redesign_continuation_spec.md` | Separate PDP-redesign research track that produced BRAND-IDENTITY-2026.md — read for real positioning research (audience, voice rules, "why it reads as dropshipping") that's independent of any specific palette |
| `mockups/research-notes/cross-category-findings.md`, `cro-compliance.md` | Supporting research behind the PDP redesign track |

Also check whether a live, currently-rendering Shopify page has ANY of this applied yet (quick
check only — fetch the live theme's current palette/logo usage via Admin API or a page load if
fast to confirm; don't spend long on this, the point is just to note whether any of these 5
threads has shipped or all 5 are still mockup-only).

**Produce an honest inventory, not a summary**: for each of purpose, vision, mission, values,
positioning, archetype/personality, voice, naming system, logo/mark, color palette, type system,
photography rules, motion rules, governance/version-of-truth — state PLAINLY whether Taurra:
(a) has zero of this written down anywhere, (b) has exactly one settled, confirmed version, (c)
has multiple competing/unreconciled versions (name every file that holds a version and how they
differ), or (d) has it only partially (what's covered, what's missing).

## Part 3: the direct question — do we need more uniqueness / more identity?

Answer this directly and specifically, using the distinctiveness research from Part 1:
- Of the 4 competing mark candidates (Lull Tile, basin window, The Draft weaving system, the
  dune/landform device) and 3 competing palettes (Desert Rose, Bench/Signal-blue, Run A's 8
  named earth tones, Run B's "Eight dyes"), which if any already clears a genuine distinctiveness
  bar (passes a "glance test" — a stranger, shown it once with no caption, recognizes it as
  deliberate and unlike anything else in the category), and which reads as generic/interchangeable?
- Is the actual gap "we need something MORE unique," or is the actual gap "we have 4 unreconciled
  attempts at uniqueness and need to pick one and commit," or both? Answer this plainly — don't
  hedge.
- Name specifically what, if anything, is missing from the full brand-identity stack (per Part 1's
  checklist) that NONE of the 5+ existing threads has addressed at all.

## Deliverable
Write to: `/Users/nadilperera/Taurra/Website/shrine-work/brand_identity_full_audit.md`

Structure: Part 1 findings (research, with citations) → Part 2 inventory (the honest audit table
+ narrative) → Part 3 (the direct uniqueness/gap answer) → a final, short, numbered "What Taurra
needs, in priority order" list — this is the actual answer to Nadil's question, make it the most
readable part of the document, no more than 10 items, each one sentence on what it is and one on
why it's needed, ordered by what blocks everything else (likely: reconciling the competing
threads into ONE confirmed direction comes before writing any more new documents on top of an
unconfirmed one).

## What must NOT happen
- No new marks, palettes, or mockups generated.
- No edits to any of the files read above — this task is read-only against all of them.
- No silent resolution of which of the 4 marks/3 palettes should win — that is Nadil's decision,
  this task's job is to lay out the honest state and the criteria, not pick for him.
- `animations_type` / license settings not applicable, hard rule regardless.

## Self-check requirement
Before reporting done: confirm you actually opened and read every file in the Part 2 table (not
just this spec's description of it), confirm every Part 1 citation was actually fetched, and
confirm the final priority list directly answers "what do we need in total" and "do we need more
uniqueness" rather than drifting into a generic brand-strategy essay.
