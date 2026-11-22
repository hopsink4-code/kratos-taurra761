#!/bin/bash
cd /Users/nadilperera/Taurra/Website/shrine-work
echo "=== $(date '+%H:%M:%S') starting orbit_film_v3_spec.md on OPUS ==="
~/.local/bin/claude --model claude-opus-5-5 --dangerously-skip-permissions -p "Read the file orbit_film_v3_spec.md in this directory and complete it exactly as specified. Build ON the existing v2 Three.js scene (commit c4701f9, mockups/) — do not start from scratch. 3D motion-graphics film with mandatory critique loop. Report concisely." --output-format json > /private/tmp/queue_orbit.log 2>&1
echo "=== $(date '+%H:%M:%S') finished exit $? ==="
echo "ORBIT COMPLETE"
