#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for orbit film run to finish
while pgrep -f orbit_film_v3_spec >/dev/null 2>&1; do sleep 20; done
echo "=== $(date '+%H:%M:%S') starting anim_icons_spec.md ==="
~/.local/bin/claude --dangerously-skip-permissions -p "Read the file anim_icons_spec.md in this directory and complete it exactly as specified. Report concisely." --output-format json > /private/tmp/queue_animicons.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "ANIMICONS COMPLETE"
