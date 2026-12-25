# Contracts — ENGINEERING.RF-Calculators

← [Repo README](../../README.md)

## Manifest

`display.json`: id `Engineering_RF_Calculators`, group `Engineering`, sub-group `RF Calculators`, `entry: index.html`, `app: APK:Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators/index.html`.

## `window.RF` (`shared/rf.js`, also a CommonJS module)

Constants: `C` = 299792458 m/s, `Z0` = 50 Ω. Functions: `gammaFromVswr, vswrFromGamma, returnLossFromGamma, gammaFromReturnLoss, mismatchLossFromGamma, reflectedFraction, gammaFromImpedance, gammaFromPowers, dbmToWatt, wattToDbm, dbmToMilliwatt, milliwattToDbm, dbmToDbw, dbwToDbm, dbmToVrms, vrmsToDbm, dbmToDbmv, dbmvToDbm, dbmToDbuv, dbuvToDbm, dbuvToVrms, wavelength, frequency`. `tests/rf.test.mjs` holds them to known values.

## `window.Calc` (`shared/calc.js`)

`Calc.mount({controls: [{id, label, min, max, step, default}], kpis: [{id, label}], compute(state), draw(ctx, w, h, state, result)})` returns `{state, update}`; also `Calc.showError(message)`. The nine generated pages use `mount`, with the elements `#controls`, `#kpis`, `#vizCanvas`; a KPI value has the id `kpi-<id>`. The other 114 pages have their own script and load `calc.js` for the error box and the help. An error shows in `.calc-error`. Each page describes itself through `APKSoftapp.describe` with problems `bad_input`, `out_of_range`, `script_error`.

## Page contract (checked by `tests/pages.test.mjs`)

- The page links `shared/calc.css`.
- It loads `shared/rf.js` and then `shared/calc.js`.
- It has no private palette and does not type the speed of light again.
- It runs at its defaults with no error and no `NaN` result.

## Files and command lines

| Item | Meaning |
|---|---|
| `catalog.json` | `title`, `intro`, `categories: [{name, pages[]}]` |
| `python3 tools/build_index.py [--check]` | writes `index.html` and the note links; `--check` changes nothing |
| `python3 generate_calculators.py` | writes the nine data-driven pages, then the index |
| `<page>.md` | theory note; the link sits between `<!-- calc:notes -->` markers |
| `npm test` | index check and node tests; `CHROME=` names the browser |

## Network

No bus topic, no HTTP call and no storage. The one optional external file is `/FrontEnd/shared/apk-palette.css` from the OS.

## Page globals and links

| Item | Content | Kept at |
|---|---|---|
| `window.APK_SOFTAPP_GUARD = false` | tells the SDK to draw no second error card | `shared/calc.js:27` |
| Error sources | `window` events `error` and `unhandledrejection` | `shared/calc.js:84` |
| Help scrape | controls from `.control-group, .input-group, .form-group` with a `label`; results from `.kpi-label` | `shared/calc.js:52` |
| Result cells in tests | the class `kpi-value` must not read `NaN` or `undefined`; two pages have known values by id | `tests/pages.test.mjs:56`, `:64` |
| `RF-Attenuator-Calculators.html` | five tabs, each an `iframe` of one attenuator page | `RF-Attenuator-Calculators.html:32` |
| Index page | generated; it calls `APKSoftapp.describe` with `http_not_found`, `script_error` | `tools/build_index.py:63` |

`VSWR-Calculator.html` animates by calling `update()` from its own draw, so each window resize starts one more animation loop (`VSWR-Calculator.html:95`, `generate_calculators.py:460`).

## Audit coverage

Read in full: `shared/calc.js`, `shared/rf.js`, `tools/build_index.py`, `generate_calculators.py`, `tests/pages.test.mjs`, `tests/rf.test.mjs`, `display.json`, `package.json`.

Read in part:
- The 114 hand-written pages: the script lines that are not shared by many pages, without the canvas drawing calls and comment lines, as one condensed listing. Their markup, style sheets and shared control code were read only as samples (`ERP-Calculator.html`, `Transmission-Line-Loss-Calculator.html`).
- The nine generated pages: through their generator.
- `catalog.json`: the first part. All pages were also searched by pattern for storage, network, message and URL use; none was found.

Not read: `shared/calc.css`, `index.html` (generated), the 65 `.md` theory notes and `README.md`, the other pages in `Documentation/` and the vendored code in `vendor/`. The formulas were not checked for correctness.
