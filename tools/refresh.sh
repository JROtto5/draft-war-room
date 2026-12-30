#!/usr/bin/env bash
# MIT License — see LICENSE. © 2026 JROtto5 / Draft War Room.
# Annual data swap — run this every summer with the new CSVs.
#
#   ./tools/refresh.sh <projections.csv> <team-board.csv> [last-season]
#
# Example for the 2027 draft (2026 season just ended):
#   ./tools/refresh.sh ~/Downloads/proj2027.csv ~/Downloads/board2027.csv 2026
#   git add -A && git commit -m "2027 data" && git push   → Vercel redeploys
set -euo pipefail
cd "$(dirname "$0")/.."

PROJ="${1:?usage: refresh.sh <projections.csv> <team-board.csv> [last-season]}"
BOARD="${2:?need the team board csv too}"
SEASON="${3:-$(($(date +%Y) - 1))}"

# 0. preflight the two CSVs (columns, depth per position, team codes, ADP cells) before touching
#    the cache or data.js: a bad export fails here in a second, with the fix spelled out
python3 tools/enrich.py --proj "$PROJ" --board "$BOARD" --season "$SEASON" --check

# the baked Sleeper league/draft IDs (season.js) are per draft year: say so loudly if they are last year's
DRAFT=$((SEASON + 1))
IDS=$(grep -o 'DEFAULT_IDS_SEASON = [0-9]*' season.js | grep -o '[0-9]*$' || echo "?")
if [[ "$IDS" != "$DRAFT" ]]; then
  echo
  echo "⚠️  season.js DEFAULT_* Sleeper IDs are for the $IDS draft, not $DRAFT."
  echo "   The site will NOT auto-wire them (Settings → paste the league/draft ID still works)."
  echo "   To bake in the $DRAFT IDs once Sleeper has renewed the league and set the draft order:"
  echo "     python3 tools/sleeper-ids.py --season $DRAFT --write     (see AUGUST_2027.md step 3)"
fi

rm -rf tools/.cache   # force fresh Sleeper/ESPN pulls (rosters, stats, injuries)
python3 tools/enrich.py --proj "$PROJ" --board "$BOARD" --season "$SEASON"

# bump the service worker so every open PWA picks up the new data
V=$(grep -o 'war-room-v[0-9]*' sw.js | head -1 | grep -o '[0-9]*')
sed -i "s/war-room-v$V/war-room-v$((V+1))/" sw.js

node --check data.js
node tests/data.test.mjs
# the golden stories/season lines are generated FROM the data, so a swap rewrites them
# (review with: git diff tests/goldens.json); then run every suite CI runs
UPDATE_GOLDENS=1 node tests/golden.test.mjs
./scripts/test-all.sh

echo
echo "✅ Data refreshed for the $(($SEASON + 1)) draft (last season: $SEASON)."
echo "   Review: git diff --stat"
echo "   In-season: re-run monthly (or after big injuries) — stats/injuries/trends all refresh."
echo "   Ship:   git add -A && git commit -m '$(($SEASON + 1)) data' && git push"
