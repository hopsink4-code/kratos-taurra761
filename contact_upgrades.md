# Contact page: art-direction upgrades (research only, nothing changed)

Audited 2026-11-04 against the live page (taurra.store/en-ca/pages/contact), the live
`sections/taurra-contact.liquid` and `assets/taurra-desert-contact.css` pulled via Admin API
(both byte-identical to local), and headless renders at 1440 and 390. Screenshots in
`/tmp/contact_audit/` (live-1440.png, live-390.png, pdp-1440.png for sibling comparison).

## Why it reads as "simple / AI-made"

Measured, not guessed:

1. **One volume, no tonal range.** Every non-heading string renders Inter 700 (commit 080fb65)
   and inherits Shrine's body tracking of 0.96px (0.06rem). Sub-line, email, city, promise,
   link labels, note, chips, floating labels, fine print: all 700, all tracked out. The page
   has exactly two voices (Caslon 400 at 63px, Inter 700 at 13 to 22px) and nothing in
   between. The PDP, by contrast, runs Inter 400 body, 700 only on labels, and Caslon for
   stat numerals. Contact is not the PDP's sibling typographically.
2. **Unbalanced split.** At 1440 the intro column is 787px tall and the form card is 568px.
   The card ends 220px above the left column, so the right side floats with dead sandstone
   under it and the sticky intro never engages (it is already the taller column). The page
   is one viewport plus footer (document height 1664px).
3. **No image, no object, no texture.** The PDP's premium feel comes from photography
   (scrubber on travertine, lifestyle band, podium shot). Contact has zero visual anchor,
   so the eye reads "form template".
4. **Stock component vocabulary.** Hairline card with 20px radius, three list-group rows
   with chevron arrows, two trust chips with Lucide 1.75 outline icons, floating labels,
   arrow-in-button. Each is correct and each is what every generator produces.
5. **Spacing is ad hoc.** Vertical gaps in use: 10, 14, 16, 18, 20, 26, 28, 36, 40, 72, 96.
   No scale, so rhythm is not felt.

Everything below stays inside Desert Rose law: sandstone #F5E6D8, surface #FBF1E5, taupe
#9E7B6E hairlines, dusty rose #D97B5A for the single action, ink #1F1410, Libre Caslon
Display 400 and Inter 400/700 only, flat, no gradients, no new colour.

## Ranked upgrades

### 1. Restore tonal range in the type (S)
**Change.** Set `letter-spacing: 0` on `.tct` so the section stops inheriting Shrine's
0.06rem body tracking. Return body-role text to Inter 400: sub-line, city, promise, note,
fine print, floating labels, success text. Keep 700 only where weight signals a role:
the two uppercase labels, the link labels, and the button. Set the sub-line to 18px/1.55 at
ink 78%, max-width 34ch.
**Why.** Premium pages have three or four distinct type voices. Right now the kicker, the
city and the fine print all shout at the same volume, which is the single strongest
"generated" tell. Tracked-out bold Inter at 15px is also what Shrine's defaults look like.
**Note.** Commit 080fb65 made everything 700 at Nadil's request. This proposal keeps bold
where it earns its place and asks for a decision on the rest rather than reversing it
silently.

### 2. Put the email address in Caslon, as the object of the page (S)
**Change.** Render the email in Libre Caslon Display at clamp(26px, 20px + 1.2vw, 36px),
letter-spacing -0.01em, ink, underline grows in rose on hover as today. Drop the "Write to
us" label above it or shrink it to the kicker style. Below it, "Calgary, Alberta, Canada"
in Inter 400 15px and the reply promise on its own line without the clock icon.
**Why.** Aesop, Le Labo and Byredo all set the direct address in the display serif. It
turns a data field into typography and gives the left column a second serif moment that
ties it to the headline. Also fixes the current 22px bold Inter email, which looks like a
default link.

### 3. Rebalance the composition: give the right column enough to stand on (M)
**Change.** Two options, pick one.
- **A (no imagery).** Drop the form card background entirely. The form sits on sandstone,
  fields separated by taupe hairlines, with a single 1px vertical hairline rule between
  the columns running the full grid height (`.tct__grid` with a pseudo-element at the 5/7
  boundary). The two columns then share one height by construction.
- **B (card stays).** Keep the surface card and add a short "Before you write" block
  below it in the right column: two hairline rows ("Where is my order number? In the
  subject line of your confirmation email." and "Tracking a parcel? The link is in the
  shipping email."), moving the current help note out of the left column. This fills the
  220px gap with useful content and lets the sticky intro engage.
**Why.** The dead space under the card is visible at every desktop width above 1100px.
A page that ends unevenly looks unfinished. Option A is the more editorial, more
Desert-Rose move (negative space carries the composition, per DESIGN.md); B is safer.

### 4. One photograph (M)
**Change.** Add a single still in the intro column, between the sub-line and the first
hairline block, 4:5 ratio, radius 10px, full column width. Use an existing verified asset:
the podium shot already on the PDP (scrubber on travertine, sandstone studio) or the
lifestyle still from the hero. Lazy-loaded with explicit width/height, no overlay, no
caption, no motion. On mobile it sits directly after the sub-line and before the form.
**Why.** This is the one change that moves the page from "form" to "brand page". The
image also restates the product on a page the customer reaches when they have a
question about it. Within law: photography is not decoration, and the asset already
exists in Shopify Files (CDN HEAD-check the handle first, per the files-verified rule).
Alternative if no image is wanted: a flat ink line-art of the scrubber silhouette at 120px,
the same bold stroke weight as the PDP buy-box icons.

### 5. Replace the Topic dropdown with a segmented chip group (M)
**Change.** Four radio inputs rendered as pills: Order help / Product question /
Wholesale / Something else. Surface background, 1px taupe border, ink text 14px 700,
radius 999px, 40px tall; checked state is ink fill with bone text (same language as the
header's active-page pill and the versus switcher). Keyboard: arrow keys move, the group
is a `fieldset` with a legend "Topic". Post the same `contact[Topic]` value.
**Why.** A native select in a floating-label field has no affordance until focused and
opens the OS menu, which breaks the page's visual world. Chips are the pattern Glossier,
Our Place and Monos use for topic routing; they are faster on mobile and look designed.
The versus section already proved the segmented control on this store.

### 6. Number the form with Caslon numerals and group fields (S)
**Change.** Split the form into two groups with a small heading row each: "01  About you"
(Name, Email, Order number) and "02  Your message" (Topic, Message). Numerals in Libre
Caslon Display 22px, label in the uppercase kicker style, a hairline under the row,
32px between groups. Remove the "Send a message" card title.
**Why.** The PDP's "Four details" list uses numbered markers; the feature cards use Caslon
for figures. Carrying the numeral motif here makes the two pages feel authored by the
same hand, and a two-group form reads as shorter than a five-field stack.

### 7. Field design: quieter labels, visible optional state, honest select affordance (S)
**Change.** Floating labels in Inter 400 at 16px resting, 12px 700 uppercase 0.08em when
floated (matches the site's label token instead of a scaled copy of the resting label).
Mark optional in a separate muted span, not inside the label text. Increase the bottom
rule to 1px taupe at full opacity on rest and 1.5px rose on focus (the box-shadow trick
already does this, keep it). Textarea minimum height 160px with a right-aligned
tabular-numeral counter "0 / 1000" in ink 78% 12px that only appears once typing starts.
**Why.** Scaled floating labels at 700 currently look like headings sitting on inputs.
A counter in tabular figures is the kind of micro-detail that signals a product team
built the form; it also sets an expectation of message length.

### 8. Submit row: lock the button, move the fine print under it (S)
**Change.** Button stays dusty rose with ink text, but set a fixed 14px/700, 0.02em
tracking, padding 16px 28px, radius 10px, and drop the arrow glyph (the hover arrow
nudge is a generated-UI tell; a brightness shift and the 0.97 press are enough per
COMPONENTS.md). Fine print moves under the button as Inter 400 13px ink 78%, max 44ch,
left-aligned, with 12px above. On desktop the row is button left, nothing right.
**Why.** The current row has two competing texts at the same weight, one in a rose block
and one in bold caption, side by side. Giving the button the whole row and demoting the
fine print makes the action unambiguous and the card quieter.

### 9. Spacing on a scale and a hairline rhythm (S)
**Change.** Adopt a 4px base with named steps: 8, 16, 24, 32, 48, 72. Block separators
become 48px above the hairline and 24px below. Kicker to headline 16px, headline to
sub-line 24px, sub-line to first block 48px. Link rows 56px tall (up from 52). Grid gap
on desktop 96px stays. Section padding 96 top, 120 bottom on desktop so the footer dune
has room.
**Why.** Rhythm is felt before it is seen. Blocks that sit on an audible scale read as
intentional; the current mix of 10, 14, 18, 26 and 28 reads as adjusted by eye.

### 10. Icon treatment: match the PDP's bold line-art or remove (S)
**Change.** The clock, shield and truck are Lucide at 1.75px stroke and 18 to 20px. Either
swap them for the same heavier stroke set used in the buy-box chips (black Lucide SVG at
2.25px stroke, 22px, per the benefit-grid commit) or remove the icons from the reassurance
row and set it as a single line of text: "30-day money-back guarantee  ·  Free shipping on
every order" in Inter 400 14px with a middle-dot separator.
**Why.** COMPONENTS.md and the buy-box decision (Nadil) specify bold thick line-art. Thin
outline icons at caption size are the default of every form generator. One consistent
icon weight across PDP and Contact is a cheap coherence win; no icons at all is the
quieter option.

### 11. Local time line in Calgary (S)
**Change.** Under the city, a single line "It is 2:14 pm in Calgary" rendered by a tiny
script using `Intl.DateTimeFormat` with `timeZone: 'America/Edmonton'`, updated each
minute, Inter 400 14px ink 78%. No-JS: the line is omitted. Keep the reply promise as is.
**Why.** It is true, it is specific, and it is the kind of human detail that studios and
small premium brands use to replace a fake "online now" badge. It also quietly explains
why a reply might arrive the next day without inventing hours.

### 12. Success and error states in the same voice (S)
**Change.** Success panel: remove the circled check icon, set "Message sent." in Caslon
at 36px, the follow-up line in Inter 400, and the "Send another message" link styled as
the text-link token. Server error alert: drop the 1px ink box, render as a hairline-topped
block with the heading in Inter 700 14px and items in 400, so it looks like the rest of
the page rather than a browser alert.
**Why.** The success state is the last thing a customer sees and the current icon-in-circle
is the most generic element on the page. States should feel like the page, not like a
component library.

## Suggested order

Ship 1, 2, 9 and 10 together (all S, all CSS, one commit) because they fix the type and
rhythm that cause the "generated" read. Then 3 or 4 (pick A/B and whether an image is
wanted; these decide the composition). Then 5, 6, 7, 8 as a form pass. 11 and 12 are polish.

## Out of scope but seen during the audit

- The header "About" link resolves to /en-ca/pages/about and returns Shopify's 404 page.
- The footer's dune divider (Shrine shape divider) is the only textured element on the
  site. It is a usable motif if a hairline "horizon" rule is ever wanted above the footer
  on Contact; not proposed above because the dune already does the job.
- Shrine's body letter-spacing (0.06rem) leaks into every custom section, not only this
  one. Worth a one-line override in `taurra-desert.css` if the type fix in item 1 is
  approved, so the PDP and Contact share the same tracking.
