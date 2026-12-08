#!/usr/bin/env bash
# Shared helpers for every demo. Source this; do not run it.
#
# Each demo runs the project's own code, unmodified, from a fresh clone.
# Nothing here fakes output: if a project fails to build or run, the demo fails.
set -euo pipefail

DEMOS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPOS="${REPOS:-$DEMOS_ROOT/.repos}"
ORG="${ORG:-https://github.com/AAI-Society}"

# fetch <repo>: shallow-clone the project once, reuse it afterwards.
fetch() {
  local name=$1
  mkdir -p "$REPOS"
  if [ ! -d "$REPOS/$name/.git" ]; then
    git clone --quiet --depth 1 "$ORG/$name" "$REPOS/$name"
  fi
}

need() {
  command -v "$1" >/dev/null 2>&1 || { echo "this demo needs \`$1\` on your PATH" >&2; exit 1; }
}

# say <text>: a narration line, kept visually apart from the tool's own output.
say() { printf '\n# %s\n' "$*"; }

# run <cmd...>: echo the command the way a person would type it, then run it.
run() { printf '$ %s\n' "$*"; "$@"; }
