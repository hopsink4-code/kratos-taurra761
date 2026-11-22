# TASK: Add French versions of the Privacy Policy and Refund Policy (LIVE store meks3s-ff.myshopify.com, theme 193475608946)

WHY: The Shopify admin's Facebook & Instagram channel shows: "Your full shop experience might not be available to some customers in Canada - Add a French version of your privacy policy and return policy." Meta requires French policy pages for Canada/Quebec.

ALREADY DONE (do not redo): the French locale 'fr' is ENABLED and PUBLISHED on the shop (shopLocales: en primary published, fr published).

Rules: token /private/tmp/taurra_token (refresh via /Users/nadilperera/Taurra/Docs/shopify-token.sh if 401). Never print the token. Do not modify the English policies. Do not install any app.

## Steps
1. Admin GraphQL: query `translatableResources(first:10, resourceType:SHOP_POLICY)` - it returns 5 policies with resourceId (gid://shopify/ShopPolicy/...) and per-key translatableContent (key 'body', locale 'en', digest). Identify the privacy policy (body ~18308 chars, contains "Privacy Policy") and the refund policy (body ~928 chars, contains "30-day"). Save their exact bodies and digests.
2. YOU translate both bodies into Canadian French (fr-CA), faithfully and completely: no summarizing, no added or removed content. Keep ALL HTML tags and attributes exactly as in the source. Keep every Liquid placeholder ({{ last_updated }}, {{ shop_name }}, {{ data_sale_opt_out_page_url }}) UNTOUCHED. Keep URLs, emails, addresses, personal/company names UNTOUCHED. This is a legal policy: precise, formal register.
3. Register with the Translations API: mutation `translationsRegister(resourceId, translations: [{key:"body", value:<french html>, locale:"fr", translatableContentDigest:<digest from step 1>}], parseEmbeddedMedia:false)` for each of the two policies. If a digest changed (content updated between your read and write), re-query and retry with the fresh digest.
4. VERIFY (real):
   - Query the translations back: `translatableResource(id:)` shows a 'fr' content for 'body' on both policies.
   - Fetch https://taurra.store/fr/policies/privacy-policy and https://taurra.store/fr/policies/refund-policy with curl - confirm HTTP 200 and the page text is French (check for "Politique de confidentialité" and the French refund heading), and that the Liquid placeholders resolved (no visible "{{" in the rendered text).
   - Tag-count comparison source vs French (h2/p/ul/li/a/strong) must match.
5. Do NOT touch theme files, animations_type, or any other policy (shipping/terms/contact stay English for now - Meta only asked for privacy + refund; report if you think the other three should also be translated).

Report concisely: the two policy IDs, confirmation both fr translations registered, the curl results for the two French URLs, tag-count table, and anything that failed.