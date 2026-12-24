# Orbital AI Data Center: Conclusion

Building a data center in space sounds like science fiction until you look at where the money actually goes. Nearly half the five-year cost of an orbital AI node is the **GPUs themselves**, the exact same chips you have to buy on Earth, while launching the node on Neutron is a modest slice of the bill.

Instead of fighting years of land, water, permitting, and grid-queue bottlenecks site by site, Rocket Lab can build standardized compute nodes on an assembly line and launch them on a repeating cadence. By 2036, that fleet reaches **$7.4B a year in revenue** and **$2.5B in annual profit**, landing within **1.28x** of ground cost before any space-native design iteration.

## The Bottom Line (FY2036 Promoted Baseline)

| Metric (FY2036, Promoted Default) | Figure | What It Means |
|---|---:|---|
| **Living fleet annual revenue** | **$7.42B / yr** | 268 active orbital nodes (~200 MW); ~12x Rocket Lab FY2025 revenue (`$602M`) |
| **Living fleet annual profit** | **$2.47B / yr** | Flat **33.3% margin** (`1.5x` modeled 5-year build-and-launch cost) |
| **2036 single-cohort earnings** | **$2.52B / yr** (`$840M` profit) | 90 new nodes deployed in 2036 (`67.7 MW`), earning every year for 5 years |
| **Orbital vs. ground 5-year cost** | **1.28x** (`$8.40B` vs. `$6.56B`) | ~28% token premium at equal margin (**0.91x** at full AI-1 spec) |
| **Compute share of node cost** | **45.5%** (`$42.4M` of `$93.3M`) | Exact wash with Earth; launch is only **14.9%** (`$13.9M`/node) |
| **2040 extrapolation (same dials)** | **$17.7B / yr** (`$5.9B` profit) | 591 living nodes (~448 MW) at 139 launches/yr (`RLDC-FORWARD-WINDOW-2040`) |

*Scope note: this is a bounded feasibility model built from source-linked assumptions, not a forecast or DCF. Modeled 5-year costs cover build and launch; orbital operations beyond build and launch, insurance, financing, taxes, and customer ground integration sit outside the baseline and are stated explicitly.*

![Living Fleet Annual Revenue vs. Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

### Quick Links

- **This page:** [Where the cost sits (compute vs. launch)](#where-the-cost-sits-compute-dominates-launch-does-not) | [Space vs. ground and the four levers](#space-vs-ground-and-the-four-cost-levers) | [Why Rocket Lab's machine matters](#why-rocket-labs-machine-matters) | [The build-out ramp (2027 to 2036)](#the-plan-by-date-the-build-out-year-by-year) | [How the model works & core assumptions](#the-engine-how-the-numbers-are-built) | [Why customers pay for orbit](#the-upside-not-priced-why-a-customer-might-care) | [Conservative fallback (<2x)](#the-one-hedge-the-conservative-exception) | [Source Snapshot](#source-snapshot)
- **Companions and sources:** [The structural case (the pitch)](structural_case.md) | [The AI-1 comparison (0.91x bracket)](ai1_comparison.md) | [Assumptions ledger](assumptions.md) | [Space promoted JSON](models/space/default.json) | [Ground promoted JSON](models/ground/default.json)

---

## Where The Cost Sits: Compute Dominates, Launch Does Not

The single most important table in the model is where the **$93.3M per-node cost** (`$8.40B` across all 90 nodes deployed in 2036) actually goes:

| 2036 Build & Launch Line | Per Node (5-Yr) | 2036 Cohort (90 Nodes) | Share Of Orbital Cost |
|---|---:|---:|---:|
| **Compute (GPU packages)** | **$42.4M** | **$3.82B** | **45.5%** |
| Solar arrays (`$20k/kW` dial) | $15.1M | $1.35B | 16.1% |
| Radiators (`$20k/kW` dial) | $15.1M | $1.35B | 16.1% |
| Neutron launch (cadence-indexed) | $13.9M | $1.25B | 14.9% |
| Spacecraft bus | $6.9M | $0.62B | 7.4% |
| **Total 5-year build & launch** | **$93.3M** | **$8.40B** | **100.0%** |

*Source: `data_center/models/space/default.json` (`physical.years."2036".cost_breakdown`; individual lines round to the nearest `$0.01B`, summing to `$8.397B` exact).*

![2036 Cohort Five-Year Build & Launch Cost Share ($8.40B, 90 Nodes)](charts/dc_node_cost_shares.svg)

*[Open full-size chart](charts/dc_node_cost_shares.svg)*

That is the split you want to see in an orbital business: **the payload (GPUs) is the biggest line item**, not dead-weight structure or launch. Halving Neutron's launch cost barely moves the needle because launch is only 15% of the five-year bill.

---

## Space vs. Ground And The Four Cost Levers

Comparing the exact same 2036 cohort (**90 nodes, 5,940 GPU packages, 67.7 MW** over five years) in orbit vs. on Earth exposes where the **$1.84B gap (`1.28x`)** comes from:

| Five-Year Cost Bucket (Same 2036 Cohort) | Ground Equivalent | Orbital Build & Launch | Orbit Minus Ground |
|---|---:|---:|---:|
| **Compute (5,940 GPU packages)** | $3.82B | $3.82B | **$0.00B** (exact wash) |
| **Platform / bus vs. ground facility & racks** | $1.69B | $0.62B | **-$1.08B** (cheaper in orbit) |
| **Power & thermal vs. ground energy, cooling & ops** | $1.05B | $2.71B | **+$1.66B** (solar + radiator capex) |
| **Neutron launch** | $0.00B | $1.25B | **+$1.25B** (orbital-only) |
| **Total five-year cohort cost** | **$6.56B** | **$8.40B** | **+$1.84B (1.28x ground)** |

*Source: `data_center/models/ground/default.json` (`comparison.component_deltas`); differences are taken before rounding. The ground reference is a rough cost screen, not a site-specific quote, and the default never claims ground parity: it reads `1.28x` (`RLDC-GROUND-ORBIT-RATIO-2036`), a ~28% token premium at equal margin (`RLDC-ORBITAL-TOKEN-PREMIUM-2036`), while only the labeled AI-1-equivalent bracket reads below ground (`0.91x`, `RLDC-AI1-EQUIVALENT`).*

![Orbital-to-Ground Five-Year Cost Ratio Across Modeled Postures](charts/dc_ground_ratio_postures.svg)

*[Open full-size chart](charts/dc_ground_ratio_postures.svg)*

### Four Separate Levers Move The Gap

| Lever | Effect On Space vs. Ground | Status |
|---|---|---|
| **1. Halving Neutron launch cost** | Moves `1.28x` only to **1.18x** | Proves launch is not the main bottleneck |
| **2. Full AI-1 equivalence** | Drops `1.28x` to **0.91x (cheaper than ground)** | Separate bracket: pinned 2026 silicon + AI-1 lighter solar & bus ([ai1_comparison.md](ai1_comparison.md)) |
| **3. Seven-year service life** | Cuts annual price ~**30%** at equal margin: spreading the build over 7 yrs instead of 5 is 1 less 5/7, 28.6%. The `1.28x` itself does not move | Unmodeled pricing lever; the payload cost is a single-digit % of payload mass ([lifetime synthesis](../research/synthesis/orbital_lifetime_5v7yr_synthesis.md)) |
| **4. Conservative fallback dials** | Moves `1.28x` to **1.69x** (`$40k/kW`) or **1.92x** (old heavy radiator) | Separate sensitivities kept under **2x** ([The One Hedge](#the-one-hedge-the-conservative-exception)) |

---

## Why Rocket Lab's Machine Matters

The interesting business case is not "a data center in space" as a slogan. It is converting site-by-site ground construction (grid queues, permitting, water, local labor) into standardized manufacturing off an assembly line.

Rocket Lab is its own customer across almost the entire stack: integrate GPUs and networking on the ground, bolt them onto a Rocket Lab bus with solar, radiators, thermal, and links, launch on Neutron, and iterate through repeated cadence. **GPUs and some networking are the main outside purchases.** Everything these baseline numbers deliberately refuse to count in Rocket Lab's favor (learning curves, captured supplier margin, sovereign/security premiums, and runway past 2036) is laid out in [the structural case](structural_case.md). This page is the baseline math; the structural case is the pitch.

### Vertical-Integration Bookkeeping (Counted vs. Uncounted)

| Stack Line | How The Default Prices It | Bookkeeping Effect |
|---|---|---|
| **Compute line: GPUs, with networking and integration** | All-in (`$42.4M`/node) | GPUs and some networking are the main outside purchases, identical on Earth; Rocket Lab builds the rest of the networking and the integration, so that margin is **uncounted headroom** |
| **Bus** | Outsider buy-rate (`$6.9M`/node) | Rocket Lab builds this: captured supplier margin is **uncounted headroom** |
| **Solar & radiator** | `$20k/kW` each (`$30.1M`/node combined) | Already assumes own scale pricing: **no second margin claimed** |
| **Neutron launch** | `$13.9M` in 2036 (`RLDC-LAUNCH-COST-2036`) | Cadence learning is **already inside the dial** |
| **On-orbit operations** | Unmodeled (held at zero) | **Stated risk**, never counted as upside |

The baseline's thermal architecture follows SpaceX's unflown June 2026 AI-1 direction: a deployed, double-sided, run-hot radiator wing (`1.65 kg/kW`, within 10% of AI-1's implied mass) rather than an older radiator backed against the solar array.

---

## The Plan By Date: The Build-Out, Year By Year

The financial scale comes from a steep S-curve cadence ramp, not a flat launch rate: launches climb from 2 in 2027 to 90 in 2036 (and push past 100 the next year). Every cohort earns a fixed **1.5x** multiple on its five-year cost (**33.3% margin**), so growth comes from cadence and advancing silicon rather than margin assumptions.

### Living Fleet Snapshot (Every Three Years)

Nodes earn for five years and then retire out of the living fleet. From 2030 to 2033 the living fleet grows **4.47x** in nodes (**4.79x** in revenue); from 2033 to 2036 it grows **3.15x** in nodes (**3.29x** in revenue):

| Year | Cumulative Launches | Living Fleet (Active Nodes) | Living Power | Living Fleet Revenue / Yr | Living Fleet Profit / Yr |
|---|---:|---:|---:|---:|---:|
| 2030 | 19 | 19 | ~12 MW | $0.47B | $0.16B |
| 2033 | 90 | 85 | ~61 MW | $2.26B | $0.75B |
| **2036** | **301** | **268** | **~200 MW** | **$7.42B** | **$2.47B** |
| *2040 (extrapolation)* | *802* | *591* | *~448 MW* | *$17.7B* | *$5.9B* |

*The 301 cumulative launches through FY2036 are the exact same Neutron cadence ramp modeled for Communications. Each application runs as if it had the ramp to itself, so their headlines never add. The 2040 row changes only the model horizon (`RLDC-FORWARD-WINDOW-2040`, 139 launches/yr, ~29x Rocket Lab's FY2025 revenue of `$602M`, [`hyperscaler_margins.md`](../research/economics/hyperscaler_margins.md)); because 2036 already uses extrapolated silicon (Gen+4), 2040 illustrates direction rather than promoted output.*

### Annual Cohort Build-Out (2027 To 2036)

Each row shows what that single launch year deploys and what **that cohort alone** earns per year for its five-year life (cadence is a scenario input, not Rocket Lab guidance):

| Launch Year | Launches (1 Node Each) | New MW Deployed | Living Fleet | Cohort Rev / Yr | Cohort Profit / Yr |
|---|---:|---:|---:|---:|---:|
| 2027 | 2 | 0.9 | 2 | $38M | $13M |
| 2028 | 3 | 1.7 | 5 | $71M | $24M |
| 2029 | 5 | 3.4 | 10 | $132M | $44M |
| 2030 | 9 | 6.2 | 19 | $231M | $77M |
| 2031 | 14 | 10.0 | 33 | $370M | $123M |
| 2032 | 22 | 16.0 | 53 | $596M | $199M |
| 2033 | 35 | 25.5 | 85 | $930M | $310M |
| 2034 | 51 | 37.8 | 131 | $1.39B | $465M |
| 2035 | 70 | 52.7 | 192 | $1.98B | $660M |
| **2036** | **90** | **67.7** | **268** | **$2.52B** | **$840M** |

**Why compounding accelerates:** in 2033 the ramp launches 35 nodes and retires 3; in 2036 it launches 90 and retires 14. Nothing in physics caps cadence at 90/yr: the model's `RLDC-CADENCE-CEILING-150` parameter is a ten-year window assumption, not a hard ceiling. 2036 sits in the steep middle of the S-curve, not the plateau.

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

---

## The Engine: How The Numbers Are Built

Every dollar in the model is bottom-up hardware and launch arithmetic priced at a flat **1.5x** revenue multiple (**33.3% margin**), matching comparable cloud and GPU operators ([operating margins research](../research/economics/operating_margins_and_revenue_multiple_2026.md)). The ground reference uses the exact same multiple so margins cancel out: the **1.28x** cost ratio equals the **28%** customer token price gap.

![How Each 2036 Node's Cost and Margin Are Built](charts/dc_node_engine.svg)

*[Open full-size chart](charts/dc_node_engine.svg)*

The modeled product is **orbital AI inference**, not frontier training, translating terrestrial hardware into a Neutron-centered orbital scenario anchored by two investor-set **2026-07-14** dials: the AI-1-class run-hot radiator (`1.65 kg/kW`) and assembly-line solar/radiator pricing (`$20k/kW` each).

### Core Default Assumptions

| Assumption | Status | Source Marker |
|---|---|---|
| 90 launches/year target by 2036 | Scenario input, not Rocket Lab guidance | `RLDC-CADENCE-90` |
| 12.5 t SSO block-upgrade mass envelope | Scenario input, not a published guarantee | `RLDC-PAYLOAD-SSO-UPGRADE` |
| Five-year service life | Scenario input | `RLDC-SERVICE-LIFE-5Y` |
| ~750 kW node (`~753 kW` in 2036) | Derived model scale | `RLDC-NODE-POWER-400KW`* |
| Launch cost around `$13.9M` in 2036 | Scenario input | `RLDC-LAUNCH-COST-2036` |
| AI-1-class radiator: `1.65 kg/kW` | Investor-set scenario (2026-07-14) | `RLDC-SOLAR-RADIATOR-MASS` |
| Solar and radiator `$20k/kW` each | Investor-set scenario (2026-07-14) | `RLDC-SOLAR-RADIATOR-COST` |
| Revenue multiple flat at `1.5x` cost | Scenario input, no taper | `RLDC-REVENUE-MULTIPLE-1_5X` |
| No separate secure-compute premium | Central cost-multiple path | Narrative boundary |

*\*The ID's 400 kW is its historical pre-rebase name. The central output is a flat **33.3% margin**; the low and high revenue bands are sensitivity outputs, not the public default.*

---

## The Upside Not Priced: Why A Customer Might Care

The 2036 deployment (`67.7 MW`, rounded elsewhere to ~68 MW) is roughly **0.07%** of a rough **100 GW** AI-capacity reference (`RLDC-MARKET-100GW-2036`). Rocket Lab does not need hyperscaler market share to fill this ramp, and **none** of orbit's structural advantages are priced as a revenue premium:

- **No grid queues or permitting battles:** relief from multi-year land, water, transmission, and local siting delays.
- **Direct solar power once deployed:** zero recurring terrestrial utility bill once on orbit.
- **Physical isolation:** sovereign, defense, and high-security inference workloads physically separated from terrestrial networks.
- **Native orbital connectivity:** direct laser, narrowband, or RF links to orbital and remote sensors.

**What sharpens the baseline next:** a vendor quote for the radiator (`RLDC-SOLAR-RADIATOR-COST`), launch and payload sensitivities (`RLDC-LAUNCH-COST-2036`, `RLDC-PAYLOAD-SSO-UPGRADE`), reconciled 2036 ground costs and time-to-power drag (`RLDC-GROUND-COST-BASIS`, `RLDC-MARKET-100GW-2036`), and chip-to-coolant-to-panel thermal/shielding engineering.

---

## The One Hedge: The Conservative Exception

If both of the model's key investor-set bets fall back to their old values, the deliberately pessimistic pre-July-2026 posture, orbital cost reads **1.92x** ground, still under **2x**:

| Posture | What Changes | Orbital vs. Ground (5-Yr) |
|---|---|---:|
| **Baseline default** | AI-1 radiator (`1.65 kg/kW`) + `$20k/kW` solar & radiator | **about 1.28x** |
| **Cost sensitivity** | Both cost dials returned to old `$40k/kW` | **about 1.69x** |
| **Prior conservative posture** | Heavy co-mounted radiator (`12 kg/kW`) + `$40k/kW` dials | **about 1.92x** |

*Both fallback ratios are claim `RLDC-SOLAR-RADIATOR-COSTDOWN-SENSITIVITY`.*

The two bets stated plainly: (1) the run-hot `1.65 kg/kW` radiator relies on real temperature-to-the-fourth-power radiation physics, yet its chip-to-coolant-to-panel loop is engineering rather than flight heritage; (2) `$20k/kW` solar has strong directional support from silicon-array programs, while `$20k/kW` radiators have no public `$/kW` benchmark yet (broader `$30k-$40k` and `$60k-$100k` stress cases stay visible in [assumptions.md](assumptions.md)).

---

## Source Snapshot

Three files below share the name `default`: the scenario YAML holds the single set of input dials, and promoting it writes two distinct outputs (the space model and the ground reference).

| Item | File | What It Is |
|---|---|---|
| Space model | [`data_center/models/space/default.json`](models/space/default.json) | Promoted orbital model: formula, units, source per cell |
| Ground reference | [`data_center/models/ground/default.json`](models/ground/default.json) | Same 2036 cohort costed on Earth (denominator of `1.28x`) |
| Default scenario | [`code/scenarios/default.yaml`](../code/scenarios/default.yaml) | Single set of input dials driving both models |
| Assumptions ledger | [`data_center/assumptions.md`](assumptions.md) | Every default assumption and source status |
| Structural case | [`data_center/structural_case.md`](structural_case.md) | Companion pitch: why Rocket Lab and why numbers are a floor |
| AI-1 comparison | [`data_center/ai1_comparison.md`](ai1_comparison.md) | SpaceX June 2026 design run through this same model |
