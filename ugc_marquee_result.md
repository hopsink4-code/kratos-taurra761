# UGC marquee — result

## Files changed (committed locally, "UGC marquee: ...", not pushed to any remote; pushed live via Admin API)
- sections/ugc-marquee.liquid (new)
- assets/taurra-marquee.css (new)
- templates/product.json (section `ugc_marquee` inserted between `taurra_moneyback` and `judgeme_reviews`; built from the LIVE JSON, which differed from the stale local copy)

## CDN URLs
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-01-bralette-arm.jpg?v=1793023937
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-02-towel-shoulder.jpg?v=1793023938
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-03-closeup-suds.jpg?v=1793023938
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-04-bikini-chest.jpg?v=1793023938
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-05-green-tile-hand.jpg?v=1793023938
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-06-outdoor-shower.jpg?v=1793023937
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-07-wooden-shelf.jpg?v=1793023937
- https://cdn.shopify.com/s/files/1/0996/9267/5442/files/ugc-08-marble-vanity.jpg?v=1793023938

## Verification (live PDP, en-ca)
- HTTP 200; `class="tmq "` markup present (1); heading "In the shower, every day" present.
- All 8 image URLs return HTTP 200.
- Not done: no browser/viewport render check (scrollWidth, visual).

## Theme Check
68 errors / 148 warnings = baseline 216, zero new offenses.

## Notes
- Image list is a textarea setting (one URL per line); Shopify has no native URL-list setting type.
- Edge fades use mask-image (the only gradient). Card radius 20px per COMPONENTS.md. Reduced motion: static, scrollable row.
- Tokens used: not available to me.
