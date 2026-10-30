# ENGINEERING.RF-Calculators principles

ENGINEERING.RF-Calculators exists so that an engineer on the bench can answer an RF question
(a VSWR, a path loss, a microstrip width, an attenuator's resistors, a unit conversion) from the
same OS that runs the plant, without a network connection and without installing anything. It is
123 static calculator pages, an index that links every one of them, 64 Markdown write-ups
of the theory behind them, and a Python script that generated the first nine pages.

## The rules it keeps

1. **One page, one calculator, nothing to install.** Every page is a single `.html` file with its
   CSS and JavaScript inline. No page loads a script or stylesheet from another file or another
   host (no `<script src=` and no `https://` in any page).
2. **Every page is reachable from the index.** `index.html` links all 123 calculator pages, grouped
   in eight categories (first card at `index.html:47`); each link resolves to a file in this folder,
   and no page is left unlisted.
3. **Inputs cannot leave their range.** In the generated pages each control is a slider and a
   number box kept in step, and a typed value is clamped to the control's `min`/`max` before it is
   used (`generate_calculators.py:172`-`generate_calculators.py:180`).
4. **The calculation and the drawing are data, the page is a template.** A generated page is the
   template (`generate_calculators.py:6`) filled with a `config` of controls and KPIs
   (`generate_calculators.py:123`) and two functions, `compute` and `draw`, which `update` calls on
   every change (`generate_calculators.py:212`).
5. **The formula is shown, not hidden.** Each page prints the formula it evaluates under the
   controls (`generate_calculators.py:118`); the hand-written pages keep the same layout.
6. **One palette.** The generator and the index share the same dark colour tokens on `:root`
   (`generate_calculators.py:13`, `index.html:8`).

## Where it breaks them

- `generate_calculators.py:4` writes to a hard-coded absolute path,
  `/home/anthony/Documents/GitProjects/APK.audio/APK:PODS/POD:APK_THICK/APK:plugin:RF Engineering/`,
  which no longer exists. Running the script fails, or would write outside this repository.
- The generator holds only 9 of the 123 pages (`generate_calculators.py:231`, ending
  `generate_calculators.py:728`) and prints a hard-coded "Generated 9 calculators"
  (`generate_calculators.py:742`). The other 114 pages are hand-written copies of the same layout,
  so a fix to the template does not reach them.
- `index.html` is a hand-kept list: every card and every category count (`index.html:45` and the
  seven after it) is typed in. A new page is invisible until someone edits the index.
- Fourteen Markdown write-ups have no page of the same name (for example
  `Capacitive-Reactance-Calculator.md`, `Wavelength-Calculator.md`, `Power-Divider-Calculator.md`),
  and two pair up only by a different suffix: `Noise-Figure-to-Noise-Temperature-Calculator.md`
  beside `Noise-Figure-to-Noise-Temperature-Converter.html`, and the same for the reverse. No page
  or index links any `.md`; they are served as raw text.
- `display.json` carries a `category` key that neither OS reader of `display.json` reads (their key lists are at `PODS/POD.THIN/WEB.OsApi/SRC/server.py:2746`).
- Nothing tests the calculations. A wrong formula shows a wrong number with no error.
- No page has a light theme; the colours are fixed dark.
