# TASK: Remove the message-match + quick-bullets block from the PDP buy box (store meks3s-ff.myshopify.com, live theme 193475608946)

WHY: Nadil reviewed the live page and wants this block deleted entirely. It lives at the TOP of the buy box in `snippets/taurra-buybox.liquid` (rendered via the `taurra_buybox` custom-liquid block), styled in `assets/taurra-buybox.css`.

## Delete exactly
1. From `snippets/taurra-buybox.liquid`: the two elements right after the opening `<div class="tbb" ...>`:
   - `<p class="tbb__match">Gentle on skin. Tough on grime.</p>`
   - the entire `<ul class="tbb__quick">...</ul>` (4 check-bullet `<li>` items: Doesn't hold odor / Dries in seconds / No bacteria build-up / Gentle exfoliation)
2. From `assets/taurra-buybox.css`: all rules for `.tbb__match` and `.tbb__quick` (including any mobile media-query variants of them). Leave everything else untouched.
3. Update the comment block at the top of the snippet so it no longer mentions "message-match line + quick bullets".

## Do NOT touch
- The rest of the buy box: benefit grid, price row + framing lines ("The last body scrubber you'll buy", "Replaces ~12 loofahs..."), sets row, ATC button, 30-day guarantee line, free-shipping line.
- `config/settings_data.json` (Shrine license token — never modify).
- `animations_type` anywhere.

## Verify + commit
- Run `shopify theme check` — confirm ZERO new offenses vs the current baseline (~216 offenses; only pre-existing OrphanedSnippet warning on taurra-buybox.liquid allowed).
- Commit locally on main with message: "PDP: remove message-match line and quick bullets from buy box". Do NOT push to any remote.
- Write a short summary (files changed, diff stat, theme check count) to `pdp_block_removal_result.md`.

## Rules
- Margin/spacing: do not add compensating spacing hacks; just remove the block. If removing it leaves a visual gap that requires adjusting a sibling margin, use steps of 3 only and note it.
- Keep OS 2.0 structure intact; Liquid + CSS only.
