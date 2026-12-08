#!/usr/bin/env bash
# parallax: describe a deployment, get back every party you are still trusting.
source "$(dirname "$0")/../../lib/common.sh"
need git; need cargo
fetch parallax
cd "$REPOS/parallax"

say "A confidential-computing deployment on Intel TDX. Who is left to trust?"
run cargo run --quiet --release --bin parallax -- solve examples/sigma2-tdx.toml

say "Is a hardware enclave more verifiable than a zero-knowledge proof?"
run cargo run --quiet --release --bin parallax -- compare examples/sigma2-tdx.toml examples/sigma4-zk.toml
