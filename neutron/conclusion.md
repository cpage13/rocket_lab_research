# Conclusion: Neutron's Second Stage Taken To Scale And Starship Comparison

> Supporting launch-economics study (version 2, 2026-12-21). Separate from the two modeled orbital markets ([Communications](../communications/conclusion.md) and [Orbital AI Data Center](../data_center/conclusion.md)). Every figure traces to [tables.md](tables.md), the promoted application models, or the repository's `NTR-*` / `ELE-*` source ledger ([research/SOURCE_INDEX.md](../research/SOURCE_INDEX.md)). No settled launch cost in the promoted JSON files changes here.

## The Core Question, Answered

Why would an expendable carbon-fiber-and-metal second stage cost millions of dollars?

**Not because of raw materials.** Metal, carbon fiber, and bought parts come to roughly **$0.5M to $2.5M** per Stage 2 at volume prices: about `$0.24M` to `$1.02M` for composite tanks, `$0.03M` to `$0.20M` for engine alloy, and `$0.22M` to `$1.30M` for bought ready-made parts (mostly study estimates; several unpriced items such as engine accessories, sensors, valves, and thermal protection push the true parts bill somewhat higher).

**What costs millions is conversion work and factory overhead.** Starting from an estimated **$11.48M** Stage 2 cost, the lead case sets volume parts at **$1.50M**, factory fixed overhead at **$2.30M** (20% share at 25 stages/year), and the remaining **$7.68M** as building, engine fabrication, integration, and test work (plus small-order premiums and unpriced hardware). Scale shrinks the conversion work through learning and spreads the factory overhead across more units, while volume parts stay flat. After ten years at 300 launches a year, Stage 2 falls to **$4.63M** (about 60% cheaper than where it starts), with `$1.50M` of that still parts.

## Verdict

**A leaning yes: Neutron gets substantially cheaper with cadence, and no artificial floor blocks it.**

- **Stage 2 alone:** falls from about **$11.5M** (`$11.48M`) to **$8.47M** after ten years at 25 launches/year, **$5.70M** at 100/year, and **$4.63M** at 300/year, staying above its `$1.50M` volume parts bill at every rate.
- **Full Neutron launch cost (internal):** with Stage 1 reuse and the launch organization added on top, a launch costs **$17.00M to $18.80M** at 25/year, **$9.93M to $10.38M** at 100/year, and **$8.06M to $8.21M** at 300/year (tooling line out to in). Spreading the launch organization (salaried crew, pads, range, and recovery) carries slightly more than half of the drop from 25 to 300/year, and Stage 2 carries the rest.
- **Beside Starship (at 100/year, matched booster refurbishment, no common orbit established):** a kilogram on Neutron costs **4.22x to 4.41x** as much as on Starship when each flies as designed (Starship ground operations borrowed at Falcon 9's `$3M`/flight), falling to **3.62x to 3.78x** if Starship ground operations cost `$6M`/flight and **3.04x to 3.18x** at `$10M`/flight. If both rockets were ideally reusable, the gap is **3.04x to 3.47x** (`$3M` ops) down to **1.85x to 2.11x** (`$10M` ops). Roughly **77% to 84%** of the realistic gap is pure vehicle size, not upper-stage reuse alone.
- **Effect on Rocket Lab's orbital businesses:** launch cost is a small swing for both the Orbital AI Data Center and the Communications Product Case (moving FY2036 margins by 10.3 and 7.7 percentage points from best corner to worst corner), while single-class communications sold without IoT are far more sensitive (25.7 to 47.0 points). Sold externally at Neutron's `$70M` base price with demand assumed, launches cover internal cost several times over, though no source counts that many external buyers.

**Confidence:** medium on the shape (Rocket Lab's own management points to facilities, headcount, and overhead rather than raw materials), low on the exact starting level (anchored to one March 2023 CFO disclosure before Neutron has flown).

## How To Read The Numbers

- **Internal costs, 2026 dollars:** Every cost figure is Rocket Lab's internal cost in 2026 dollars unless noted otherwise. Each steady launch rate is evaluated after ten years at that rate, in no specific calendar year.
- **Lead-case rulings:** Salaried launch crew sits inside the annual launch organization (spreading with cadence rather than charged per flight), third-party liability insurance is stated outside per-flight totals (self-insurance / fleet policy), and Starship comparisons use one matched booster refurbishment share on both rockets (`6.7%` of booster build per flight).
- **Tooling-line range:** Every full launch cost prints as a range (`tooling line out` to `tooling line in`) because `$45.00M/yr` of sustaining engineering, tooling, and facilities may already sit inside Stage 2's factory overhead. Showing both avoids double-counting without hiding the line.

---

## 1. Stage 2 Alone

**Stage 2 falls from `$11.48M` to `$8.47M` (25/yr), `$5.70M` (100/yr), and `$4.63M` (300/yr) after ten years. At every rate it ends above its `$1.50M` volume parts bill.**

The starting figure (`$11.48M`, midpoint of `$9.84M` to `$13.12M`) comes from Rocket Lab's March 2023 CFO statement placing total Neutron cost of goods at `$20M` to `$25M` with "close to half of that" in Stage 2, inflated to 2026 dollars and anchored at unit 20 on a 25-stage/year baseline line.

### What Learning And Scale Each Remove (Counted Once)

| One Stage 2 | Volume Parts (Flat) | Build & Conversion Work (Learns) | Factory Fixed Overhead / Stage (Spreads) |
|---|---:|---:|---:|
| Start (`$11.48M`) | `$1.50M` | `$7.68M` | `$2.30M` |
| Ten years at 25/yr (`$8.47M`) | `$1.50M` | `$4.67M` | `$2.30M` |
| Ten years at 100/yr (`$5.70M`) | `$1.50M` | `$3.62M` | `$0.57M` |
| Ten years at 300/yr (`$4.63M`) | `$1.50M` | `$2.94M` | `$0.19M` |

Source: [tables.md](tables.md), Tables 1a and 1b (lead case). Rows round to the cent.

- **At 25/yr, learning does all the work.** The factory runs at its starting rate, so factory overhead stays at `$2.30M`/stage while build work falls from `$7.68M` to `$4.67M`.
- **At 300/yr, both pull together.** Build work falls to `$2.94M` and the same `$57.4M/yr` factory spreads over 300 stages, cutting overhead per stage from `$2.30M` to `$0.19M`.
- **No double-counting:** Combined learning-and-rate evidence (Falcon 9's upper stage implies roughly 11.1% to 18.1% per doubling across analysts' estimates) is calibrated to a 15% combined slope, split cleanly into 12.4% pure conversion learning per doubling plus fixed factory spreading.

### Stage 2 Year By Year (Share Of `$11.48M` Start In Parentheses)

| Year At Held Rate | 25 Launches / Year | 100 Launches / Year | 300 Launches / Year |
|---|---:|---:|---:|
| Year 1 | `$10.38M` (90%) | `$7.53M` (66%) | `$6.21M` (54%) |
| Year 2 | `$9.84M` (86%) | `$6.93M` (60%) | `$5.68M` (49%) |
| Year 3 | `$9.50M` (83%) | `$6.60M` (57%) | `$5.39M` (47%) |
| Year 5 | `$9.06M` (79%) | `$6.19M` (54%) | `$5.05M` (44%) |
| Year 10 | `$8.47M` (74%) | `$5.70M` (50%) | `$4.63M` (40%) |

Source: [tables.md](tables.md), Table 1a.

An earlier draft capped Stage 2 at a borrowed `$6.58M` floor derived from Electron's cost per kilogram. That floor was removed because it priced no Neutron hardware and mixed in Electron launch work. In this model, Stage 2 trends asymptotically toward volume parts plus factory share (`$3.80M` at 25/yr, `$2.07M` at 100/yr, `$1.69M` at 300/yr given unlimited cumulative volume); reaching `$2.0M` requires rates above ~115/yr and far more than ten years of cumulative volume.

---

## 2. Stage 1 Reuse And Launch Operations On Top

**A complete Neutron launch costs `$17.00M` to `$18.80M` at 25/yr, `$9.93M` to `$10.38M` at 100/yr, and `$8.06M` to `$8.21M` at 300/yr.** Stage 1 reuse (`$1.00M` amortized build over 15 flights + `$1.00M` refurbishment) is already inside the first column and held flat on purpose because boosters are built in small batches.

| Cost Component Per Launch | 25 Launches / Year | 100 Launches / Year | 300 Launches / Year |
|---|---:|---:|---:|
| Stage 2 (from Section 1) | `$8.47M` | `$5.70M` | `$4.63M` |
| Stage 1: amortized build (15 flights) | `$1.00M` | `$1.00M` | `$1.00M` |
| Stage 1: booster refurbishment | `$1.00M` | `$1.00M` | `$1.00M` |
| Launch organization (crew, pads, range, recovery, tooling) | `$6.20M` to `$8.00M` | `$1.90M` to `$2.35M` | `$1.10M` to `$1.25M` |
| Propellant | `$0.30M` | `$0.30M` | `$0.30M` |
| FAA fee | `$0.03M` | `$0.03M` | `$0.03M` |
| **Total internal launch cost (tooling out to in)** | **`$17.00M` to `$18.80M`** | **`$9.93M` to `$10.38M`** | **`$8.06M` to `$8.21M`** |
| Stage 2 share of total launch cost | 50% to 45% | 57% to 55% | 57% to 56% |

Source: [tables.md](tables.md), Table 4a (lead case).

- **Launch organization scaling:** Modeled at `$200M/yr` with salaried crew included on one pad, plus `$35M/yr` per additional pad (`$375M/yr` on six pads at 300/yr). From 25 to 300/yr, total launch cost drops **52.6% to 56.3%**, with the launch organization accounting for 57% to 64% of the drop and Stage 2 accounting for 43% to 36%. If crew headcount scaled proportionally past 100/yr, the 300/yr launch cost would sit at `$8.80M` to `$8.95M`.
- **Third-party insurance:** Stated outside the per-flight table. Under 14 CFR 440, a launch operator can self-insure or carry a fleet policy; each `$10M/yr` of fleet liability cover adds `$0.40M`/launch at 25/yr, `$0.10M` at 100/yr, and `$0.03M` at 300/yr.

### Cross-Check At The Applications' FY2036 State (90/yr, 301 Cumulative Launches)

| FY2036 Launch Cost Comparison | Cost Per Launch |
|---|---:|
| Stage 2 (301 cumulative units, 90/yr) | `$6.66M` |
| Stage 1 (build amortization + refurbishment) | `$2.00M` |
| Launch organization (tooling line out to in) | `$2.11M` to `$2.61M` |
| Propellant and FAA fee | `$0.33M` |
| **This study's FY2036 launch cost** | **`$11.10M` to `$11.60M`** |
| Communications model settled internal cost (flat) | `$13.00M` |
| Data Center model settled internal cost (FY2036 rate) | `$13.904M` |

Source: [tables.md](tables.md), Tables 1b, 4a, 7, and 8. This study lands `$1.40M` to `$1.90M` below Communications' settled `$13.0M` and `$2.30M` to `$2.80M` below Data Center's `$13.904M`.

---

## 3. Starship, Strictly Like For Like

**Read first: no common orbit is established for the two payloads.** Neutron's 13 t LEO figure is reported at 500 km and 40 degrees (`NTR-001`). Starship's 100 t figure is a design quote with no orbit stated; flights to date have carried roughly 50 t to ~260 to 270 km, and no Starship upper stage has yet flown twice or flown a booster 20 times. Every Starship row below is a design-to-design comparison, and Starship is an outside benchmark only.

**At 100 launches a year, with both boosters given the same refurbishment share (6.7% of booster build per flight), a kilogram on Neutron costs 4.22x to 4.41x as much as on Starship as designed, or 3.04x to 3.47x if both rockets were ideally reusable (with Starship ground ops at Falcon 9's `$3M`/flight).**

| Neutron Cost/kg Divided By Starship Cost/kg (100 Launches / Year) | Starship Ground Ops `$3M` (Falcon 9) | Starship Ops `$6M` (No Source) | Starship Ops `$10M` (No Source) |
|---|---:|---:|---:|
| **Each as designed (Neutron S2 expended; Starship ship 10 flights)** | **4.22x to 4.41x** | **3.62x to 3.78x** | **3.04x to 3.18x** |
| Both upper stages expended (Starship 133.4 t untaxed) | 2.97x to 3.10x | 2.73x to 2.85x | 2.46x to 2.58x |
| **Both ideally reusable (every stage 20 flights, no reuse tax)** | **3.04x to 3.47x** | **2.39x to 2.72x** | **1.85x to 2.11x** |

Source: [tables.md](tables.md), Table 5 (tooling line out to in; FAA fee omitted on both sides).

In dollars per kilogram at 100 launches/year: Neutron as designed runs **`$761` to `$796`/kg** on 13 t, while a realistic Starship runs **`$180`/kg** on 100 t at `$3M` ops (`$210`/kg at `$6M`, `$250`/kg at `$10M`), and an idealized Starship runs **`$82`/kg** on 133.4 t.

- **Size drives most of the gap (77% to 84%).** In logarithmic decomposition, sheer rocket size (spreading fixed flight operations over roughly 8x to 10x the payload) explains **77% to 84%** of the realistic cost-per-kg gap (76% to 78% with size taken first). Upper-stage reuse accounts for most of the remainder, while matched booster refurbishment (`$4.69M`/flight on Starship's `$70.4M` booster vs. `$1.00M` on Neutron's `$15M` booster) narrows Starship's edge.
- **Equal booster lives and payload sensitivities (at `$3M` ops):** Setting both boosters to 15 flights gives **3.96x to 4.14x** (both at 20 flights: **4.11x to 4.30x**). At 90 t Starship payload the gap is **3.80x to 3.97x**; at 50 t (roughly what has flown) it is **2.11x to 2.21x**.
- **Why the popular "10x" headline is misleading:** Comparing a realistic Neutron to an idealized, zero-refurbishment Starship produces **9.31x to 9.74x** ([tables.md](tables.md), Table 5d). That mixes a real-world cost basis on one rocket with a frictionless theoretical paper design on the other.
- **Why `$/kg` is not the whole business:** For high-value orbital payloads such as AI compute nodes (where GPUs, solar, and radiators dominate node cost) or dedicated orbital deployments, launch cost per kg is a modest slice of system economics rather than the deciding factor.

---

## 4. What Launch Cost Does To Rocket Lab's Orbital Services

**No promoted model number moves here.** Testing this study's FY2036 launch cost (`$11.10M` to `$11.60M`) and its best-to-worst corners (`$5.64M` to `$20.10M`) against both promoted applications shows where launch cost matters and where it does not:

| FY2036 Margin By Business Line | On Settled Launch Cost | On This Study (`$11.10M` to `$11.60M`) | Best Corner To Worst (`$5.64M` to `$20.10M`) |
|---|---:|---:|---:|
| Orbital AI Data Center (price held flat) | 33.3% | 35.3% to 35.0% | 39.2% to 28.9% |
| Communications: Product Case (typical market) | 84.6% | 85.6% to 85.4% | 88.5% to 80.8% |
| Communications: Small terminal alone | 34.3% | 38.6% to 37.5% | 51.0% to 18.3% |
| Communications: Mounted terminal alone | 5.6% | 11.8% to 10.2% | 29.6% to -17.5% |
| Communications: Phone class alone | 48.4% | 51.8% to 50.9% | 61.5% to 35.8% |

Source: [tables.md](tables.md), Tables 7 and 8. Each communications engineering row sells the whole fleet to one class alone and never adds.

- **Data Center:** Launch is only **12.3% to 12.7%** of a node's 5-year build-and-launch cost on this study's launch cost (`14.9%` at settled `$13.904M`). Holding the 33.3% margin flat, orbit-to-ground cost moves from **1.28x** (settled) to **1.24x to 1.25x** (`1.17x` to `1.37x` across corners). Even at `$0` launch cost, the promoted baseline would still sit at **1.09x** ground, proving that cheaper launch alone does not close the data-center gap.
- **Communications:** Launch is **41.0% to 42.0%** of the fleet's annual cost (`44.8%` settled), yet only **6.9%** of Product Case revenue at `$13.0M`/launch. Product Case margin barely budges (`84.6%` to `85.4%-85.6%`).
- **Sold as standalone launches (demand assumed):** At Rocket Lab's `$70M` base Neutron price (`ELE-064`), implied launch margin runs **73.1% to 75.7%** at 25/yr (`$1.75B` rev), **85.2% to 85.8%** at 100/yr (`$7.00B` rev), and **88.3% to 88.5%** at 300/yr (`$21.00B` rev). No source establishes external demand at 100 to 300 launches a year; Rocket Lab's own orbital fleets are what realistically drive high cadence.

---

## 5. Sensitivity Corners, What It Hinges On, And The One Hedge

### Best Corner, Lead Case, And Worst Corner (Internal Launch Cost)

| Scenario (Tooling Line Out To In) | 25 Launches / Year | 100 Launches / Year | 300 Launches / Year |
|---|---:|---:|---:|
| Best corner | `$10.03M` to `$11.23M` | `$4.77M` to `$5.07M` | `$3.31M` to `$3.41M` |
| **Lead case** | **`$17.00M` to `$18.80M`** | **`$9.93M` to `$10.38M`** | **`$8.06M` to `$8.21M`** |
| Worst corner | `$25.31M` to `$27.71M` | `$18.99M` to `$19.59M` | `$18.41M` to `$19.01M` |

Source: [tables.md](tables.md), Table 4a corners. Best corner takes `$9.84M` Stage 2 start, 20% combined learning, 4 t dry mass, single factory, `$140M` launch organization, and 20 booster flights. Worst corner takes `$13.12M` start, 10% learning, 8 t mass, factory growing in step, `$280M` organization scaling past 100/yr, and 10 booster flights.

- **What moves the answer most:** At 25/yr, annual launch organization cost (`$140M` to `$280M`) swings a launch widest (`$14.60M` to `$20.20M`). At 300/yr, Stage 2's learning rate (10% to 20%: `$10.21M` to `$6.70M`) and whether one Stage 2 factory serves the whole rate (`$8.06M` vs. `$10.17M`) dominate. The parts bill (`$0.49M` to `$2.52M`) barely moves totals because it already sits inside the `$11.48M` start.
- **Key soft barriers and open unknowns:** Neutron has not flown yet (first flight no earlier than 2027); scaling Archimedes production from ~33 engines/year claimed in 2025 toward 435 to 570 engines/year at 300 launches/year; booster refurbishment cost in actual barge recovery; Rocket Lab's fixed vs. variable cost split; and Starship's actual operational orbit, payload, and ground operations cost.

### The One Hedge

Neutron has not flown, and every cost level in this study traces back to a single March 2023 remark about the whole vehicle. The directional shape is much firmer than the exact dollar level: volume materials are modest, while conversion labor, factory overhead, and launch-organization fixed costs drop steeply with cadence. The sensitivity corners (`$3.31M` to `$19.01M` at 300/year) show how wide the band stays until Rocket Lab flies Neutron and discloses real unit costs.
