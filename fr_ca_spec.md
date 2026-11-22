# TASK: Rename the French storefront subfolders to the Canadian format (store meks3s-ff.myshopify.com)

Context: MarketWebPresence 73765257586 (Canada market, primary) currently serves https://taurra.store/en-fr/ (English) and https://taurra.store/fr-fr/ (French). The "fr" suffix reads as France. Canadian stores use /en-ca/ and /fr-ca/.

Steps:
1. `marketWebPresenceUpdate(webPresenceId:"gid://shopify/MarketWebPresence/73765257586", webPresence:{ defaultLocale:"en", alternateLocales:["fr"], subfolderSuffix:"ca" })`. Wait ~10s.
2. Verify with curl and report a table:
   - https://taurra.store/fr-ca/policies/privacy-policy -> 200 French ("Politique de confidentialité")
   - https://taurra.store/fr-ca/policies/refund-policy -> 200 French
   - https://taurra.store/en-ca/policies/privacy-policy -> 200 English
   - https://taurra.store/ -> 200, English, no redirect
   - https://taurra.store/fr-ca/ -> 200 homepage, html lang="fr"
   - old /fr-fr/ and /en-fr/ -> 404 or redirect (report which)
   - root homepage hreflang: report the fr and en targets (they should now be /fr-ca/ and /en-ca/)
3. If the update errors, report the exact error and leave everything as-is.
Rules: token /private/tmp/taurra_token (refresh via /Users/nadilperera/Taurra/Docs/shopify-token.sh if 401). Never print the token. Do not touch theme files or animations_type.