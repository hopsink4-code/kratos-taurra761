# Spec: Redesign + rebuild the Contact page (taurra.store)

## Goal
Make the Contact page the best-in-class premium DTC contact page — better than typical Shopify contact pages, matching the quality bar of our PDP. Fable designs it; then it is built and shipped.

## Current state
- Store: meks3s-ff.myshopify.com, MAIN theme id 193475608946 (Shrine Pro).
- Contact page reachable from nav ("Contact"). Find how it is currently implemented (likely a page template `page.contact.json` or a default page template with a contact form section) by reading the live theme and the page handle (probably /pages/contact or similar — check the nav link in the live header).

## Design direction (Desert Rose law)
- Tokens: sandstone `#F5E6D8` backgrounds, dusty-rose `#D97B5A` for the submit CTA only, ink `#1F1410` text. Libre Caslon Display headings, Inter 400/700 body. Flat/matte, no gradients. Quiet-premium voice, no exclamation marks.
- Desert Rose DESIGN.md / MOTION.md / COMPONENTS.md in this repo are law — read them first.
- Motion: soft reveals only, CSS-only, `prefers-reduced-motion` respected. Never touch theme settings `animations_type` (Shrine license — fatal if shortened).

## Required content (truth-only, no invented claims)
1. **Header block:** warm serif headline (e.g. "Talk to a human.") + one short supporting line (e.g. "Questions, order help, or wholesale — we read everything.")
2. **Contact form (functional, native Shopify contact form):** name, email, order number (optional), topic dropdown (Order help / Product question / Wholesale / Something else), message. Submit = solid dusty-rose button "Send message". Inline validation, no page reload jank; success/error states styled on-brand. Must post to Shopify's native /contact#contact_form (or the theme's equivalent) so messages actually arrive.
3. **Response promise (honest):** "We reply within 1 business day." (only if true — otherwise omit; do not invent SLAs)
4. **Direct contact card:** email estystore25@gmail.com, Calgary AB, Canada. Business hours if known — otherwise omit.
5. **Self-serve help block:** 3-4 quick links (Shipping policy, Refund policy, Track order / order status page, FAQ if exists) linking to the store's real policy pages (find their real URLs from the store's menus/policies).
6. **Optional small reassurance row:** "30-day money-back guarantee" and "Free shipping" — both are true store facts.

## Quality bar
- Premium typography and spacing — this should look like the PDP's sibling, not a generic form page.
- Fully responsive: verify 1440 and 390, scrollWidth must equal viewport at both.
- Form must be keyboard accessible, labels tied to inputs, focus states visible (avoid Shrine's 3px outline double-border issue — style focus cleanly).
- No apps, no libraries, no external fonts. Vanilla Liquid/CSS/JS only.
- If the current page is plain, build a dedicated `sections/taurra-contact.liquid` + wire it into the page template (page template JSON), keeping Shopify's contact form action intact.

## Implementation rules (hard)
- Read the LIVE theme files via Admin API (SHOPIFY_TOKEN env var), mutate, push complete JSON. Never push blind local copies.
- Never touch `config/settings_data.json` (`animations_type` = license).
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live: load the real contact URL at 1440 + 390, screenshot, check form posts (dry-submit and confirm the error/success path renders), no overflow.
- Commit locally with a clear message. Never push remote.

## Process (two phases, like the versus table)
1. **Design phase:** decide the layout (sections, order, copy) — document it briefly in this file under "## Design decision".
2. **Build phase:** implement, push, verify, commit.

## Deliverables
1. Redesigned contact page live on the MAIN theme.
2. Commit + verification notes appended here.

## Design decision (Fable, 2026-11-03)

**Shape.** One new section, `sections/taurra-contact.liquid`, replaces the seven custom-liquid sections in `templates/page.contact.json`. Styles live in `assets/taurra-desert-contact.css` (rewritten; theme.liquid already loads it for `page.contact`). No libraries, no external fonts beyond the Libre Caslon import that `taurra-desert.css` already carries.

**Layout.** Editorial split, the PDP's sibling rather than a centered form:
- Desktop (≥990px): 5/7 grid. Left column is sticky and carries the voice: kicker "Contact", h1 "Talk to a human." (Libre Caslon Display, 40–64px), one supporting line, then three hairline-separated blocks: direct contact (email link, Calgary, Alberta, Canada, reply promise), self-serve links, reassurance row. Right column is the form card (surface #FBF1E5, hairline border, radius 20, 40–48px padding).
- Mobile (390px): header → form card → direct contact → links → reassurance. Button goes full width.

**Form.** Native `{% form 'contact' %}` POST (the store has Shopify's captcha enabled, so an AJAX submit would break delivery). Fields: Name, Email, Order number (optional), Topic select (Order help / Product question / Wholesale / Something else), Message. Inputs per COMPONENTS.md §2: borderless, taupe bottom rule, floating labels, focus turns the rule dusty rose, no focus ring. `novalidate` plus JS inline validation on blur/submit with `aria-invalid` and `aria-describedby` messages in ink. Submit: dusty rose with ink text (DESIGN.md on-primary rule), loading spinner with locked width. On return: success panel replaces the form (check glyph, "Message sent.", reply promise, "Send another message"); server errors render in an ink alert above the form with values preserved.

**Copy (truth-only).** Reply promise "We reply within 1 business day." is published in the live shipping and refund policies. Hours are not published anywhere, so omitted. Reassurance row: "30-day money-back guarantee" (returns page) and "Free shipping on every order" (shipping policy).

**Self-serve links.** Shipping and delivery → /pages/shipping, Returns and the 30-day guarantee → /pages/returns, Refund policy → /policies/refund-policy (footer menu + shop policies). No FAQ page and no track-order page exist on the store (the old "Track your order" link 404'd), so the order-status answer is an honest one-line note: the tracking link is in the shipping confirmation email.

**Removed.** Help search, track-order section (no destination), inline FAQ (contradictory delivery windows and described a peel-and-stick caddy, not The Polish), email capture (duplicate of footer newsletter, off-spec).

**Motion.** CSS transitions only: IntersectionObserver adds `.is-in`, blocks rise 12px and fade over 400ms with a 70ms stagger. Heading text does not animate (LCP rule). `prefers-reduced-motion` disables all of it; a no-JS page renders fully visible.

## Build + verification (2026-11-04)

**Files.** `sections/taurra-contact.liquid` (new), `assets/taurra-desert-contact.css` (rewritten), `templates/page.contact.json` (one section). Pushed to MAIN theme 193475608946 via Admin API `themeFilesUpsert` after a read-check of the live copies (local matched live byte-for-byte apart from the generated header).

**Theme check.** 68 errors / 148 warnings before and after; the three touched files carry zero offenses.

**Live checks (Playwright, taurra.store/pages/contact).**
- 1440 and 390: `scrollWidth === innerWidth`, no console errors from the section. Form action `/en-ca/contact#ContactForm`, method POST, fields `contact[name]*`, `contact[email]*`, `contact[Order number]`, `contact[Topic]*`, `contact[body]*`, every input has a bound `<label for>`.
- Inline validation: empty submit flags all four required fields with ink messages and focuses Name; a malformed email reads "Enter a valid email address."; a valid fill clears every flag. Tab from Message lands on the button with the 2px ink focus ring.
- Success state renders at both widths (checked via Shopify's `contact_posted=true`) and receives focus.
- Reduced motion: all reveal blocks at opacity 1 with no transition. No-JS: page fully visible, native browser validation applies.
- Submission round trip could not be completed by automation: the store's hCaptcha holds every scripted submit (the old live form behaves identically), which is also why the form stays a native POST. The button hands itself back after 15 s if a challenge is dismissed.

**Screenshots.** /tmp/contact_live/live-1440.png, live-390.png, live-1440-invalid.png, liveposted-1440.png, liveposted-390.png.

**Not touched.** `config/settings_data.json`, `layout/theme.liquid`, `assets/taurra-motion.js` (its five old `contact_*` MAP entries are now dead and harmless; left as-is to keep the push minimal).
