#!/bin/bash
cd ~/Taurra/Website/shrine-work
export CLAUDE_CODE_OAUTH_TOKEN="$(cat ~/.claude-token)"
claude --model claude-opus-5-5 --dangerously-skip-permissions \
  -p "$(cat site_wide_redesign_spec.md)" \
  --allowedTools "Read,Write,Edit,Bash,Glob,Grep" \
  --max-turns 150 \
  --output-format json
