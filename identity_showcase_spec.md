# Signature Identity Showcase — orchestration spec for Fable

## What Nadil actually said (verbatim intent, not paraphrased away)
"the colors look okay but just get fable orchestrated to make something proper, also let it
change any other colors to its liking as well as the text, nothing is official and everything
is okay to change, the only thing that stays the same is the brand logo style and colors, and
the premium aesthetic kind of — keep the [feel], either way dispatch."

Translation: this is an OPEN creative mandate. Nearly everything is a free variable. Only two
things are fixed inputs, not up for debate:
1. The real Taurra wordmark — its letterform/style and its color (`#B98B6F` on light, light-on-dark)
   — unchanged, never redrawn, never recolored. File: `mockups/redesign-assets/logo-real.png`.
2. The premium aesthetic / overall quality bar — minimal, considered, no-drill-bathroom-storage-brand
   feel. Not "cheap," not "fun/bubbly," not a loud startup look. This is a feeling to preserve,
   not a locked palette.

Everything else — the Bench/Signal/Carbon palette, Archivo/Geist Mono typefaces, the
"catalogue/spec-sheet" voice, all copy, all section structure — is explicitly OPEN. Fable may
keep any of it, change any of it, or replace it, if doing so serves a genuinely unique brand
identity. Do not treat `BRAND-IDENTITY-2026.md` or `DESIGN.md` as binding law for this run —
treat them as one input among several, superseded by this mandate where they conflict.

## Context: why this run exists
A prior run (full_brand_and_pdp_redesign) produced a complete PDP identity (Concept A "Bench")
that Nadil approved as competent but NOT unique. His words: "when i asked for unique design i
mean something unique like teenage engineering — not the same, don't use it as a reference,
just as an idea of what's unique and special." He also said Concept A currently reads as
technically clean but not distinctly "Taurra's" — it borrows the spec-sheet/catalogue convention
that Aesop, Everlane, Fellow, etc. already occupy. His examples of what DOES feel unique and
ownable (for reference, NOT to copy): a dot-matrix/pixel typeface used as a brand signature, a
diagonal gradient stripe system (Grate Studio), a disciplined black/white/red system with one
weird consistent device repeated everywhere. The common thread Nadil is pointing at: ONE
specific, repeatable, structural visual device that is unmistakably theirs, applied everywhere.

A prior conversation (this session, with Taurra's web agent, not part of this dispatch) explored
candidate device directions, ranked loosely as: the "mount mark" (corner registration crosshairs,
referencing the physical act of positioning a no-drill adhesive mount) was the top pick, with
a batch-stamp/part-number device as fallback. A basic non-final test mockup of the mount-mark
idea was shown to Nadil (`mockups/signature-device-basic.html`) and he said the colors were okay
but to let Fable fully orchestrate a proper version with full creative freedom on color/text per
the mandate above. Treat the mount-mark idea as ONE candidate worth exploring, not a mandate —
Fable should generate and fairly weigh several candidate devices, including ones with no relation
to "mounting" at all, and pick (or blend) whichever is strongest.

## What products this brand sells (ground truth, for context only)
Taurra: premium no-drill bathroom storage / bathroom hardware. Current hero product: "The Polish",
a silicone body scrubber, CA$24.99. Brand is aimed at women. Future product line is earth-toned
(sand/clay/sienna — Nadil's reference is Skims). Two reference mood images were shown to the web
agent (not included here, described only): one showed a 4-tier color-coded product variant system
(pastel blue / grey / nude / black bands, each a different absorbency tier) on a hygiene-product
brand called "aorital" — interesting as a STRUCTURAL idea (color used as information/tier system)
not as a palette to copy. The other was a neutral warm-beige/white activewear mood board (Pix & Hue)
confirming the earth-tone direction already known. Neither is a style reference — use only as
loose inspiration for what "a confident, premium, color-disciplined system" can look like.

## Orchestration model (how to run this)
Fable (you) orchestrates. Spin up 3-4 parallel subagents, each assigned ONE candidate signature
device to develop independently so they don't converge on the same idea. Suggested starting points
(not exhaustive — invent others if stronger ideas emerge):
  a. The mount mark — corner registration crosshairs, from the physical no-drill install gesture.
  b. A numbering/cataloguing device pushed further than TR-01/Plate 01 — e.g. a literal stamped
     batch/date code, treated as a recurring graphic element, not just text.
  c. A material/texture-grain device — something drawn from the product's actual silicone/adhesive
     texture, abstracted into a repeatable pattern or line motif.
  d. A free exploration — subagent's own best idea for an ownable device, unconstrained by a-c.

Each subagent should: propose the device, sketch its logic (why it's Taurra's and not generic),
and mock up 2-3 small applications of it (e.g. a product card corner, a packaging detail, an icon
treatment) as plain self-contained HTML/CSS files, saved to
`mockups/identity-showcase/candidates/<device-name>.html`. These are rough exploration artifacts,
not final.

After subagents report back, Fable itself judges the candidates, picks the strongest single
direction (or a deliberate blend of two), and builds ONE polished, complete showcase deliverable
(see below). "Subagents finished" is not a stopping point — the final showcase must exist on disk.

## The final deliverable
A single, self-contained, polished HTML file:
`mockups/identity-showcase/taurra-identity-showcase.html`

Must read like the reference examples Nadil showed (a Grate Studio-style brand identity sheet —
logo, color swatches with hex values, type specimen, the chosen signature device, applied across
AT LEAST these touchpoints, each clearly labeled:
  1. Logo lockup + clear space rules (logo itself unchanged — see fixed inputs)
  2. Color palette — may be entirely new or revised from Bench/Signal/Carbon, Fable's call, with
     hex values shown as swatches
  3. Type specimen — may keep or replace Archivo/Geist Mono, Fable's call
  4. The signature device, shown on its own as a mark/motif
  5. The device applied to a product card / website hero corner
  6. The device applied to packaging (a box face, label, or similar)
  7. The device applied to a small digital surface (app icon, favicon, or social tile) at small
     scale, to prove it still reads small
  8. One more surface of Fable's choosing (business card, shipping box, website footer, etc.)

Desktop-width, real-looking placeholder content, Taurra's real wordmark present and unchanged
and recolored only to #B98B6F / light-on-dark as the fixed rule states. No other brand constraint.

Also write a short `mockups/identity-showcase/identity-showcase-notes.md` (1-2 pages) explaining:
which device was chosen and why, what was kept vs. changed from the prior Bench identity, and
2-3 open questions for Nadil.

## Non-negotiables
- The real wordmark file and its two colors (#B98B6F on light, light-on-dark) are the ONLY fixed
  visual constraint. Do not redraw, re-letter, or recolor the logo outside those two states.
- Preserve a premium, considered, minimal feel — avoid cheap/bubbly/loud-startup aesthetics —
  but this is a feeling to protect, not a locked palette or type system.
- The chosen device must be genuinely structural (tied to something true about the product or
  brand) not arbitrary decoration, and must not closely resemble Teenage Engineering, Grate
  Studio, or any other reference brand's actual visual style — those are inspiration for the
  KIND of uniqueness wanted, never to be copied or cited as a visual source.
- No fake urgency, no medical claims, no fabricated review counts, no claims not already in the
  approved-claims registry (`[[approved-claims]]`), if any text resembling product copy appears.

## Non-interactive run — do not stop to ask questions
This is a background run with no human available mid-run. If a decision point comes up that
would normally need Nadil's input, make the best reasonable call yourself, log the decision and
your reasoning under the "open questions" section of the notes file, and KEEP GOING. Do not end
the turn early to ask a clarifying question — the run has no way to receive an answer.

## Keep going until done
All deliverables above must exist as real files on disk with substantial, polished content before
this run is considered finished. Write incrementally so a crash does not lose completed work.
