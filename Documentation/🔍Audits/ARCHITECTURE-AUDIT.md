# 🔍 Architecture audit — ENGINEERING.RF-Calculators (2026-10-30)

Audited against the APK.audio multi-repo architecture standard: coupling, boundaries, duplication, contracts.
← [Audits](INDEX.md) · Improvements: [🛣Roadmap/IMPROVEMENTS.md](../%F0%9F%9B%A3Roadmap/IMPROVEMENTS.md)

## Bounded context
A static suite of 123 RF / microwave / broadcast calculators (plus `index.html`, 124 HTML files) and 65 Markdown theory notes, with a 745-line Python generator. No server, no bus. **Sampled:** `generate_calculators.py` (whole), `index.html` links (all 123 checked to exist), `display.json`, `VSWR-Calculator.html` and the VSWR/dBm families; duplication measured by grep across all pages.

## Context map
| Talks to | How (topic / endpoint / file / import) | Relationship |
|---|---|---|
| WEB.OsApi project-app walker | `display.json` (`name`, `icon`, `description`, `entry: index.html`) | Customer–Supplier (OsApi supplies) |
| WEB.Frontend-Assets image | carries the folder with the other Softapps | baked in by design |
| Other repos | none | — |

## Scorecard
| Category | Score (0–3) | Finding |
|---|---|---|
| Coupling & Cohesion | 3 | Self-contained; the generator writes beside itself; the only outside load is the OS palette stylesheet, optional (fallbacks in `shared/calc.css`). |
| Boundary Integrity | 3 | No third-party libraries, no external APIs, no payloads. |
| Duplication Control | 2 | One shell (`shared/calc.css`, `@layer calc`) carries the look and layout of all 123 pages — inline CSS fell from 9,367 to 959 declarations, what remains is each page's exceptions; one `shared/rf.js` for the mismatch and level families and c. The 114 hand pages still each carry their own control/draw JavaScript. |
| Testing & Contracts | 3 | `npm test`: index check, `rf.test.mjs` (known values for every shared relation), `pages.test.mjs` (every page on the shell; all 123 run in headless Chrome without an error or a NaN KPI; known answers). It found and fixed 9 pages that threw on load. |
| Change management | 3 | `index.html` generated from `catalog.json` (`tools/build_index.py --check` fails on an unfiled page); `display.json` carries `id`/`group`/`app`/`tech`; `package.json` 1.1.0. |
Score key: 3 meets the standard · 2 minor gaps · 1 significant gaps · 0 absent / violated.

## Findings
1. **Good.** No network, no install, no cross-repo reference; the wiki documents the remaining gap accurately.
2. **Per-page JavaScript.** Only the nine generated pages run on `Calc.mount`; the 114 hand pages keep their own control and drawing code (they share the shell's look, `RF.*` and the error banner). Folding them into the generator's data table is open-ended work, not an audit gap the shell leaves.

The first pass's findings 1–6 (template drift, copied math, private palette, hand-kept index, orphan notes, manifest shape) were delivered — see [🌍Publishing/DELIVERY.md](../%F0%9F%8C%8DPublishing/DELIVERY.md).
