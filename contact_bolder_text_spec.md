# Spec: Bolder non-heading typography on the Contact page

## Goal
Increase the font weight of all non-title text in `sections/taurra-contact.liquid` so subtitles, body text, labels, and links read bolder and more confident. Keep the serif display headings ("Talk to a human.", "Send a message.") exactly as they are.

## Changes (CSS only)
1. **Section labels** (CONTACT / WRITE TO US / HELP YOURSELF): `font-weight: 700`, letter-spacing slightly tighter or same.
2. **Intro paragraph** ("Questions, order help, or wholesale. We read every message."): `font-weight: 600`.
3. **Direct contact details** (email address, location, "We reply within 1 business day."): `font-weight: 600` (email may go 700 if it reads better).
4. **Help links** ("Shipping and delivery", "Returns and the 30-day guarantee", "Refund policy"): `font-weight: 700`.
5. **Small support lines** ("Tracking a parcel?...", "Your details are only used to reply to you."): `font-weight: 500` (slightly bolder, still secondary).
6. **Reassurance rows** ("30-day money-back guarantee", "Free shipping..."): `font-weight: 600`.
7. **Form labels** (Name / Email / Order number / Topic / Message): `font-weight: 600`.
8. **Button text** ("Send message"): `font-weight: 700`.
- Use Inter weights only (500/600/700 — Inter 400/700 are loaded; if 500/600 aren't loaded as separate files, use 700 for all bolding rather than faux weights — check how the theme loads Inter and use available weights only).
- Do NOT change font sizes, colors, spacing, or any layout. Weight only.

## Rules
- Edit only `sections/taurra-contact.liquid` (its style block). Read LIVE via Admin API (SHOPIFY_TOKEN env), push complete file JSON.
- Never touch `config/settings_data.json` (`animations_type` = license).
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live at 1440 and 390 (weights render, no layout shift, scrollWidth == viewport).
- Commit locally. Never push remote.
