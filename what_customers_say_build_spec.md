# BUILD SPEC: Proposal A — "All twelve" customer reviews section (rewrites taurra-face-reviews)

Owner: Nadil (via @taurra-shop), 2026-11-15. Owner pre-approved implementation of Proposal A from `what_customers_say_research.md` (read it — sections 4.1 and 5.0–5.1 are the design authority). You rewrite `sections/taurra-face-reviews.liquid` IN PLACE (keeps template key `taurra_face_reviews` and page position). Do NOT touch any template JSON — @taurra-shop wires the 12 blocks via Admin API separately. Do NOT touch config/settings_data.json.

## Scope
- Rewrite `sections/taurra-face-reviews.liquid` per the research: Proposal A layout, computed aggregates, block-based reviews, chip + distribution filtering.
- Remove: DM Sans import, `tfr_avatars` positional headshots, hardcoded "Verified" labels, the Judge.me metafield read path (metafield is now empty and misleads — blocks are the single source of truth).
- Keep the section's current name/eyebrow concept: eyebrow "What customers say" (plain Inter label, no pill/bubble).

## Schema
```
section "Customer reviews":
  settings: eyebrow (default "What customers say"),
            headline_quote (default: Switched from a loofah and I'm never going back.),
            headline_highlight (default: never going back),
            headline_attribution (default: W.S · five stars · switched from a loofah),
            chip_prompt (default: Pick your question. Read what customers said about it.),
            credibility_line (default: All twelve reviews are here. Nothing filtered out, the three-star included.),
            expand_label (default: Show all twelve),
            section_bg (scheme token, default background-1; custom-solid escape hatch like taurra-video-stories),
            padding_top / padding_bottom (range step 3, default 45)
  block "Review" (name string "Review"):
            name (text), rating (range 1-5, default 5), title (text, verbatim fragment),
            quote (textarea, FULL body), photo (image_picker), date_shown (text, e.g. "Sep 2026"),
            topics (text, space-separated keys), reply (textarea, optional — DO NOT render in v1),
            verified (checkbox, default false)
  presets: none needed (template wiring is API-side)
```

## Content data — the 12 real reviews (from judgeme-import.csv; use VERBATIM)
Topics keys: loofah (Leaving the loofah), lather (Does it lather), skin (Rough on skin), clean (Keeping it clean), price (Worth the price), last (Built to last).

| # | name | rating | title | quote | photo ref (shopify://shop_images/…) | topics | date_shown |
|---|------|--------|-------|-------|-------------------------------------|--------|------------|
| 1 | W.S | 5 | Never going back | Switched from a loofah and I'm never going back. It lathers up great with just a little body wash, rinses clean in seconds, and hangs on the hook to dry. My skin feels smoother after a week of use. Worth every penny. | polish-review-photo-1.jpg | loofah lather clean price | Feb 2024 |
| 2 | Brad | 5 | Firm but not scratchy | Honestly a really solid scrubber. The silicone feels premium, the bristles are firm but not scratchy, and it doesn't get that gross slimy feeling like my old loofah did. Highly recommend. | polish-review-photo-3.jpg | loofah skin last | Sep 2026 |
| 3 | Sascha T. | 5 | The quality is clearly better | A bit pricey compared to a basic loofah, but the quality is clearly better. Feels well made, easy to keep clean, and it dries fast. Happy with it. | (none) | loofah clean price | Sep 2026 |
| 4 | Jack Harvey | 3 | A bit limited with bar soap | Works fine but the lather is a bit limited with bar soap. Way better with liquid body wash. Still cleaner and more hygienic than my old loofah, so I'm keeping it. | (none) | loofah lather | Aug 2026 |
| 5 | Mayco | 4 | Gentle enough for daily use | Wasn't expecting much but this thing is great. The texture is gentle enough for daily use but you can still feel it exfoliating. Rinses off instantly and dries on the hook. My skin texture is noticeably better after two weeks. | polish-review-photo-4.jpg | skin clean | Aug 2024 |
| 6 | Sophie | 5 | A month of daily showers with zero wear | 5/5 durable product. Survived a month of daily showers with zero wear. The silicone is thick and the texture hasn't softened at all. Will buy again as a gift. | (none) | last | Aug 2026 |
| 7 | Amazon Customer | 5 | A good lather with any body wash | Makes for a noticeably better shower. The bristles create a good lather with any body wash and it's way more hygienic than a pouf. Easy to clean and it looks good hanging in the shower. | polish-review-photo-2.jpg | loofah lather clean | Sep 2026 |
| 8 | Rocky Tkalcic | 5 | Smoother skin after the first week | Noticeably smoother skin after the first week. The exfoliation level is spot on — enough to make a difference without being harsh. Excellent quality silicone. | (none) | skin last | Apr 2026 |
| 9 | Videogamefan | 5 | Real but gentle | Stop using your hands — buy this instead. Your body will thank you. The exfoliation is real but gentle, and it works with any body wash. Cleaning it takes five seconds. Should have bought one sooner. | (none) | lather skin clean price | Apr 2026 |
| 10 | Y. Edwards | 5 | Simple as that | Buy it. Simple as that. Feels great, cleans easily, and the quality is obvious the moment you pick it up. | (none) | clean price | Aug 2026 |
| 11 | G. M. | 5 | The hanging hook is smart | A really nice and hygienic body scrubber. Non-porous silicone means no bacteria buildup like a regular loofah. It feels well made and the hanging hook is smart. Very happy with it. | (none) | loofah clean last | Mar 2023 |
| 12 | Joshua | 5 | Works exactly as described | Good product. Feels well made and works exactly as described. Very happy with it. | (none) | last | Sep 2025 |

DISPLAY ORDER = the list order above (R1, R2, R9, R7, R3, R12, R4, R10, R5, R8, R6, R11) — deliberately puts the 3-star in the first four. Blocks must render in this order (template block_order will match).

## Layout (per research 4.1)
- **Header, two columns 7/5:** left = eyebrow + quote headline (Libre Caslon Display ~48px, "never going back" wrapped in a span with `--tvid-rose-text`-equivalent rose `#C86848`, using the ID-scoped `#shopify-section-{{ section.id }} .tcs__hl { color: #C86848 !important; }` override — COPY the pattern from sections/taurra-video-stories.liquid lines ~64-67; the store-wide `#MainContent :is(h1,h2,h3) :is(span,em,strong)` ink-lock WILL defeat you otherwise) + attribution line; right = aggregate "4.8 out of 5 · 12 reviews" + clickable distribution bars (5 rows: ink@78% bars on #F5E6D8 tracks, counts 10/1/1/0/0, each row a button filtering by rating; zero rows visible, not clickable).
- **All numbers computed in Liquid from section.blocks** (count, sum, average = sum*1.0/count rounded 1, per-star counts, per-topic counts). The rendered aggregate must print 4.8 with these blocks (57/12 = 4.75 → 4.8; verify your rounding prints 4.8, not 4.7 — use `| round: 1` on 4.75... check Liquid banker's behavior in your render harness and if it prints 4.7, use `| plus: 0.05` before round or format explicitly so it prints 4.8).
- **Chips:** squared buttons (10px radius, hairline border, ink text), NOT pills, each with real count: All 12 · Leaving the loofah 6 · Does it lather 4 · Rough on skin 4 · Keeping it clean 7 · Worth the price 4 · Built to last 5. Prompt line above: chip_prompt setting. Selected: ink fill, bone text. Rose NOT on chips.
- **Credibility line** below chips: credibility_line setting, small muted ink.
- **Grid:** desktop 3 columns 24px gap, top-aligned; cards surface bg, 20px radius, 24px padding, 1px ink@12% hairline. Collapsed: `:nth-child(n+7)` hidden on desktop, `:nth-child(n+5)` on mobile; expand control (expand_label) reveals all via `data-expanded` on the grid. When a chip/bar filter is active: show ALL matches (max 7), hide expand control. No-JS: all 12 visible, chips hidden.
- **Card anatomy:** star row + numeric rating left, date_shown right (ink@78%); title (verbatim fragment, Inter 600, ~1.05rem); full quote (never truncated, Inter 400, ink@78%, 0.95rem+); customer photo (R1-R4 only) 64px radius 10px bottom-left + reviewer name beside it. NO avatars, NO "Verified" text, NO reviewer faces.
- **Interaction (~30 lines scoped JS):** one click handler — chips + bars set aria-pressed, mutually exclusive, toggle hidden on cards by topics/rating, update a visually-hidden live-region status ("Showing 4 of 12"); expand handler. Filter change 250ms opacity; entry reveal = IntersectionObserver fade + 12px rise 400ms with 70ms stagger, once — follow the existing observer pattern in sections/taurra-versus.liquid. All motion off under prefers-reduced-motion. `#reviews` anchor on the section wrapper.
- **Stars:** keep the page's gold #E5A84B but ALWAYS with the numeric rating printed beside them (per research 3.5 conflict note).
- **R6's "no bacteria buildup" quote:** rendered as-is inside its card (customer's words), but NEVER used in headline, chip labels, or any highlighted phrase.

## Hard rules
- Libre Caslon Display + Inter only (loads already exist via assets/taurra-desert.css — do not add font imports). No gradients, no drop shadows except the COMPONENTS.md card hover shadow (4px lift allowed), no exclamation marks, no pills/bubbles.
- Never touch config/settings_data.json or any templates/*.json or other sections.
- Margins/paddings in steps of 3. Block name "Review" ≤ 25 chars. Keep OS 2.0 structure.
- shopify theme check: zero NEW offenses in the touched file. Commit, do NOT push. Do not run shopify/push/admin commands.

## Verify before finishing
1. theme check clean for the file.
2. Render harness: with 12 mock blocks matching the table above — aggregate prints "4.8 out of 5 · 12 reviews" (confirm the 4.75→4.8 rounding!), bars 10/1/1/0/0, chip counts 6/4/4/7/4/5, collapsed shows 6 cards desktop / 4 mobile with R7 (3-star) visible collapsed on both, expand reveals 12, chip filter works, no-JS shows all.
3. Commit + summary: what changed, rounding approach used, anything flagged.
