#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
export CLAUDE_CODE_OAUTH_TOKEN=$(cat ~/.claude-token)
echo "=== $(date '+%H:%M:%S') starting sage_bay_color_research_spec.md ==="
~/.local/bin/claude --model claude-opus-5-5 --dangerously-skip-permissions -p "Read the file sage_bay_color_research_spec.md in this directory and complete it exactly as specified. Report concisely, including which model you are." --output-format json > /private/tmp/queue_sage_bay.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "SAGE BAY RESEARCH COMPLETE"
