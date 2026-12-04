# Build spec: perfect the Design Preview section — brand identity + Higgsfield website elements

## Context

`sections/taurra-redesign-preview.liquid` is a live Shopify section, currently rendered at `taurra.store/pages/redesign-preview` (linked from the top nav as "Design Preview"). It is NOT part of the real product page — it's an isolated preview of a brand-aligned PDP redesign. Do not touch any other file in this repo except the ones listed below.

Nadil's instruction (verbatim intent): take this section and make it PERFECT — use Higgsfield for any new website design elements needed (decorative graphics, backgrounds, textures — NOT product photography), and make sure every design decision strictly follows the brand identity files.

## Required reading, in this order, before writing any code

1. `BRAND.md` (repo root) — THE canonical identity file. Colors, fonts, voice, naming system, governance rules. This supersedes every other design doc in this repo if there's any conflict.
2. `mockups/identity-reference-v2/the-lull-earth-rebuild.html` — the fully-built reference render of the brand system: landform/mountain-formation signature device, the 8-color palette in practice, dune rollout, tape-strip artwork convention. Open this in a real browser (not just read the HTML) to see how it actually looks rendered.
3. `mockups/redesign_concept_a_r2.html` — the PDP mockup that `taurra-redesign-preview.liquid` was built FROM. This is your baseline — you are refining it, not starting over.
4. The current `sections/taurra-redesign-preview.liquid` itself — read it fully before changing anything.

## What "perfect" means here — concrete acceptance criteria

1. **Colors**: ONLY the 8 hex values defined in `BRAND.md` may appear anywhere in this file (CSS, inline styles, SVG fills) — Chalk, Oat, Obsidian, Clay, Carbon, Basalt, Umber, Pumice (confirm exact hex values from BRAND.md, do not rely on memory). Zero retired tokens (no `1C3FD1`, `TR-01`, `Archivo`, `Geist Mono`, `Signal` blue, no leftover Sage/Bay hex). Run a full hex-grep self-check and report the result.
2. **Fonts**: ONLY the 3 fonts named in BRAND.md section 4 (Newsreader, Hanken Grotesk, DM Mono) — confirm exact names/weights from BRAND.md. No bold on serif if BRAND.md says serif has no bold weight. Interface labels in Hanken Grotesk caps, mono reserved for notation/spec numbers only (re-verify this reading of BRAND.md section 4, don't just trust the last pass).
3. **Contrast**: every text/background pairing must pass WCAG AA (4.5:1) — if a BRAND.md-specified pairing fails (this has happened before — Pumice-on-Chalk fails at 2.68:1), substitute Umber instead (passes at 6.61:1) and leave a one-line HTML comment flagging the substitution and why. Do not silently ship failing contrast.
4. **Scoping discipline**: every CSS class and id in this file must carry the `trp-` prefix (already established convention — verify it's still 100% applied, no drift). Zero `:root` declarations in this file — all custom properties scoped to the section's own top-level wrapper. Zero global selectors that could leak into other sections.
5. **Signature device**: the landform/mountain-formation motif from BRAND.md must appear somewhere in this section in a way that feels integrated, not bolted on — a header accent, a divider, a background texture. Use REAL art: either reuse existing assets from `mockups/identity-reference-v2/assets/` (tape strips, dune art) recolored to the current palette if needed, OR generate a new decorative element via Higgsfield (see below) if nothing existing fits well. Do not invent a new signature device — it must be recognizably the same landform language already established.
6. **Naming convention**: product/finish naming must follow BRAND.md's "The + earth word | function" pattern if BRAND.md specifies one for this context — check and apply exactly, don't guess.
7. **Real data, not placeholders**: product title, price, and finish names must pull from the real Shopify product object (same approach as the current file) — do not hardcode anything that already has a real source.
8. **No invented specs**: if a spec claim (thickness, weight, dishwasher-safe, etc.) isn't confirmed anywhere in BRAND.md or the product object, leave it as whatever the current file already has (don't invent new unconfirmed numbers) — flag it as still-unconfirmed in your report instead.
9. **Fix, don't just preserve, the 7 open issues from the last pass** where you can make an objectively correct call without guessing at business decisions Nadil hasn't made:
   - Conflicting scale labels ("1:1" in one spot, "NOT TO SCALE" in another) on any diagram — pick ONE and apply it consistently (if the diagram isn't truly to scale, "NOT TO SCALE" is the honest label — use that).
   - Any remaining broken/invisible-text bugs from standalone rendering — re-render and check at both 1440px and 412px widths before calling this done.
   - Dead `href="#"` links that aren't intentional mockup placeholders — wire them to something real or remove them.
   - Leave untouched (these need Nadil's business decision, not an engineering fix): which of the two mockup files is canonical, whether Gray/Black finish photos should be real photos vs CSS-tinted, whether to keep "See it below" vs wire real add-to-cart, the unconfirmed review count/average source, whether a green-tiled placeholder photo should be replaced.

## Higgsfield usage — strict scope

You have access to the `higgsfield` CLI (already authenticated, `estystore25@gmail.com`, confirm credit balance before use). You may use it ONLY to generate NEW DECORATIVE WEBSITE ELEMENTS if the existing art assets in `mockups/identity-reference-v2/assets/` genuinely don't cover a need — e.g. a subtle background texture, a divider graphic, an abstract landform-language accent shape.

HARD RULE: Never use Higgsfield to generate product photography, product mockups, or anything depicting the actual Taurra product. Product imagery in this section must continue to come from the real Shopify product's existing image set. If you don't end up needing Higgsfield at all (the existing assets are sufficient), that's a perfectly good outcome — don't force its use. Report exactly how many credits you spent, if any, and on what.

## Workflow

1. Read all four files in "Required reading" above fully.
2. Re-render the CURRENT `taurra-redesign-preview.liquid` standalone in a browser first (you'll need to mock the Liquid product-object variables with realistic Taurra data) to see exactly what exists today before changing it.
3. Make the fixes/improvements per the acceptance criteria above, directly in `sections/taurra-redesign-preview.liquid`. Back up the current file first as `sections/taurra-redesign-preview.pre-perfect.liquid.bak` (plain copy, not committed as a Shopify file).
4. Re-render standalone again at 1440px and 412px, screenshot both, and visually confirm against BRAND.md before calling it done.
5. Run a full self-check and report:
   - Exact hex values found vs. the 8 allowed (grep results)
   - Exact font-family values found vs. the 3 allowed (grep results)
   - Contrast ratios for every text/background pairing used
   - `trp-` prefix compliance (0 unprefixed classes/ids, excluding deliberate references to the live theme's existing elements like `.product__info-wrapper` used as a scroll target)
   - Higgsfield credits spent (if any) and what was generated
   - List of what you fixed from the 7 open issues, and which ones you correctly left alone for Nadil's call
6. Do NOT push anything to Shopify yourself — this is a local file edit only. I will push and verify it live myself after reviewing your report.

## Do not touch

- Any file outside `sections/taurra-redesign-preview.liquid` (except reading for reference, and writing the one `.bak` backup named above).
- `templates/product.json`, `sections/footer.liquid`, `sections/header.liquid` — these are the real live site, already correctly configured, out of scope for this task.
- `BRAND.md` itself — read-only source of truth, never edit it.
- The Shopify `main-menu`/nav menu object — already correctly configured, not part of this task.
