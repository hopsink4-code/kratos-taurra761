# The Lull, earth-landscape rebuild: notes

Deliverable: `the-lull-earth-rebuild.html` (self-contained, 509 KB). Built from `earth-rebuild/template.html` by `earth-rebuild/build.py`, which holds the geometry and its self-checks. Source: `candidates/the-lull.html`, which is identical to the Obsidian copy.

Every letter-pair gap-block (T·A, A·U, U·R, R·R, R·A) is gone. In its place are eight flat landforms, one per palette colour. The device keeps its name: a lull is now a place where the land rests.

## The rule that places them

The ground colour picks the landform and its ink, everywhere. A Bay surface always carries the iceberg in Oat, an Oat surface always carries the dune in Umber, and so on. This is how one system covers swatches, tapes, tags, avatars, lockups and punctuation without any two colours sharing a shape.

## Assignments

| Ground | Landform | Ink | The one observed detail it is built from | Why this pairing |
|---|---|---|---|---|
| Carbon #1E1C1A | Scarp (tilted fault block) | Clay | The summit sits on the very lip of the break: a long stepped back slope, then a near-vertical scarp (~72°). Checked in build: summit x > 0.85 × width. | Nadil's example was a mountain in Clay on Carbon. A fault scarp is a mountain that is not a symmetric peak. Clay on Carbon is freshly broken rock against shadow. |
| Chalk #F9F7F2 | Downs | Carbon | Chalk weathers into rounded swells, and the sea cuts them off dead: a vertical cliff on one end, soft rolls behind (Seven Sisters). | It is the chalk landscape itself. Dark ink on the white, as the spec suggested ("dark-ink ridge"). |
| Pumice #9D988F | Blown cone | Chalk | Pumice is volcanic ejecta. A stratovolcano with concave flanks whose summit is open on one side, where the flank blew out. | Pumice is literally what this landform throws out. Chalk on Pumice is ash on rock. This departs from the spec's iceberg/glacier suggestion: see open questions. |
| **Oat #E8E0D4** | **Dune: the brand mark** | **Umber** | **One curve and one straight line. The slip face is exactly 34°, the angle of repose of dry sand: the angle at which sand stops sliding.** The windward side is one long curve, concave at the toe and convex at the brink, and its chord is ~19.5°. Checked in build: slip 34.00°. | Nadil named it, and the real sand-coloured scrubber is Oat. Umber is wet sand and shadow on the slip face. Ratio about 4.2:1. In the tissue wrap every slip face points the same way, as in a real dune field, because one wind made them all. |
| Clay #B98B6F | Caprock (mesa, butte, spire) | Carbon | All three tops are at one height, because one hard caprock layer protects them all. Each has a sheer cliff and a talus flare at the foot, and they are set in erosion order: mesa, then butte, then spire. Checked in build: tops equal. | Clay is the colour of desert sandstone. Carbon ink, not Chalk, because Chalk on Clay is too weak at small sizes. |
| Umber #6A5446 | Staircase | Clay | The Grand Staircase in Utah: cliffs all face one way, and every tread dips back toward the next cliff. | The lowest step there is the Chocolate Cliffs (umber), and the next is the Vermilion (clay-red). So the ink and the ground are the two real cliff colours. |
| Sage #A8B09D | Tree line | Bay | Trees shrink as they climb and then stop. The summit is bare (the literal tree line), and the last two trees lean downwind (krummholz). | Sage is vegetation; Bay is the darker conifer. The spec suggested a tree line here. |
| Bay #4E5A4B | Iceberg | Oat | About one ninth shows above water (ice 917 kg/m³ in sea water 1025 kg/m³). The tip is off-centre because a melting berg rolls. The waterline is a gap, not a drawn line. Checked in build: area below:above = 7.69. | A bay is sea. Oat ice reads as old, dirty berg ice and keeps the light wordmark distinct on Bay lockups. The spec suggested an iceberg in Chalk or Oat. |

All eight are flat fills with sharp vector edges and 1 to 3 shapes each (the caprock has 3 and the iceberg 2). None has a gradient, texture, ground line or horizon line. Build asserts check the shape count, that all eight are distinct, and each measured fact above.

## Element map (every former lull location)

| Location | Was | Now |
|---|---|---|
| Hero figure | gap blocks between the wordmark letters, with leader lines | Two rows of four in palette order, in Clay, on dashed x-height/baseline pairs, with colour and landform labels under each. A 34° arc is drawn on the dune toe, labelled "Dune / the brand mark". |
| R·R construction panel | R·R block with construction | The dune on Oat, in Umber, with x-height, baseline, crest tick, a wind arrow and a 34° arc. Labels read "Windward, one curve" and "Slip face, one line, at the angle sand stops sliding". |
| Palette swatches | one letter pair each | Each colour's own landform in its ink, plus a mono line such as "Dune · Umber". The swatch description copy is unchanged. |
| Punctuation stops | lull glyph after the sentence | Type spec and note card (Chalk ground) use the downs in Carbon. The site headline (Oat ground) uses the dune in Umber. All are 0.24em high and joined to the last word with a non-breaking wrapper. |
| Lockups | wordmark + R·R | On Chalk: wordmark + downs in Carbon. On Bay: the light wordmark + iceberg in Oat. Same baseline, x-height tall, one x-height clear. |
| Avatars | letter pairs | Bay circle: iceberg in Oat. Clay rounded square: caprock in Carbon. |
| Size ladder | R·R at 64/32/16/12 px | The dune on Oat at 160/64/32/16 px wide. Its width is what limits it. |
| Tissue wrap + seal | tonal letter-pair pattern + R·R seal | A tone-on-tone dune field (#D9CCBA on Oat) with all slip faces facing one way. The Chalk seal carries the downs in Carbon. |
| Tape | 3 strips | **8 strips**, one per colour in palette order. Each repeats its landform seamlessly (SVG pattern tile) and is labelled in mono, e.g. "Oat / dune". Two strips have slight tilts. The caption lists all eight. |
| Hang tags | 5 tags with letter pairs | 5 tags: Carbon/scarp, Chalk/downs, Oat/dune, Clay/caprock, Bay/iceberg, labelled with landform and number. |
| Site band | row of letter pairs, r·r lit | A palette-order slice running off the right edge (cone, dune, caprock, staircase) in #DCD1C1. Only the dune is lit, in Umber. |

## Wordmark and self-containment

- `logo-real.png` is embedded once as a base64 data URI and reused. The decoded bytes have sha256 `f381c086d846b09564f44720cc07104f9a65117c41a959e60207e2170322fe3e`, identical to `redesign-assets/logo-real.png`. build.py asserts this on every build. The PNG is never re-encoded or recoloured. The light version on Bay, Carbon and Clay is a CSS filter on the same image, as in the original candidate.
- The page loads five woff2 files as data URIs: Newsreader normal and italic, Hanken Grotesk, and DM Mono 400 and 500. It contains no `http` URL and makes no external requests.
- The copy has no exclamation marks, there is no pink, and there is no product photography.

## Verification done

The page was rendered with headless Chrome at 1440 px and every section was inspected:
- The hero shows eight distinct Clay silhouettes in two rows.
- The swatches show eight different landforms, each in its paired ink.
- The construction panel shows the Umber dune with a readable 34° arc.
- The Chalk lockup shows the downs and the Bay lockup the iceberg. The avatars show the iceberg and the caprock. The ladder shows the dune at four widths.
- The wrap is an even dune field with the Chalk seal.
- The tapes show eight strips, each with its own repeating landform.
- The tags show five grounds and five landforms.
- The note card and headline end on the stop glyph.
- The site band shows the lit Umber dune among pale forms.

Three fixes were made after the first render:
- The hero label text had inherited a stroke and rendered bold.
- The construction label overflowed the panel.
- The first dune, with a 25° windward side, read too close to a symmetric triangle. It was redrawn longer and lower.

## Open questions for Nadil

1. **Pumice got the blown cone, not the iceberg or glacier the spec suggested.** The iceberg already belongs to Bay (sea), and a second ice form would make the pair hard to tell apart. Pumice really is volcanic. Swapping it back is a one-line change in build.py (`FORM`).
2. **Copy that described the letter-pair geometry was false after the rebuild, so it was rewritten.** The changed passages are: the hero sub and rule paragraph, the four columns (Why, Prior art, Construction rules, Varies/Fails), the type-section mono specimen (now "DUNE / SLIP 34° / NO. 04 OF 08 / #E8E0D4"), the sketch B heading ("A row is the land with the name set down"), and the captions that named letters. All headings and section order are unchanged, and so are the masthead, palette descriptions and type paragraphs. Please check the new voice.
3. **Brand mark = the dune, but lockups follow the ground.** The Chalk lockup carries the downs and the Bay lockup the iceberg, under the rule that the ground picks the lull. The alternative is always the dune, in whatever ink the ground allows. Which do you want?
4. **The dune's windward side is steeper than nature.** Real windward slopes are 10–15°. This one is ~19.5° so the shape survives at 16 px and does not become a sliver. The 34° slip face is exact.
5. **Clay's ink changed to Carbon** (Chalk was the obvious tone, but it is too weak at small sizes).
6. **Three of eight are American desert geology** (scarp, caprock, staircase). If that reads too "outdoor brand", the staircase is the easiest to replace, for example with a sea stack.
7. **The iceberg is the closest of the eight to an example in the spec.** It is built from the one-ninth fact and the rolled, off-centre tip, but the idea is not new.
8. **Hang tags stay at 5,** as in the original layout. The tapes carry all eight.
9. **The size ladder moved to an Oat box and is measured by width** (160/64/32/16). The original's height ladder does not suit a 4.2:1 shape.
10. **Punctuation stops are 0.24em high,** smaller than the original 0.455em block, because a landform reads heavier than a gap-block at the same height.
