#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for the running dr_pages CC to finish
while pgrep -f "dr_pages_spec.md" >/dev/null 2>&1; do sleep 20; done
for spec in dr_icons_v2_spec.md; do
  echo "=== $(date '+%H:%M:%S') starting $spec ==="
  ~/.local/bin/claude --dangerously-skip-permissions -p "Read the file $spec in this directory and complete it exactly as specified. Report concisely." --output-format json > "/private/tmp/queue_${spec%.md}.log" 2>&1
  echo "=== $(date '+%H:%M:%S') finished $spec exit $? ==="
done
echo "QUEUE2 COMPLETE"
