#!/usr/bin/env bash
# MIT License — see LICENSE. © 2026 JROtto5 / Draft War Room.
# Rehearse the August data swap end to end in a throwaway git worktree, using the dummy CSVs.
# This checkout's data.js is never touched.
#
#   tools/rehearse.sh [--season 2025] [--fresh-dummy] [--keep]
#
#   --season       last completed season passed to refresh.sh (default 2025: the newest one whose
#                  NEXT-year ESPN schedule is out; in August 2027 use 2026)
#   --fresh-dummy  regenerate tests/fixtures/dummy-*.csv from Sleeper first
#   --keep         keep the worktree and print how to serve + screenshot it
# Rehearses the committed HEAD (commit or stash local edits first if you want them included).
set -euo pipefail
cd "$(dirname "$0")/.."
SEASON=2025; FRESH=0; KEEP=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --season) SEASON="${2:?--season needs a year}"; shift 2 ;;
    --fresh-dummy) FRESH=1; shift ;;
    --keep) KEEP=1; shift ;;
    *) echo "usage: tools/rehearse.sh [--season YYYY] [--fresh-dummy] [--keep]" >&2; exit 2 ;;
  esac
done
REPO=$PWD
WT=$(mktemp -d "${TMPDIR:-/tmp}/wr-rehearsal.XXXXXX")
git worktree add --detach "$WT" HEAD >/dev/null
cleanup(){ cd "$REPO"; git worktree remove --force "$WT" 2>/dev/null || true; rm -rf "$WT"; }
[[ $KEEP == 1 ]] || trap cleanup EXIT
[[ -d node_modules ]] && cp -r node_modules "$WT/"
cd "$WT"
[[ $FRESH == 1 ]] && python3 tools/make-dummy-csv.py
./tools/refresh.sh tests/fixtures/dummy-proj.csv tests/fixtures/dummy-board.csv "$SEASON"
echo
echo "✅ Rehearsal passed: preflight, Sleeper/ESPN pulls, data.js build, sw bump, goldens, every suite."
if [[ $KEEP == 1 ]]; then
  echo "   Worktree kept at $WT (dummy data.js: never commit from there)."
  echo "   Look at it:  (cd $WT && node tools/serve.mjs --port 8771)  →  http://127.0.0.1:8771/draft?e2e"
  echo "   Clean up:    git worktree remove --force $WT"
fi
