#!/usr/bin/env python3
# MIT License — see LICENSE. © 2026 JROtto5 / Draft War Room.
"""Write DUMMY projections + team-board CSVs in the format tools/enrich.py reads,
so tools/refresh.sh can be rehearsed end to end before the real CSVs exist.

  python3 tools/make-dummy-csv.py [--season 2026] [--out tests/fixtures]

Numbers come from Sleeper's public season projections (real names/teams so the
Sleeper/ESPN joins are exercised); playoff-week opponents and ranks are made up.
Never ship a data.js built from these files.
"""
import argparse, csv, json, os, random, urllib.request

INV = {"SF":"SFO","GB":"GBP","KC":"KCC","NE":"NEP","NO":"NOS","TB":"TBB","LV":"LVR","JAX":"JAC"}
LIMITS = [("QB",60),("RB",130),("WR",180),("TE",70),("DEF",32)]
PROJ_COLS = ["PLAYER","TEAM","POS","G","PAYDS","PATD","INT","RUYDS","RUTD","TAR","REC","REYDS","RETD","PPR","HALF"]

def sleeper(season, pos):
    url = f"https://api.sleeper.com/projections/nfl/{season}?season_type=regular&position[]={pos}&order_by=adp_ppr"
    req = urllib.request.Request(url, headers={"User-Agent": "draft-war-room-dummy/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--season", type=int, default=2026, help="projection season to borrow numbers from")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tests", "fixtures"))
    a = ap.parse_args()
    random.seed(a.season)
    os.makedirs(a.out, exist_ok=True)
    rows, adp, qbs = [], [], {}
    for pos, lim in LIMITS:
        n = 0
        for r in sleeper(a.season, pos):
            t, s, pl = r.get("team"), r.get("stats") or {}, r.get("player") or {}
            if not t or n >= lim: continue
            g = lambda k: s.get(k) or 0
            if pos != "DEF" and g("pts_ppr") < 30: continue
            name = f"{pl.get('first_name','')} {pl.get('last_name','')}".strip()
            team = INV.get(t, t)
            rows.append({"PLAYER":name,"TEAM":team,"POS":"DST" if pos=="DEF" else pos,"G":17,
                "PAYDS":round(g("pass_yd")),"PATD":round(g("pass_td"),1),"INT":round(g("pass_int"),1),
                "RUYDS":round(g("rush_yd")),"RUTD":round(g("rush_td"),1),"TAR":round(g("rec")*1.35),
                "REC":round(g("rec")),"REYDS":round(g("rec_yd")),"RETD":round(g("rec_td"),1),
                "PPR":round(g("pts_ppr"),1),"HALF":round(g("pts_half_ppr"),1)})
            n += 1
            if pos == "QB":
                qbs.setdefault(team, (name, g("adp_ppr") or 200))
            elif 0 < g("adp_ppr") < 999:
                adp.append((g("adp_ppr"), name))
        if n < lim // 2:
            raise SystemExit(f"Sleeper {a.season} projections have only {n} {pos}s; pick an earlier --season")
    with open(os.path.join(a.out, "dummy-proj.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, PROJ_COLS); w.writeheader(); w.writerows(rows)
    teams = sorted({r["TEAM"] for r in rows if r["POS"] == "DST"})
    adp.sort()
    cells = [f"{int(round(v))}-{nm}" for v, nm in adp]
    nadp = -(-len(cells) // len(teams))
    with open(os.path.join(a.out, "dummy-board.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["TEAM","QUARTERBACK","QBRANGE","W15","15RK","W16","16RK","W17","17RK"] + [f"ADP{i+1}" for i in range(nadp)])
        for i, t in enumerate(teams):
            qb, v = qbs.get(t, ("", 200)); v = int(min(v, 250))
            opp = [teams[(i + k) % len(teams)] for k in (1, 2, 3)]
            w.writerow([t, qb, f"{max(1, v-12)}-{v+12}", opp[0], random.randint(1,32), opp[1], random.randint(1,32), opp[2], random.randint(1,32)]
                       + [cells[j*len(teams)+i] if j*len(teams)+i < len(cells) else "" for j in range(nadp)])
    print(f"wrote {len(rows)} projection rows and {len(teams)} team rows to {a.out}/dummy-*.csv")

if __name__ == "__main__":
    main()
