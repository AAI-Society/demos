#!/usr/bin/env bash
# ephemeris: an operator who holds the signing key rewrites history.
# Every internal check still passes. Only a previously published root catches it.
source "$(dirname "$0")/../../lib/common.sh"
need git; need cargo
fetch ephemeris
cd "$REPOS/ephemeris"

say "Rewrite one record in a signed, hash-chained log, then relink the chain."
run cargo run --quiet --release --example rewrite
