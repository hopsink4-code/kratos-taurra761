# TASK: Clean up the French storefront URLs (finish fr_webpresence_spec.md). Store meks3s-ff.myshopify.com

Current state (verified): fr locale published; fr translations registered on Privacy + Refund policies; a secondary MarketWebPresence (gid://shopify/MarketWebPresence/73765257586) on the Canada market serves /en-fr/ and /fr-fr/; the primary domain presence gid://shopify/MarketWebPresence/72832287090 (taurra.store root, no subfolder) serves the default English site. /fr/ currently 404s. marketWebPresenceUpdate takes webPresenceId: and rejects empty/null subfolderSuffix.

GOAL: French pages at clean https://taurra.store/fr/... ; root stays English; remove the /fr-fr/ and /en-fr/ folders.

## Steps
1. `marketWebPresenceUpdate(webPresenceId:"gid://shopify/MarketWebPresence/72832287090", webPresence:{ defaultLocale:"en", alternateLocales:["fr"] })` - add fr as an alternate locale on the domain-level presence. If it needs other fields, read the presence first (market(id:) -> webPresences) and reuse its values.
2. Wait ~10s, then curl:
   - https://taurra.store/fr/policies/privacy-policy -> expect 200 French ("Politique de confidentialité")
   - https://taurra.store/fr/policies/refund-policy -> expect 200 French
   - https://taurra.store/ -> 200, still English by default, no redirect
   - https://taurra.store/fr/ -> 200 homepage
3. If /fr/ works: delete the secondary presence `marketWebPresenceDelete(id:"gid://shopify/MarketWebPresence/73765257586")`, then re-verify: /fr-fr/policies/privacy-policy now 404s or redirects, /fr/policies/privacy-policy still 200, root still 200 English, and the root homepage hreflang block now points fr -> /fr/ (or taurra.store/fr).
4. If step 1 fails or /fr/ does not appear: DO NOT delete the secondary presence. Report the exact API error and leave /fr-fr/ working (it satisfies Meta).
5. Report: final URL set, curl results table, hreflang values seen, and whether any visitor-facing redirect by browser language seems enabled.

Rules: token /private/tmp/taurra_token (refresh via /Users/nadilperera/Taurra/Docs/shopify-token.sh if 401). Never print the token. Do not touch theme files or animations_type.