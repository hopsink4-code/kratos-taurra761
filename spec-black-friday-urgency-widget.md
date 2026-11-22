Build spec: Replace PDP benefit-icon grid with Black Friday urgency widget

SCOPE
Touch ONLY two files:
1. snippets/taurra-urgency-widget.liquid -- NEW FILE, create it.
2. templates/product.json -- swap the render calls for this new snippet (two spots: desktop block id ~163, mobile block id ~430). Do not touch any other key in product.json.
Do not touch snippets/taurra-benefit-grid.liquid, taurra-animated-icon.liquid, or assets/taurra-animated-icons.css. Leave them in the repo untouched (unused but not deleted -- in case of rollback).

WHAT THIS REPLACES
Currently templates/product.json renders {% render 'taurra-benefit-grid' %} (desktop) and {% render 'taurra-benefit-grid', uid: 'm' %} (mobile) -- a 2x3/3x2 grid of six animated icons: Anti-Mold, Non-Porous, Rinses Clean, Gentle Exfoliation, Hangs to Dry, Lasts Years. Nadil wants this icon grid GONE (not modified, removed) and in its exact place a new urgency widget.

NEW WIDGET: two stacked rows inside one card

ROW 1 -- Black Friday countdown (REAL deadline, not fake)
- Label line: "BLACK FRIDAY SALE" in uppercase, bold, letter-spacing, small caps size (~13px), color var(--color-base-accent-1) or brand rose/clay -- reuse existing Taurra brand CSS custom properties already defined in the theme (grep base.css / settings for the exact rose token name; do not invent a new hex, reuse what main-product.liquid or footer.liquid already reference, e.g. a clay/rose accent variable). If no CSS var is found reusable, fall back to the literal Desert Rose clay hex #B98B6F (already brand-approved per Brand/palette-CURRENT.md) -- never invent a new brand color.
- Countdown row below: three boxed units HH : MM : SS with small "Hours" "Min" "Sec" captions underneath each, similar visual language to a typical Shopify countdown bar (rounded-rect boxes, bold numerals).
- The deadline is REAL and hardcoded: 2026-11-27T23:59:59 in America/Edmonton timezone (Calgary). Compute client-side with JS using a fixed ISO timestamp with explicit -07:00 offset (America/Edmonton is UTC-7 in November, no DST active) -- i.e. new Date("2026-11-27T23:59:59-07:00"). Do NOT make this timer reset, loop, or regenerate on page reload -- it must count down to that one fixed real moment and then show a "Sale ended" or similar state (do not just show 00:00:00 forever or restart). This is a legal requirement, not a style preference -- the one explicit instruction from this build: the countdown must be mathematically tied to one fixed real timestamp, with no reset-on-reload logic anywhere in the script.
- After the deadline passes, the countdown row should gracefully show something like "Sale ended" text instead of negative numbers or broken output -- handle the past-deadline case explicitly in the JS (if diff <= 0, show end-state markup, do not let it go negative).

ROW 2 -- fake stock urgency bar (static, no real inventory tie-in, this one is intentionally not real per explicit instruction)
- Text line above or beside the bar: "98% sold" (exact text, static, hardcoded, always this number, never computed from real inventory -- this is intentionally a static marketing number per explicit direction).
- A horizontal progress bar beneath/beside it, visually filled to 98%, rounded ends, fill color = brand rose/clay accent, track = light sand/muted background. Modern look, not cheap-looking -- reference quality bar: smooth gradient or solid fill, soft rounded corners, subtle depth (slight shadow or border), similar polish level to the "98% Sold" dark-navy-gradient-bar example and the pink progress-bar example Nadil referenced from competitor sites, but entirely in Taurra's Desert Rose palette (sandstone/dusty-rose/ink -- NO new colors, no blue/navy, no gradients outside the existing brand tokens).
- Optionally a short supporting line matching the "Selling out fast" / "Due to high demand, quantities are limited" style Nadil referenced, but keep it tasteful and on-brand tone (quiet-premium, not screaming caps everywhere) -- use sentence case for supporting copy, reserve full uppercase for the main "BLACK FRIDAY SALE" label and "98% SOLD" only if that reads better bolded.

DESIGN DIRECTION -- make this look premium, not cheap
Nadil's instruction was explicitly "use creativity, blow me away, show me the best design possible" and "better than other brands." This is not a generic countdown-app widget. Design it like a tasteful premium DTC black friday card:
- Live inside a card/container styled consistently with existing Taurra component language (rounded corners matching other PDP cards/buttons, consistent border/shadow treatment with the rest of the page -- check main-product.liquid or taurra-buy-bullets.liquid for the established border-radius/shadow/padding pattern and match it, do not invent a new visual language).
- Typography: Inter for all numerals/labels in this widget (it is UI/data, not a heading -- do not use Libre Caslon here).
- Two rows should feel like one cohesive card, not two unrelated widgets glued together -- a single container with a visual separator (thin hairline divider) between the countdown row and the stock-bar row works well, or a two-column layout on desktop (countdown left, stock bar right) collapsing to stacked rows on mobile.
- Respect the 25-character block-name limit if you add any new theme block/schema settings (not expected to be needed here since this is a custom_liquid snippet swap, but keep in mind if you do add schema).
- Respect the "margin values in steps of 3" Shrine convention already used elsewhere in this codebase for any new margin/padding values you introduce.
- Mobile: must not overflow horizontally at 390px/412px viewport widths. Stack the two rows vertically on mobile if a 2-column layout is used on desktop.
- prefers-reduced-motion: if you add any reveal/fade-in animation on this widget (fine to add a tasteful one), respect prefers-reduced-motion:reduce like the benefit-grid snippet you are replacing did.

TECHNICAL NOTES
- This is a self-contained Liquid snippet (same pattern as taurra-benefit-grid.liquid: inline <style> and <script> inside the snippet file, no new asset files needed unless you have a strong reason).
- No app installs, no third-party scripts, no external API calls -- pure vanilla JS countdown computed from the hardcoded Date object, pure CSS using existing brand tokens.
- Do not touch settings_data.json, do not touch animations_type (license token) under any circumstance.
- The countdown JS must run once per page load without errors if the snippet is rendered twice on the same page (desktop block + mobile block both present in the DOM at once, like taurra-benefit-grid.liquid handles via the uid param) -- use a similar data-attribute guard pattern (grep taurra-benefit-grid.liquid's `data-tbg` guard for reference) so you don't double-register intervals if both blocks are visible, or at minimum ensure duplicate instances don't produce console errors or conflicting timers.
- Use setInterval tick every 1000ms, clear it gracefully, no memory leak patterns.

DELIVERABLE
After building: report the exact diff, confirm `shopify theme check` offense count is unchanged from the 216-baseline (68 errors + 148 warnings) and that the two touched files show zero NEW offenses, and confirm the git commit hash. Do not claim done without actually reasoning through: did you literally remove the old icon-grid render calls and replace them with the new snippet in both the desktop and mobile locations in product.json? If you are not fully sure both call sites were replaced, say so explicitly rather than asserting success.
