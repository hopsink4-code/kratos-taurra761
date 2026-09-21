# Task: Rebuild the contact page to the QUASI reference design

## Goal
Nadil: the contact page drifted to an older style. Rebuild templates/page.contact.json + CSS to
match the Quasi Care contact page (reference described below), adapted to Taurra brand tokens.

## Reference layout (Quasi, adapted to Taurra)

### 1. Hero (top, centered, on bone #FAF7F2)
- Eyebrow: small gold dot + "TAURRA CARE" (uppercase, letterspaced, muted)
- Headline (two-tone, matching our existing heading style):
  "Hi — how can we" in DM Serif (dark onyx) + "help you glow?" in italic DM Serif, clay #B98B6F
- Sub-line: "Get answers to common questions, track your order, or reach our team directly — we're here for you."
- Button: "Message us →" — clay solid, rounded, scrolls to the form card (anchor #contact-form)
- Below button: small gold dot + "Real humans on the team — we usually reply within **one business day**."

### 2. Two cards side by side (max-width ~1080px, equal columns, gap 24px; stack on mobile)
**LEFT CARD — "Send a message"** (white card, radius ~20px, subtle border/shadow)
- Header: small gold chat-bubble icon + "Send a message" (DM Serif)
- Intro: "Tell us what's up and we'll reply by email, usually within one business day."
- Form (KEEP THE EXISTING WORKING FORM SUBMISSION — same endpoint/fields as current contact_form):
  Full name + Email side-by-side (two inputs in one row), then Subject, then Order number (optional),
  then "How can we help?" textarea, then "Send message →" clay button full-width.
  No visible borders on inputs (Nadil preference: no outline borders — use soft filled inputs, bone bg #F5F1EA, radius 12).

**RIGHT CARD — "Email us"** (same card style)
- Header: gold envelope icon + "Email us"
- Intro: "Prefer your own inbox? Write to us anytime — include your order number if you have one."
- Rows: Email: estystore25@gmail.com (clay, mailto link) / Hours: Mon–Fri · 9 AM–6 PM MT / Typical reply: Within 1 business day
- Two text links with arrows: "Track your order →" (→ /pages/track-order) and "Browse the FAQs →" (→ anchor #contact-faq)

### 3. FAQ section below (KEEP existing contact_faq17 content and anchor id contact-faq)

## What to do with the OLD sections
- contact_hero (rich-text) → REWRITE as the new hero (or replace with custom-liquid markup)
- contact_helpsearch (search bar), contact_track (track-order section), contact_email (old email rich-text) → REMOVE from the template (their functions are covered by the cards)
- contact_form → keep the form fields/submission but RESTYLE to the new card layout (or rebuild as custom-liquid with the same form action/fields)
- contact_fixes_css → keep/merge needed CSS
- contact_emailcapture → keep (email capture)

## Style rules
- Brand tokens: bone #FAF7F2 bg, clay #B98B6F accents/buttons, onyx #1A1714 text, DM Serif Display for headings + italic accents, DM Sans body
- Cards: white #FFFFFF, border-radius 20px, border 1px rgba(26,23,20,0.08), soft shadow
- Inputs: filled #F5F1EA, radius 12, NO visible borders, padding 12px 16px
- Mobile: cards stack, hero headline scales down
- No exclamation marks in copy. No emojis.

## Deliverables
- Rewritten templates/page.contact.json (all markup/sections inline via custom-liquid/rich-text sections; keep existing form submission working)
- CSS: put all new styles in the contact_fixes_css custom-liquid (scoped, no base.css edits needed)
- Theme check: zero new offenses
- Commit locally; do NOT push (taurra-shop pushes). Report what changed.
