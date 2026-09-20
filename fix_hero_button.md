# Task: Fix "Message us" button on contact page hero — remove duplicate arrows, add hover/click animations

## Problem (Nadil's report, with screenshot)
On the contact page hero, the "Message us" pill button shows TWO arrows — one before and one after the text. Remove both arrows entirely.

## Root cause analysis (already done, confirm while implementing)
1. Arrow #1: our custom rule in `assets/base.css` — find the block starting with the comment `/* Arrow after CTA text */` (inside the `/* ===== TAURRA CONTACT PAGE PREMIUM ===== */` section). It adds `[id*="contact_hero"] .button::after { content: ' →' !important; }`.
2. Arrow #2: Shrine's rich-text button block renders its own arrow (SVG icon or a `::before`/`.icon-arrow` element inside the button markup). Inspect `sections/main-page.liquid` / `blocks/button.liquid` / `snippets/` to find how the hero rich-text button renders its arrow, or check the live DOM at /pages/contact.

## Required changes (in assets/base.css)
1. DELETE the `/* Arrow after CTA text */` rule block (the `[id*="contact_hero"] .button::after` / `a[class*="button"]::after` content arrow) — or replace it with rules that HIDE arrows.
2. Add rules scoped to `[id*="contact_hero"]` that kill ALL arrow sources on the button:
   - `.button svg, .button .icon, .button .icon-arrow { display: none !important; }`
   - `.button::before, .button::after { content: none !important; }`
   - Same for `a[class*="button"]` variants.
3. Add hover animation: background shifts to a deeper clay (e.g. `#A67856`), slight lift (`translateY(-2px)`), shadow deepens, smooth `transition: all 0.25s ease`. Keep the existing pill radius and clay shadow as the base state.
4. Add active/click state: `transform: translateY(0) scale(0.98)`, shadow tightens, slightly darker still (`#96684B`). Transition fast (0.1s) for the press feel.
5. Optionally a subtle focus-visible state (2px clay outline offset 3px) for accessibility.

## Rules
- Only touch `assets/base.css`. Do NOT touch any other file. NEVER touch `config/settings_data.json` → `current.animations_type`.
- Edit the local working copy `assets/base.css` in this repo.
- Keep the changes grouped under a new marker comment: `/* ===== TAURRA CONTACT HERO BUTTON v2 (no arrows + animations) ===== */` appended at the END of base.css (existing rules use !important, so later source order + !important wins).
- Run `shopify theme check` (if available) and confirm no NEW offenses in base.css vs baseline.
- Do NOT push to Shopify — @taurra-shop pushes via Admin API after review.
- Report: exact rules added, confirmation the old arrow rule is neutralized, theme-check result.
