# Contracts — ENGINEERING.RF-Calculators

← [Repo README](../../README.md)

## Manifest

`display.json`: id `Engineering_RF_Calculators`, group `Engineering`, sub-group `RF Calculators`, `entry: index.html`, `app: APK:Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators/index.html`.

## `window.RF` (`shared/rf.js`, also a CommonJS module)

Constants: `C` = 299792458 m/s, `Z0` = 50 Ω. Functions: `gammaFromVswr, vswrFromGamma, returnLossFromGamma, gammaFromReturnLoss, mismatchLossFromGamma, reflectedFraction, gammaFromImpedance, gammaFromPowers, dbmToWatt, wattToDbm, dbmToMilliwatt, milliwattToDbm, dbmToDbw, dbwToDbm, dbmToVrms, vrmsToDbm, dbmToDbmv, dbmvToDbm, dbmToDbuv, dbuvToDbm, dbuvToVrms, wavelength, frequency`. `tests/rf.test.mjs` holds them to known values.

## `window.Calc` (`shared/calc.js`)

`Calc.mount({controls: [{id, label, min, max, step, default}], kpis: [{id, label}], compute(state), draw(ctx, w, h, state, result)})` and `Calc.showError(message)`. Page elements: `#controls`, `#kpis`, `#vizCanvas`. An error shows in `.calc-error`. Each page describes itself through `APKSoftapp.describe` with problems `bad_input`, `out_of_range`, `script_error`.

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
