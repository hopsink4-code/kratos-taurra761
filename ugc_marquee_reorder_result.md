# UGC marquee reorder - result

- templates/product.json: moved `ugc_marquee` to immediately after `main` in the `order` array. Nothing else changed.
- Read live file first via Admin API (theme 193475608946, 2026-01). It matched local apart from the auto-generated header comment, which was kept on the live push.
- Pushed with `themeFilesUpsert` (the `themeFilesUpdate` named in the spec does not exist in the Admin API). userErrors: none.
- settings_data.json not touched.
- Verification: fetched /en-ca/products/silicone-body-scrubber-taurra. `ugc_marquee` markup is at byte 449561, `taurra_problem` at byte 456636, so the marquee comes first.
