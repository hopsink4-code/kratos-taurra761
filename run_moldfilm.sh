#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for any in-flight CC runs (pages / icons v2 / type size)
for s in dr_pages_spec.md dr_icons_v2_spec.md dr_type_size_spec.md; do
  while pgrep -f "$s" >/dev/null 2>&1; do sleep 20; done
done
echo "=== $(date '+%H:%M:%S') starting mold_race_film_spec.md ==="
~/.local/bin/claude --dangerously-skip-permissions -p "Read the file mold_race_film_spec.md in this directory and complete it exactly as specified. This is a motion-graphics VIDEO production task with a mandatory critique loop. Report concisely." --output-format json > /private/tmp/queue_moldfilm.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "MOLDFILM COMPLETE"
