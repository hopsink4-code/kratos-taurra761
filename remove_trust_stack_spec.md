# Task: Remove the buy-box trust/evidence stack from the PDP (keep the Duo block)

## User directive
The stack built in the last run under the PDP Add to Cart — the ships-by line
("Order today — arrives ..."), the guarantee one-liner ("Don't love it? Full refund
within 30 days — no questions."), the mini trust row ("Free shipping · 30-day
returns · Dishwasher-safe") and the free-from chips ("No latex / No BPA / No
phthalates / No microplastics / Cruelty-free") — is considered useless clutter.
REMOVE ALL FOUR ELEMENTS from the live PDP.

## KEEP (do not touch)
- The Duo bundle offer block ("The Polish Duo — second one 50% OFF" with color
  chips and "Add Duo — $37.49")
- The shipping timeline if it is a separate element (leave as-is unless it was
  part of the same removed component)
- Everything else on the PDP

## Steps
1. Locate the component you added in the previous run (grep base.css / templates /
   liquid for "arrives" / "Full refund within 30 days" / "No latex" /
   "Dishwasher-safe" chips) — it may live in a snippet, liquid section, or template.
2. Remove the four elements cleanly (markup + their CSS rules in base.css).
3. LIVE read-modify-write: apply the same removal to the LIVE theme files via Admin
   API (assets/base.css and whichever liquid/template file holds it). Never push
   local template copies wholesale — edit the live file content.
4. theme check: zero NEW offenses vs baseline.
5. Verify live PDP (Playwright, 1440×804 and 412×915): the four elements gone,
   Duo block intact and working, ADD TO CART clay fill intact (bg #B98B6F via the
   .main-product-atc emergency rule — do not remove that rule), no overflow.
6. Save /private/tmp/pdp_trust_removed.png.
7. Commit locally: "Remove PDP trust stack (user: clutter) — Duo block kept".
8. Report exactly what was removed and from where.

## Do NOT touch
- settings_data.json / animations_type
- Duo bundle block, sticky ATC, Pro Tips section, CTA animation block