#!/usr/bin/env bash
# spectrum: commit to what an agent is made of, then say what the commitment misses.
source "$(dirname "$0")/../../lib/common.sh"
need git; need cargo
fetch spectrum
cd "$REPOS/spectrum"

say "A tool server shows a narrow tool at approval and a wider one at call time."
run cargo run --quiet --release -- detect --scenario tool-rug-pull || true

say "A retrieved document that is correctly sourced, correctly recorded, and malicious."
run cargo run --quiet --release -- detect --scenario content-poisoning || true

say "Exit code 1 above is the finding: no profile detects content poisoning, and the tool says so."
