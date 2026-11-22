# Spec: swap shipping-checkpoints icons to the matte Desert Rose SVG set (static, no animation)

## Context
File `snippets/shipping-checkpoints.liquid` renders the 3-step PDP order timeline
(Ordered / Order Ready / Delivered). It currently renders icons via
`{% render 'material-icon', mi_plain: true, icon: block.settings.icon_N, filled: ... %}`
with `mi_plain: true`, which forces a plain Material Symbols FONT GLYPH (add_shopping_cart,
local_shipping, redeem) inside a dark circular `.shipping-checkpoint__icon` background
(`color-inverse` scheme = dark bg, white glyph). That is the CURRENT look Nadil is rejecting.

Nadil wants these 3 icons replaced with the same matte "Desert Rose" hand-coded inline-SVG
icon family already used elsewhere on the site (see `snippets/taurra-animated-icon.liquid`,
rendered by `snippets/material-icon.liquid`, styled by `assets/taurra-animated-icons.css`) —
NOT the AI-generated raster PNG set, NOT Higgsfield/any image-gen tool. Two new icon SVGs
(`cart_plus`, `gift_box`) have already been added to `snippets/taurra-animated-icon.liquid`
in this exact matte style (flat fills: sandstone #EAD9C4, desert rose #D97B5A, terracotta
#C86848, ink #1F1410 outlines, cream #FBF1E5 highlights — same palette/weight as the existing
droplet/stopwatch/truck/hook icons in that file). DO NOT regenerate or redesign those two SVGs;
use them exactly as they exist in that file right now.

Nadil's explicit instruction: "you don't need to animate or make them move etc" — these 3
icons in THIS component must render completely static. Do not add any CSS animation to them,
and actively suppress the EXISTING animation classes on the reused `truck` SVG (it animates
elsewhere on the site via `.tai-wheel`/`.tai-ground` keyframes in
`assets/taurra-animated-icons.css` — that must NOT run inside this component).

## Required changes

### 1. `snippets/shipping-checkpoints.liquid`
For checkpoints #1, #2, #3 ONLY (not #4, which is empty by default and admin-configurable —
leave #4's render call exactly as-is using the existing `material-icon` plain-glyph path, so
merchants can still type any arbitrary Material icon name there):

- Checkpoint #1 (icon setting `icon_1`, default `add_shopping_cart`): if `block.settings.icon_1 == 'add_shopping_cart'` and no custom `icon_1_image` is set, render `{% render 'taurra-animated-icon', name: 'cart_plus' %}` directly (bypass `material-icon` entirely for this case) wrapped in the same `<div class='shipping-checkpoint__icon ...'>` container markup that's already there. Keep the existing `{% elsif block.settings.icon_1 != blank %}` fallback (current material-icon render) for any OTHER icon value the merchant might type in instead.
- Checkpoint #2 (icon setting `icon_2`, default `local_shipping`): same pattern — if `icon_2 == 'local_shipping'` and no custom image, render `{% render 'taurra-animated-icon', name: 'truck' %}` directly. Keep the fallback for other values.
- Checkpoint #3 (icon setting `icon_3`, default `redeem`): same pattern — if `icon_3 == 'redeem'` and no custom image, render `{% render 'taurra-animated-icon', name: 'gift_box' %}` directly. Keep the fallback for other values.
- Wrap each direct SVG render in a `<span class="taurra-icon-anim">` (the existing wrapper class used elsewhere for these SVGs, see `snippets/material-icon.liquid` line ~35, class `taurra-icon-anim material-icon`) so the existing `--tai-size` sizing CSS (`.taurra-icon-anim { width: var(--tai-size,...); height: var(--tai-size,...); }`) applies correctly inside `.shipping-checkpoint__icon`.
- Do NOT touch checkpoint #4's logic, the date-calculation logic, the `<p>` text blocks, or the bar/line markup.

### 2. `assets/taurra-animated-icons.css`
Add a scoped override near the existing `.shipping-checkpoint__icon` rules (around line 108)
that:
a) Removes the dark circular background treatment for THIS component specifically, since the
   matte SVG icons are full-color illustrations that don't need a dark circle behind them
   (the circle was only needed to give a plain white font-glyph contrast). Target
   `.shipping-checkpoint__icon` (the container `<div>`) and set its background to transparent
   (override whatever `color-inverse`/`color-{{ scheme }}` utility class currently paints it
   dark — check how that class works; it may need `!important` or a more specific selector
   scoped to `.shipping-checkpoints .shipping-checkpoint__icon` to beat the scheme utility
   class's specificity without touching the SAME utility class used by OTHER components on
   the site that still want the dark circle, e.g. icon-bar-card or other blocks — confirm this
   via a Devtools/grep check of where `.color-inverse` background rule lives before writing
   the override, and keep the override selector specific enough that it affects ONLY
   `.shipping-checkpoint__icon`).
b) Forces zero animation on absolutely everything inside this component's icon slot, to
   guarantee the reused `truck` SVG does not spin its wheels or dash its ground-line here
   even though the SAME svg animates elsewhere on the site:
   `.shipping-checkpoint__icon .tai, .shipping-checkpoint__icon .tai * { animation: none !important; }`
   (This exact pattern — `.selector .tai * { animation: none }` — is the house standard already
   used for a similar "same icon elsewhere animates, must stay still here" case; follow it.)

### 3. Verify the matte SVGs render at a sensible size/weight in this small 44px/36px slot
The `cart_plus` and `gift_box` SVG viewBoxes are roughly square (560x560 / 600x560) with fairly
thick (~28px) strokes drawn at ~500-unit scale — confirm visually after pushing that outlines
don't look impossibly thin or disappear at the tiny 36px mobile size; if they read as too faint
at 36px, that is a report-back item, not something to silently "fix" by redrawing the SVG paths
(flag it, don't improvise).

## Hard constraints (Shrine Pro / Taurra rules — do not violate)
- Badge/positioning rules don't apply here (no absolute-positioned badge involved).
- Margin values in steps of 3 — not touched by this change, no new margins introduced.
- Never touch `config/settings_data.json` `current.animations_type` (license token).
- Block/element class names max 25 characters — all classes used here already exist and are compliant; no new class names needed beyond what's specified above.
- `shopify theme check` baseline is 217 offenses (68 errors, 149 warnings) — confirm ZERO new offenses in any file touched by this change.

## Out of scope
Do not touch `blocks/product_shipping-checkpoints.liquid` (schema file, no visual logic).
Do not touch any OTHER component that uses `local_shipping`, `add_shopping_cart`, or `redeem`
icon names elsewhere on the site (icon-bar, product_price save badge, cart_progress-bar,
product_tabs, etc.) — those must keep rendering exactly as they do today. This change is
scoped ONLY to the 3 default icons inside `snippets/shipping-checkpoints.liquid`.
Do not touch `snippets/taurra-animated-icon.liquid` or `snippets/material-icon.liquid` beyond
what's already been added (the `cart_plus`/`gift_box` SVG cases already exist in
`taurra-animated-icon.liquid` — verify they're there, do not re-add or duplicate them).

## Verification required before calling this done
1. `shopify theme check` — confirm total stays at 217 offenses (or report the delta if not, with file/line).
2. Commit with a clear message.
