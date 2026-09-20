# Task: Make the homepage hero match the "Hero Pro" reference (badge, stars, checks, guarantee)

## Goal
Homepage hero (taurra.store, section taurra_hero_v2 in templates/index.json, type slideshow-hero) must gain the Hero Pro content stack seen in the reference:
1. "NOW ON SALE" pill badge above the heading
2. Star rating row under the description: 5 gold stars (#E5A84B) + "4.9/5 — rated by early customers"
3. Checkmark feature row: "✓ Anti-mold by design   ✓ Gentle exfoliation   ✓ Rinses in seconds"
4. "✓ 30-Day Money-Back Guarantee" line under the CTA buttons

## State when you take over (my failed attempt — fix or replace it)
- templates/index.json slide_main text setting is back to plain `<p>` description (Shopify richtext validator rejects div/class attributes — pseudo-elements or other markup routes are the way).
- A CSS block `/* ===== TAURRA HERO PRO CONTENT ... ===== */` was appended to assets/base.css targeting `.hero-slide__text` and `.hero-slide__buttons` / `.banner__buttons` — but those selectors DO NOT MATCH the live DOM (computed content shows the pseudo-elements not applied). Inspect the LIVE page https://taurra.store/ in the rendered DOM (the theme is Shrine Pro; hero markup may use different classes/structure than my guesses) and find the REAL containers: the element holding the slide paragraph, and the element wrapping the CTA button.
- You may edit templates/index.json AND/OR assets/base.css, and you may also edit the section file sections/slideshow-hero.liquid if a structural change is cleaner (e.g. a dedicated Liquid snippet). Choose the most robust route.
- Live page currently renders correctly otherwise: 100vh hero, zellige image, transparent header, heading "Stays clean. Never smells. Exfoliates gently.", CTA "Shop The Polish — $24.99". Do not break these. Transparent header over the hero must keep working.
- Mobile (412px): content centers, scrollWidth must stay 412 (no horizontal overflow).

## Rules
- Shopify Admin API is available for reading the live theme: credentials in ~/Taurra/Docs/shopify-token.sh (export SHOPIFY_SHOP slug — append .myshopify.com; SHOPIFY_CLIENT_ID/SECRET; client_credentials grant to /admin/oauth/access_token). Read-only use for inspecting the live rendered page/DOM is allowed. DO NOT push to Shopify — commit locally only; @taurra-shop pushes after review.
- NEVER touch config/settings_data.json → current.animations_type (license token).
- `shopify theme check`: zero new offenses in files you touch.

## Report
- The route you chose and why, exact file/changes, theme-check result, and any risk to the transparent header.
