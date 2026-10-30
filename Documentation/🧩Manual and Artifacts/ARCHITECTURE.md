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
| Index | `index.html` | Eight categories (Antenna 17, Microstrip & Waveguide 13, Coaxial & Transmission Line 6, VSWR & Impedance 12, Attenuator 6, Radar 6, Broadcast & Propagation 10, Unit Conversion 53), one card per page. |
| Calculator pages | `*-Calculator.html`, `*-Converter.html`, `RF-Attenuator-Calculators.html`, `Wavelength-Calculator-TEM.html` | 123 self-contained pages: controls, KPI cells, a canvas drawing, the formula. |
| Write-ups | `*-Calculator.md` | 64 Markdown pages of theory, derivations and worked examples; not linked from the pages. |
| Generator | `generate_calculators.py` | The page template and the definitions of nine VSWR / return-loss / reflection-coefficient pages. |
| Launcher manifest | `display.json` | Name, icon, description, `entry: index.html`. |

## Data flow

1. **Open.** The browser loads `index.html` and follows a card to a calculator page.
2. **Build the controls.** A generated page reads its inline `config.controls` and `config.kpis`
   and creates a slider and number box per control and a cell per KPI. Hand-written pages have the
   controls in the markup.
3. **Compute.** On every input change the page clamps the value, calls `compute(state)` and writes
   each KPI.
4. **Draw.** `draw(ctx, w, h, state, result)` redraws the canvas (a standing-wave envelope, a
   curve with the current point, a network sketch).
5. **Regenerate (developer only).** `python3 generate_calculators.py` fills the template for the
   nine pages it defines and writes them beside itself (`base_dir` is the script's own folder).

No page reads or writes the bus, calls an HTTP endpoint, stores anything or fetches a file.
