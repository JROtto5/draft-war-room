# August 2027 runbook: Draft War Room (johnr's Sleeper league)

This is the yearly refresh for Buck Breakers. Dad's separate ESPN board has its own runbook in `JROtto5/dads-draft-room` (`AUGUST_2027.md` there).

## What johnr supplies

| Input | Where it comes from | Used by |
|---|---|---|
| **Projections CSV** for 2027 | The same source as 2026 (session upload, not committed) | `tools/refresh.sh` arg 1 |
| **Team board CSV** for 2027 | The same source as 2026 | `tools/refresh.sh` arg 2 |
| **Sleeper league ID + draft ID** for 2027 | Sleeper app → league → Settings, and the draft's URL. A renewed league gets **new** IDs each year. | `season.js` defaults (step 3) |
| Your draft slot and the slot → roster map | Sleeper draft board, once the order is set | `season.js` defaults (step 3) |

Sleeper and ESPN player data (rosters, stats, injuries, headshots, schedule and byes) is pulled automatically.

### CSV format `tools/enrich.py` expects

These are the columns the code reads. `tests/fixtures/dummy-*.csv` are working examples.

- **Projections:** `PLAYER,TEAM,POS,G,PAYDS,PATD,INT,RUYDS,RUTD,TAR,REC,REYDS,RETD,PPR,HALF`
  - Team codes are in the FantasyPros style (`SFO GBP KCC NEP NOS TBB LVR JAC`, the rest standard).
  - `POS` is one of `QB RB WR TE DST`.
  - `PPR` and `HALF` are season totals with 4-pt pass TDs; the script adds +2 × `PATD` for the league's 6-pt passing TDs.
- **Team board:** one row per team, `TEAM,QUARTERBACK,QBRANGE,W15,15RK,W16,16RK,W17,17RK`, plus any number of extra columns.
  - Any cell shaped like `12-Josh Allen` is read as ADP 12 for that player.
  - `QBRANGE` looks like `24-48`.

## 0. Rehearse anytime (no real CSVs needed)

```bash
cd ~/fantasy-draft
git worktree add /tmp/wr-rehearsal HEAD && cd /tmp/wr-rehearsal
cp -r ~/fantasy-draft/node_modules .
python3 tools/make-dummy-csv.py                 # writes tests/fixtures/dummy-*.csv from Sleeper
./tools/refresh.sh tests/fixtures/dummy-proj.csv tests/fixtures/dummy-board.csv 2025
cd ~/fantasy-draft && git worktree remove --force /tmp/wr-rehearsal
```

Never commit a `data.js` built from the dummy CSVs.

## 1. Pre-flight (May–July)

- ESPN publishes the 2027 schedule in May. Until then `refresh.sh … 2026` stops with "ESPN gave bye weeks for only 0/32 teams for 2027", and `data.js` is left unchanged.
- Sleeper renews the league over the summer. Grab the new **league ID** and **draft ID** once they exist.

## 2. Data swap

```bash
cd ~/fantasy-draft && git checkout main && git pull
git checkout -b data-2027
./tools/refresh.sh ~/Downloads/proj2027.csv ~/Downloads/board2027.csv 2026
```

This does the following:

- Clears `tools/.cache`.
- Rebuilds `data.js` with `LAST_SEASON = "2026"`. The kickoff countdown, "'27 proj" labels, history windows and one-pager year all follow from that.
- Bumps the service-worker cache.
- Regenerates `tests/goldens.json`, because the golden stories are built from the data.
- Runs every suite CI runs.

It also prints two notes:

- **"season.js DEFAULT_* Sleeper IDs are for the 2026 draft, not 2027"** → do step 3.
- **"analyst/prop intel … is for 2026; skipped"** → the `TARGETS`/`PROPS` tables in `tools/enrich.py` are 2026 notes and are left out of 2027 builds. To use fresh 2027 intel, paste it there, set `INTEL_SEASON = 2027`, and re-run.

Review with `git diff --stat` and `git diff tests/goldens.json`.

## 3. Sleeper IDs (`season.js`, "One-tap Season Mode" block)

```js
const DEFAULT_LEAGUE  = "<2027 league id>";
const DEFAULT_DRAFT   = "<2027 draft id>";
const DEFAULT_SLOT2RID = { ... };   // draft slot -> roster_id, from GET https://api.sleeper.app/v1/draft/<draft id> (slot_to_roster_id)
const DEFAULT_ROSTER_ID = <your roster_id>;
const DEFAULT_IDS_SEASON = 2027;
```

Until `DEFAULT_IDS_SEASON` matches the draft year, the site won't pre-wire the old IDs. Draft import also refuses any draft whose Sleeper `season` isn't the current draft year, so last year's picks can't load onto the new board. Pasting an ID in Settings always works.

If your slot changed from #12, also update `S.settings.slot` in the app (Settings), or the default `slot:12` in `core.js`.

## 4. Ship

```bash
./scripts/test-all.sh
git add -A && git commit -m "2027 data"
git push -u origin data-2027 && gh pr create --fill
# after CI is green:
gh pr merge --rebase --match-head-commit "$(gh pr view --json headRefOid -q .headRefOid)"
```

Vercel auto-deploys `main` to https://draft-war-room-chi.vercel.app. Open it and check the following:

- Season HQ shows the 2027 kickoff countdown.
- Player cards say "'27 proj".
- Settings → Sleeper shows the 2027 IDs.
