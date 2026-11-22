# TASK: Fix the French storefront subfolders, then verify the French policy pages (store meks3s-ff.myshopify.com)

Context: For the Meta/Facebook Canada requirement (French privacy + refund policies), the following is ALREADY DONE:
- fr locale enabled + published; fr translations registered on the Privacy and Refund policies (Translations API).
- A MarketWebPresence was created on the primary Canada market (gid://shopify/Market/119932780914) with defaultLocale en, alternateLocales [fr], subfolderSuffix "fr".
- PROBLEM: that produced root URLs https://taurra.store/en-fr/ and https://taurra.store/fr-fr/ (suffix collided with locale). /fr/policies/... 404s. "fr-fr" also reads as France, not Canada.

Rules: token /private/tmp/taurra_token (refresh via /Users/nadilperera/Taurra/Docs/shopify-token.sh if 401). Never print the token. Don't touch theme files or animations_type.

## Steps
1. Read the MarketWebPresence (id gid://shopify/MarketWebPresence/73765257586) via `market(id:)` -> webPresences to confirm current state.
2. Use `marketWebPresenceUpdate(id:, webPresence: MarketWebPresenceUpdateInput)` with subfolderSuffix set to an EMPTY string (or omitted if null works) so the primary market uses plain language subfolders: expected rootUrls https://taurra.store/en/ and https://taurra.store/fr/. If an empty suffix is rejected, try omitting the field; if it still cannot produce clean subfolders, leave the presence as-is and report exactly what URLs exist.
3. VERIFY with curl:
   - https://taurra.store/fr/policies/privacy-policy -> HTTP 200, French text (grep for "Politique de confidentialité"), no visible "{{" placeholders.
   - https://taurra.store/fr/policies/refund-policy -> HTTP 200, French text ("Garantie de tenue de 30 jours" or similar).
   - https://taurra.store/en/policies/privacy-policy -> 200 English.
   - https://taurra.store/ (root) -> 200 and does NOT redirect to /fr/ (default stays English).
   - https://taurra.store/fr/ homepage -> 200; note whether theme strings render in French (locales/fr.json exists in the theme).
   - Check the English homepage HTML now contains hreflang alternates for fr (nice-to-have; report either way).
4. If the redirect setting auto-sends visitors to /fr/ based on browser language, report whether that appears enabled (Shopify Markets setting) - do not change it.

Report concisely: final subfolder URLs, the curl results table, and anything that failed.