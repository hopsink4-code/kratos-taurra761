# Spec: Remove the old static comparison section from the homepage

## Goal
Delete the `taurra_homecmp_pro` section from `templates/index.json` — the new interactive `taurra-versus` section replaces it. The owner confirmed: remove the old one.

## Implementation
- Read LIVE `templates/index.json` via Admin API (SHOPIFY_TOKEN env), remove the `taurra_homecmp_pro` section entry, push complete JSON.
- Do NOT delete the section file itself (`sections/taurra-homecmp-pro.liquid` or whatever it's named) — other templates might reference it; only remove it from the homepage template. Note the file name in your report.
- Keep everything else in index.json untouched.

## Rules
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live homepage at 1440 and 390: old table gone, new versus section still renders, no overflow.
- Commit locally. Never push remote.
