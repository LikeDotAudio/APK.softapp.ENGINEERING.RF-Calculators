# ENGINEERING.RF-Calculators architecture

## Using it

The OS lists Softapps from `PODS/POD.THIN/OS/system/project-apps.json`, which `walk_project()`
(`PODS/POD.THIN/WEB.OsApi/SRC/server.py:3842`) builds from the checkout. Under Softapps it reads
`display.json`'s `entry`; here that is `index.html`, so the Launch Pad lists "RF Engineering
Calculators" as a `web` app and opens `APK:Softapps/HARDWARE_AND_NETWORK/ENGINEERING.RF-Calculators/index.html`.

On its own, open `index.html` (or any single page) in a browser straight from the folder; nothing
needs a server. Each page works alone and can be bookmarked.

## Parts

| Part | File | What it holds |
| :-- | :-- | :-- |
| Index | `index.html` (generated) | Written by `tools/build_index.py` from `catalog.json`: eight categories, one card per page titled by the page's `<title>`, counts counted, a "theory notes" link where a note exists. |
| Catalog | `catalog.json` | Which category each page is filed under. |
| Shared shell | `shared/calc.css`, `shared/calc.js`, `shared/rf.js` | The look and layout (in `@layer calc`, theme tokens from the OS shell with fallbacks), the generated pages' runtime and the error banner, the RF identities. |
| Calculator pages | `*-Calculator.html`, `*-Converter.html`, `RF-Attenuator-Calculators.html`, `Wavelength-Calculator-TEM.html` | 123 pages: controls, KPI cells, a canvas drawing, the formula; each `<style>` holds only its exceptions to the shell. |
| Write-ups | `<page>.md` | 64 Markdown pages of theory; 62 paired with a page (linked from it and its card), 2 without a calculator yet. |
| Generator | `generate_calculators.py` | Nine VSWR / return-loss / reflection-coefficient pages as data on `Calc.mount`; runs `tools/build_index.py` after writing. |
| Tests | `package.json`, `tests/` | `npm test`: index check, `rf.test.mjs` (known values), `pages.test.mjs` (every page links the shell; in headless Chrome every page runs clean at its defaults; known answers). |
| Launcher manifest | `display.json` | `id`, `name`, `icon`, `group`, `kind`, `class`, `entry`, `tech`, `app`, `description` like the sibling softapps. |

## Data flow

1. **Open.** The browser loads `index.html` and follows a card to a calculator page.
2. **Shell.** The page links `shared/calc.css` (and the OS palette when served by the OS), then
   loads `shared/rf.js` and `shared/calc.js` before its own script.
3. **Build the controls.** A generated page hands its `config` to `Calc.mount`, which creates a
   slider and number box per control and a cell per KPI; hand-written pages have them in markup.
4. **Compute.** On every input change the page clamps the value, computes (through `RF.*` where a
   relation is shared) and writes each KPI.
5. **Draw.** The page redraws its canvas on the scope screen.
6. **Regenerate (developer only).** `python3 generate_calculators.py` writes the nine pages and
   then `tools/build_index.py`; `python3 tools/build_index.py` alone after adding a page to
   `catalog.json`.

No page reads or writes the bus, calls an HTTP endpoint, stores anything or fetches a file.
