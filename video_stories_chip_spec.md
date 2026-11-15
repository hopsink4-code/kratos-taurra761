# Spec: taurra-video-stories — remove caption chip from video cards

Owner: Nadil (via @taurra-shop), 2026-11-14. Only file: `sections/taurra-video-stories.liquid`.

## Change
The caption chip (currently top-left on every card) must NOT render on cards that have a video (`block.settings.video_url != blank`). Owner's screenshots show it overlaying the playing video — remove it there.
- Poster-only cards (no video): KEEP the caption chip exactly as-is (posters still need their label).
- The `caption` setting stays in the schema (used by posters, and by `tvid_label` for the aria-label fallback).
- Do not touch anything else: controls, 9:16 ratio, autoplay, reveal, states.

## Hard rules
- Never touch config/settings_data.json. Zero new Theme Check offenses. Keep `tvid` prefix + section scoping. Commit, do NOT push. One-line summary.
