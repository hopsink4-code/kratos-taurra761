#!/bin/sh
# Selftest for .githooks/pre-commit (claims hook, Layer 0).
# Builds a temp git repo, stages each fixture line, runs the hook's scan
# pipeline, and asserts the expected FLAGGED/silent outcome per case —
# including the exact historical incident lines (trp_avg_rating = 4.8 /
# trp_review_count = 12) end-to-end through the real hook script.
# Zero network, zero Shopify calls. Failure here = hook regressed; fix the
# hook before changing any pattern.
# Spec: 1-Projects/Workflows/2026-12-08-pre-commit-claims-hook-spec.md §5.

set -u
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE   # guard against leaked exports
HOOK_DIR=$(cd "$(dirname "$0")" && pwd)

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
cd "$TMP" || exit 1
git init -q .
git config user.email selftest@example.com
git config user.name selftest

mkdir -p sections
printf 'placeholder\n' > sections/seed.liquid
git add -A >/dev/null
git commit -qm seed

pass=0; fail=0

scan_lines() {
  # reads diff-added lines on stdin, applies the hook's exemptions, prints matches
  awk '
    /^[[:space:]]*[{]%/ {
      if ($0 ~ /[{]%[[:space:]]*comment/) { incomment=1 }
      if ($0 ~ /endcomment/) { incomment=0; next }
      if (incomment) next
    }
    incomment { next }
    /claims-hook:allow/ { next }
    /^[[:space:]]*([<][!][-][-]|[{]%[[:space:]]*#|#)/ { next }
    { print }
  ' | grep -nE \
    -e '[aA][sS][sS][iI][gG][nN][[:space:]]+[[:alnum:]_]*([rR][aA][tT][iI][nN][gG]|[rR][eE][vV][iI][eE][wW]|[sS][tT][aA][rR]|[tT][eE][sS][tT][iI][mM][oO][nN][iI][aA][lL]|[tT][rR][uU][sS][tT][pP][iI][lL][oO][tT])[[:alnum:]_]*[[:space:]]*=[[:space:]]*-{0,1}[0-9]' \
    -e '([aA][sS][sS][iI][gG][nN]|[cC][aA][pP][tT][uU][rR][eE])[[:space:]]+[[:alnum:]_]*([cC][uU][sS][tT][oO][mM][eE][rR]|[oO][rR][dD][eE][rR]|[sS][oO][lL][dD])[[:alnum:]_]*[[:space:]]*=[[:space:]]*-{0,1}[0-9]' \
    -e '[0-9]+([.,][0-9]+)?[[:space:]]*([·•]|/|o[uU][tT] [oO][fF])[[:space:]]*[0-9][0-9,]*[[:space:]]*[rR][eE][vV][iI][eE][wW][sS]?' \
    -e '\"(ratingValue|ratingCount|reviewCount|bestRating|worstRating)\"[[:space:]]*:[[:space:]]*\"?-?[0-9]' 2>/dev/null
}

check() {
  label="$1"; expect="$2"; shift 2
  printf '%s\n' "$@" > sections/case.liquid
  git add sections/case.liquid >/dev/null
  hits=$(git diff --cached -U0 -- sections/case.liquid | grep '^[+][^+]' | sed 's/^[+]//' | scan_lines)
  if { [ "$expect" = "FLAGGED" ] && [ -n "$hits" ]; } || { [ "$expect" = "silent" ] && [ -z "$hits" ]; }; then
    echo "PASS  $label"; pass=$((pass+1))
  else
    echo "FAIL  $label (expected $expect; got: ${hits:-<none>})"; fail=$((fail+1))
  fi
  git reset -q HEAD -- sections/case.liquid
}

# --- Fixture cases (spec §5) ---
check "P1 incident line 1 (verbatim)" FLAGGED '{% assign trp_avg_rating = 4.8 %}'
check "P1 incident line 2 (verbatim)" FLAGGED '{% assign trp_review_count = 12 %}'
check "P3 rendered fake badge, no assign" FLAGGED '<span>4.8 · 12 reviews</span>'
check "P4 schema JSON-LD hardcode" FLAGGED '"ratingValue": 4.8'
check "sourced metafield assign stays silent" silent 'assign avg_rating = product.metafields.reviews.rating'
check "pagination_count = 12 stays silent" silent 'assign pagination_count = 12'
check "claims-hook:allow marker suppresses" silent '{% assign trp_avg_rating = 4.8 %} {% # claims-hook:allow — preview %}'
check "assign inside {% comment %} block silent" silent '{% comment %}' '{% assign trp_avg_rating = 4.8 %}' '{% endcomment %}'

# --- End-to-end: run the actual hook script, assert exit 0 + both incident lines named ---
printf '{%% assign trp_avg_rating = 4.8 %%}\n{%% assign trp_review_count = 12 %%}\n' > sections/case.liquid
git add sections/case.liquid >/dev/null
GIT_DIR=$(git rev-parse --absolute-git-dir)
export GIT_DIR
export GIT_WORK_TREE="$TMP"
OUT=$(sh "$HOOK_DIR/pre-commit" 2>&1)
rc=$?
if [ "$rc" -eq 0 ]; then echo "PASS  hook exits 0 (warnings-only)"; pass=$((pass+1))
else echo "FAIL  hook exited $rc"; fail=$((fail+1)); fi
if printf '%s' "$OUT" | grep -q 'UNSOURCED_NUMERIC_CLAIM' && \
   printf '%s' "$OUT" | grep -q 'trp_avg_rating' && \
   printf '%s' "$OUT" | grep -q 'trp_review_count'; then
  echo "PASS  end-to-end: hook flags both historical bug lines"; pass=$((pass+1))
else
  echo "FAIL  end-to-end: hook output missing incident lines:"; echo "$OUT"; fail=$((fail+1))
fi
git reset -q HEAD -- sections/case.liquid

echo ""
echo "selftest: $pass passed, $fail failed"
[ "$fail" -eq 0 ] || exit 1
exit 0
