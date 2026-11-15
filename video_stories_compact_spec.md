# Spec: taurra-video-stories — compact pass (smaller title, tighter section)

Owner: Nadil (via @taurra-shop), 2026-11-14. Owner compared our section to the reference and wants the headline SMALLER and the whole section MORE COMPACT. Only file: `sections/taurra-video-stories.liquid`.

## Changes
1. **Headline down-size:** from clamp(38px, 4vw, 54px) to `clamp(22px, 2vw, 28px)` (mobile `clamp(19px, 5.5vw, 22px)`). The "5K+" stat from 1.5× to `1.25×` — it should still read as the emphasized unit, but the line must read as a TITLE again, not a hero banner.
2. **Two-line split stays** (ink "5K+ happy customers." / rose "Watch it in real hands.") and colors stay as shipped (`#C86848` rose-text, scoped override intact).
3. **Compact spacing:** reduce the heading block's bottom margin to ~15px; gap between sub-line and track ~24px; section `padding_top`/`padding_bottom` defaults from 60 to **45** (multiples of 3). Compare against the reference proportions: text block ≈ half a card's height, section reads as a band, not a showcase.
4. Sub-line down to 0.9rem.
5. Nothing else changes: cards, controls, autoplay, chips, hover, knob, reveals.

## Hard rules
- Never touch config/settings_data.json; zero new Theme Check offenses; `tvid` prefix; reduced-motion intact; verify no overflow at 320/390/1440 with your render harness (the smaller sizes make this easier, confirm anyway). Commit, do NOT push. Short summary.
