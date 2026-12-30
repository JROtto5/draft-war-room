// tools/enrich.py --check: the August CSV preflight. No network: --check exits before any fetch.
import { spawnSync } from "node:child_process";
import { mkdtempSync, writeFileSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import assert from "node:assert";

const P = "tests/fixtures/dummy-proj.csv", B = "tests/fixtures/dummy-board.csv";
const run = (proj, board) => spawnSync("python3", ["tools/enrich.py", "--proj", proj, "--board", board, "--check"], { encoding: "utf8" });
const dir = mkdtempSync(join(tmpdir(), "wr-check-"));
try {
  let r = run(P, B);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stdout, /inputs OK: \d+ projections .* 32 teams/);

  r = run(B, P);                                                    // swapped arguments
  assert.notEqual(r.status, 0); assert.match(r.stderr, /looks like the TEAM BOARD/);

  const proj = readFileSync(P, "utf8");
  writeFileSync(join(dir, "nopp.csv"), proj.replace(/^(.*?),PPR,/, "$1,PTS,"));
  r = run(join(dir, "nopp.csv"), B);
  assert.notEqual(r.status, 0); assert.match(r.stderr, /missing column\(s\) PPR/);

  writeFileSync(join(dir, "thin.csv"), proj.split("\n").slice(0, 30).join("\n"));
  r = run(join(dir, "thin.csv"), B);
  assert.notEqual(r.status, 0); assert.match(r.stderr, /too thin/);

  // spreadsheet-export quirks are accepted: BOM, lower-case headers, standard team codes
  const lines = proj.split("\n");
  lines[0] = lines[0].toLowerCase();
  writeFileSync(join(dir, "quirky.csv"), "﻿" + lines.join("\n").replace(/,SFO,/g, ",SF,").replace(/,KCC,/g, ",KC,"));
  r = run(join(dir, "quirky.csv"), B);
  assert.equal(r.status, 0, r.stderr);

  writeFileSync(join(dir, "badteam.csv"), proj.replace(/,BUF,/g, ",BUFF,"));
  r = run(join(dir, "badteam.csv"), B);
  assert.notEqual(r.status, 0); assert.match(r.stderr, /unknown team code\(s\).*BUFF/);
} finally { rmSync(dir, { recursive: true, force: true }); }
console.log("enrich-check OK — preflight accepts the fixtures, rejects swapped/missing/thin/bad-team CSVs");
