# Spec: Move "Write a review" button to the very bottom of the reviews section

Owner: @taurra-shop for Nadil · 2026-11-15 · Commit only — do NOT push, do NOT run shopify push/admin commands.

## Goal
On `sections/taurra-face-reviews.liquid`, the "Write a review" anchor (`.tcs__write`, around line 644-645, currently inside the top header/aggregate panel next to the rating bars) must move to the VERY BOTTOM of the section — after the review grid and the "Show all twelve" expand control (`.tcs__more`, ~line 721-722). Nadil wants the review entry point at the end, where customers finish reading reviews.

## Required changes
1. Cut the `{%- if section.settings.write_review_label != blank -%}<a class="tcs__write" ...>{{ ... }}</a>{%- endif -%}` anchor out of the top panel and re-insert it directly AFTER the `.tcs__more` expand button (or after the grid if the more-button condition doesn't render), at the very end of the section's inner content, centered.
2. CSS: keep the existing `.tcs__write` styling (solid ink button). Add centering for its new context: e.g. wrap in nothing — just make it `display: inline-flex; margin: <step-of-3>px auto 0;` inside a full-width centered container, or apply `text-align: center` on the wrapper that already holds `.tcs__more` if one exists — pick the minimal clean approach. Desktop AND mobile must look right (button centered, not stretched).
3. Do NOT touch: the modal JS wiring (`data-tcs-write` click → open Judge.me form modal must keep working — verify the handler binds by class/data attribute, not by DOM position), the headline panel layout (it must not collapse or leave a hole where the button was — check the panel column still looks balanced without the button), anything else in the section.
4. If the JS binds via `[data-tcs-write]` selector, moving the element is safe; confirm in the summary.

## Hard rules
- Touch ONLY sections/taurra-face-reviews.liquid. No palette/font changes, margins in steps of 3, no new copy.
- `shopify theme check`: zero NEW offenses in the touched file vs its current 0.
- Commit with a clear message.

## Report back
Where the button now renders, JS binding confirmation, panel layout impact, theme check delta, commit hash.
