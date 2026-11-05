# Spec: Remove the photograph from the Contact page intro column

## Goal
The owner reviewed the art-direction pass and wants the photograph (batch 2, item 4) REMOVED from the intro column of `sections/taurra-contact.liquid`. Everything else from the art-direction pass stays.

## Changes
- Remove the photograph element from the intro column entirely.
- Keep the rebalanced split layout (item 3) — if the layout relied on the image for balance, adjust spacing so the column reads well without it (4px rhythm, hairline dividers).
- Do NOT revert batch 1 (tonal range, Caslon email, icon weights) or batch 3 (form pass) changes.

## Rules
- Edit only `sections/taurra-contact.liquid`. Read LIVE via Admin API (SHOPIFY_TOKEN), push complete file JSON.
- Never touch `config/settings_data.json` (animations_type = license).
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live at 1440 and 390: no overflow, column balanced without the image.
- Commit locally. Never push remote.

---
## Result (2026-11-04)
Photograph markup + `.tct__photo` CSS removed from sections/taurra-contact.liquid (read LIVE, pushed full file via themeFilesUpsert). Spacing needed no change: the first block already carries 48 margin / 24 padding under the sub-line, so the column reads sub-line, hairline, email. Option A hairline, sticky form column, batch 1 and the rest are untouched.
Live 1440: scrollWidth 1440, intro 180-968, form 180-648 (sticky), no img in .tct. Live 390: scrollWidth 390, order head, form, email, links, reassurance. Theme check 68E/148W (baseline), 0 in taurra-contact.liquid.
