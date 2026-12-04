
# Build the ONE canonical Taurra brand identity file

Model: claude-opus-5-5 (default per D-012, no opt-in needed).

## What this is
Nadil has made the real decisions. This is a CONSOLIDATION/WRITE task, not new research and
not new design. Build one single file every agent (and future Claude Code run) reads before
touching Taurra's store, mission copy, or any color/design decision, so nobody conflates
systems again. This followed a direct user complaint: a product-colors table was mistaken for
website colors, and the user explicitly asked for "one file for the brand identity which the
agents can use so they know everything... what our mission is, what our design styles are,
colors are, etc, so no agent gets confused."

## Nadil's confirmed decisions (do not relitigate, do not re-propose alternatives)
1. **Website palette = "the lull" (Run A) palette.** This is now locked. Source of exact values:
   `mockups/identity-reference-v2/run-a/run-a-notes.md` section "Palette" — read it yourself,
   don't trust this summary for exact hex:
   - Chalk #F9F7F2 — ground, paper/card background
   - Oat #E8E0D4 — ground, everyday warm background (wrap, boxes, web sections)
   - Pumice #9D988F — support, hairlines/captions/quiet type
   - Sage #A8B09D — accent, cool counterweight note
   - Bay #4E5A4B — signature, deep green, dark grounds/seals
   - Carbon #1E1C1A — ink, warm near-black for text (never pure black)
   - Umber #6A5446 — support, depth tone
   - Clay #B98B6F — wordmark color, fixed, everything else arranges around it
   - Proportions: Chalk 34, Oat 22, Bay 12, Clay 10, Carbon 9, Sage 6, Umber 4, Pumice 3.
2. **Type = Run A's three families**: Newsreader (names/display/headlines, 300/400 + italics),
   Hanken Grotesk (body/interface/labels/prices, 400/500/600), DM Mono (notation only — batch
   numbers, color codes, construction labels).
3. **Signature design device = the landform system**, not The Cove, not the Lull Tile, not the
   basin window, not The Draft weaving system. Nadil explicitly asked for "the minimal detailed
   landscape mountain formations" to be a core design element, plus earth tones called out as a
   core design element in their own right (not just incidental background color). Source:
   `mockups/identity-reference-v2/the-lull-earth-rebuild.html` +
   `mockups/identity-reference-v2/the-lull-earth-rebuild-notes.md` — read both yourself. The rule:
   one landform per palette color, always the same pairing, everywhere (swatches, tags, tape,
   avatars, lockups, hero). The eight pairings (ground → landform → ink), read exactly from the
   notes file's table, do not approximate:
   - Carbon → Scarp (tilted fault block) → Clay
   - Chalk → Downs → Carbon
   - Pumice → Blown cone (volcanic) → Chalk
   - Oat → Dune (the brand mark) → Umber
   - Clay → Caprock (mesa/butte/spire) → Carbon
   - Umber → Badlands (eroded hoodoos — REPLACED from "Staircase" on 2026-11-29, confirm this
     correction landed by reading the live file, not these notes, which still say "Staircase")
   - Sage → Tree line → Bay
   - Bay → Iceberg → Oat
   Also note: as of 2026-11-29 the dune device was rolled out to ALL use-sites (not just the tape
   strip) and the "SLIP 34°" angle-construction diagram was removed as disconnected from current
   direction — read `umber-badlands-notes.md` and check the live
   `the-lull-earth-rebuild.html` file state yourself rather than trusting any older note.
4. **Naming system = "The + earth word" + pipe-separated function** (e.g. "The Polish | Body
   Scrubber"), matching what is already live on the PDP. Not TR-01 part numbers (Bench), not a
   weft-per-collection (Run B).
5. **Mission/vision/values/positioning**: base content already exists in
   `mockups/identity-reference-v2/brand-mission-identity.md` (purpose, vision, mission, 5
   values, positioning statement, brand story, governance criteria) — read it in full and pull
   it into the canonical file, lightly edited only to remove any sentence that falsely implies
   the landform device or a specific palette was "locked" before this spec (that doc was written
   before the landform choice was fully confirmed — correct any now-inaccurate claims in light of
   decisions 1-4 above, don't just copy it verbatim if it contradicts them).

## THE CRITICAL DISTINCTION — the actual reason this file is being built
Nadil was shown this table and flagged it explicitly as a confusion point:

| Token | Hex | Use |
|---|---|---|
| Bench | `#EEEEEB` | Page ground. |
| Plate | `#FAFAF8` | Cards, tables, inputs, the photographic plate. |
| Scribe | `#CDCDC8` | Hairlines, 1px only. |
| Graphite | `#5C5C58` | Secondary text and labels. 5.8:1 on Bench. |
| Carbon | `#151514` | Text, primary button, footer ground. 15.7:1 on Bench. |
| Signal | `#1C3FD1` | The one colour. See rules. Plate on Signal is 7.5:1. |
| Mist | `#C6D2D8` | One quiet panel per page at most. |

This table is from the OLD "Bench" vault proposal (`BRAND-IDENTITY-2026.md`) and is explicitly
NOT the confirmed website palette — decision 1 above supersedes it entirely for website/UI use.
Nadil's point stands regardless of which specific table it was: there must be a hard, labeled,
visually separated distinction in the canonical file between:
- **WEBSITE / BRAND colors** — the lull palette (decision 1), used for all site UI, theme
  sections, buttons, backgrounds, text, the landform device fills.
- **PRODUCT / FINISH colors** — whatever colors the physical products themselves ship in (the
  scrubber finishes — pink, gray, black, and any planned additions like sand/clay/sienna, per
  product-color mockups in `identity-showcase` and the live PDP). These describe the physical
  object and may appear in product photography, variant swatches on the PDP, and packaging, but
  MUST NOT be used as site chrome, section backgrounds, button colors, or any other UI role.
  Note there is also a SEPARATE registry of planned product finish names (Bone/Sand/Clay/Mist/
  Onyx, from the repo's `CLAUDE.md`) that may or may not be fully reconciled with the finish
  names in the identity-showcase mockup (Pink/Gray/Black/Sand/Clay/Sienna) — read both, note the
  overlap and any conflict plainly in the canonical file's product-colors section as an open
  item, do not silently pick one.

Make this distinction impossible to miss: separate headed sections, a one-line rule stated near
the top of the file in plain words ("Website colors and product colors are two different
systems. Never use one in place of the other."), and label every color table explicitly as one
or the other.

## What to read before writing (don't rely on this spec's summaries — read the real files)
- `mockups/identity-reference-v2/run-a/run-a-notes.md` (exact palette/type)
- `mockups/identity-reference-v2/run-a/taurra-brand-guide-a.html` (visual reference)
- `mockups/identity-reference-v2/the-lull-earth-rebuild.html` (live current state of the device)
- `mockups/identity-reference-v2/the-lull-earth-rebuild-notes.md` (landform pairings, rationale)
- `mockups/identity-reference-v2/umber-badlands-notes.md` (most recent device fix)
- `mockups/identity-reference-v2/brand-mission-identity.md` (mission/vision/values/positioning)
- `brand_identity_full_audit.md` (repo root — the full gap audit, for the "what's still open"
  section below)
- `/Users/nadilperera/Taurra/Website/shrine-work/CLAUDE.md` (repo root — product naming/colors
  thread, theme-code hard rules, Shrine quirks — carry its "never touch animations_type" and
  theme-check rules forward into the canonical file's governance section)
- `/Users/nadilperera/Taurra/Website/shrine-work/DESIGN.md`, `MOTION.md`, `COMPONENTS.md` (the
  OLD "Desert Rose" live-theme law — note in the canonical file that these are now SUPERSEDED by
  decision 1-4 above for palette/device purposes, but motion timing values in MOTION.md may
  still be valid — read and decide, state your reasoning)
- `mockups/identity-showcase/identity-showcase-notes.md` and `taurra-identity-showcase.html`
  (product finish colors: Pink/Gray/Black/Sand/Clay/Sienna dry/wet pairs)

## Deliverable
Write ONE file: `/Users/nadilperera/Taurra/Website/shrine-work/BRAND.md`

Required structure:
1. **Header**: one line stating this is the single source of truth, supersedes DESIGN.md /
   BRAND-IDENTITY-2026.md / all mockup notes for identity questions, with today's date and a
   changelog section (empty table ready for future entries: date, what changed, who approved).
2. **The one-line rule** about website vs. product colors (verbatim near the top, prominent).
3. **Mission / Vision / Values / Positioning / Brand story** — pulled from brand-mission-
   identity.md, corrected for the now-confirmed device/palette as described above.
4. **Website color palette** — the lull palette, full table (name/hex/role/meaning/proportion),
   clearly headed "WEBSITE COLORS — use for all site UI, theme, backgrounds, buttons, device
   fills."
5. **Product / finish colors** — clearly headed "PRODUCT COLORS — physical product finishes
   ONLY, never for site UI", both registries noted (showcase Pink/Gray/Black/Sand/Clay/Sienna
   and CLAUDE.md's Bone/Sand/Clay/Mist/Onyx), with the unreconciled overlap flagged as open.
6. **Type system** — Newsreader / Hanken Grotesk / DM Mono, roles, weights.
7. **The signature device: the landform system** — the rule (one landform per color, same
   pairing everywhere), the full 8-pairing table with the Badlands correction applied, and a
   short "why this is ownable" paragraph (reuse reasoning from the full audit's Part 3 — cite it
   as a system asset, not a lone glyph, per the Ehrenberg-Bass distinctiveness research already
   done).
8. **Naming system** — "The + earth word | function", with the live example (The Polish).
9. **Governance / hard rules** — carry forward from CLAUDE.md: never touch `animations_type`,
   theme-check mandatory before commits, no new offenses vs baseline, honesty rules (no fake
   review counts/urgency/stock-percentage claims), all theme code through Claude Code never
   hand-edited directly, margin steps of 3, badge block absolute-only, block names max 25 chars.
10. **Status register** — a table listing every element (mission, vision, palette, type, device,
    naming, product colors, voice, photography rules, motion rules, governance) with a status:
    CONFIRMED / OPEN / NOT STARTED, pulled honestly from `brand_identity_full_audit.md`'s
    findings, updated for what's now CONFIRMED per this spec's decisions 1-5. Be honest — several
    things (trademark search, unbranded distinctiveness testing, photography/AI-image policy,
    packaging rules, voice do/don't list, archetype) are still genuinely NOT STARTED per the
    audit; don't mark them confirmed just because a palette/device decision was made.
11. **What's still open** — short list of the real remaining gaps from the audit (trademark
    search, unbranded testing, photography policy, voice doc, packaging rules, archetype
    decision, the Bone/Sand/Clay/Mist/Onyx vs Pink/Gray/Black/Sand/Clay/Sienna product-color
    overlap) so the next agent or Opus run knows exactly what's left, not just what's done.

## What must NOT happen
- Do not re-propose The Cove, the Lull Tile as a standalone mark, the basin window, or The Draft
  as alternatives — decision 3 (landform system) is final, don't relitigate it.
- Do not invent new hex values, new type families, or new landform pairings not already present
  in the source files.
- Do not edit `the-lull-earth-rebuild.html`, any theme file, or any live Shopify asset — this is
  a new standalone markdown file only.
- Do not touch `animations_type` / Shrine license settings, not applicable here but stated as a
  hard rule regardless.
- Do not silently resolve the Bone/Sand/Clay/Mist/Onyx vs. showcase product-color overlap —
  flag it, don't pick a winner.

## Self-check requirement
Before reporting done: confirm every file in the "what to read" list was actually opened, confirm
the website-vs-product-color distinction is stated at least twice (once as the one-line rule,
once in the two tables' headers) and is unmissable, confirm the 8 landform pairings exactly match
the current live notes (Badlands not Staircase for Umber), and confirm the status register
entries are grounded in `brand_identity_full_audit.md`'s actual findings, not optimistic guesses.
