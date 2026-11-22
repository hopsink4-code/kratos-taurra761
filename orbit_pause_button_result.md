# Orbit pause/play button — result
Commit: e78000e (local only, not pushed). File: sections/taurra-orbit.liquid only.

Added: `<button type="button" class="tor--{{ section.id }}-pp" data-tor-pp>` inside the stage, rendered only inside the video_1080 branch. Two inline SVGs (`-pp-play`, `-pp-pause`); `.is-playing` class on the button swaps them. 40px circle, bottom/right 14px, card tone at 0.88 alpha + blur(6px), hairline border, ink icon, box-shadow focus ring on :focus-visible, hover opacity to 1 (hover:hover only), colour transition only under prefers-reduced-motion: no-preference.

JS: play/pause listeners sync icon + aria-label ("Play video"/"Pause video"); click sets `userControlled = true`, and the scroll IntersectionObserver callback returns early once set. No new observers or script blocks.

Verify in browser: select `[data-tor-pp]`.

Theme check: total offenses 217 before (file stashed) -> 217 after; taurra-orbit.liquid absent from JSON output = 0 errors, 0 warnings.
