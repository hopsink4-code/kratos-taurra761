# Spec: taurra-video-stories — title size correction (owner: "too small now, spread it out like the example")

Owner: Nadil (via @taurra-shop), 2026-11-14. Only file: `sections/taurra-video-stories.liquid`. Previous pass shrank the headline too far (28px max). The Blue Bebe reference has a LARGE bold title (~half a video card's height in text-block) with tight spacing. Match that.

## Changes
1. Headline: `clamp(28px, 2.8vw, 38px)` desktop; `clamp(21px, 6vw, 26px)` mobile.
2. "5K+" stat: `1.4×` the headline (so ~53px at 1440) — big and bold like the reference, still not banner-scale.
3. Keep the tight vertical rhythm from the compact pass (15px heading margin, 45px section padding) — the size comes back, the air does not.
4. Colors, split, cards, controls, everything else unchanged.

## Hard rules
- Never touch config/settings_data.json; zero new Theme Check offenses; `tvid` prefix; verify no overflow at 320/390/1440 in your render harness. Commit, do NOT push. Two-line summary.
