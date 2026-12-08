#!/usr/bin/env bash
# poc-audit: read an evidence record and report, field by field, what backs each claim.
source "$(dirname "$0")/../../lib/common.sh"
need git; need cargo
fetch poc-audit
cd "$REPOS/poc-audit"

say "A hardware-attested evidence record that passes the standard's validator."
run cargo run --quiet --release -- tests/fixtures/vectors/positive/hardware-attested.json || true
