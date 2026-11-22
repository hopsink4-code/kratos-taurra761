# Task: Rebuild the fiber_cutaway icon as clean inline SVG from new AI reference

## Context
A new AI-generated reference image for this icon was created via Higgsfield
(gpt_image_2_5) specifically to match this icon's visual intent precisely.
This replaces the hand-estimated geometry currently in the file. Use the
same rigorous method as your prior loofah/mesh_pouf/washcloth/konjac/
polish_pill run: read the reference, measure real pixel positions, generate
SVG, render in headless Chrome, overlay against the reference, score IoU,
iterate.

## Reference image
`/Users/nadilperera/Taurra/Brand/icons/icon-refs/fiber-cutaway-ai-gen-v1.png`
— a circular cross-section cutaway: a thick dark brown (`#1F1410`) circular
outline border containing a tangled, interwoven network of wavy fiber
strands in warm taupe/brown (`#9E7B6E`), with 5-6 small solid dark brown/
black (`#1F1410`) dots scattered inside representing trapped particles.
Background is light cream (close to `#FBF1E5`, the icon's existing fill).

## Target file
`snippets/taurra-animated-icon.liquid` — find the ONE block
`{%- when 'fiber_cutaway' -%} ... <svg>...</svg>` and replace only that
block's SVG content. Do NOT touch any other `{%- when -%}` block in this
file (loofah, mesh_pouf, washcloth, konjac, polish_pill, droplet, stopwatch,
infinity, truck, scrubber, hook, handwash, antimold, nonporous, cart_plus,
gift_box) — all of those are correct and already shipped, byte-identical
required. NOTE: another Claude Code run may have been editing polish_pill in
this same file recently — check git diff / git log before you start so you
build on the latest state, not an old cached version.

## Current (to-be-replaced) code for reference, do not just copy it:
```
{%- when 'fiber_cutaway' -%}
    <svg class="tai tai--fiber-cutaway" viewBox="0 0 240 240" fill="none" aria-hidden="true" focusable="false">
      <circle cx="120" cy="120" r="98" fill="#FBF1E5" stroke="#1F1410" stroke-width="7"/>
      <path d="M60 90 Q90 70 85 110 Q80 150 115 145 Q150 140 140 95 Q135 65 170 85 Q195 100 185 140 Q175 180 130 185 Q85 190 65 150 Q50 120 60 90Z" fill="none" stroke="#9E7B6E" stroke-width="5" stroke-linejoin="round" opacity=".85"/>
      <path d="M100 100 Q115 120 105 145" stroke="#9E7B6E" stroke-width="4" opacity=".6"/>
      <path d="M150 105 Q140 130 155 150" stroke="#9E7B6E" stroke-width="4" opacity=".6"/>
      <circle cx="92" cy="98" r="5.5" fill="#1F1410"/>
      <circle cx="140" cy="88" r="4.5" fill="#1F1410"/>
      <circle cx="158" cy="135" r="5" fill="#1F1410"/>
      <circle cx="110" cy="150" r="4.5" fill="#1F1410"/>
      <circle cx="78" cy="138" r="4" fill="#1F1410"/>
      <circle cx="128" cy="118" r="4" fill="#1F1410"/>
    </svg>
```
This current version was hand-estimated, not traced from a real reference —
that is exactly what this task is fixing. The new version should look
notably more organic/tangled/woven (matching the new AI reference's actual
interweaving pattern), not just a cleaner version of the same simple
S-curve shape above.

## Where this icon is used (check it renders well at this size)
This icon renders at 230px desktop / 170px mobile in `sections/
taurra-problem.liquid` (`.tpr__cutaway svg`), inside a circular "cross-
section" visual — larger than the other static icons, so texture/line
detail should hold up at that size, not just at a small icon size.

## Method (same rigor as your prior run)
1. Read the reference image with your vision-capable Read tool.
2. Crop/grid it, read real pixel positions for the outer circle, the woven
   fiber strand paths, and the dot positions.
3. Write Python generating SVG path `d` strings from measured anchor points
   — smooth cubic beziers, no raw pixel-contour dumps, no jagged/self-
   intersecting paths. The woven look matters: strands should visibly
   overlap/cross each other (use path ordering or opacity to suggest
   over-under weave), not just be separate disconnected squiggles.
4. Render your SVG in headless Chrome at 230px (primary) and 170px.
5. Overlay your render against the reference crop, compute IoU, iterate
   until it's a confident improvement over a hand-guessed shape. Report
   the final IoU number.
6. Keep the outer circle fill `#FBF1E5`, outer stroke `#1F1410`, fiber
   strand color `#9E7B6E`, dot fill `#1F1410` — these brand tokens are
   correct already, only the shape/path geometry is being redone.

## Hard requirements
- Inline hand-coded SVG, viewBox can stay `0 0 240 240` or be refined.
- class name `tai--fiber-cutaway` (already used, keep it).
- No animation classes — static/matte icon per standing rule... actually
  CHECK: grep this file for `.tai-` class usage near fiber_cutaway's
  current block before assuming; if it currently has no animation classes,
  keep it that way.

## Verification before you report done
1. `shopify theme check` in this repo root — baseline ~217-222 offenses.
   Your edit must add ZERO NEW offenses. Confirm total count unchanged.
2. Print the final IoU score and your honest assessment vs the old
   hand-guessed geometry.
3. Do NOT touch the Shopify Admin API, do NOT push to the live theme, do
   NOT commit to git. Just edit the local file. A human (Nadil, via
   @taurra-shop) will review your diff, verify it live, and push it
   themselves.

## Output
Print exactly what changed, the final IoU score, and whether the woven/
tangled look reads correctly at both 230px and 170px.
