# Neutron At Scale And Starship Comparison: Reference Tables

Numerical tables supporting [conclusion.md](conclusion.md) (lead case on 2026 dollars). They come from a calculation script (428/428 internal consistency checks passing) and research not yet in this repository; the inputs are named under Table 4a and in the conclusion's [Source Snapshot](conclusion.md#source-snapshot). Every steady rate (`25` to `300` launches/year) is evaluated after ten years at that rate, in no specific calendar year.

**Lead-case basis:**
1. Salaried launch crew sits inside the annual launch organization (`$200M/yr` on one pad, `+$35M/yr` per additional pad), not charged per flight.
2. Third-party liability insurance is stated outside per-flight totals (`$0.40M`, `$0.10M`, and `$0.03M` per launch at 25, 100, and 300/yr per `$10M/yr` of fleet cover).
3. Starship comparisons apply one matched booster refurbishment share on both rockets (`6.7%` of booster build per flight; the ideally reusable pair, none), with Starship ground operations shown at `$3M` (Falcon 9), `$6M`, and `$10M`.

---

## 1a. Stage 2 Cost By Year At Each Held Rate (Share Of `$11.48M` Start)

| Rate Held / Year | Year 1 | Year 2 | Year 3 | Year 5 | Year 10 | Year 10 (Factory In Step) |
|---|---:|---:|---:|---:|---:|---:|
| 25 | `$10.38M` (90%) | `$9.84M` (86%) | `$9.50M` (83%) | `$9.06M` (79%) | `$8.47M` (74%) | `$8.47M` |
| 50 | `$8.69M` (76%) | `$8.10M` (71%) | `$7.75M` (68%) | `$7.32M` (64%) | `$6.77M` (59%) | `$7.92M` |
| 100 | `$7.53M` (66%) | `$6.93M` (60%) | `$6.60M` (57%) | `$6.19M` (54%) | `$5.70M` (50%) | `$7.42M` |
| 200 | `$6.64M` (58%) | `$6.08M` (53%) | `$5.77M` (50%) | `$5.41M` (47%) | `$4.97M` (43%) | `$6.97M` |
| 300 | `$6.21M` (54%) | `$5.68M` (49%) | `$5.39M` (47%) | `$5.05M` (44%) | `$4.63M` (40%) | `$6.74M` |

At the applications' FY2036 state (`90/yr`, `301` cumulative Stage 2s built): **`$6.66M`** (`58%` of start; `$8.31M` if the factory grows in step).

## 1b. Stage 2 Cost Components At Year 10

| Launches / Year | Volume Parts (Flat) | Conversion Work (Learns) | Factory Fixed / Stage (Spreads) | Total Stage 2 | Share Of Launch (Tooling Out To In) |
|---|---:|---:|---:|---:|---:|
| Start (stage 20, on a 25/yr line; before the ten years) | `$1.50M` | `$7.68M` | `$2.30M` | `$11.48M` | |
| 25 | `$1.50M` | `$4.67M` | `$2.30M` | `$8.47M` | 50% to 45% |
| 50 | `$1.50M` | `$4.12M` | `$1.15M` | `$6.77M` | 55% to 52% |
| 100 | `$1.50M` | `$3.62M` | `$0.57M` | `$5.70M` | 57% to 55% |
| 200 | `$1.50M` | `$3.18M` | `$0.29M` | `$4.97M` | 58% to 56% |
| 300 | `$1.50M` | `$2.94M` | `$0.19M` | `$4.63M` | 57% to 56% |
| FY2036 state | `$1.50M` | `$4.52M` | `$0.64M` | `$6.66M` | 60% to 57% |

---

## 4a. Full Internal Launch Cost At Year 10 (Lead Case And Corners)

| Launches / Year | Stage 2 | Stage 1 | Launch Org (Tooling Out To In) | Propellant + FAA | Lead Launch Cost (Out To In) | Low Corner | High Corner |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25 | `$8.47M` | `$2.00M` | `$6.20M` to `$8.00M` | `$0.33M` | `$17.00M` to `$18.80M` | `$10.03M` to `$11.23M` | `$25.31M` to `$27.71M` |
| 50 | `$6.77M` | `$2.00M` | `$3.10M` to `$4.00M` | `$0.33M` | `$12.20M` to `$13.10M` | `$6.62M` to `$7.22M` | `$20.83M` to `$22.03M` |
| 100 | `$5.70M` | `$2.00M` | `$1.90M` to `$2.35M` | `$0.33M` | `$9.93M` to `$10.38M` | `$4.77M` to `$5.07M` | `$18.99M` to `$19.59M` |
| 200 | `$4.97M` | `$2.00M` | `$1.30M` to `$1.52M` | `$0.33M` | `$8.60M` to `$8.82M` | `$3.72M` to `$3.87M` | `$18.46M` to `$19.06M` |
| 300 | `$4.63M` | `$2.00M` | `$1.10M` to `$1.25M` | `$0.33M` | `$8.06M` to `$8.21M` | `$3.31M` to `$3.41M` | `$18.41M` to `$19.01M` |
| FY2036 state | `$6.66M` | `$2.00M` | `$2.11M` to `$2.61M` | `$0.33M` | `$11.10M` to `$11.60M` | `$5.64M` to `$5.98M` | `$19.43M` to `$20.10M` |

**The inputs, by case.** Each corner is a selected scenario, never every input at its end.

| Input | Low Corner | Lead Case | High Corner |
|---|---:|---:|---:|
| Stage 2 start | `$9.84M` | `$11.48M` | `$13.12M` |
| Fall per doubling of stages built (learning and scale together, on Falcon 9's record) | 20% | 15% | 10% |
| Falcon 9's record, which splits that fall in two | 87.5 to 728 upper stages built, 26 to 165 launches a year | The same | The same |
| Learning alone, on the build and conversion work | 17.9% | 12.4% | 2.7% |
| Stage the start describes | 5th | 20th | 50th |
| Yearly rate the start holds at | 25 | 25 | 25 |
| Factory's fixed share of the start | 15.2% | 20% | 30% |
| Stage 2 factory's fixed cost | Flat | Flat | Grows in step with the rate |
| Stage 2 dry mass | 4 t | 5.7 t | 8 t |
| Volume parts | `$0.37M` | `$1.50M` | `$3.00M` |
| Least labor a mature stage needs | 0 hours | 0 hours | 20,000 hours at `$127.2` |
| Booster build | `$10.94M` | `$15.00M` | `$18.00M` |
| Flights per booster | 20 | 15 | 10 |
| Booster refurbishment per flight | `$0.30M` | `$1.00M` | `$1.50M` |
| Launch organization per year, crew included | `$140.00M` | `$200.00M` | `$280.00M` |
| Its tooling line, inside that total | `$30.00M` | `$45.00M` | `$60.00M` |
| How that total grows with the rate | Flat (its two pad rows are not used) | A step for each further pad | The larger of two: a step for each further pad, or the whole total (tooling line too) in step with launches past 100 a year |
| Launches per pad per year | 90 | 50 | 50 |
| Each further pad per year | `$25.00M` | `$35.00M` | `$45.00M` |
| Propellant per flight | `$0.30M` | `$0.30M` | `$0.30M` |
| FAA fee per flight | `$0.01M` | `$0.03M` | `$0.04M` |

### 4b. Internal Cost Per Kilogram By Payload Basis (Lead Case; Corners In Parentheses)

| Launches / Year | 13 t LEO Downrange (`NTR-001`) | ~9.5 t SSO Reusable (`NTR-005`) | 10.1 t Polar 500 km (`NTR-004`) | 12.5 t SSO Block Upgrade (`RLDC-PAYLOAD-SSO-UPGRADE`) |
|---|---:|---:|---:|---:|
| 25 (tooling out) | `$1,307` (`$772` to `$1,947`) | `$1,789` (`$1,056` to `$2,664`) | `$1,683` (`$993` to `$2,506`) | `$1,360` (`$803` to `$2,025`) |
| 25 (tooling in) | `$1,446` (`$864` to `$2,131`) | `$1,979` (`$1,182` to `$2,917`) | `$1,861` (`$1,112` to `$2,743`) | `$1,504` (`$899` to `$2,217`) |
| 100 (tooling out) | `$764` (`$367` to `$1,461`) | `$1,045` (`$502` to `$1,999`) | `$983` (`$472` to `$1,880`) | `$794` (`$381` to `$1,519`) |
| 100 (tooling in) | `$798` (`$390` to `$1,507`) | `$1,092` (`$533` to `$2,062`) | `$1,027` (`$502` to `$1,940`) | `$830` (`$405` to `$1,567`) |
| 300 (tooling out) | `$620` (`$255` to `$1,416`) | `$849` (`$349` to `$1,938`) | `$798` (`$328` to `$1,822`) | `$645` (`$265` to `$1,473`) |
| 300 (tooling in) | `$632` (`$262` to `$1,462`) | `$865` (`$359` to `$2,001`) | `$813` (`$338` to `$1,882`) | `$657` (`$273` to `$1,521`) |

---

## 5. Starship Comparison: Neutron Cost/kg Over Starship Cost/kg (100 Launches / Year)

**Orbit caveat:** Neutron's 13 t is reported at 500 km, 40 degrees (`NTR-001`). Starship's 100 t quote carries no stated orbit (flights to date: ~50 t to 260 to 270 km). Both sides omit FAA fees and insurance; both boosters use Neutron's `6.7%` refurbishment share, except in the idealized pair, which charges none.

| Comparison Pair | Vehicles Compared | Starship Ops `$3M` | Starship Ops `$6M` | Starship Ops `$10M` |
|---|---|---:|---:|---:|
| Idealized with idealized | Idealized reusable Neutron; idealized Starship (20 flights, no tax, 133.4 t) | 3.04x to 3.47x | 2.39x to 2.72x | 1.85x to 2.11x |
| Expended with expended (133.4 t) | Neutron as designed; Starship ship expended, booster realistic | 2.97x to 3.10x | 2.73x to 2.85x | 2.46x to 2.58x |
| **Realistic with realistic (as designed)** | **Neutron as designed; realistic Starship (ship 10 flights, 100 t)** | **4.22x to 4.41x** | **3.62x to 3.78x** | **3.04x to 3.18x** |
| Realistic with realistic (both upper stages reused) | Unflown reusable Neutron S2 (10 flights); realistic Starship | 2.49x to 6.21x | 2.14x to 5.32x | 1.80x to 4.47x |

### 5a. Central Realistic Pair Sensitivities (Starship Ops `$3M`)

| Variation | Neutron / Starship Cost/kg |
|---|---:|
| Lead matched refurbishment (`6.7%` on both boosters) | 4.22x to 4.41x |
| Equal booster lives (both 15 flights) | 3.96x to 4.14x |
| Equal booster lives (both 20 flights) | 4.11x to 4.30x |
| Both boosters refurbished at 2% of build | 4.79x to 5.03x |
| Starship payload at 90 t (payload only, no orbit equalization) | 3.80x to 3.97x |
| Starship payload at 50 t (roughly what has flown) | 2.11x to 2.21x |
| Not like for like: realistic Neutron over idealized Starship ("10x headline") | 9.31x to 9.74x |

### 5b. Logarithmic Decomposition Of The Realistic Gap (Lead Case, `$3M` Ops)

| Decomposition Ordering | Size Share (With Orbit And Cost Basis) | Upper-Stage Reuse Share | Booster Share |
|---|---:|---:|---:|
| Stated order (tooling out to in) | 77% to 84% | 13% to 8% | 9% |
| Size first (tooling out to in) | 76% to 78% | 14% | 9% |

The size share holds everything the pair does not hold equal (the orbit, the cost basis) beside the vehicles' size, and it leans on the borrowed `$3M` of Starship ground operations.

---

## 6. Standalone Launch Reading At `$70.0M` Base Price (`ELE-064`, Demand Assumed)

| Launches / Year (Out To In) | Internal Cost / Launch | Margin On The Launch Cost Alone, At `$70M` | Annual Revenue (All Sold) | Annual Profit On The Launch Cost Alone (All Sold) |
|---|---:|---:|---:|---:|
| 25 | `$17.00M` to `$18.80M` | 75.7% to 73.1% | `$1.75B` | `$1.33B` to `$1.28B` |
| 50 | `$12.20M` to `$13.10M` | 82.6% to 81.3% | `$3.50B` | `$2.89B` to `$2.85B` |
| 100 | `$9.93M` to `$10.38M` | 85.8% to 85.2% | `$7.00B` | `$6.01B` to `$5.96B` |
| 200 | `$8.60M` to `$8.82M` | 87.7% to 87.4% | `$14.00B` | `$12.28B` to `$12.24B` |
| 300 | `$8.06M` to `$8.21M` | 88.5% to 88.3% | `$21.00B` | `$18.58B` to `$18.54B` |

Profit here is revenue less the launch cost alone, and the margin is that profit over revenue. The launch cost holds the factory's overhead and the launch organization; nothing is charged separately for corporate overhead, R&D or liability cover.

---

## 7. FY2036 Orbital AI Data Center Cross-Check (90 Launches, 1 Node / Launch)

| Launch Cost Per Node | Launch Share Of Node | Orbit / Ground (5 Years) | Margin At The Base Case's Price (1.5 Times The Higher Cost) |
|---|---:|---:|---:|
| Low corner (`$5.64M` to `$5.98M`) | 9.5% to 10.0% | 0.92x | 38.9% to 38.5% |
| **This study (`$11.10M` to `$11.60M`)** | **17.1% to 17.7%** | **1.00x to 1.01x** | **33.3%** |
| Promoted model (`$11.396M`) | 17.5% | 1.01x | 33.3% |
| High corner (`$19.43M` to `$20.10M`) | 26.5% to 27.2% | 1.13x to 1.14x | 33.3% |

At `$0` launch cost, a 2036 node would read `0.83x` the ground, and its margin 44.7%. The two sides are level at a launch of `$11.03M`. The table reads the data center's promoted files of 2026-12-29: a node costs `$53.82M` to build and to fly for five years before its launch, and the ground pays `$64.85M` over five years for the same work.

## 8. FY2036 Communications Cross-Check (4,288 Living Satellites, 16 / Launch)

| Launch Cost | Launch Share Of Fleet Cost | Product Case Margin | Small Terminal Alone | Mounted Terminal Alone | Phone Class Alone |
|---|---:|---:|---:|---:|---:|
| Low corner (`$5.64M` to `$5.98M`) | 26.1% to 27.2% | 88.5% to 88.3% | 51.0% to 50.2% | 29.6% to 28.5% | 61.5% to 60.9% |
| **This study (`$11.10M` to `$11.60M`)** | **41.0% to 42.0%** | **85.6% to 85.4%** | **38.6% to 37.5%** | **11.8% to 10.2%** | **51.8% to 50.9%** |
| Promoted model settled (`$13.00M`) | 44.8% | 84.6% | 34.3% | 5.6% | 48.4% |
| High corner (`$19.43M` to `$20.10M`) | 54.8% to 55.7% | 81.2% to 80.8% | 19.8% to 18.3% | -15.3% to -17.5% | 37.0% to 35.8% |

## 9. Vehicle Size Against Internal Cost Per Kilogram (Each Orbit And Basis Named)

| Vehicle, Launches / Year | Payload To LEO (Reuse Mode; Orbit) | Internal Cost / kg | Basis / Reference |
|---|---|---:|---|
| Electron, 24 (today) | 265 to 276 kg (expendable; 500 km, 45 deg) | `$17,743` to `$18,513` | `electron/tables.md` (`ELE-107`) |
| Electron, 400 (10 yrs held) | 265 to 276 kg (expendable; 500 km, 45 deg) | `$6,337` to `$6,612` | `electron/tables.md` (`ELE-107`) |
| Neutron, 25 (10 yrs held) | 13 t LEO (booster downrange; 500 km, 40 deg, `NTR-001`) | `$1,307` to `$1,446` | Table 4b (tooling out to in) |
| Neutron, 300 (10 yrs held) | 13 t LEO (booster downrange; 500 km, 40 deg, `NTR-001`) | `$620` to `$632` | Table 4b (tooling out to in) |
| Falcon 9, 165 (2025 count) | 17.5 t (booster reused; orbit unstated) | `$785` (`$629` on `$11M`) | Marginal analyst estimates (`$13.74M` / `$11M`) |
| Starship, realistic, 100 | 100 t quoted (ship 10 flights, booster 20; orbit unstated) | `$180` | Outside design benchmark (`$3M` ops) |
| Starship, idealized, 100 | 133.4 t (no reuse tax; every stage 20 flights) | `$82` | Theoretical zero-refurb benchmark |
| Starship, as flown in 2026 | ~50 t (whole stack expended; ~260 to 270 km) | `$1,928` | `$96.4M` flight estimate on ~50 t |
