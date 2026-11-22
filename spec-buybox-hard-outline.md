# Spec: Buy box set-row cards — swap soft shadow for flat hard-outline treatment

## Scope (ONLY this)
`assets/taurra-buybox.css` — the `.tbb__opt` rule block (the "Choose your set" rows) ONLY.
Do not touch any other file, any other section, or any other card/button on the site.
Do not touch `config/settings_data.json` under any circumstances.

## What's wrong
The current `.tbb__opt` box-shadow is a soft blurred drop-shadow (dual-layer blur:
`0 20px 48px rgba(31,20,16,.26), 0 4px 10px rgba(31,20,16,.12)`), with hover lift
`translateY(-5px)`. Owner does NOT want a shadow/blur effect. Reference: a competitor
screenshot shows a flat "pop-off-the-page" sticker look: a crisp dark outline/border around
the control, plus a solid-color flat offset layer peeking out from behind one edge — zero
blur, zero gradient. That is a hard-shadow / neo-brutalist technique: a second flat shape
offset a few px behind the element (via box-shadow with 0 blur, 0 spread, just x/y offset),
not a diffused shadow.

## Exact change required
Replace the blurred box-shadow on `.tbb__opt` with a FLAT HARD OUTLINE treatment:

1. Give `.tbb__opt` a crisp 2px solid ink border (replace the current 1px hairline border
   that's barely visible) — `border: 2px solid var(--tbb-ink);`
2. Replace the blurred box-shadow with a zero-blur offset box-shadow using the dusty-rose
   token as the offset "peek" color: `box-shadow: 4px 4px 0 0 var(--tbb-rose);`
   (x-offset 4px, y-offset 4px, 0 blur, 0 spread — this is what reads as the orange
   sticking-out part in the reference, NOT a shadow in the blur sense)
3. Hover state: keep it simple and flat, no blur, e.g. nudge the offset slightly on hover
   (`translate(-2px, -2px)` + bump shadow offset to `6px 6px 0 0 var(--tbb-rose)`) so it still
   feels interactive without reintroducing blur/glow. Keep `transition` on transform/box-shadow
   only (steps of transform/opacity/box-shadow, no layout props), 150-200ms, same easing var.
4. Respect `prefers-reduced-motion`: the existing `@media (prefers-reduced-motion: reduce)`
   block already kills `transform`/`transition` for `.tbb__opt` — keep that, just make sure
   it also neutralizes the new hover offset-shadow change (no animated shift when reduced
   motion is on; static offset shadow is fine at rest).
5. The `.is-on` (selected) state currently adds an ink inset ring via `.tbb__opt::after`
   (`inset: -1px; border: 1px solid var(--tbb-ink); box-shadow: inset 0 0 0 1px var(--tbb-ink)`).
   With the new 2px border this double-ring may look redundant/muddy on the selected card —
   either remove the `::after` ring (rely on the already-present radio dot fill + surface bg
   swap to show "selected") or keep it only if it reads clean against the new 2px border.
   Use judgement; if removing, confirm nothing else depends on `.tbb__opt::after` existing
   (check for JS hooks referencing it — there should be none, it's pure CSS decoration).
6. Keep the dusty-rose token reference as `var(--tbb-rose)` (already defined at the top of
   the file as `--tbb-rose: var(--dr-rose, #D97B5A)`) — do not hardcode a new hex, reuse the
   existing Desert Rose token so this stays on-brand and themeable.
7. Border radius stays `10px` (already correct, matches the rest of the buy box).

## Explicitly out of scope
- Do NOT apply this to any other card, button, or component anywhere else in the theme
  (not the ATC button, not the color swatches, not any other section). This is scoped
  strictly to the "Choose your set" option rows (`.tbb__opt`) in the buy box.
- Do NOT touch `.tbb__tag` (BEST VALUE badge), `.tbb__atc`/`.tbb__buy` (buttons), or any
  other `.tbb__*` class.
- Do NOT reintroduce any blur/glow effect anywhere.
- Do NOT touch settings_data.json or animations_type under any circumstances.

## Verification (must do before reporting done)
1. `shopify theme check` in the repo root — confirm zero NEW offenses in
   `assets/taurra-buybox.css` vs the baseline (~216 offenses baseline; do not fix
   pre-existing baseline issues, just don't add new ones).
2. Diff the file and confirm ONLY the `.tbb__opt`, `.tbb__opt:hover`,
   `.tbb__opt::after` (if touched), and the reduced-motion block for `.tbb__opt` changed —
   nothing else in the file.
3. Commit locally with a clear message describing what changed and why (reference this
   spec, note owner wants flat hard-outline not shadow). Do NOT push to any remote, do NOT
   create a new branch.
4. Report back: exact final CSS block for `.tbb__opt` + related rules, confirmation of
   theme-check pass, and the commit hash.
