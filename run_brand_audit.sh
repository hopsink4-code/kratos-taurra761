#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
export CLAUDE_CODE_OAUTH_TOKEN=$(cat ~/.claude-token)
echo "=== $(date '+%H:%M:%S') starting brand_identity_full_audit_spec.md ==="
~/.local/bin/claude --model claude-opus-5-5 --dangerously-skip-permissions -p "Read the file brand_identity_full_audit_spec.md in this directory and complete it exactly as specified. Report concisely, including which model you are." --output-format json > /private/tmp/queue_brand_audit.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "BRAND AUDIT COMPLETE"
