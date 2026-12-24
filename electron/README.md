# Electron At Scale

If Rocket Lab scales Electron from 24 launches a year today to 100, 200, or 400 launches a year (with demand assumed), does its price per kilogram drop to SpaceX's rideshare price, and does dedicated demand last? This folder holds the study's verdict, its script-verified tables, and the two Python scripts behind every table.

- **Launch cost drops from $4.90M today to about $1.75M at 400 launches a year** (after ten years at that rate, in 2026 dollars, on the investor's settings), bringing full-rocket cost to LEO near SpaceX's 2026 $7,000 rideshare price, while price at today's 43.7% margin stays **1.6 to 1.7 times** rideshare to LEO and **2.2 times** to SSO.
- **Holding today's $8.7M price lifts full-cost margin from 5.1% to about 78%** (77.6%, with R&D and overhead charged), turning scale into margin rather than price cuts.
- **Apart from the applications:** No application flies on Electron. Both repository applications (Data Center and Communications) stay on Neutron, and Electron's numbers never add to either. Start with **[conclusion.md](conclusion.md)**, then **[tables.md](tables.md)**.

### Quick Links

- **The verdict and charts:** [conclusion.md](conclusion.md)
- **Every script-printed table:** [tables.md](tables.md)
- **The research wiki and thesis:** [research/rocket_lab/electron/scale/README.md](../research/rocket_lab/electron/scale/README.md) and [electron_thesis.md](../research/vision/electron_thesis.md)
- **The `ELE-*` source ledger:** [research/SOURCE_INDEX.md](../research/SOURCE_INDEX.md)
- **Re-running and testing the tables:** [commands below](#how-to-re-run-the-tables)

## How The Study Builds Its Tables

This study has no promoted JSON. Two deterministic scripts make its tables: M13 reads Rocket Lab's launch CSV, and M14 reads M13's output and prints the verified tables. A person reviews them into the conclusion by hand:

![Electron Study Flow: Launch Record to Verified Tables](charts/electron_pipeline.svg)

*[Open full-size chart](charts/electron_pipeline.svg)*

## What This Folder Holds

| Path | What it holds |
|---|---|
| [conclusion.md](conclusion.md) | Verdict and charts, prose reviewed by hand against the tables. Start here. |
| [tables.md](tables.md) | Script-printed tables: cost, price, price/kg, and held-price margin at 24 to 400/yr. |
| [tier_arithmetic_w2_12_08.py](measurements/tier_arithmetic_w2_12_08.py) | M13: tier arithmetic fitted on Electron's launch record (`tier_arithmetic_w2_12_08.txt`). |
| [tables_12_08.py](measurements/tables_12_08.py) | M14: reads M13 and prints every row of `tables.md` (`tables_12_08.txt`). |

- **M13 output:** [measurements/tier_arithmetic_w2_12_08.txt](measurements/tier_arithmetic_w2_12_08.txt) (full-cost margin under each allocation rule, cost, price, and price a kilogram at each launch rate).
- **M14 output:** [measurements/tables_12_08.txt](measurements/tables_12_08.txt) (exact table rows comparing Electron at 24, 100, 200, and 400 launches a year against SpaceX's rideshare price, and margin with today's price held).

## Where To Start And Where The Research Lives

Read the [conclusion](conclusion.md), then the [tables](tables.md). The settings the tables run on are the investor's, stated at the top of the tables page.

All underlying evidence lives in [research/rocket_lab/electron/scale/](../research/rocket_lab/electron/scale/), starting at its front page, [research/rocket_lab/electron/scale/README.md](../research/rocket_lab/electron/scale/README.md). The investor's hypothesis and belief after each wave live in the thesis, [research/vision/electron_thesis.md](../research/vision/electron_thesis.md), and every hard number the study rests on is an `ELE-*` claim in the source ledger, [research/SOURCE_INDEX.md](../research/SOURCE_INDEX.md).

## How To Re-Run The Tables

From the repo root, run M13 first (it reads M1's launch record, `research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv`), then M14 (it reads M13's output):

```sh
python3 -I -B electron/measurements/tier_arithmetic_w2_12_08.py
python3 -I -B electron/measurements/tables_12_08.py
```

Each writes its output beside itself with its checks at the end. If a check fails, it stops with an error and leaves its output as it was. Then `git status electron/` shows whether an output moved.

The automated test re-runs both scripts with the research's twelve, compares every output with the copy in the repository (and finds no output left without its script), checks that the table lines of `tables.md` are the rows M14 prints line for line and in order, and checks that every launch-rate row of the conclusion's tables and of the root README's Electron section is one of those rows:

```sh
uv run --project code pytest code/tests/test_electron_measurements.py -q
```
