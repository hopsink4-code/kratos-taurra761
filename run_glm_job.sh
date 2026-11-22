#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
export GLM_KEY="$(grep '^GLM_API_KEY=' ~/.hermes/.env | head -1 | cut -d= -f2- | tr -d '[:space:]')"
export ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic"
export ANTHROPIC_AUTH_TOKEN="$GLM_KEY"
export ANTHROPIC_MODEL="glm-5.2"
export ANTHROPIC_SMALL_FAST_MODEL="glm-4.5-air"
~/.local/bin/claude --dangerously-skip-permissions -p "Read the file perf_and_color_bug_spec.md in this directory and complete the task exactly as specified. Read the LIVE theme files first. Report concisely." --output-format json > /private/tmp/perf_color_glm_run.log 2>&1
