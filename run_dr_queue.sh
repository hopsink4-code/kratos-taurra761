#!/bin/bash
# Desert Rose build queue — waits for any running CC, then runs specs sequentially
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for phase2 CC (pid from dr2) to finish
while ps -p 84317 >/dev/null 2>&1; do sleep 20; done
for spec in dr_icons_swap_spec.md dr_contact_spec.md dr_pages_spec.md; do
  echo "=== $(date '+%H:%M:%S') starting $spec ==="
  ~/.local/bin/claude --dangerously-skip-permissions -p "Read the file $spec in this directory and complete it exactly as specified. Report concisely." --output-format json > "/private/tmp/queue_${spec%.md}.log" 2>&1
  echo "=== $(date '+%H:%M:%S') finished $spec exit $? ==="
done
echo "QUEUE COMPLETE"
