#!/usr/bin/env bash
# Run every demo and save what each one printed next to its script.
# Usage: ./run-all.sh            run all
#        ./run-all.sh 03-transit run one
set -uo pipefail
cd "$(dirname "$0")"
status=0
for dir in demos/${1:-*}/; do
  name=$(basename "$dir")
  printf '\n======== %s ========\n' "$name"
  if "$dir/run.sh" 2>&1 | tee "$dir/output.txt"; then :; else status=1; echo "FAILED: $name"; fi
done
exit $status
