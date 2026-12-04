#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
export CLAUDE_CODE_OAUTH_TOKEN=$(cat ~/.claude-token)
echo "=== $(date '+%H:%M:%S') starting dune_full_rollout_spec.md ==="
~/.local/bin/claude --model claude-opus-5-5 --dangerously-skip-permissions -p "Read the file dune_full_rollout_spec.md in this directory and complete it exactly as specified. Report concisely, including which model you are." --output-format json > /private/tmp/queue_dune_rollout.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "DUNE ROLLOUT COMPLETE"
