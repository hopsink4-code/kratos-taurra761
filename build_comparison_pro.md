# Task: Build "Taurra Comparison Table Pro" section

Build a NEW Shopify OS 2.0 section at `sections/taurra-comparison-pro.liquid` for the Shrine Pro theme. It reverse-engineers Section Store's "Comparison Table Pro" (feature list below from their marketing screenshot; write ours natively — do NOT copy their code). Purpose: on a product page, directly under the product main section, it compares our product vs alternatives with a highlighted "us" column.

## Design (Nadil-approved direction, matching the reference preview)
- Card-style table: white (or bone #FAF7F2) card, rounded corners 20px, soft shadow `0 12px 32px -18px rgba(38,36,31,0.18)`, 1px border rgba(185,139,111,0.22)
- 3 columns: feature label column + "us" column (highlighted) + "them" column. Support 2-4 comparison columns total (us + 1 to 3 others).
- **Highlighted "us" column**: clay-tinted background `rgba(185,139,111,0.10)`, header cell solid clay #B98B6F with bone text, cells get the tint. Header shows the product name (setting).
- Other column headers: plain, onyx text.
- Cells: green check `✓` (use a clay-friendly green #4C8C4A or brand-neutral clay check for "us") and red ✕ (#C0392B) for "them" — BUT make each cell value configurable per block: `✓` (check), `✕` (cross), `~` (partial, renders as a hollow circle), or custom text.
- "us" column checks render in green #4C8C4A; "them" crosses in red; partial in clay.

## Schema requirements
- Section settings: heading (optional), subheading (optional), us_column_label (default "Taurra"), highlight color (color picker, default #B98B6F), card background (color picker, default #FAF7F2), section background (color, default transparent), text color mode (Onyx/Bone auto), padding top/bottom (range step 4, 0-100).
- Blocks: type `header_col` (up to 2 extra columns beyond us — each: label text) and type `row` (feature label + us value select [check/cross/partial/text] + us custom text + other1 value + other2 value, each select-or-text pattern: value_type select [check/cross/partial/custom] + custom_text string). Max 12 rows, max 2 extra header cols.
- Simpler alternative if select-per-cell is too many settings: per-row setting pattern of checkbox us_value (default true) + checkboxes for each other column + optional custom text override per cell. Choose the pattern that stays under Shrine's setting-count sanity and is easy in the editor.

## Technical rules
- Scoped styles: `.tcp--{{ section.id }}` class prefix, <style> INSIDE the section file (self-contained, multiple instances safe).
- Mobile (<=749px): the table must stay readable — recommended pattern: first column (labels) becomes sticky-left OR the table scrolls horizontally inside its card with the "us" column visually pinned (whichever is cleaner in pure CSS). NO horizontal page overflow — the card clips internally (Nadil's hard rule: no page-level sideways scroll).
- Fonts: body DM Sans (already on site), heading optional serif — match the existing comparison table style on the PDP so they don't clash if both exist.
- Accessibility: real `<table>` with `<th scope>`, aria-label on the table, check/cross cells get visually-hidden text ("Included"/"Not included"/"Partial").
- Do NOT touch config/settings_data.json or any existing file. NEW file only.
- Run `shopify theme check`; ZERO new offenses in the new file.
- Do NOT push to Shopify — @taurra-shop pushes via Admin API.

## Report back
- Schema settings/block list, theme check result, and the mobile handling approach you chose.
