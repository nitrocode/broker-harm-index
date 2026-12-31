#!/usr/bin/env bash
# Fail if any commit in range lacks a gpgsig header.
# Usage: check_signed_commits.sh [range]   (default: all of HEAD)
set -euo pipefail
range="${1:-HEAD}"
fail=0
for c in $(git rev-list "$range"); do
  if ! git cat-file commit "$c" | grep -q '^gpgsig '; then
    echo "unsigned commit: $c $(git log -1 --format=%s "$c")"
    fail=1
  fi
done
[ "$fail" -eq 0 ] && echo "all commits in $range carry a signature"
exit "$fail"
