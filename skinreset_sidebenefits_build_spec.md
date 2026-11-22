# Build spec: redesign `taurra-orbit.liquid` — video-center, benefits-flank

Implements the final recommendation in `skinreset_sidebenefits_research.md` section 7
(layout 6.1 "Centred stacks", Set C copy, max_blocks 6). Read that file's sections 7-9 first —
every number below comes from there, re-derive nothing. This REWRITES `sections/taurra-orbit.liquid`
in place (same file, same block type `feature`, extended with one new setting) — do not create a
new section file. The only consumer of this section type is `taurra_orbit_skinreset` in
`templates/product.json`; there is no other instance to protect, per research section 7.6.

## Defaults for the 4 open questions (section 8) — stated here, not left for you to invent

Nadil said "build it now" without answering section 8's 11 open questions individually. These 4
defaults are being used; call them out clearly in your final response so Nadil can override any
of them in one follow-up message rather than you silently picking without flagging it:

1. **Heading weight (Q1):** keep Libre Caslon Display at the forced weight 400, 24px desktop /
   22px mobile — do NOT attempt to override `taurra-desert.css`'s `!important` h3 lock.
2. **"Touch" vs "Gentle" (Q2):** use **Touch** (keeps all 4 headings as nouns, per research 5.5).
3. **Band / allowlist (Q3):** do NOT touch `taurra-desert.css`'s band allowlist in this build —
   leave the section on sand as today. That file is shared by other sections; changing it is a
   separate, smaller follow-up if Nadil wants it (do not bundle it into this build).
4. **Block cap (Q4):** use `max_blocks: 6` as the research recommends (designed for 4, tolerates
   5-6 with the known flank-taller-than-video degradation on narrower desktops — not a hard break).
5. **Pause control (Q7):** do NOT add a pause button in this build — flagged as an existing
   accessibility gap, real fix, but out of scope for this redesign pass. Separate follow-up.
6. **Grip claim (Q10):** keep it (research rated it "OK, thinly sourced" not "out of lane") —
   flag to Nadil in your response that it rests on one disabled section + one video caption.
7. **Side padding (Q8):** leave the inherited 20/40px side padding as-is (not a multiple of 3) —
   do not "fix" it to 21/39, per the research's own recommendation to match the rest of the page.
8. **Kicker (Q9):** keep "How it works" as the default (research: still holds for Set C).
9. **Icons (Q6):** ship with placeholder glyphs live (the solid-dot placeholder spec in research
   4.7) — no real icon artwork is being supplied in this build. Nadil draws/sources them later via
   the per-block `image_picker` with zero code change.
10. **Stats-bar icon family (Q11):** no action — flag only, do not change `taurra-statsbar`.

## What to remove (research 3.9)

- `setActive` and the `timeupdate` handler (video-synced highlight) and the `is-active` dimming
  CSS — the whole "feature highlights in sync with video playback" mechanism.
- The progress track and ticks (the 2px bar with per-block tick marks).
- The number badge (the circled 1/2/3/4).
- The pointer/hover/active affordance on list items (`cursor: pointer`, hover border, `:active`
  nudge, `:focus-visible` outline) — these are false affordances today (nothing handles a click,
  items are not focusable) and the new callouts are not interactive, so none of this carries over.

## What to keep (research 3.9)

- Lazy video metadata load within 600px of viewport.
- Play-in-view / pause-out-of-view via IntersectionObserver at 0.35 threshold.
- The reduced-motion gate that leaves the poster showing with no JS-driven motion.
- The reveal-on-scroll fade+12px-rise, 400ms, once — extend the 70ms child stagger to the new
  callouts in reading order (left column top-to-bottom, then right column, per research 3.5).

## New layout (research 7.1, 7.2)

**Structure:** `[left flank list] [video stage] [right flank list]`, as a 3-column grid at 990px
and up. Below that, responsive per research 3.8 (video first, then benefits).

**Grid, 990px and up, when `section.blocks.size >= 2`:**
- `grid-template-columns: minmax(0, 27fr) minmax(0, 40fr) minmax(0, 27fr)`
- `column-gap: 36px`
- DOM order: left list, video stage, right list — placed via explicit `grid-column` (stage in
  column 2, left list column 1, right list column 3), all in row 1, so DOM/reading order can stay
  left-list-first without visually reordering.
- Stage: `align-self: center`, otherwise unchanged (1:1 aspect, hairline border, 20px radius,
  `--dr-card` fill, same video/poster/source markup as today).
- Each flank: `display: grid`, `grid-auto-rows: 1fr`, `align-items: center`,
  `justify-items: center`, `row-gap: 36px`.
- Callout: text-align center, `max-width: 288px`.

**750px to 989px:** video `max-width: 480px`, centered, spanning full width above the lists; the
two flank lists sit side by side below it (36px gap between video and lists, 36px column gap
between the two lists); callouts unchanged (centered, icon above).

**Below 750px:** single column. Video full width first, 36px gap, then callouts as ROWS (not
centered stacks): 40px icon on the left, 15px gap to text, text left-aligned, 24px between rows,
left list's items then right list's items in sequence (reads as one list). This is a DIFFERENT
internal callout layout than desktop/tablet — icon-beside-text, not icon-above — per research 3.8.

**Fewer than 2 blocks:** no flank grid at all. Video centered, capped at 480px, with the single
callout (if any) centered beneath it, centered-stack style.

**Benefit distribution across left/right (research 3.5):** split via Liquid, no JS.
`{% assign left_count = section.blocks.size | plus: 1 | divided_by: 2 %}` gives the left-side
count (integer division floors this correctly into a ceiling-of-half). First loop:
`for block in section.blocks limit: left_count` → left list. Second loop:
`for block in section.blocks offset: left_count` → right list. This exact pattern (`offset:` on
`section.blocks`) is already used live in this same file today — follow that precedent.

## Callout markup + styling (research 7.2, 4.7)

Each callout (one per block):
```
<div class="{{ tor_p }}-benefit">
  <span class="{{ tor_p }}-icon" aria-hidden="true">
    {% if block.settings.icon != blank %}
      <img src="..." width="40" height="40" alt="" loading="lazy"
           style="width:100%;height:100%;object-fit:contain;display:block;">
    {% else %}
      <!-- inline placeholder SVG per research 4.7: viewBox 0 0 24 24, width/height 40,
           fill none, stroke currentColor, stroke-width 2, round caps/joins,
           solid circle radius 9 with a filled center dot radius 1.5 -->
    {% endif %}
  </span>
  <h3 class="{{ tor_p }}-benefit-heading">{{ block.settings.title | escape }}</h3>
  <p class="{{ tor_p }}-benefit-text">{{ block.settings.text | escape }}</p>
</div>
```
- Icon slot: `flex: 0 0 40px` (or grid equivalent), `aspect-ratio: 1`, no container/ring/chip
  around it (research 4.5 — a shared container shape would homogenize the one thing that
  differentiates ink-only icons: silhouette). `aria-hidden="true"` on the slot, `alt=""` on the
  `<img>`, `focusable="false"` on the inline placeholder SVG — the heading carries the meaning,
  do not duplicate it as alt text.
- Icon to heading: 12px gap (desktop/tablet, icon above). On mobile (icon beside text), this
  becomes the icon-to-text horizontal gap of 15px instead — same 40px icon, different axis.
- Heading: real `<h3>`, NOT a span — scope the font-size/line-height rule as
  `#shopify-section-{{ section.id }} .{{ tor_p }}-benefit-heading` (same specificity pattern this
  file already uses for `.tor-hl`) since `taurra-desert.css` forces every h3 inside `#MainContent`
  to Libre Caslon Display weight 400 ink with `!important` — do NOT fight that lock, just set
  `font-size: 24px` desktop / `22px` below 750, `line-height: 1.2`, color ink. No per-benefit
  color — single-accent-color rule, ink only (research 4.4/4.5: rose fails contrast here anyway).
  Heading-to-sentence gap: 6px.
- Sentence: `<p>`, 15px / line-height 1.55, color ink at 78% opacity (`rgba(31, 20, 16, 0.78)`,
  matches 7.93:1 / 8.34:1 contrast already used elsewhere in this file), `text-wrap: pretty` if
  supported.
- No hover/active/pointer styling anywhere on the callout — it is not interactive.

## Schema changes (research 7.4, 7.5)

- Add ONE new block setting: `{ "type": "image_picker", "id": "icon", "label": "Icon", "info": "Square, transparent background, ink #1F1410 line art. PNG 240×240 or SVG. Leave blank to show the placeholder mark." }`
  — keep existing `title` (text) and `text` (textarea) setting ids unchanged, so the 4 stored
  blocks (`sr1`-`sr4`) keep rendering through this change without data loss.
- Change `max_blocks` from `4` to `6`.
- Add ONE new section-level setting for the video's accessible description (replaces the
  hardcoded, now-wrong `aria-label`/`alt` text that still describes the removed `taurra_orbit`
  clip — see "defects" below): `{ "type": "text", "id": "video_alt", "label": "Video description (for screen readers)", "default": "A hand using the silicone body scrubber in gentle circular motions." }`
  Use this value in both the `<video aria-label="...">` and the `<img alt="...">` fallback.
- Section name stays "Taurra Orbit" (do not rename — avoid breaking the existing entry in the
  theme editor's section list; this is a cosmetic mismatch the research flagged as an acceptable
  cost, not something to fix by renaming).
- Block name: keep "Feature" (already compliant, 7 characters, under the 25-character rule) — do
  not rename to "Benefit", not required by the research, avoid unnecessary churn.
- Update the block `settings` schema defaults AND the `presets` block defaults to the Set C copy
  (see below) — this also removes the out-of-lane "nothing grows" wording currently in the preset.

## Content update: `templates/product.json`, `taurra_orbit_skinreset` instance (research 5.3 Set C, 5.6 order)

Replace the 4 existing blocks' `title`/`text` with (order matters — left-top, left-bottom,
right-top, right-bottom, per research 5.6):

1. **Silicone** — "One non-porous material throughout, so nothing soaks in."
2. **Bristles** — "Soft silicone bristles lift loose, dry skin from the surface."
3. **Grip** — "A center grip pad stays secure, even in soapy hands."
4. **Touch** — "Made for light, gentle circles rather than hard scrubbing."

Leave `icon` blank on all 4 blocks (no artwork supplied this build — placeholders render).
Leave the new `video_alt` setting at its schema default, or set it explicitly to "A hand using
the silicone body scrubber in gentle circular motions." in this instance's settings too, your
choice — just make sure it's not blank (falls back to default if omitted, confirm which).
Keep `kicker: "How it works"` and the existing `heading`/`highlight` ("A reset for your skin,
every time" / "reset", already #C86848) untouched — this build does not change those.

**Do this content update in the SAME push/commit as the section file** — the research flags this
explicitly as a build requirement, because the OLD 3-4 word titles ("Reveals what's underneath")
would wrap badly as 24px headings in a 241-324px flank column if the section code shipped before
the copy did.

## Hard rules (do not violate)

- NEVER touch `config/settings_data.json` → `current.animations_type` (Shrine license token).
- Do NOT touch `assets/taurra-desert.css` in this build (the band-allowlist question, open
  question 3, is explicitly deferred — see defaults above).
- No gradients. Colors via existing `--dr-*` custom properties / the ink rgba pattern already in
  this file — no new hex literals except `#C86848` (already present, untouched) and the icon spec
  text's `#1F1410` (which is documentation in the schema `info` string, not a new color rule).
  Radii: 20px (unchanged, the stage card). Margins/gaps: all new spacing values must be multiples
  of 3 — 36, 24, 15, 12, 6 are all compliant; do not introduce a non-multiple-of-3 value.
  (The inherited 20/40px side padding is explicitly exempted — see defaults above, do not "fix" it.)
- No Shrine badge block (absolute-positioned only) — not applicable here, no badges in this build.
- Block name max 25 characters (already compliant, not changing it).
- Motion: transform/opacity only for the reveal; no video-synced motion remains after this build
  (the sync mechanism is being removed per "what to remove" above). Reduced-motion: static final
  state, no transitions, exactly as today's gate already provides — do not weaken it.
- Run `shopify theme check` after your edits. Zero NEW offenses vs. baseline (~222: 73 errors,
  149 warnings — confirm the exact current baseline yourself, don't trust this stale number).

## Verification steps (do these yourself before reporting done)

1. Confirm the section renders with 4 blocks, 2-and-2 split, at a 1200px-equivalent width
   (desktop CSS resolves to 324/480/324 per the grid math — you don't need to screenshot this,
   just confirm the grid-template-columns math is correct via `theme check` + a read-through).
2. Confirm the responsive behavior described above is implemented at all 3 breakpoints (990,
   750, and below) — read your own CSS back and trace through each media query.
3. Confirm the video-sync JS (`setActive`, `timeupdate` handler, fill/tick DOM) is fully removed,
   not just hidden via CSS — dead JS referencing now-removed elements is worse than no JS.
4. Confirm the icon placeholder renders correctly when `block.settings.icon` is blank (all 4
   blocks in this build, since no artwork is supplied) — the solid-dot SVG, not a broken image.
5. Confirm `templates/product.json`'s 4 blocks now carry the Set C copy, not the old numbered-list
   copy, and that the schema `presets` default also uses Set C (not the old "nothing grows" text).
6. `git diff` shows exactly: `sections/taurra-orbit.liquid` and `templates/product.json`, nothing
   else.
7. `shopify theme check` — zero new offenses vs. baseline.
8. Commit locally (do not push — @taurra-shop pushes via Admin API after review) with a message
   describing what changed and citing this spec / the research file.

Report back: the commit hash, confirmation theme check added zero new offenses, and an explicit
list of the 4 open-question defaults you used (reiterate them in your final message) so Nadil can
override any of them in a one-line follow-up without re-reading this spec.
