# Electron at scale

The Electron study's verdict, its tables and the two scripts that make the
tables. The study asks whether Electron, at about 100 and then 200 to 400
launches a year with demand assumed, brings its price a kilogram down to
SpaceX's rideshare price, and whether a market for dedicated Electron launches
lasts. No application flies on Electron: the repository's two applications
stay on Neutron.

## What this folder holds

| Path | What it holds |
|---|---|
| [conclusion.md](conclusion.md) | the verdict, prose reviewed by hand against the tables |
| [tables.md](tables.md) | the tables the conclusion picks from: cost, price and price a kilogram at 24, 100, 200 and 400 launches a year against SpaceX's rideshare price, and the margin with today's price held |
| [measurements/tier_arithmetic_w2_12_08.py](measurements/tier_arithmetic_w2_12_08.py) | M13, the tier arithmetic: Electron's cost, price and price a kilogram at each launch rate, fitted on its own launch record, with the full-cost margin under each allocation rule; its output is [measurements/tier_arithmetic_w2_12_08.txt](measurements/tier_arithmetic_w2_12_08.txt) |
| [measurements/tables_12_08.py](measurements/tables_12_08.py) | M14, the tables script: reads M13's output and prints the rows of `tables.md`; its output is [measurements/tables_12_08.txt](measurements/tables_12_08.txt) |

## Where to start

Read the [conclusion](conclusion.md), then the [tables](tables.md). The
settings the tables run on are the investor's, stated at the top of the tables
page.

## Where the research is

The evidence is in
[research/rocket_lab/electron/scale/](../research/rocket_lab/electron/scale/);
start at its front page,
[research/rocket_lab/electron/scale/README.md](../research/rocket_lab/electron/scale/README.md).
The investor's hypothesis and the belief after each wave are in the thesis,
[research/vision/electron_thesis.md](../research/vision/electron_thesis.md),
and every hard number the study rests on is an `ELE-*` claim in the source
ledger, [research/SOURCE_INDEX.md](../research/SOURCE_INDEX.md).

## How to re-run the tables

From the repo root, M13 first (it reads M1's launch record,
`research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv`),
then M14 (it reads M13's output):

```sh
python3 -I -B electron/measurements/tier_arithmetic_w2_12_08.py
python3 -I -B electron/measurements/tables_12_08.py
```

Each writes its output beside itself, its checks at the end; if a check
fails, it stops with an error and leaves its output as it was. Then
`git status electron/` shows whether an output moved. The test re-runs both
scripts with the research's twelve, compares every output with the copy in the
repository (and finds no output left without its script), checks that the
table lines of `tables.md` are the rows M14 prints, line for line and in its
order, and checks that every launch-rate row of the conclusion's tables and of
the README's Electron section is one of those rows:

```sh
uv run --project code pytest code/tests/test_electron_measurements.py -q
```
