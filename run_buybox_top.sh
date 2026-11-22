#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
# wait for the badge job to finish so the two never push the same files at once
while pgrep -f badge_move_spec >/dev/null; do sleep 10; done
~/bin/cc --dangerously-skip-permissions -p "Read the file buybox_top_spec.md in this directory and complete the task exactly as specified. The badge-move job has just finished; re-read LIVE templates and assets first. Report concisely." --output-format json > /private/tmp/buybox_top_run.log 2>&1
