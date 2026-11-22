#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for any in-flight CC runs
for s in dr_pages_spec.md dr_icons_v2_spec.md dr_type_size_spec.md mold_race_film_spec.md; do
  while pgrep -f "$s" >/dev/null 2>&1; do sleep 20; done
done
echo "=== $(date '+%H:%M:%S') starting mold_race_film_v2_spec.md on OPUS ==="
~/.local/bin/claude --model claude-opus-5-5 --dangerously-skip-permissions -p "Read the file mold_race_film_v2_spec.md in this directory and complete it exactly as specified. This is a 3D motion-graphics VIDEO production task (Three.js, continuous scene) with a mandatory critique loop. Report concisely, including which model you are." --output-format json > /private/tmp/queue_moldfilm2.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "MOLDFILM2 COMPLETE"
