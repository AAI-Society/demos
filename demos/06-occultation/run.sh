#!/usr/bin/env bash
# occultation: what unlinkable agent identity costs, and what gives it away.
source "$(dirname "$0")/../../lib/common.sh"
need git; need cargo
fetch occultation
cd "$REPOS/occultation"

say "120 hosts, all patched alike: every agent hides among 120."
run cargo run --quiet --release --bin occultation -- anonymity --fleet examples/fleet-uniform.toml

say "The same fleet after ordinary patch drift. The hardware quote identifies hosts before any credential is shown."
run cargo run --quiet --release --bin occultation -- anonymity --fleet examples/fleet-drifted.toml

say "Unlinkable credentials are pre-computed. At agent speed the pool runs dry."
run cargo run --quiet --release --bin occultation -- pool --burst 5000 --duration 2s --refill 700us --online 60us
