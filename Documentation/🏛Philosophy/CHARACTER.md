# Character — ENGINEERING.RF-Calculators

← [Repo README](../../README.md)

## What it cares about

It cares that one relation is written once. "A relation two pages share lives here, not in either page" (`shared/rf.js`, header). It cares that a fault is seen: an error "is shown on the page (.calc-error) instead of leaving a KPI frozen on its last value" (`shared/calc.js`, header).

## Its voice

- "Speed of light in vacuum, m/s (exact, SI)." (`shared/rf.js`)
- "A page that exists but is filed nowhere fails --check (it would otherwise be invisible)" (`tools/build_index.py`)
- "Pure functions of numbers; no DOM."

## Odd choices and their reasons

- The plot is a dark scope screen in light theme also, because the traces use bright colours.
- The first generator wrote into a folder that no longer existed, "so the generator wrote into nothing". It now writes beside itself (`generate_calculators.py`).
- There are 114 hand-written pages and nine generated pages. Both use one shell.
