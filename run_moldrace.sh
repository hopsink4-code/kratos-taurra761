#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for queue3 (type size) to finish so no CC collision
while pgrep -f "dr_icons_v2_spec.md" >/dev/null 2>&1; do sleep 20; done
while pgrep -f "dr_type_size_spec.md" >/dev/null 2>&1; do sleep 20; done
echo "=== $(date '+%H:%M:%S') starting mold_race_spec.md ==="
~/.local/bin/claude --dangerously-skip-permissions -p "Read the file mold_race_spec.md in this directory and complete it exactly as specified. This is a MOCKUP ONLY - do not modify any theme files or templates. Report concisely." --output-format json > /private/tmp/queue_moldrace.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "MOLDRACE COMPLETE"
