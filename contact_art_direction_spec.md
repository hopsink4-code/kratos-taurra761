# Spec: Contact page art-direction pass — apply Fable's ranked upgrades (all batches)

## Context
contact_upgrades.md in this directory contains the ranked proposals from the design audit. contact_page_spec.md documents the current build. Apply ALL upgrades from contact_upgrades.md in the suggested order, as three commits.

## Batch 1 — CSS commit (items 1, 2, 9, 10)
1. Restore tonal range: body-role text → Inter 400, 700 stays ONLY on labels (WRITE TO US / HELP YOURSELF), help links, form labels, button text. Zero out the inherited 0.96px body tracking on this section. NOTE: this partially revisits commit 080fb65 (bold-everything) — that is intended and approved by the owner.
2. Email address (estystore25@gmail.com) set in Libre Caslon, 26-36px, as the hero object of the left column.
9. Spacing on a 4px rhythm: 8/16/24/32/48/72 steps; 48px above and 24px below each hairline.
10. Icons: match the buy-box stroke weight (bold), or collapse the reassurance row to a middle-dot text line if that reads cleaner.

## Batch 2 — composition commit (items 3, 4)
3. Rebalance the split: choose whichever of Fable's two options reads better after batch 1 — full-height hairline between columns (no card), or keep the card and add a "Before you write" block under it. Document the choice in this file.
4. Add ONE photograph to the intro column: use an existing PDP image (the product podium/hero still from the live gallery, 4:5 crop). Hotlink to the existing Shopify CDN URL of a gallery image — do not upload new assets. This is the single biggest change; art-direct its placement (e.g., under the email block, top-aligned with the intro).

## Batch 3 — form pass (items 5, 6, 7, 8, 12)
5. Topic chips instead of the select dropdown: radio-pill group (Order help / Product question / Wholesale / Something else) styled in the same language as the versus switcher (white pill container, ink thumb/pill on the selected chip). Keep the values submitting as the same topic field the native form expects (use a hidden input or radio name="contact[topic]" equivalent so Shopify still receives it).
6. Number the form groups 01 / 02 in Caslon numerals (01 = who you are: name/email/order; 02 = your message: topic/message).
7. Field refinements: uppercase floated labels at the site label token; "(optional)" rendered as a muted span; live message character counter (tabular numerals) if trivially possible.
8. Submit row: remove the arrow glyph from the button; button takes the full row width; fine print ("Your details are only used to reply to you.") sits under the button in Inter 400.
12. Success/error states in the page's voice: Caslon success title (e.g. "Message sent."), no circled check icon, hairline alert style instead of boxed alert. Keep the native Shopify contact_posted behavior.

## Hard rules
- Only sections/taurra-contact.liquid (and its inline styles) may change. Read LIVE via Admin API (SHOPIFY_TOKEN), push complete file JSON. If the photograph needs a new asset, prefer reusing an existing CDN URL instead.
- Never touch config/settings_data.json (animations_type = license).
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live at 1440 and 390 after each batch: scrollWidth == viewport, weights computed correctly, form still posts natively, chips keyboard-accessible.
- One local commit per batch. Never push remote.
- The header About link 404 is OUT OF SCOPE — do not fix it here.

## Deliverables
- Three commits, live verification notes appended to this file after each batch.

---

## Verification notes

### Batch 1 — commit a85b9dd, pushed live 2026-11-04 (themeFilesUpsert, theme 193475608946)
Implementation note: all overrides live in the section's inline `{% style %}` block scoped to
`#shopify-section-{{ section.id }}`; `assets/taurra-desert-contact.css` was not touched (hard rule).
Item 10 decision: reassurance collapsed to a single Inter 400 14px line with a middle-dot
separator (icons removed); help-link arrows moved to the buy-box 2.25 stroke.

Live, Playwright/Chrome, computed styles:
| | 1440 | 390 |
|---|---|---|
| scrollWidth / innerWidth | 1440 / 1440 | 390 / 390 |
| `.tct` letter-spacing | normal | normal |
| Section padding | 96 / 120 | 56 / 72 |
| Sub-line | Inter 400 18px / 27.9, ink 78%, max 34ch | Inter 400 17px |
| Email | Libre Caslon Display 400 36px, -0.36px | Caslon 26px |
| City / promise / note / fine / float | Inter 400 | Inter 400 |
| Labels / links / button | Inter 700 | Inter 700 |
| Block rhythm | margin 48, padding 24 above content | padding 24 (grid gap carries 32) |
| Link row | 56px | 56px |
| Fonts loaded | Inter 400, Inter 700, Libre Caslon Display 400 | same |
| Form | native POST /en-ca/contact#ContactForm | same |
Theme check: 68 errors / 148 warnings (baseline), 0 in taurra-contact.liquid.
Known after batch 1: intro column ends at 968, card at 746 (220px gap) — addressed by batch 2.
Mobile: middle dot wraps to the start of the second line — fixed in batch 2 (dot moves to `::after`).

### Batch 2 — commit 564f817, pushed live 2026-11-04
**Item 3 decision: Option A.** The card is gone (transparent, no border, no radius, no padding);
the form sits on sandstone and a 1px taupe hairline runs the full grid height at the 5/7
boundary (`.tct__grid::before`, offset by half the grid gap). Because the photograph makes the
intro the taller column by a wide margin, the sticky role is swapped: the intro scrolls and the
form column is sticky (top 112px, align-self start). The two columns now share one height by
construction and the right side never floats below its content. Option B's "Before you write"
block was not added; the help note stays in the intro column.
**Item 4 photograph:** PDP gallery media 5, `final-08-lifestyle.png` (The Polish on the travertine
hook, eucalyptus), hotlinked from the CDN with `format=pjpg` (70 KB at 600w, 141 KB at 900w,
vs 1.2 MB as PNG), srcset 600/900/1024, `sizes` matched to the column, 4:5 CSS crop with
object-position 40% 50% so the scrubber sits left of centre with the leaves on the right,
10px radius, lazy, explicit 1024x1024 intrinsic dimensions, no overlay/caption/motion.
Placement: 48px under the sub-line, before the Write-to-us hairline. Mobile: after the
sub-line and before the form; the form gets its own hairline (16 margin + 32 gap = 48 above, 24 below).

Live, Playwright/Chrome:
| | 1440 | 390 |
|---|---|---|
| scrollWidth / innerWidth | 1440 / 1440 | 390 / 390 |
| Photo rect | 451 x 564 (4:5), radius 10px, object-position 40% 50% | 350 x 438 (4:5) |
| Card | transparent, no border, padding 0 | transparent, top hairline, padding-top 24 |
| Intro bottom / form bottom | 1579 / 648 (form sticky) | stacked |
| Reassurance | one line, dot after item 1 | wraps after the dot, second line has no leading dot |
| Form | native POST, 5 fields unchanged | same |
Theme check: 68 / 148 (baseline), 0 in taurra-contact.liquid.
Seen: on mobile the stacked blocks get only the 32px grid gap above their hairline; batch 3 adds
16px so the 48/24 rhythm holds when stacked.

### Batch 3 — form pass, pushed live 2026-11-04 (after the photograph removal, commit 6b68cd8)
Items 5-8 and 12 applied in sections/taurra-contact.liquid only.
- Topic: select replaced by a radio group (`name="contact[Topic]"`, same values, native POST), white pill container with a sliding ink thumb (same markup/JS pattern as the versus switcher). Arrow keys move selection; focus ring on the focused chip.
- 01 / 02 group heads in Libre Caslon with small uppercase Inter 700 captions ("About you", "Your message") over a hairline. The "Send a message" card title is kept.
- Floated labels: uppercase, Inter 700, ink 78%; "(optional)" is a muted 400 span. Message counter (tabular numerals, "n / 1000", maxlength 1000) appears once typing starts.
- Submit: arrow glyph removed, full row width; fine print below in Inter 400.
- Success: Caslon title, circled check removed. Alert: hairline-topped, no box. `contact_posted` behaviour untouched.
Live check: 1440 and 390 scrollWidth equals viewport; form POST /en-ca/contact#ContactForm; empty submit shows 4 inline errors; keyboard Tab/Arrow selects a chip; thumb 157px (1440) / 141px (390), white container, ink thumb. Chips wrap to a second row inside the pill at 390. Theme check 68E/148W (baseline), 0 in taurra-contact.liquid.
Not tested live: a real submission (would send mail) and the success/alert states, which were checked by reading the markup only.
