#!/usr/bin/env bash
# Proof-of-Control: eleven attacks on an agent's evidence trail,
# each run twice: without the requirement, then with it.
source "$(dirname "$0")/../../lib/common.sh"
need git; need python3
fetch ov-poc-standard
cd "$REPOS/ov-poc-standard/impl"

if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install --quiet --disable-pip-version-check cryptography jsonschema
fi

say "22 correctness tests for the reference implementation"
echo '$ python tests/test_core.py'
.venv/bin/python tests/test_core.py | tail -n 2

say "11 attacks, each executed without and then with the requirement that stops it"
echo '$ python attacks/run_attacks.py'
.venv/bin/python attacks/run_attacks.py | sed "s#$REPOS/##"
