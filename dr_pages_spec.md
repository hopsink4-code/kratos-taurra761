# TASK: Desert Rose restyle — all remaining pages (catalog/collection, policies, misc)

DESIGN.md + COMPONENTS.md are law. Same treatment as previous phases:
alternating sandstone/surface bands, hairline taupe borders, ink text, Libre Caslon
headlines, uppercase Inter kickers, single accent per viewport, no gradients,
reduced-motion respected.

## Scope — enumerate and restyle EVERY remaining template
1. Run: list all templates in templates/ (JSON) and map each to its live URL:
   - catalog/collection page (product grid) — product cards: surface bg, taupe borders,
     ink titles, price Inter 700; hover lift -4px; ONE accent (nothing colored — the
     grid has no CTA, that's fine)
   - any About/story page
   - policy pages (shipping, returns, privacy, terms, refund), search page, 404
2. For each: apply tokens (headings serif, bands, hairlines), input/button states where
   present, motion script inclusion where a template has sections (skip pure-liquid
   policy pages beyond color/type restyle).
3. Keep all copy, structure, links, pagination, logic unchanged.

## Verify + commit
- shopify theme check: zero NEW offenses.
- Live checks (1440×804 + 412×915, scrollWidth === innerWidth each):
  /collections (or catalog URL), one policy page, /search?q=polish, a 404 URL.
- Screenshots to /private/tmp/dr4_<page>_desktop.png + _mobile.png.
- Push via live read-modify-write only. Commit: "Desert Rose: all remaining pages".
