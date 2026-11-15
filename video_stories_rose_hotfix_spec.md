# Spec: taurra-video-stories — hotfix: rose text blocked by global heading-span lock

Owner: Nadil (via @taurra-shop), 2026-11-14. Only file: `sections/taurra-video-stories.liquid`.

## Root cause (verified live in the DOM)
A store-wide Desert Rose rule — `#MainContent :is(h1, h2, h3) :is(span, em, strong) { ...; color: var(--dr-ink) !important; }` — forces every span inside headings to ink, overriding `.tvid__hl` / `.tvid__stat` `color: var(--tvid-rose-text)` (no !important there). Computed color on live PDP: `rgb(31,20,16)` for both.

## Fix
Add a scoped override AFTER that cascade point, using the section wrapper id for specificity:
`#shopify-section-{{ section.id }} .tvid__hl, #shopify-section-{{ section.id }} .tvid__stat { color: var(--tvid-rose-text) !important; }`
(Specificity (1,1,0) + !important beats the (1,0,3) + !important global rule.) Keep everything else in the existing rules; you may merge into the existing `.tvid__hl`/`.tvid__stat` blocks plus this extra selector list. Do not modify the global store rule in base/global CSS — scope only to this section.

## Verify locally (required this time)
Render the section (your Liquid + mock data harness) and confirm the `.tvid__hl` and `.tvid__stat` spans compute to the rose hex, not ink, WITH a rule like the global lock present in the test stylesheet.

## Hard rules
- Never touch config/settings_data.json or any global/base CSS file. Zero new Theme Check offenses. Commit, do NOT push. One-line summary.
