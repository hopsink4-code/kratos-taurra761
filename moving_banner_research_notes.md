# Moving holiday banner — research notes (2026-12-02)

For human review only. Not shown on the page.

## Findings
- Manscaped's 2025 Cyber Week promo was "25% off sitewide" (19–30 Nov) with up to 50% off selected items ([newsroom](https://www.manscaped.com/blogs/newsroom/manscaped%C2%AE-kicks-off-black-friday-and-cyber-monday-with-major-savings-on-bestselling-grooming-essentials)). The banner treatment below comes from the reference screenshot in the spec. No public write-up of the bar's code was found.
- WCAG 2.2.2 (Pause, Stop, Hide): content that moves for more than 5 seconds needs a way to stop it. Hover alone does not count because keyboard and touch users cannot hover. Best practice is a pause button of at least 24×24px in the same row ([disabilityworld](https://www.disabilityworld.org/toolkit/standards/wcag/2-2-2-pause-stop-hide/), [Shopify theme issue](https://github.com/itsmylife44/shopify-theme-builder/issues/170)).
- Well-built marquees pause on hover and on keyboard focus, and stop when reduced motion is on ([CreaTech accessible marquee](https://www.crea-tech.uk/lab/accessible-marquee), [omisilli/marquee](https://github.com/omisilli/marquee)).
- Not done: a live fetch or screenshot of each brand site (Blissy, Ridge, Caraway, OSEA and others). Those sites block text fetchers (see the competitor-capture recipe), so this pass relied on the spec's reference description plus the accessibility sources above.

## Where ours beats the reference
1. **Accessible and seamless motion.** The bar uses a pure CSS `@keyframes` loop: two identical copies translate by -50%, so there is no JS stutter or jump. It pauses on hover and also on keyboard focus (`:focus-within`). A real pause/play button flips `animation-play-state`, and its `aria-label` switches between "Pause scrolling message" and "Resume scrolling message". Screen readers hear the message and link once: the duplicates are `aria-hidden` and their links are taken out of the tab order.
2. **Reduced motion done properly.** With reduced motion on, the bar shows one static line with no animation. The line wraps on narrow screens so "Shop now" is never clipped, and the pause button is hidden because nothing moves.
3. **Taurra's palette, not a copy.** The bar is Obsidian with Chalk text and a Clay `HOLIDAY SALE` badge in Obsidian DM Mono caps (about 5.4:1 contrast). Clay dot separators and soft fade masks at the edges replace Manscaped's bronze gradient and gift-box clip art. This matches the quiet-premium tone, and there are no images to load.
