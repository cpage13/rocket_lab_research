# Electron at 24 to 400 launches a year: the tables

The tables the conclusion (`electron/conclusion.md`) picks from, on the investor's settings of 2026-12-08: the cost of building a rocket falls 15% with each doubling of rockets built, the rate Electron's record gives read together with today's $39M a year of fixed costs (the pool); the hardware of one rocket never costs less than a $1.5M floor; the pool grows to $100M a year at 200 and 400 launches a year; each launch rate is held for ten years (the 24 row is today); and R&D and overhead are charged by rule R3, the middle of document 05's five: Electron's share of Rocket Lab's overhead by revenue, plus Rocket Lab's R&D from before Neutron, in 2026 dollars, $80.5M a year. Below 200 a year the study places the pool by its own rule: today's $39M up to 52 launches a year, then a straight line to $100M at 200 a year, so the 100-a-year row carries $58.8M (M13 § 3); the line under table 5 gives that row on the whole $100M. Payload: 200 kg to a 500 km SSO; to LEO, 265 to 276 kg, a 500 km orbit at 45 degrees, the inclination of the Bandwagon rideshare its price is set against (M13 § 1; launched due east from Mahia, at about 39 degrees, the same height takes 270 to 282 kg). Rideshare: SpaceX's $7,000 a kilogram in 2026 on both routes (Transporter to SSO; Bandwagon to the 45-degree LEO, on one source; `research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md`). Tables 1 to 4 keep today's 43.7% margin on the launch cost, so the price falls with the cost; table 5 holds today's $8.7M price, so the margin rises. Tables 7 to 9 are the other tables the conclusion and the repository's front page show, printed by the same script.

Sources: cost, price and price per kilogram are M13's rows for the investor's pair, 15% with $39M ("$39M, 15%"; `electron/measurements/tier_arithmetic_w2_12_08.txt`, § 4 and § 6.1); the payloads are M13 § 1's; the margins with R&D and overhead are M13 § 9's rule R3 (S2 § 1's table; `research/rocket_lab/electron/scale/synthesis/wave_2_synthesis.md`); cells marked [DERIVED] are arithmetic on those, named in each table's heading. Tables 1 to 9 and the line under table 5 are rebuilt by a script that reads M13's output and checks it (M14, `electron/measurements/tables_12_08.py`, writing `electron/measurements/tables_12_08.txt`; run `python3 -I -B <script>`; it stops with an error if a check fails): 49 checks, 0 failed, and its rows match these line for line. Each number's claim is a row of the source ledger, `research/SOURCE_INDEX.md` (tables 1 to 5 and the lines under them: `ELE-104`, `ELE-105`, `ELE-107` to `ELE-110`, `ELE-112`, `ELE-114` and `ELE-116`; table 6: `ELE-073` and `ELE-074`; tables 7 to 9: `ELE-102` to `ELE-104`, `ELE-108`, `ELE-113` and `ELE-119`); the rows carry the corrections a separate check made on 2026-12-08, before the study moved into the repository.

## 1. Cost and price a launch (price at today's 43.7% margin)

| Launches a year | Cost | Price |
|---|---|---|
| 24 (today) | $4.90M | $8.70M |
| 100 | $2.45M | $4.36M |
| 200 | $2.10M | $3.74M |
| 400 | $1.75M | $3.11M |

## 2. Cost per kilogram [DERIVED: cost divided by the payload]

| Launches a year | To a 500 km LEO at Bandwagon's 45 degrees (265 to 276 kg) | To SSO (200 kg) |
|---|---|---|
| 24 (today) | $17,743 to $18,513 | $24,500 |
| 100 | $8,872 to $9,256 | $12,250 |
| 200 | $7,604 to $7,934 | $10,500 |
| 400 | $6,337 to $6,612 | $8,750 |

## 3. Price per kilogram at today's margin, both orbits (M13 § 6.1)

| Launches a year | To a 500 km LEO at Bandwagon's 45 degrees (265 to 276 kg) | To SSO (200 kg) |
|---|---|---|
| 24 (today) | $31,503 to $32,870 | $43,500 |
| 100 | $15,780 to $16,464 | $21,789 |
| 200 | $13,527 to $14,114 | $18,678 |
| 400 | $11,251 to $11,739 | $15,536 |

## 4. Times SpaceX's rideshare price, at today's margin [DERIVED: price per kilogram divided by $7,000]

| Launches a year | To a 500 km LEO at Bandwagon's 45 degrees (265 to 276 kg), against Bandwagon | To SSO, against Transporter |
|---|---|---|
| 24 (today) | 4.50 to 4.70 | 6.21 |
| 100 | 2.25 to 2.35 | 3.11 |
| 200 | 1.93 to 2.02 | 2.67 |
| 400 | 1.61 to 1.68 | 2.22 |

SSO's penalty [DERIVED]: 200 kg against 265 to 276 kg is 24% to 28% less payload, so SSO's price per kilogram is 1.32 to 1.38 times LEO's at every rate. It is the orbit's, not the pad's: Electron flies SSO from Mahia directly, with no detour (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`).

## 5. The margin if the price is held at $8.7M

| Launches a year | With R&D and overhead (rule R3, in 2026 dollars; M13 § 9) | On Rocket Lab's launch cost (M13 § 6.1) |
|---|---|---|
| 24 (today) | 5.1% | 43.7% |
| 100 | 62.5% | 71.8% |
| 200 | 71.2% | 75.8% |
| 400 | 77.6% | 79.9% |

At 100 a year on the whole $100M pool (the rule gives $58.8M; M13 § 3), after 10 years: cost $2.87M, price $5.09M; $25,448/kg to SSO (3.64 times rideshare) and $18,430 to $19,229/kg to the 45-degree LEO (2.63 to 2.75 times); with the price held, 67.1% on launch cost and 57.8% with R&D and overhead (rule R3, in 2026 dollars).

## 6. Beside the investor's earlier analysis

His tiers, from his earlier analysis (made with another agent on 2026-12-08, unverified, and kept with the study's working records, not published here; its § 4), against the study's, with 400 a year standing for his 200-to-400 tier; the column "His earlier analysis" is that analysis (`ELE-073`, `ELE-074`):

| | His earlier analysis | This study |
|---|---|---|
| Cost a launch, 100 a year | $2.5M to $2.7M | $2.45M |
| Cost a launch, 400 a year | $1.0M to $1.5M | $1.75M |
| Price per kg to SSO, 400 a year | $12,500 (39% margin) | $15,536 (43.7%) |
| Price per kg to LEO, 400 a year | $8,300 (on 300 kg) | $11,251 to $11,739 (on 265 to 276 kg, at Bandwagon's 45 degrees) |

The gap at 400 a year: his $1.0M to $1.5M is the whole cost, where the study's $1.75M is a $1.5M hardware floor plus $0.25M a launch of fixed costs; Wright's law alone would take the hardware to $1.37M, under the floor (M13 § 4).

## 7. Cost a launch and price per kilogram, both orbits, at today's margin

The repository's front page (`README.md`) shows this table: tables 1 and 3 side by side (`ELE-104`, `ELE-108`).

| Launches a year | Cost a launch | Price per kg to LEO, today's margin | Price per kg to SSO, today's margin |
|---|---|---|---|
| 24 (today) | $4.90M | $31,503 to $32,870 | $43,500 |
| 100 | $2.45M | $15,780 to $16,464 | $21,789 |
| 200 | $2.10M | $13,527 to $14,114 | $18,678 |
| 400 | $1.75M | $11,251 to $11,739 | $15,536 |

## 8. A launch's cost, part by part

The hardware of one rocket and its share of the fixed costs (M13 § 4; together, the cost a launch of table 1, to the cent), and R&D and overhead a launch under rule R3 (M13 § 9), which sit outside Rocket Lab's cost a launch (`ELE-102`, `ELE-103`, `ELE-113`). The conclusion shows it under Why the Cost Falls.

| Launches a year | Hardware a launch | Fixed costs a launch | R&D and overhead a launch |
|---|---|---|---|
| 24 (today) | $3.28M | $1.62M | $3.36M |
| 100 | $1.87M | $0.59M | $0.81M |
| 200 | $1.60M | $0.50M | $0.40M |
| 400 | $1.50M (the floor) | $0.25M | $0.20M |

## 9. Revenue a year, with demand assumed

Electron's revenue a year after ten years at each rate, in billions of 2026 dollars: the launches a year times the price, held at $8.7M or with the savings passed on (M13 § 6.6; `ELE-119`). Demand is the investor's assumption, not a forecast.

| Launches a year | Revenue a year, price held at $8.7M | Revenue a year, savings passed on |
|---|---|---|
| 100 | $0.87B | $0.44B |
| 200 | $1.74B | $0.75B |
| 400 | $3.48B | $1.24B |
