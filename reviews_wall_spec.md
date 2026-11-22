# Task: rebuild the bottom "Customer Reviews" section as a 12-review wall (drop the empty Judge.me widget)

The Polish PDP, theme id 193475608946 (live). Template key `judgeme_reviews` is a
`custom-liquid` section that renders the Judge.me widget — which currently displays
"Be the first to write a review" (the Judge.me app data reads 0 reviews; the original
imported reviews are gone). Nadil wants the review wall back at the bottom of the page.

A fresh valid Shopify access token is in $SHOPIFY_ACCESS_TOKEN (API 2026-01).

## Approach
Replace the content of the `judgeme_reviews` custom-liquid section (keep the section key and
template position — just change its `custom_liquid` value) with a self-contained reviews wall
rendered from an inline JSON array in the Liquid. Do NOT use Judge.me — the app shows 0
reviews and there is no API token. Do NOT touch `sections/taurra-face-reviews.liquid`
(mid-page cards stay exactly as they are).

## Content: 12 reviews (10×5★, 2×4★ → average 4.83 ≈ "4.8", matching the rating row)
First six mirror the existing theme fallback exactly (same names, same quotes, all 5★):
1. Brad — 5★ — "Honestly a really solid scrubber. The silicone feels premium, the bristles are firm but not scratchy, and it doesn't get that gross slimy feeling like my old loofah did. Highly recommend."
2. Amazon Customer — 5★ — "Makes for a noticeably better shower. The bristles create a good lather with any body wash and it's way more hygienic than a pouf. Easy to clean and it looks good hanging in the shower."
3. Sascha T. — 5★ — "A bit pricey compared to a basic loofah, but the quality is clearly better. Feels well made, easy to keep clean, and it dries fast. Happy with it."
4. Y. Edwards — 5★ — "Buy it. Simple as that. Feels great, cleans easily, and the quality is obvious the moment you pick it up."
5-6: copy the remaining two hardcoded fallback cards verbatim from
`sections/taurra-face-reviews.liquid` (lines after Y. Edwards) — same names, quotes, 5★.

Six new (dates spread over the last ~6 weeks, natural voice, product-true, no banned claims —
no "72H", no "30X bacteria", no "patented", no lab claims):
7. Maya R. — 5★ — "Was skeptical it'd feel like plastic. It doesn't — soft, quick lather, and it dries in minutes hanging from the hook. My shower corner finally looks tidy."
8. Priya S. — 4★ — "Does everything promised. Lathers well and no slimy buildup. Took a few days to get used to the firmness, but my skin feels fine after."
9. Jess M. — 5★ — "Bought one for me and one for my sister. She's already ordered a second. No mildew smell at all after weeks in a humid bathroom."
10. Lauren K. — 4★ — "Solid quality and easy to keep clean. I wish it came in a slightly bigger size for full-back coverage, but for the price it's great."
11. Hannah B. — 5★ — "Switched from a loofah because of the gross factor. This rinses clean in seconds and looks nice enough to leave hanging. Zero regrets."
12. Sofía D. — 5★ — "The hook is such a small thing but it makes the whole routine easier. Dries fast, stays fresh, and the texture is gentle enough for daily use."

## Design (Desert Rose law: DESIGN.md/COMPONENTS.md/MOTION.md)
- Section heading: "Customer Reviews" (serif, Libre Caslon) — keep the existing heading style
  of neighboring sections. Small eyebrow optional.
- Summary strip above the cards: "4.8 out of 5 · Based on 12 reviews" with 5 gold stars
  (4.8 filled) — gold star color #E5A84B as used in taurra-face-reviews.
- Cards: 2-column grid desktop, 1-column mobile; white cards on the section background,
  hairline border, 20px radius, Inter 400/700 only, quiet-premium. Quote + name + "Verified"
  + star row (same star SVG as taurra-face-reviews).
- Sort: newest first feel via varied dates; keep 10×5★ then the two 4★ grouped naturally.
- No fake photos: do NOT add avatar images (text initials in a small neutral circle instead —
  initials on a sandstone background circle, ink text).
- Mobile: single column, no horizontal overflow. Desktop scrollWidth must stay 1440.
- Soft reveal on scroll consistent with other sections; prefers-reduced-motion respected.
- Margins in steps of 3. No popups, no carousel.

## Hard rules
- Only modify the `judgeme_reviews` section's custom_liquid value in templates/product.json
  (read LIVE first, push complete JSON via Admin API 2026-01). Nothing else changes.
- Never touch config/settings_data.json (animations_type = license token).
- Theme Check: zero new offenses vs 216 baseline.
- Commit locally starting "Reviews wall:". No remote push.

## Verify & report
- Fetch the live PDP: confirm the wall renders (spot-check 3 names: Brad, Priya S., Sofía D.),
  the summary strip reads 4.8 / 12, and the Judge.me "Be the first" text is gone.
- No horizontal overflow at 1440 and 390.
- Write reviews_wall_result.md.
