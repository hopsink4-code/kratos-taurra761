#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
~/bin/cc --dangerously-skip-permissions -p "Read the file audit_fixes_spec.md in this directory and complete the task exactly as specified. Report concisely." --output-format json > /private/tmp/audit_fixes_run.log 2>&1
~/bin/cc --dangerously-skip-permissions -p "Read the file pdp_orbit_section_spec.md in this directory and complete the task exactly as specified. The audit fixes have just been pushed; re-read the LIVE templates first. Report concisely." --output-format json > /private/tmp/orbit_section_run.log 2>&1
