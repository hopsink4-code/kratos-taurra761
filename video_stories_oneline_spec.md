# Spec: taurra-video-stories — headline on one line

Owner: Nadil (via @taurra-shop), 2026-11-14. Only file: `sections/taurra-video-stories.liquid`.

## Change
The headline currently forces "Watch it in real hands." onto its own line (the `.tvid__hl` rule has `display: block`). Owner wants the full headline as ONE flowing line: "5K+ happy customers. Watch it in real hands." with the dual color running inline mid-sentence (exactly like the Blue Bebe reference).
- Change `.tvid__hl` from `display: block` to `display: inline` (or just remove the block declaration). Everything else — colors (`#C86848` scoped override), sizes, stat emphasis, spacing — unchanged.
- Mobile: the line will wrap naturally at 390px (expected and fine; do NOT shrink text further or add nowrap).
- Confirm with your render harness at 1440: single line, no wrap. At 390: wraps gracefully, no overflow.

## Hard rules
- Never touch config/settings_data.json; zero new Theme Check offenses; `tvid` prefix. Commit, do NOT push. Two-line summary.
