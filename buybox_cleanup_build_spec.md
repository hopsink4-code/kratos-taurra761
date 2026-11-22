# Build spec: Buy box cleanup (Proposal A from buybox_redesign_research.md)

Implements Proposal A, top-ranked in `buybox_redesign_research.md` — read that file first,
especially sections 1 (current state), 4 (badge/claim honesty), 5 (accessibility), and 6
(Proposal A). Nadil confirmed two blocking decisions:

- **$34.99 was a genuine former selling price** — KEEP the existing $69.98 / "SAVE 46%" claim
  on the Two-scrubber card as-is. Do NOT implement the A3 change (do not recompute the Two-set
  comparison against $49.98). This simplifies the build: skip A3 entirely.
- **"MOST POPULAR" badge → "BEST VALUE"** (provable: $18.74/unit in the Two-set vs $24.99/unit
  buying One — keep the badge, just change its text).

This is a small, surgical edit to two files: `snippets/taurra-buybox.liquid` and
`assets/taurra-buybox.css`. NOT a rebuild — the component is already well-built and on-brand;
you are fixing specific bugs and one honesty issue, not redesigning the structure.

## Exact changes

1. **Badge text (A1):** Change "MOST POPULAR" to "BEST VALUE" in
   `snippets/taurra-buybox.liquid` (around line 67). Keep its existing styling exactly
   (absolute positioned, ink fill, surface text, 11.5px/700/0.1em, radius 10px) — only the text
   string changes.

2. **Per-unit price line (A2):** Add a per-unit price to the Two-scrubber card's subtitle. It
   should read "Second one 50% off · $18.74 each" — computed live in Liquid/JS from the actual
   variant price (never hardcoded), matching the existing floor-rounding convention already
   used elsewhere in this file for percentages (research doc section 4.2 confirms $18.74, not
   $18.75, is the "never overstated" floor of $18.745). Find where the Two-card subtitle
   currently renders ("Second one 50% off") around line 70 and extend it. If the file already
   computes `tbb_two_price` or similar per-unit logic elsewhere (check lines ~12-24), reuse that
   pattern rather than duplicating computation logic.

3. **Swatch edge contrast (A4):** The unselected swatch edge currently uses an inset shadow at
   ink 15% opacity (`assets/taurra-buybox.css` around line 123) — this fails WCAG 1.4.11 (the
   Pink and Gray swatches measure 2.16:1 and 2.90:1 against the 3:1 minimum). Change the inset
   shadow opacity from 15% to 45% ink, which the research measured at 4.11:1 (Pink) / 5.15:1
   (Gray), both passing.

4. **Ring gap consistency (A5):** The selected-swatch ring currently sits at `inset: -5px`
   (around line 129) giving a 3px gap; the native Shrine swatch styling elsewhere in this theme
   (`assets/taurra-desert.css` line ~165) uses `inset: -4px` (2px gap), matching
   `COMPONENTS.md`'s documented spec. Change `taurra-buybox.css` to `inset: -4px` so custom and
   native swatches agree (apply to both the One-mode swatch ring and the Two-mode cell ring
   around line 145).

5. **Focus state distinct from selection (A6):** Currently a focused-but-unselected swatch
   shows the full selection ring plus an outline (around line 136), making focus look
   indistinguishable from "selected." Change so `:focus-visible` on an unselected swatch draws
   ONLY the outline (2px ink, offset 3px — matching `COMPONENTS.md` section 11's global
   focus-ring spec), and the selection ring remains reserved for the actual `:checked` state.
   Do not change the selected+focused combined appearance — only fix the unselected+focused case.

6. **Sold-out indicator (A7):** Sold-out swatches currently rely on opacity alone (35%, around
   line 138) which fails WCAG 1.4.1 "Use of Color" (a color/opacity-only cue). Add a diagonal
   hairline strike through the swatch dot (a simple CSS `background` diagonal line or a
   pseudo-element line) IN ADDITION TO the existing opacity — do not remove the opacity cue,
   add the line as a second, non-color-dependent cue.

7. **Two-mode swatch size (A8):** The Two-mode color-picker cells currently use 28px dots
   (around line 144) — one-mode uses 32px per `COMPONENTS.md`'s spec. Increase Two-mode dots to
   32px to match. Verify the three 44px touch targets still fit within a Two-mode cell at a
   412px mobile viewport after this change (the research estimated ~185px cell width is enough
   — confirm, don't just assume).

8. **SAVE pill radius (A9):** The "SAVE 28%" / "SAVE 46%" pill currently uses a 6px border
   radius (around line 54 in the CSS) which is off the DESIGN.md radius scale (4/10/20px only).
   Change to 4px (`rounded.sm`).

9. **Under-button lines merge (A10):** Currently two separate lines render under the Add
   to Cart / Buy It Now buttons (around lines 142-146 in the Liquid, 194-200 in the CSS):
   "30-Day Money-Back Guarantee — Try It, Love It or Return It." and "Free shipping on every
   order" (two rows). Merge into ONE line, sentence case, dot-separated:
   "30-day money-back guarantee · Free shipping" — removing the shield icon's accompanying
   longer guarantee sentence in favor of the terser merged form. Confirm the shield icon still
   renders beside the single merged line (don't drop the icon, just the redundant second
   sentence and the extra row).

10. **Label size/tracking — SKIP for this build.** The research flagged a real open question
    (DESIGN.md says 0.72rem labels, a later `dr_type_size_spec.md` decision raised labels to
    0.85rem, but the buy box itself uses 12.5px/0.14em, matching neither) — this needs Nadil's
    explicit ruling on which is law before touching it. Leave the label CSS untouched in this
    build; do not guess at a value.

## Explicitly NOT in scope for this build (do not touch)

- A3 (recomputing the Two-set comparison price) — SKIPPED per Nadil's confirmation that $34.99
  was a real former price; the existing $69.98 / "SAVE 46%" math stays exactly as-is.
- Proposal B's card-carried-benefits restructuring — not approved, do not implement.
- Proposal C's native-Shrine-block migration — explicitly rejected in the research (would
  regress accessibility and lose live computation), do not implement.
- The settings-hygiene table (replacing purple hex values in the hidden/dead native
  `product_quantity-selector` and variant-picker block settings in `templates/product.json`)
  — this is a separate, lower-priority cleanup (those blocks are hidden and have zero visible
  effect). Flag it in your response as a follow-up opportunity but do not do it in this build
  unless it's truly trivial to include; if you do include it, keep it as a clearly separated
  commit/diff section so it can be reviewed independently.
- Gallery badges "BEST SELLER" / "5,000+ Happy Customers" (open question 4 in the research,
  separate honesty issue, out of scope here).
- French locale strings — out of scope, flagged as a future task in the research.
- `COMPONENTS.md` documentation corrections (e.g. line 8's button-text-color error) — flag in
  your response as a doc fix worth making separately, but do not edit `COMPONENTS.md` in this
  theme-code build (that's a skill/doc update, different process).

## Hard rules (do not violate)

- NEVER touch `config/settings_data.json` → `current.animations_type` (Shrine license token).
- No gradients anywhere — DESIGN.md bans them (this build shouldn't introduce any; just
  confirming it stays banned).
- Colors via the theme's existing `--dr-*` custom properties with hex fallbacks (ink #1F1410,
  rose #D97B5A used only on Add to Cart — nowhere else in this box, taupe #9E7B6E, sand
  #F5E6D8, surface #FBF1E5) — not Shrine color schemes.
- Radii only from 4/10/20px (`rounded.sm/md/lg`).
- Margins/padding in steps of 3 where they are Shrine theme range settings (this build is
  mostly custom CSS, not theme range settings, so this mainly matters if you touch any
  `templates/product.json` range values — you shouldn't need to for this spec).
- No "MOST POPULAR" anywhere after this build — confirm it's fully replaced, not just
  commented out or left as a fallback string anywhere in the file.
- Run `shopify theme check` after your edits. Zero NEW offenses vs. the existing baseline
  (~222 offenses / 73 errors / 149 warnings pre-existing — don't fix Shrine's baseline, don't
  add to it in the two files you're touching).

## Verification steps (do these yourself before reporting done)

1. `git diff` shows only `snippets/taurra-buybox.liquid` and `assets/taurra-buybox.css`
   changed (plus optionally the settings-hygiene JSON diff, clearly separated, if included).
2. `shopify theme check` — confirm zero new errors/warnings in the changed files.
3. Confirm "MOST POPULAR" no longer appears anywhere in the changed files; confirm "BEST VALUE"
   does.
4. Confirm the per-unit price renders as "$18.74 each" (not $18.75) — check the actual computed
   output, don't just eyeball the Liquid logic.
5. Confirm $69.98 / "SAVE 46%" is UNCHANGED on the Two-scrubber card (this build does not touch
   that math).
6. Check swatch contrast numbers after the CSS change (can state confidence from the CSS value
   change alone, full browser contrast-checker verification is a nice-to-have not a blocker).
7. Commit locally (do not push, do not create a new branch) with a clear message listing each
   numbered fix (1-9) and the honesty rationale for the badge change.

Report back: the commit hash, confirmation theme check added zero new offenses, and a brief
list of what changed per numbered item above, so it can be pushed and verified live.
