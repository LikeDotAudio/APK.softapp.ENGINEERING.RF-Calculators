# RF Engineering Calculators — operator manual

← [Repo README](../../README.md)

## Purpose

This set has 123 calculator pages for radio-frequency and broadcast engineering. The pages cover antennas, lines, matching, attenuators, radar, propagation and unit conversion.

## Before you start

- Use a current web browser.
- You do not need a server or a network.

## Start

1. Open `index.html`, or open **RF Engineering Calculators** from the OS Launch Pad.
2. Select a category.
3. Select a calculator card.

## The index

![The index page of the calculator suite](../%F0%9F%93%B8Shots/index.png)

Each card has the name of a calculator. Some cards have a **theory notes** link.

## A calculator

![The VSWR calculator at its default value](../%F0%9F%93%B8Shots/vswr-calculator.png)

The page has controls on the left, a plot on the right and the formula below. The result cells change when you change a value.

## Use a calculator

1. Move a slider, or type a number.
2. Read the result cells.
3. Read the formula below the plot.
4. Press F1 or the `?` button to see the inputs and outputs.
5. Select **Theory notes** to read the theory.

A typed value outside the range goes to the nearest limit.

## Add a page (maintainers)

1. Make the page in the repo folder.
2. Add its file name to a category in `catalog.json`.
3. Run `python3 tools/build_index.py`.
4. Run `npm test`.

CAUTION: Do not edit `index.html` by hand. The build writes it again.

## Troubleshooting

| Problem | Cause | Action |
|---|---|---|
| "This calculator hit an error" | A script fault (`script_error`) | Put the last value back in range, or reload. |
| The colours look plain | The OS palette is not available from disk | This is normal. |
| A new page is not on the index | It is not in `catalog.json` | Add it, then run the build. |
| `npm test` skips the page tests | No Chrome or Chromium | Set `CHROME` to the browser path. |

## Limits

- The results are ideal formulas. Measure the real part before you rely on it.
- The page saves nothing.
- The formula tests cover the shared relations and the default values. They do not cover each formula of each page.
