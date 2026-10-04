# Task: Remove remaining hero overlay tint (code-tier — edit sections/slideshow-hero.liquid)

## Context
Homepage hero (template index.json, section taurra_hero_v2 → Shrine `slideshow-hero.liquid`).
User reports a light/washed tint over the hero photo. Findings from live DOM:
- `.hero-slide__overlay mobile-hidden` renders FULL-SIZE (1440×804) with
  `background: rgb(0,0,0)` at `opacity: 0.1` — this is Shrine's built-in overlay,
  driven by block settings `desktop_overlay_color` (currently #000000) and
  `desktop_overlay_opacity` (currently 10%).
- My custom scrim renders were already removed from the liquid (confirmed gone in DOM).

## Goal (user directive)
NO fade/tint/wash anywhere on the hero photo EXCEPT the top menu band is allowed —
and the user has now asked to remove the LEFT/side tint as well. Net: the photo must
show with no overlay wash at all on the body of the hero.

## How to fix (preferred: data, not code)
1. Read LIVE `templates/index.json` via API (read-modify-write rule — NEVER push local
   copies). In section `taurra_hero_v2` → block `slide_main` → settings:
   - set `desktop_overlay_opacity` to 0 (and `mobile_overlay_opacity` to 0)
   - keep `desktop_overlay_color` as-is (opacity 0 makes it invisible)
   - if zero-opacity still renders a wash (some themes multiply), ALSO set
     `desktop_overlay_color` / `mobile_overlay_color` to `#FFFFFF00` or equivalent
     transparent value the schema accepts.
2. Push the COMPLETE JSON back via GraphQL themeFilesUpsert. Touch nothing else.
3. Verify LIVE with Playwright (NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules):
   - `.hero-slide__overlay` computed opacity must be 0 (or element not rendering)
   - screenshot /private/tmp/hero_nofade.png at 1440×804 dsf2
   - scrollWidth === innerWidth at 1440 AND 412
4. Sync local templates/index.json DOWN from the live file after the push.
5. Commit with message "Hero overlay tint removed via data (overlay opacity 0)".

## Constraints
- Do NOT edit slideshow-hero.liquid for this (settings-level fix only).
- Do NOT touch settings_data.json, animations_type, or any other template/section.
- If the overlay opacity 0 doesn't fully clear the wash, report what's still
  rendering (with computed styles) — do not improvise deeper code changes.
- Report concise; report usage in tokens not dollars.
