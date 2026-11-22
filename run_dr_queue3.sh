#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for dr_pages CC, then dr_icons_v2 CC to finish
while pgrep -f "dr_pages_spec.md" >/dev/null 2>&1; do sleep 20; done
while pgrep -f "dr_icons_v2_spec.md" >/dev/null 2>&1; do sleep 20; done
echo "=== $(date '+%H:%M:%S') starting dr_type_size_spec.md ==="
~/.local/bin/claude --dangerously-skip-permissions -p "Read the file dr_type_size_spec.md in this directory and complete it exactly as specified. Report concisely." --output-format json > /private/tmp/queue_dr_type_size.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "QUEUE3 COMPLETE"
