#!/usr/bin/env python3
# MIT License — see LICENSE. © 2026 JROtto5 / Draft War Room.
"""Find the renewed Buck Breakers league on Sleeper and print (or write) the season.js DEFAULT_* block.

  python3 tools/sleeper-ids.py --season 2027            # print the block + sanity checks
  python3 tools/sleeper-ids.py --season 2027 --write    # also patch season.js in place

The league is found from the user's leagues for that season: the one whose league_id or
previous_league_id is the current DEFAULT_LEAGUE (Sleeper keeps that link when a league renews).
Public Sleeper endpoints only, no key. Nothing here changes the league's scoring; it only warns
if Sleeper's settings no longer match what the app's projections assume.
"""
import argparse, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEASON_JS = os.path.join(ROOT, "season.js")
API = "https://api.sleeper.app/v1"
# what data.js projections + the engine assume (6-pt pass TD, full PPR, superflex shape)
EXPECT_SCORING = {"pass_td": 6.0, "rec": 1.0}
EXPECT_SLOTS = ["QB", "RB", "RB", "WR", "WR", "TE", "FLEX", "SUPER_FLEX", "DEF"]

def get(path):
    req = urllib.request.Request(API + path, headers={"User-Agent": "draft-war-room-ids/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def current(name):
    m = re.search(r"const %s\s*=\s*(.+?);" % name, open(SEASON_JS, encoding="utf-8").read())
    return m.group(1).strip().strip('"') if m else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--season", type=int, required=True, help="the draft year, e.g. 2027")
    ap.add_argument("--user", default="Otto5")
    ap.add_argument("--league", help="league id, if auto-detection picks the wrong one")
    ap.add_argument("--write", action="store_true", help="patch season.js")
    a = ap.parse_args()

    user = get(f"/user/{a.user}")
    if not user: sys.exit(f"ERROR: Sleeper has no user {a.user!r}")
    uid = user["user_id"]
    prev = current("DEFAULT_LEAGUE")
    if a.league:
        league = get(f"/league/{a.league}")
    else:
        leagues = get(f"/user/{uid}/leagues/nfl/{a.season}") or []
        hits = [l for l in leagues if prev in (l.get("league_id"), l.get("previous_league_id"))]
        if not hits and len(leagues) == 1: hits = leagues
        if len(hits) != 1:
            names = "; ".join(f"{l['name']} = {l['league_id']}" for l in leagues) or "none yet"
            sys.exit(f"ERROR: can't tell which {a.season} league is Buck Breakers ({names}). "
                     f"Sleeper renews it over the summer; once it exists, pass --league <id>.")
        league = hits[0]
    if str(league.get("season")) != str(a.season):
        sys.exit(f"ERROR: league {league['league_id']} is the {league.get('season')} season, not {a.season}")
    draft_id = league.get("draft_id")
    draft = get(f"/draft/{draft_id}") if draft_id else {}
    rosters = get(f"/league/{league['league_id']}/rosters") or []
    rid = next((r["roster_id"] for r in rosters if r.get("owner_id") == uid), None)
    s2r = draft.get("slot_to_roster_id") or {}
    s2r = {str(k): v for k, v in sorted(s2r.items(), key=lambda kv: int(kv[0]))}
    slot = next((int(k) for k, v in s2r.items() if v == rid), None)

    warn = []
    sc = league.get("scoring_settings") or {}
    for k, v in EXPECT_SCORING.items():
        if float(sc.get(k, 0)) != v: warn.append(f"scoring {k} is {sc.get(k)} on Sleeper; projections assume {v}")
    slots = [p for p in (league.get("roster_positions") or []) if p not in ("BN", "IR")]
    if sorted(slots) != sorted(EXPECT_SLOTS): warn.append(f"starting slots changed: {slots}")
    teams = (league.get("settings") or {}).get("num_teams")
    if teams and teams != 12: warn.append(f"{teams} teams (app default is 12: Settings → teams)")
    if not s2r: warn.append("draft order isn't set yet (slot_to_roster_id empty): re-run once Sleeper shows the order")
    if rid is None: warn.append(f"{a.user} has no roster in this league yet")

    block = (f'const DEFAULT_LEAGUE = "{league["league_id"]}";\n'
             f'const DEFAULT_DRAFT  = "{draft_id}";\n'
             f'const DEFAULT_SLOT2RID = {json.dumps(s2r, separators=(",", ":"))};\n'
             f'const DEFAULT_ROSTER_ID = {rid if rid is not None else "null"};\n'
             f'const DEFAULT_IDS_SEASON = {a.season};')
    print(f"{league['name']} {a.season}: league {league['league_id']}, draft {draft_id} ({draft.get('status','?')}), "
          f"{a.user} = roster {rid}, draft slot {slot if slot else '?'}")
    print(block)
    for w in warn: print("WARNING:", w, file=sys.stderr)

    if a.write:
        if not s2r or rid is None:
            sys.exit("ERROR: not writing season.js until the draft order and your roster exist (see warnings)")
        js = open(SEASON_JS, encoding="utf-8").read()
        subs = {"DEFAULT_LEAGUE": f'"{league["league_id"]}"', "DEFAULT_DRAFT": f'"{draft_id}"',
                "DEFAULT_SLOT2RID": json.dumps(s2r, separators=(",", ":")),
                "DEFAULT_ROSTER_ID": str(rid), "DEFAULT_IDS_SEASON": str(a.season)}
        for name, val in subs.items():
            js, n = re.subn(r"(const %s\s*=\s*).+?;" % name, lambda m: m.group(1) + val + ";", js, count=1)
            if n != 1: sys.exit(f"ERROR: couldn't find const {name} in season.js")
        open(SEASON_JS, "w", encoding="utf-8").write(js)
        print(f"wrote season.js. Your draft slot is #{slot}: if it isn't 12, set it in Settings (or core.js slot:12).")

if __name__ == "__main__":
    main()
