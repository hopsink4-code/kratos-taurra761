# Taurra Brand Identity Reference Sheet — corrected orchestration spec v2

## Why this spec replaces the prior run entirely
A prior run (`identity_showcase_spec.md`, output in `mockups/identity-showcase/`) got the brief
wrong in several ways that Nadil corrected across a long back-and-forth. Do NOT reuse its
palette, its "cove" device, its single-accent-colour thinking, or its single-font thinking.
Treat that prior output as a reference for TONE (premium, considered) only, not as a starting
point to extend. Read this spec fresh.

## What this deliverable IS and IS NOT
IS: a pure brand identity reference sheet, like a graphic design studio's self-portfolio brand
book — logo, a full colour palette (several colours, named, with hex), two or more type
families shown as specimens, and an invented signature visual device/motif. Abstract graphic
treatments, patterns, and blank surface mockups (a card, a tag, a sheet of paper, a wall) are
welcome.

IS NOT: a product page, a PDP, a page with "The Polish" scrubber on it, any pink/grey/black
product photography, or anything that shows the current silicone scrubber. The scrubber and its
colours (pink, grey, black) are dropshipped placeholder inventory with zero brand meaning — they
must not appear anywhere in this deliverable, not as a photo, not as a swatch, not as a hex
value, not implied. This is a brand identity sheet with no product in it.

## Nadil's exact corrections, read carefully, do not re-interpret loosely
1. "nothgin like it we need somthign the same way one of a kind nothing like it and special" —
   the brand needs ONE invented, structural, never-seen-before design idea (a device, a
   construction principle, a typographic trick — something like Nothing's transparency-as-law,
   or a brand's own invented monogram/motif) that becomes Taurra's signature across every
   surface. This is still required. It is judged by: has this exact idea been done before?
   If yes, it fails, pick another.
2. "don't use just one font or on[e] colors" — do NOT restrict to one font family or a
   single-accent colour system. Use MULTIPLE fonts (two or more, shown as full specimens) and a
   FULL colour palette (five or more named colours with hex values), the way the reference brand
   guides below do it.
3. "its okay to be similar to our competiors not a requirement and not somethignt o aviod" — do
   NOT avoid resemblance to Aesop, Rhode, Konsilee, Nothing, Grate Studio, Teenage Engineering,
   or any other brand. Resemblance is neutral, not a constraint. Delete any "must not resemble X"
   language from your own reasoning if you were about to apply it.
4. "the picture was jsut a refrence not somehtign to copy just guidance and there doen't need to
   be porudts with our colors liekt he compeitors did just hav bradn identiy without products" —
   the Konsilee product-swatch-row screenshot Nadil sent is loose colour-mood guidance only
   (their swatches run warm latte/taupe/sage/white/grey/black). Do not copy it, do not build
   actual product swatches, do not put products in the sheet at all. It is inspiration for the
   KIND of warm-neutral-plus-tonal mood that reads premium, nothing more.
5. "have fbael pic the colors that would look good the carbon and grey white are a good idea to
   sue as two of the colors add mroe" — use a near-black "Carbon" tone and a grey/white pairing
   as TWO of the palette's colours (confirmed starting point), then add more colours on top to
   build out a complete, premium palette (5-8 colours total is a reasonable range, named, with
   hex values, the way the brand-guide references below do it).
6. "amke sure to amekit look premium" — premium is the one fixed aesthetic quality bar. Avoid
   cheap, mass-market, overly cute/toylike, or garish execution. Within "premium" there is no
   other restriction — bold and colourful can be premium (see Noova, Jolly Lush references),
   quiet and neutral can be premium (see Aesop) — Fable's call on where in that range to land.
7. The brand is for women. Signal it through colour choice, type character, and the overall
   feeling of the sheet — not through literal pink, not through "glow"/script-font cliches,
   and not by putting a product or photograph of a woman on the sheet (no products at all, see
   above).
8. The real Taurra wordmark — its letterform/style and its current colour (`#B98B6F` on light
   grounds, light-on-dark) — is UNCHANGED. Never redrawn, never recoloured. File:
   `mockups/redesign-assets/logo-real.png`. This is the only fixed visual constraint in this
   entire spec.

## Reference brand guides Nadil sent (style/structure to emulate, not to copy)
These were shown to Nadil and he said "basically create a brand guide like the ones I sent you."
Match their STRUCTURE and AMBITION, not their specific colours, fonts, or mascots:
- **So Matcha** — leaf-as-the-letter-O signature device, 5 named colours (Tea Green, Vanilla,
  Celtic Blue, Ivory, Drab Dark Brown) with hex, 2 fonts (Poppins + Comfortaa) shown as full
  specimens, logo variations (logotype / brandmark / submark, each on a different palette
  colour), then applications (tote bag, signage, bottles, apron).
- **Noova** — starburst icon as signature device, 5 named colours with hex (deep blue through
  lime green), 2 fonts (Poppins + Inter), full product lineup with colour-coded flavour variants,
  packaging, social posts, website mockup, merch (tote, coaster, cap, sticker, tape).
- **Jolly Lush** — soft pink + deep teal/green palette (~5-6 named colours), full brand guideline
  deck structure: overview, logo, colours, typography, imagery direction, iconography.
- **Taste MOD** — playful wordmark with a constructed letterform quirk (bite taken out of the
  "t"), 4 named colours with hex and one-line descriptions of what each communicates, one bold
  display font, applications across packaging, signage, cards, stickers, a repeating icon
  pattern strip.
- **Clube do Livro da Meia-Noite** — illustrated brandmark + wordmark pairing, 5 named colours
  with hex, 2 fonts (a decorative serif + a clean sans), logo-on-different-backgrounds grid,
  merch applications (tote, book covers, bookmarks, pins).

The common shape across all of these, which this deliverable must also have:
1. Primary logo lockup
2. Logo variations shown on 3+ different palette-colour backgrounds
3. Full named colour palette with hex values (5-8 colours)
4. Two or more type specimens (full alphabet, numbers, symbols, shown at size)
5. The invented signature device/motif, explained and shown on its own
6. A small set of abstract/surface applications that are NOT the current product — e.g. a
   tag, a card, a sheet of wrapping or box material, a pattern swatch, a social avatar grid,
   a website header treatment with no product photo in it, a sticker, a ribbon/tape pattern.
   Pick 4-6 such surfaces. No scrubber, no pink/grey/black product photography, anywhere.

## Orchestration model
Fable (you) orchestrates. Spin up 3-4 parallel subagents, each independently inventing ONE
candidate signature device + a matching multi-colour palette + font pairing idea, so they explore
genuinely different territory from each other (not variations of one idea). Each subagent writes
its proposal and 2-3 small exploratory mockups to
`mockups/identity-reference-v2/candidates/<name>.html`. No brief-given starting points this time—
each subagent free-invents; do not seed them with "mount mark" or "the cove" or any device from
the prior run.

After subagents report, Fable itself judges all candidates against the real test — "has this
exact structural idea been done before, anywhere" — and picks (or combines) the strongest. Build
ONE final polished deliverable. "Subagents finished" is not a stopping point.

## The final deliverable
`mockups/identity-reference-v2/taurra-brand-guide.html` — one self-contained HTML file, desktop
width, fonts and the real wordmark image embedded, structured per the 6-part shape above.

Also write `mockups/identity-reference-v2/brand-guide-notes.md` (1-2 pages): which device was
chosen and why, the full palette with hex and one-line meaning for each colour (per the Taste MOD
pattern), the two+ fonts chosen and why, and 2-3 open questions for Nadil.

## Non-interactive run — do not stop to ask questions
No human is available mid-run. If a decision point comes up, make the best call yourself, log it
under "open questions" in the notes file, and KEEP GOING. Do not end the turn to ask a question.

## Keep going until done
All deliverables must exist as real files on disk with substantial, polished content. Write
incrementally so a crash never loses completed work.
