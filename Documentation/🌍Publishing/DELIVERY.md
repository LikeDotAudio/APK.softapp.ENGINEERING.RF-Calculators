# ENGINEERING.RF-Calculators delivery

- **Repository:** https://github.com/LikeDotAudio/APK.softapp.ENGINEERING.RF-Calculators (private),
  a submodule of the APK.audio monorepo at
  `PODS/POD.THIN/Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators`.
- **Build:** nothing to build. The pages and `shared/` are the deliverable. `generate_calculators.py`
  (nine pages) and `tools/build_index.py` (index.html, note links) are developer tools and run in no build.
- **Test:** `npm test` = `python3 tools/build_index.py --check && node --test tests/*.test.mjs` — 7 pass
  (2026-10-30); the headless-page tests skip without Chrome/Chromium (`CHROME=` names one).
- **Images:** `PODS/POD.THIN/WEB.Frontend-Assets/Docker/Dockerfile` copies the whole
  `PODS/POD.THIN/Softapps` tree to `/srv/www/Softapps` (web-static) and links it as
  `/srv/www/APK:Softapps`. The root `.dockerignore` drops `PODS/POD.THIN/Softapps/**/*.py`
  (`.dockerignore:81`), so the generator and `tools/build_index.py` never reach an image; the `.html`,
  `.md`, `shared/` and `display.json` files do. `PODS/POD.THICK/NODE.BareMetal/Docker/Dockerfile` also copies the
  Softapps tree into its build stage, for another crate, and does not serve it. Storage-Portal
  (`DATABASE.server.SQL`, :8080) no longer carries a copy: its nginx proxies `/APK:Softapps/` and
  `/Softapps/` to web-static (PLAN-3421.01,
  `PODS/POD.database/DATABASE.server.SQL/Docker/Dockerfile:35`).
- **Where it lands:** `/APK:Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators/index.html` on
  web-static, and the same path through :8080.
- **After an edit:** run `PODS/POD.manager/MANAGER.Docktor/K8/up-stack.sh WEB.Frontend-Assets`.
  A `DATABASE.server.SQL` rebuild is no longer needed for Softapps since PLAN-3421.01. Commit in
  this repository, then bump the submodule pointer in APK.audio.

## Delivered from the 2026-10-30 audit

This folder is the OS Launch Pad's "RF Engineering Calculators" softapp, carried by the web-static image's Softapps copy.

- **One shell for all 123 pages** — `shared/calc.css` (look and layout in `@layer calc`, so a page's own rules win) linked by every page; the inline CSS of the 114 hand pages was reduced to each page's exceptions (9,367 → 959 declarations), and the generator's template now emits pages on the shell with its runtime moved to `shared/calc.js` (`Calc.mount`). Verified: page text at defaults identical before/after in headless Chrome for all 123 pages; `tests/pages.test.mjs` checks every page links the shell and carries no palette.
- **Shared RF identities** — `shared/rf.js` (`window.RF`): VSWR↔|Γ|↔RL↔mismatch loss, Γ from impedance/powers, dBm↔W↔mW↔dBW↔Vrms↔dBmV↔dBµV into an impedance, wavelength/frequency, `RF.C`. Adopted by the 9 generated pages, the two hand VSWR pages, 10 level converters, and the 23 pages that typed c (now `RF.C`). Verified: `tests/rf.test.mjs` (4 tests, known values and round trips).
- **Formula tests** — `npm test` runs `rf.test.mjs` and `pages.test.mjs` (every page in headless Chrome at its defaults: no error, no NaN/undefined KPI; known answers for VSWR pages). It caught 9 pages that threw on load (draw before compute in 7, an undefined `Z0` in Resonant-Frequency, a missing input id in Microstrip-Width); all fixed. `shared/calc.js` now shows any page error on the page. No CI workflow in this repo: `npm test` is the local check.
- **Generated index** — `tools/build_index.py` writes `index.html` from `catalog.json` + each page's `<title>` (counts counted, note links); `--check` fails on an unfiled or missing page. The generator runs it after writing.
- **Manifest aligned** — `display.json` now has `id`, `group`, `subGroup`, `kind`, `class`, `tech`, `app`, `autostart` like the sibling softapps; `category` dropped. The Launch Pad snapshot (`OS/system/project-apps.json`) gains `app` on regeneration (handoff filed).
- **The shell's theme** — page chrome reads the APK.audio tokens (`--surface`, `--surface-raised`, `--border`, `--text`, `--text-muted` from `/FrontEnd/shared/apk-palette.css`) in dark and light, with fallbacks when opened alone; the plot stays a dark scope screen in both themes (the traces are bright literals); accents darken in light. Verified by screenshots in both schemes.
- **Notes paired** — 12 of the 14 orphan notes renamed to their page's name (`git mv`, history kept); 62 notes are linked from their page (`<!-- calc:notes -->`, written by `build_index.py`) and their index card; the 2 with no calculator yet are listed under "Theory notes" on the index.

## Delivered 2026-11-11 – 2026-11-12

From this repository's own commits (the commit message is the record):

- vendor: apk-contracts web bundle refreshed from contracts/generated/web (report.ts: LogLine + ProblemRecord, System/Problems family) (`2d5d3b1`)
- vendor/apk-softapp: re-vendored — every problem card is reported through the SDK (ROAD-3695 step 2) (`cb5b68d`)
- vendor: apk-contracts web bundle refreshed from contracts/generated/web (five report codes, ROAD-3695; unit-gate, ROAD-3684) (`0d51863`)
- re-vendor apk-contracts web bundle: contracts 2.4.0 retires APK.audio/Tests/{suite} (ROAD-3729) (`dff62d2`)
- wiki: lanes, README and smoke result refreshed (wiki.py + smoke.py) (`fc5f80e`)
- docs(smoke): pass — results in the wiki (`1e4cc62`)
- vendor: apk-contracts re-vendored (contracts gained the youtube_audio problem codes, root f013ba68a) (`bcde5e3`)
- vendor/apk-contracts: refresh to contracts/generated/web after ROAD-3759 (contracts split; CHAT_TOPIC origin note) (`319d111`)
- vendor: apk-softapp / apk-table re-joined from their parts (one GENERATED banner line; ROAD-3762) (`274c6de`)

## Releases
- **Released `2.0.0`, tag `v2.0.0`** (2026-11-01, ROAD-3452, the owner's V2) — no SDK pin; every manifest says 2.0.0; GitHub release `v2.0.0`.
