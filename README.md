<div align="center">

# 🏈 Draft War Room: Buck Breakers Edition

**A superflex fantasy-football cockpit for draft day and the season after it. Monte Carlo survival odds, an engine that out-drafts ADP, start/sit consensus, waiver radar and live injuries, all in a zero-build installable PWA.**

[![Live demo](https://img.shields.io/badge/%E2%96%B6%20LIVE-draft--war--room--chi.vercel.app-22c55e?style=for-the-badge&labelColor=0b111b)](https://draft-war-room-chi.vercel.app/)

![Zero build](https://img.shields.io/badge/build%20step-none-22c55e?style=flat-square)
![Vanilla JS](https://img.shields.io/badge/vanilla-JS%20%2B%20CSS-f7df1e?style=flat-square&logo=javascript&logoColor=black)
![PWA](https://img.shields.io/badge/PWA-installable%20%C2%B7%20offline-5A0FC8?style=flat-square&logo=pwa&logoColor=white)
![Vercel](https://img.shields.io/badge/deployed%20on-Vercel-000?style=flat-square&logo=vercel)
![Sleeper API](https://img.shields.io/badge/data-Sleeper%20%C2%B7%20ESPN%20%C2%B7%20CBS-0ea5e9?style=flat-square)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

<a href="https://draft-war-room-chi.vercel.app/"><img src="docs/hero.jpg" alt="Season HQ: season command center, weekly start/sit decision sheet and the Sleeper/ESPN/CBS consensus starting lineup" width="900"></a>

</div>

The full draft-day cockpit for **any league shape** (built for a 12-team superflex, 6-pt pass TD, slot 12). Live Sleeper draft sync, real 2026 byes and schedules, three seasons of usage-grade stats on every player. Once the draft is done, **Season Mode** takes over as a weekly command center. Static site — pushes to `main` auto-deploy on Vercel. Installable PWA, works offline once loaded.

**House key to enter:** the classic. 🔑

## Highlights

- ⚡ **On-the-Clock Takeover**: your top three picks, survival odds if you wait, and one-tap drafting
- 🎲 **Monte Carlo survival odds** at both of your turn picks, with CPU drafters seeded from the real pick log
- 🏆 **Benchmarked engine** that out-drafts a pure-ADP bot in **100/100 rooms**, gated in CI
- 📋 **Weekly start/sit sheet** built on an equal-weight Sleeper + ESPN + CBS projection consensus, scored with your league's settings
- 📥 **Waiver radar, trade builder, playoff and title odds** (a 5,000-run all-team championship sim)
- 🩺 **Live injuries** from ESPN, 🔔 **opt-in phone alerts** via Web Push, and 🎙 **voice control**
- 🧪 **No build step**, plus a CI pipeline with type-checking, data, logic and golden tests, a 192-pick marathon and a headless-Chrome E2E

## Draft day
When your pick arrives, the screen becomes the **⚡ On-the-Clock Takeover** — top three choices with the argument for each, survival odds if you wait, one-tap draft. Before that: 🎯 **snipe alerts** warn you who's about to steal your targets, the 📜 **War Plan** pre-decides your next three picks with fallbacks, 🧠 **Coach's Call** argues the case in plain English, and a 🎙 voice toggle lets you say "taken Gibbs" / "mine Bowers" hands-free. A 📺 booth ticker narrates steals, reaches and runs; a 👻 ghost drafter races you; afterwards, watch the 🏁 60-second story replay or settle regrets with the 🔀 what-if time machine.

Flip **🔴 Live** on when the draft starts: pace clock + ETA, a chime and a panic banner with a one-tap `TAKE <TOP PICK>` when you're on the clock, and confetti + auto-report when your 16th pick lands. Mark every pick (`✓ MINE` / `✕ taken`, `📋 Paste` to catch up, click the pick banner to resync). Keyboard: `/` search · `↑↓` highlight · `M` mine · `T` taken · `D` never · `N` note · `C` compare · `Ctrl+Z/Y` undo/redo · `?` help.

## The engine
Value-over-replacement scaled for superflex scarcity, positional saturation (your 4th QB is worthless, your 3rd is insurance), requirement floors with hard locks, tier cliffs, team-stack boosts with stack-opportunity alerts, analyst targets ⭐, prop-market leans ▲▼, market Edge column, 💎 fallers, and **Monte Carlo survival odds at both of your turn picks** — with CPU teams seeded from the actual pick log, injury-discounted ADP, live ADP drift, QB-stack and handcuff tendencies, and a tunable run-contagion dial. Benchmarked: the engine out-drafts a pure-ADP bot **100/100 rooms (+363 projected starter points)** — `node scripts/benchmark.mjs`, gated in CI. See [BENCHMARK.md](BENCHMARK.md).

## Every player has a story

![player card](assets/player-card.png)
Hometown (with 💖 favorite-state/college mode — set OH and feel it), college in
school colors, high school, rookie class, three seasons of points and positional
finishes with trend bars, breakout/bust/prime-year tags, and an auto-written
scouting paragraph on every card. Research-mapped against FantasyPros Draft
Wizard, PlayerProfiler, Sleeper and RotoWire — see BESTPRACTICES.md.

## Intelligence
- **🩺 Injury Center** — live ESPN reports (auto-refresh every 5 min) graded Q/D/O/IR, mid-draft change toasts, roster-health warnings, ESPN headlines, Sleeper trending buzz 📈
- **Player cards** — photo, bio (age / seasons / college / size), 2025 actuals vs 2026 projected stat table, positional finish, PPG, depth chart, his QB, playoff-week slate
- **🎲 Mocks** (5 strategies + consensus) — every pick reason-tagged (Need/Stack/Value/Forced), reproducible by seed with A/B seed compare · **🎓 Draft Report** (grade, steals, stacks, superlatives, standings) · **🗂 Board** with real league-mate names (each with an emoji identity), projected standings and a pick-trade calculator · threat board ("4 QB-needy teams before your pick")

## Season Mode
Season Mode turns on by itself once your Sleeper league ID is in Settings and the draft is complete. The finished draft imports, and **Season HQ** becomes page 1:
- **Weekly decision sheet.** A legal lineup recommendation against your real Sleeper opponent, built on an equal-weight **Sleeper + ESPN + CBS** consensus scored with your league's settings. Every starter shows each source's number and the range between them. It never submits anything to Sleeper. You copy the lineup, apply it in Sleeper, then refresh to verify.
- **📊 Scores**: live matchups with projected finals and win %, power rankings, an all-play luck index and playoff odds. **📥 Waivers**: add/drop upgrade pairs, a FAAB bid suggester and a claim planner. **🔁 Trades**: a builder that gives verdicts for both lineups and scans every roster. **📈 Season** and **📖 Recap** cards.
- **Command center.** League-wide waiver radar, a 5,000-run championship simulation, source-health indicators, and opt-in **phone notifications** (Web Push; encrypted at rest; scanned every five minutes by Vercel cron).
- **War Room Mode**: a fullscreen Sunday dashboard. **The Voice**: hands-free questions answered aloud. **The Arsenal**, **Broadcast**, **The Vault** and **Edge Radar** round it out. See [BADASS.md](BADASS.md).
- **`/bets`**: an NFL + college football page that reads the separate Edge Board feed, plus "$5 Party Parlay" ideas. It only shows quotes and never places bets.

Full details: [SEASON.md](SEASON.md).

## Every-summer data swap
```
./tools/refresh.sh <new-projections.csv> <new-team-board.csv> [last-season]
git add -A && git commit -m "2027 data" && git push
```
That regenerates everything (projections, ADP, playoff slates, headshots, bios, last-season stats, injury snapshot via public Sleeper/ESPN APIs), bumps the PWA cache, and runs the test suite. Step-by-step for next season, including the CSV format, the Sleeper ID update and a dummy-CSV rehearsal: [AUGUST_2027.md](AUGUST_2027.md). Mid-season news? Settings → import a projections CSV right in the app.

## Docs
[MANUAL](MANUAL.md) — how to use it · [PREP](PREP.md) — before draft day · [ENGINE](ENGINE.md) — how it thinks · [SEASON](SEASON.md) — Season Mode · [PERF](PERF.md) · [DATA](DATA.md) · [ARCHITECTURE](ARCHITECTURE.md) · [BESTPRACTICES](BESTPRACTICES.md) · [PRIVACY](PRIVACY.md) · [CONTRIBUTING](CONTRIBUTING.md) · [CHANGELOG](CHANGELOG.md)

## Architecture
- **Client: zero-build static PWA.** `index.html` + `styles.css` + plain script modules loaded in order (`data.js` → `engine.js` → `core.js` → `season.js` → `win.js` → `simx.js` → `ultra.js` → `views.js` → `wire.js` → `campaign.js` → `boot.js`). A service worker (`sw.js`) handles offline caching, and state lives in `localStorage` with versioned migrations. There's no framework and no bundler.
- **Engine.** `engine.js` is the draft kernel: value-over-replacement, saturation, tiers, stacks and Monte Carlo. CI type-checks it with `tsc --checkJs`. See [ENGINE.md](ENGINE.md) and [SIM.md](SIM.md).
- **Server: a few small Vercel functions in `api/`** for the things a browser can't do alone. These are ESPN/CBS projection fetching with a 15-minute cache, the season campaign model, Web Push alert subscriptions and scans (`web-push` + `@vercel/blob`, encrypted at rest), and the Edge Board feed. Fixed `vercel.json` rewrites proxy the ESPN injury and scoreboard feeds around CORS.
- **Data pipeline.** `tools/refresh.sh` and `tools/enrich.py` rebuild `data.js` from projection and board CSVs plus the public Sleeper and ESPN APIs.
- **Integrity.** Releases ship a sha256 `integrity.json`, and `vercel.json` sets strict security headers.

More: [ARCHITECTURE.md](ARCHITECTURE.md) · [DATA-FLOW.md](DATA-FLOW.md) · [SYNC.md](SYNC.md) · [SECURITY.md](SECURITY.md)

## Run it locally
```bash
git clone https://github.com/JROtto5/draft-war-room.git
cd draft-war-room
npm ci --ignore-scripts        # only needed for the api/ functions (web-push, @vercel/blob)
node tools/serve.mjs           # http://127.0.0.1:8767, with the same feed rewrites and api/ routes as Vercel
```
Run the test suites with:
```bash
./scripts/test-all.sh           # lint + engine, data, golden, logic, weekly, provider, campaign, party suites
node scripts/benchmark.mjs      # engine vs. pure-ADP drafter
```

## Development
`index.html` + `styles.css` + plain JS modules + `data.js`, no build step. `node tools/serve.mjs` runs it locally with the same injury/schedule feed routes and `api/` functions as Vercel. CI (GitHub Actions, Node 20 and 22) runs syntax checks, a tsc type gate on the engine kernel, HTML sanity, lint and size budgets, data-sanity tests, all node suites with coverage, a benchmark smoke (the engine must beat ADP), a full 192-pick marathon and a 69-check headless-Chrome E2E on every push. Releases ship a sha256 `integrity.json`. The repo's 1,250+ closed issues are the changelog.

## License
MIT. See [LICENSE](LICENSE).
