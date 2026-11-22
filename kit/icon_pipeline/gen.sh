#!/bin/bash
# One icon = one generation call (taurra-icons-matte rule), style sheet + refs repeated every time.
# usage: gen.sh <name> [anchor.png]   -> icons_v2/_work/<name>.raw<N>.png   (N = attempt, hard cap 2)
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd); W=$D/../../icons_v2/_work; mkdir -p "$W"
NAME=$1; ANCHOR=${2:-}
N=$(( $( (ls "$W/$NAME".gen*.log 2>/dev/null || true) | wc -l) + 1 ))
# budget guard: counts attempts by log, so a failed download still counts as a spent call
[ "$N" -le 2 ] || { echo "BUDGET STOP: $NAME already used 2 generation calls. Report to the director."; exit 3; }
PROMPT="$(cat "$D/style.txt")"
REFS=(); for r in "$D"/refs/*.png; do REFS+=(--image-references "$r"); done
if [ -n "$ANCHOR" ]; then
  REFS+=(--image-references "$ANCHOR")
  PROMPT="$PROMPT The LAST reference image is an approved finished icon from this exact family of four: match its colour balance, two-tone flat shading, outline weight and level of detail precisely, but draw only the subject described below."
fi
PROMPT="$PROMPT SUBJECT: $(cat "$D/subjects/$NAME.txt")"
printf '%s\n' "$PROMPT" > "$W/$NAME.prompt$N.txt"
LOG="$W/$NAME.gen$N.log"
higgsfield generate create gpt_image_2_6 --prompt "$PROMPT" "${REFS[@]}" --aspect_ratio 1:1 --resolution 1k --quality medium --wait --wait-timeout 10m > "$LOG" 2>&1 || { echo "CREATE FAILED, see $LOG"; tail -5 "$LOG"; exit 1; }
URL=$(grep -oE 'https://[^[:space:]"]+' "$LOG" | tail -1 || true)
[ -n "$URL" ] || { echo "NO RESULT URL in $LOG. Do not re-run: recover with 'higgsfield generate list'"; exit 1; }
curl -sfL "$URL" -o "$W/$NAME.raw$N.png"
echo "$W/$NAME.raw$N.png"
