# Spec: Restyle the competitor switcher in `sections/taurra-versus.liquid`

## Goal
Make the competitor picker look like a modern segmented control (reference: Blissal's picker). Replace the current three separate bordered pills with ONE white pill-shaped container holding a sliding dark "thumb".

## Target design
- One elongated white (#FFFFFF) container, fully rounded (pill radius ~999px), subtle drop shadow (soft, e.g. 0 2px 12px rgba(31,20,16,0.08)), inline-block centered under the subtitle.
- The three labels sit inside it, evenly spaced: "Loofah" / "Plastic pouf" / "Washcloth" — Title case, Inter medium, ink `#1F1410`, NO "1/7" scores in the labels (scores stay on the panels only).
- Selected label: a dark inner pill (ink `#1F1410` bg, white text) that wraps just the selected label with comfortable padding (~10px 22px). Implemented as a sliding thumb: one absolutely-positioned dark pill that animates (transform: translateX, 220ms ease) to sit behind the active label; labels sit above it (position relative, z-index). This gives the native segmented-control feel where the thumb glides between options.
- Unselected labels: plain ink text on the white container, no borders, no backgrounds.
- Accessibility: keep aria-selected semantics on the buttons; the thumb is decorative (aria-hidden).
- Reduced motion: no slide animation, thumb jumps instantly (respect existing `prefers-reduced-motion` handling in the section).
- Mobile (≤749px): container stays centered, labels may shrink slightly (font ~14px); if 3 labels don't fit at 390px, let the container scale text down rather than overflow. scrollWidth must equal viewport at 390px — verify.
- Everything else in the section (panels, rows, count-up, CTA) unchanged.

## Implementation rules (hard)
- Edit ONLY `sections/taurra-versus.liquid` (markup for the switcher + its CSS). Read LIVE via Admin API, mutate, push complete file JSON. SHOPIFY_TOKEN env var holds the token.
- Do not touch `config/settings_data.json` (license in `animations_type` — never modify).
- Theme Check: zero NEW offenses vs baseline 68E/148W.
- Verify live at 1440 and 390 (PDP: /en-ca/products/silicone-body-scrubber-taurra): thumb slides on click, no overflow, panels still switch correctly.
- Commit locally with clear message. Do not push remote.

## Deliverables
1. Restyled switcher live on the theme.
2. Commit + verification notes appended to this file.

---

## Result (2026-11-03)

**Status: LIVE on theme 193475608946, committed locally.**

### What changed (`sections/taurra-versus.liquid` only)
- Three bordered uppercase pills replaced by one white segmented control: `#FFFFFF`, 999px radius, `0 2px 12px rgba(31,20,16,0.08)` shadow, inline-flex centered under the subtitle, 3px inner padding.
- Labels: Inter 500, 15px desktop / `clamp(12px, 3.6vw, 14px)` mobile, ink `#1F1410`, no text-transform, no borders, no backgrounds. "N/7" score spans removed from the labels (scores remain on the panels). The unused per-tab `tvs_wins` Liquid loop was removed with them.
- Sliding thumb: one `aria-hidden` span (`data-tvs-thumb`) absolutely positioned inside the tablist, ink background, 999px radius. JS sets its `width` and `transform: translateX()` from the active tab's `offsetLeft/offsetWidth` on select, on resize (rAF-throttled) and after `document.fonts.ready`. Transition `transform 220ms ease, width 220ms ease` is applied only after the first placement (`.is-ready`) so there is no slide on page load. Labels sit above it (`position: relative; z-index: 1`); the selected label turns white via a 220ms color transition.
- No-JS fallback: without the `-js` class the selected button keeps the ink background and white text, so the control still reads correctly.
- Reduced motion: thumb added to the existing `prefers-reduced-motion: reduce` `transition: none` list and the slide transition is only declared under `no-preference`.
- Mobile: the old negative-margin horizontal scroll track is gone; the control stays centered with `max-width: 100%`. The now-pointless `scrollIntoView` call in the tab JS was removed.
- `aria-selected`, `tabindex` roving, `aria-controls`, arrow/Home/End keys, panel `aria-hidden` toggling: unchanged.

### Verification (live, Playwright headless Chromium)
| Check | 1440 | 390 | 390 + reduced motion |
|---|---|---|---|
| `scrollWidth` == viewport | 1440 | 390 | 390 |
| Container bg / radius / shadow | white / 999px / spec shadow | same | same |
| Control width | 345px | 289px (360 available) | 289px |
| Thumb matches tab 0 on load | x=3 w=93 | x=3 w=76 | x=3 w=76 |
| Mid-slide sample ~90ms after click on tab 2 | x=68.6 (target 96) | x=56.8 (target 79) | x=79 (instant) |
| Thumb settles on tab 2 / tab 3 | 96/128, 224/118 | 79/108, 187/99 | same |
| Panels switch (`is-active` + `aria-hidden`) | pass | pass | pass |
| Label style | Inter 500 15px, no uppercase, no border | Inter 500 14px | same |

Theme Check: 68 errors / 148 warnings after the edit, identical to baseline; `taurra-versus.liquid` has zero offenses.

### Note
The second label renders as "Plastic Pouf" (capital P) because that is the stored block label in `templates/product.json`, which this spec did not allow editing. Change the block label in the editor if "Plastic pouf" is preferred.
