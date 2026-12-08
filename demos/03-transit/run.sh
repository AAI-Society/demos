#!/usr/bin/env bash
# transit: one signed request, two readings, two different transfers.
source "$(dirname "$0")/../../lib/common.sh"
need git; need cargo
fetch transit
cd "$REPOS/transit"

say "One byte sequence, signed once. The policy engine and the backend read it differently."
run cargo run --quiet --release --example duplicate_key

say "The same gap in number formatting: one double, two canonical forms."
run cargo run --quiet --release --example tie_break
