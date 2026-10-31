# ENGINEERING.RF-Calculators principles

ENGINEERING.RF-Calculators exists so that an engineer on the bench can answer an RF question
(a VSWR, a path loss, a microstrip width, an attenuator's resistors, a unit conversion) from the
same OS that runs the plant, without a network connection and without installing anything. It is
123 static calculator pages, an index that links every one of them, 64 Markdown write-ups
of the theory behind them, one shared shell they all stand on (`shared/`), and the tools that
write the index and nine of the pages.

## The rules it keeps

1. **Nothing to install, nothing to fetch from outside.** Every page is a static `.html` file that
   works from the folder, from `file:` or behind the OS. Its only loads are this folder's own
   `shared/calc.css`, `shared/rf.js` and `shared/calc.js`, plus the shell palette
   `/FrontEnd/shared/apk-palette.css`, which is optional (absent on `file:`, the fallbacks in
   `calc.css` stand in). No `https://` in any page.
2. **One shell.** `shared/calc.css` is the look and layout every page shares, in `@layer calc`, so
   a page's own `<style>` only states its exceptions (and always wins). `shared/calc.js` is the
   generated pages' runtime (`Calc.mount`) and shows any error a page throws on the page.
3. **One rule per relation.** VSWR ↔ |Γ| ↔ return loss ↔ mismatch loss, dBm ↔ W ↔ dBW ↔ Vrms ↔
   dBmV ↔ dBµV and c live once in `shared/rf.js` (`window.RF`), pinned by `tests/rf.test.mjs`.
4. **Every page is reachable from the index, and the index is generated.** `tools/build_index.py`
   writes `index.html` from `catalog.json` and each page's `<title>`; a page filed nowhere fails
   `--check`. A page with a theory note (`<page>.md`) links it.
5. **Inputs cannot leave their range.** Slider and number box are kept in step and a typed value is
   clamped to `min`/`max` (`shared/calc.js`).
6. **The formula is shown, not hidden.** Each page prints the formula it evaluates.
7. **The shell's theme.** Chrome follows the APK.audio tokens (`--surface`, `--border`, `--text`…)
   in dark and light; the plot is a dark scope screen in both, because the traces are drawn in
   bright literal colours.

## Where it breaks them

- The 114 hand-written pages keep their own JavaScript (each builds its controls and draws its
  canvas its own way); only the nine generated pages run on `Calc.mount`. Their shared look and the
  shared relations are one source; their behaviour is per page.
- Two theory notes have no calculator yet (`Capacitive-Reactance-Calculator.md`,
  `Inductive-Reactance-Calculator.md`); the index lists them under "Theory notes".
- Formula tests cover the shared relations and every page's defaults (no error, no NaN), not every
  page's own formula.
