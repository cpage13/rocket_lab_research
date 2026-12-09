# Electron at scale: the research

The evidence behind the Electron study, a feasibility study of Electron's own
launch prices, apart from the repository's two applications on Neutron.

## The question

With demand assumed, does Electron at about 100, then 200 to 400 launches a
year bring its price a kilogram down to SpaceX's rideshare price to the same
orbit, and does a market for dedicated Electron launches last? That is the
investor's hypothesis; his words, and the belief after each wave of research,
are in the thesis, `research/vision/electron_thesis.md`.

## Where the answer is

The study's verdict is its conclusion, `electron/conclusion.md`.

## What each folder holds

| Folder | What it holds |
|---|---|
| `economics/` | 01 and 05: Electron's revenue and cost a launch from Rocket Lab's filings (FY2020 to Q3 2026), its share of R&D and SG&A under each allocation rule, the fixed pool and its record |
| `cost_curve/` | 02 and 06: how fast Electron's cost falls with rockets built (Wright's law) and where it stops (the floor); what an Electron costs to build, bottom up |
| `pads_and_orbits/` | 03: what the pads, the fixed pool and a new pad cost and carry; what Electron lifts to each orbit |
| `cadence/` | 08: what 200 to 400 launches a year take: the licences, the sites, the factory lines and the engines |
| `market/` | 04, 07 and 09: SpaceX's rideshare and the other rides; launch prices in 2029 to 2035; whether a market for dedicated Electron launches lasts past 2028 |
| `synthesis/` | S1 and S2: what wave 1 and both waves add up to |
| `measurements/` | M1 to M12: the scripts, each with its output, and the two CSVs of Rocket Lab's reported launch record they read |

The documents cite each other by number (document 05, S2, M13 § 9). The tier
arithmetic (M13) and the tables script (M14) sit beside the conclusion, in
`electron/measurements/`; M13 reads M1's launch record from `measurements/`
here. Every file is catalogued in `research/LIBRARY.md` (Electron At Scale),
and the study's words are in its Glossary.

## The order to read

1. The thesis, `research/vision/electron_thesis.md`: the hypothesis and the
   belief after each wave.
2. The wave 2 synthesis, `synthesis/wave_2_synthesis.md`: what both waves add
   up to.
3. The documents behind any claim you want to check.

## How it was checked

Two lint passes read the research for contradictions, stale claims and broken
references, and their fixes are applied. Before the move into the repository,
a separate reviewer, one that wrote none of it, validated it: it re-checked at
its source every number the tables rest on and re-ran every script, M1 to M14,
and its corrections are applied. Those records stay local, in the study's
working folder, `.agent/other/feasibility_electron_scale/` (local).

## How to cite

Cite a hard number by its `ELE-*` claim ID in `research/SOURCE_INDEX.md`, or a
document by its path from the repo root and its section, for example
`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`,
§ 2.

## How to re-run a measurement

Each script uses the standard library only and writes its output beside
itself; a second run writes the same bytes. From the repo root, for example:

```sh
cd research/rocket_lab/electron/scale/measurements
python3 -I -B electron_launch_series_12_08.py
```

From the repo root, `uv run --project code pytest code/tests/test_electron_measurements.py -q`
re-runs all fourteen scripts and compares each output with the copy in the
repository.
