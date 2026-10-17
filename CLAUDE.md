# Taurra Store — Shrine Pro Theme (Claude Code rules)

This is the working copy of the Taurra Shopify store's Shrine Pro theme (store: meks3s-ff.myshopify.com, live theme id 193475608946). It syncs context with the Shopify store via the Shopify GitHub integration / Admin API pushes by @taurra-shop.

## CRITICAL: never touch
- `config/settings_data.json` → `current.animations_type`: this holds the Shrine LICENSE token. If its value goes under ~196 characters, ALL PAGES HIDE (main{visibility:hidden}). Never shorten, clear, or reformat it. Never commit changes to this field.

## Shrine Pro theme quirks (hard rules)
- Badge block: absolute-positioned only
- Theme settings use scheme tokens unless `*_scheme=custom-solid`
- Margin values in steps of 3 only
- Block names max 25 characters
- Brand: premium, minimal, quiet-premium voice. No exclamation marks in copy.

## Brand tokens
- Palette: Bone / Sand / Clay / Mist / Onyx (earthy neutrals, quiet-premium aesthetic)
- Product naming: single-word earth names prefixed with "the" + pipe-separated function subtitle (e.g. "The Ledge | Corner Caddy")
- Hero SKU: The Ledge (flat-wall caddy). Planned: Grip (hooks), Pool (soap dish), Sheen (mirror), Dune (squeegee), Reel (toothbrush holder)

## Working rules
- Liquid + JSON template changes; keep Shopify OS 2.0 structure intact
- THEME CHECK IS MANDATORY before committing: run `shopify theme check` in the repo root. The theme (Shrine Pro vendored code) has a pre-existing baseline of ~222 offenses (73 errors, 149 warnings). Your job: do NOT fix Shrine's pre-existing baseline issues, but ZERO NEW offenses are allowed in files you touch. Run the check after your edits and confirm your changed files add no new errors/warnings vs. baseline.
- JSON must stay valid (settings_data.json especially — see license rule above)
- After code changes, changes get pushed/synced by @taurra-shop (Admin API or GitHub integration) — commit with clear messages describing WHAT changed and WHY
- Do not create new git branches; work on the current branch as instructed by the task spec
- If a requested change conflicts with a Shrine quirk above, flag it in your response instead of forcing it

## SKILL PRECEDENCE (locked Oct 15)
DESIGN.md (Desert Rose), COMPONENTS.md and MOTION.md are LAW for palette, type, radii, motion tokens.
Installed skills (tastemaker, frontend-design, ui-ux-pro-max, impeccable, emil-*, make-interfaces-feel-better,
ux-laws-reviewer) ADVISE on craft and audit only. They must NEVER generate a new palette, swap fonts,
add gradients, or override these files. tastemaker: use its audit scripts (anti_slop_scan, audit_motion,
check_contrast, check_component_coherence, extract_palette on reference images) ONLY - never generate_palette,
never create a style-lock that differs from DESIGN.md. ux-laws-reviewer is read-only: report findings, no edits.
