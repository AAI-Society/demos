#!/usr/bin/env bash
# VSLA: a finder claims a level; the receiver verifies one.
# Same signed statement, verified twice: once with the platform's receipt,
# re-execution and ledger, once with only the finder's own word.
source "$(dirname "$0")/../../lib/common.sh"
need git; need python3
fetch vsla
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$REPOS/vsla"

if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install --quiet --disable-pip-version-check -e ".[dev]"
fi
E=schema/examples

say "A finding claims L2. The platform re-ran the test, signed a receipt, and the finder's ledger checks out."
echo '$ vsla_verify finding-l2.dsse.json --receipt ... --reexec ... --ledger ... --require-anchor'
.venv/bin/python tools/vsla_verify.py $E/finding-l2.dsse.json \
  --keyring $E/keyring.json --expectations $E/expectations.json \
  --report $E/report.json --leaves $E/leaves.json --ledger $E/ledger.json \
  --receipt $E/finding-l2.receipt.dsse.json --reexec $E/reexecution.json \
  --intake https://cvd.example.org/mcp --require-anchor | python3 "$HERE/summarize.py"

say "The same signed statement, with nothing but the finder's own word behind it."
echo '$ vsla_verify finding-l2.dsse.json'
.venv/bin/python tools/vsla_verify.py $E/finding-l2.dsse.json \
  --keyring $E/keyring.json --expectations $E/expectations.json \
  --report $E/report.json --leaves $E/leaves.json | python3 "$HERE/summarize.py"

say "Claimed is not verified. The receiver computes the level; the sender does not get to."
