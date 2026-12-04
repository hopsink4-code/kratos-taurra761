#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
export CLAUDE_CODE_OAUTH_TOKEN="$(cat ~/.claude-token)"
export CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0
claude --model claude-opus-5-5 --dangerously-skip-permissions -p "$(cat concept_a_r2_brand_align_spec.md)" --allowedTools "Read,Write,Edit,Bash,Glob,Grep" --max-turns 80 --output-format json
