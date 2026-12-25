# Orbital AI Data Center: Conclusion

Rocket Lab is an advanced, large-scale manufacturing company that makes rockets. Space wins here because it turns construction into an assembly line. On the ground, every AI data center is its own building project: land, permits, water, and a grid hookup that can take years. In orbit, it is a standardized product. Dense compute cores of silicon and memory (GPU modules) are built straight into the satellite's own body (the flight bus) on an assembly line, ride a Neutron up, and the next launch is already behind them.

By 2036, on this plan, Neutron flies **90 times a year** and puts up **90 new nodes**, about **65 MW** of fresh compute. A node is one launch's worth of GPU modules with the satellite hardware around them. It costs **12% less** to build and launch than the same compute costs on the ground over the same five years (**0.88x**). Add flying the fleet, and the hours a node loses to shadow and fading panels, and it is about level with the ground (**1.03x**, `RLDC-ORBIT-UNCOUNTED-2036`).

Those are this page's two counts. *Built and launched* is the GPU modules, the spacecraft, and the launch. *Everything counted* adds flying the fleet and the lost hours.

The whole fleet in orbit that year (the living fleet) is **268 nodes**, the last five years of launches. Its price is set off the ground: `1.5x` what a ground operator pays for the same GPU modules and power, the low end of the investor's range. At that price it brings in **$5.03B a year** at a **39.6% margin** built and launched, or **$4.50B** at **28.7%** with everything counted. At the high end, `1.7x`, it is **$5.70B** at **46.7%**, or **$5.10B** at **37.0%** with everything counted.

The reason is simple. Both sides buy the same GPU modules, and in orbit, once the spacecraft comes off an assembly line, those modules are more than three fifths of the bill (**62.1%**). What is left on Earth is a building, racks, a power bill, and cooling. What is left in orbit is a bus, solar panels, a radiator, and a launch, flown at Rocket Lab's own cadence. Built and launched, they cost less than what they replace.

This is the base case: moving from feasibility to reasonability once hardware comes off a production line. The more cautious July 2026 [feasibility (bear) case](#the-one-hedge-the-feasibility-bear-case), with solar and the radiator still at `$20,000` a kilowatt each, stays whole beside it at **1.28x** the ground.

## The Bottom Line (FY2036, Built And Launched)

*Built and launched only. The same fleet with everything counted has [its own table](#fy2036-living-fleet-everything-counted-adding-flying-and-lost-hours) below.*

| Metric (FY2036, 1.5x Base) | Figure | What It Means |
|---|---:|---|
| **2036 deployed scale** | **90 launches, ~65 MW** | 90 new nodes (`64.7 MW`, `5,670` GPU modules), earning `$1.72B` a year (`$716M` profit) for five years |
| **Living fleet revenue** | **$5.03B a year** | 268 nodes in orbit (`~191 MW`, `18,978` GPU modules); about 8.3x Rocket Lab's FY2025 revenue (`$602M`) |
| **Living fleet profit** | **$1.99B a year** | A **39.6% margin** at `1.5x` (`$2.66B` and **46.7%** at `1.7x`), after GPU modules, spacecraft, and launch |
| **Cost against the ground** | **0.88x** (`$5.02B` vs. `$5.73B`) | Same GPU modules and power for five years (`RLDC-GROUND-ORBIT-RATIO-2036`) |
| **GPU modules' share of a node** | **62.1%** (`$34.6M` of `$55.7M`) | Same compute on both sides; Neutron launch is **20.4%** (`$11.4M`) |
| **2040, at 300 launches a year** | **$18.1B a year** (`$7.6B` profit) | 898 living nodes (`~651 MW`, **41.9% margin** at `1.5x`; `$20.5B` and **48.7%** at `1.7x`, `RLDC-FORWARD-WINDOW-2040`) |

*Scope note: this is a bounded model built from source-linked assumptions, not a forecast or a DCF. Insurance, financing, taxes, and company overhead sit outside both counts.*

![Living Fleet Annual Revenue and Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

### From Pure Cost To Margin: Three Cases (Bear, Base, And Up)

Pricing works from the bottom up: start with pure cost, add a realistic margin, and check the price against the ground. The ground is the floor: none of the three cases undercuts it. At `1.5x` a customer pays what a ground operator would charge. Above that, either the ground's price has risen too or orbit is worth more to them.

Start with the 2036 living fleet. Its `268` nodes cost `$3.04B` a year to build and launch and `$0.17B` to fly, `$3.21B` in all. With lost hours counted too, that is **1.07x** what the ground pays for the same GPU modules and power. A brand-new 2036 launch reads **1.03x**, because the older launches cost more:

| 2036 Living Fleet Pure Cost Buildup | Times The Ground's Cost |
|---|---:|
| Build and launch (`$3.04B/yr`) | 0.91 |
| Fly the fleet (`$0.17B/yr`, estimate) | + 0.05 |
| Hours lost to shadow and fading panels (`10.5%`, estimate) | + 0.11 |
| **Pure cost, everything counted** | **1.07** |

The investor's range, **1.5x to 1.7x**, is about what it takes to keep **30% to 40%** of the price once everything is counted. Across it, a new 2036 launch keeps **31.0% to 39.1%** and the whole fleet **28.7% to 37.0%**. (For the fleet to keep exactly 30% takes `1.53x`, 40% takes `1.78x`, and a 50% peak year takes `2.14x`.)

That gives three cases. Base and Up fly the same launches at the same cost; only the price moves:

- **Bear (July's feasibility case):** hardware stays expensive (`$20,000/kW` solar and radiator). Priced at `1.5x` its own cost, it charges `1.97x` what the ground pays across the fleet (`1.92x` on a 2036 launch).
- **Base (`1.5x` ground cost, low end of the investor's range):** the published default. It leaves a ground operator a 33% margin, before company overhead. In early 2026 the biggest clouds earned about 33% to 45% across their whole cloud business, after overhead. The clouds that mainly rent out GPUs earned far less ([operating margins](../research/economics/operating_margins_and_revenue_multiple_2026.md)).
- **Up (`1.7x` ground cost, high end of the investor's range):** straight arithmetic on the base case (`RLDC-PRICE-UP-CASE-1_7X`), since the published files carry only `1.2x`, `1.5x`, and `1.8x`.

#### FY2036 Living Fleet: Built And Launched Only (The Published Files)

| Case (FY2036, 268 Nodes) | Price vs. Ground Cost | Revenue / Yr | Profit / Yr | Margin |
|---|---:|---:|---:|---:|
| Bear: July's model at its own price | 1.97x | $7.42B | $2.47B | 33.3% |
| Bear: sold at the ground's price | 1.50x | $5.65B | $0.70B | 12.5% |
| **Base (low end of investor range)** | **1.50x** | **$5.03B** | **$1.99B** | **39.6%** |
| **Up (high end of investor range)** | **1.70x** | **$5.70B** | **$2.66B** | **46.7%** |

#### FY2036 Living Fleet: Everything Counted (Adding Flying And Lost Hours)

*Applies the 2036 flying and lost-hours estimates (`RLDC-ORBIT-UNCOUNTED-2036`) to the same 268-node fleet.*

| Case (FY2036, 268 Nodes) | Price vs. Ground Cost | Revenue / Yr | Profit / Yr | Margin |
|---|---:|---:|---:|---:|
| Bear: July's model at its own price | 1.97x | $6.64B | $1.51B | 22.8% |
| Bear: sold at the ground's price | 1.50x | $5.06B | -$0.07B | -1.4% |
| **Base (low end of investor range)** | **1.50x** | **$4.50B** | **$1.29B** | **28.7%** |
| **Up (high end of investor range)** | **1.70x** | **$5.10B** | **$1.89B** | **37.0%** |

*Why Base brings in less than July but at a wider margin: July charged 1.5x its own expensive hardware, 31% more than the ground's `1.5x` price across the fleet, on `$643,000` GPU modules. The base case prices off the ground's cost, on `$549,000` modules, and keeps the spacecraft savings as margin.*

#### Good Years And Bad

`1.5x` is the low end of a range, not a guarantee, and GPU compute runs in cycles. A shortage pushes prices up: an H100 rented for `$7` to `$10` an hour in 2023. The market then fell about 64% from peak to trough, and rose again in 2026 ([rental rates](../research/economics/gpu_hour_rental_rates.md)). In a glut the ground's price drops, and orbit's drops with it. The published files mark both ends:

| Price vs. Ground Cost (FY2036, 268 Nodes) | Built And Launched | Everything Counted |
|---|---:|---:|
| 1.2x, the bottom | $4.02B at 24.5% | $3.60B at 10.8% |
| 1.8x, the top | $6.03B at 49.6% | $5.40B at 40.5% |

A fleet that launches every year sells through both, so read the range, not one year.

### Quick Links

- **This page:** [Where the cost sits](#where-the-cost-sits-the-gpus) | [Space vs. ground](#space-vs-ground) | [Why Rocket Lab](#why-rocket-lab) | [The build-out by year](#the-plan-by-date-the-build-out-year-by-year) | [How the numbers are built](#the-engine-how-the-numbers-are-built) | [Why a customer might care](#the-upside-not-priced-why-a-customer-might-care) | [The one hedge](#the-one-hedge-the-feasibility-bear-case) | [Source snapshot](#source-snapshot)
- **Companions and sources:** [The structural case (the pitch)](structural_case.md) | [The AI-1 comparison](ai1_comparison.md) | [Assumptions ledger](assumptions.md) | [Base case JSON](models/space/default.json) | [Feasibility case JSON](models/space/feasibility.json) | [Ground JSON](models/ground/default.json)

---

## Where The Cost Sits: The GPUs

Once everything around the compute comes off a production line, what dominates the bill is the compute itself. Here is where the **$55.7M** it takes to build and launch a 2036 node goes:

| 2036 Build And Launch Line | Per Node (5 Years) | 90 Nodes | Share |
|---|---:|---:|---:|
| **Compute (GPU modules, networking, and integration)** | **$34.6M** | **$3.11B** | **62.1%** |
| Neutron launch | $11.4M | $1.03B | 20.4% |
| Spacecraft bus | $6.9M | $0.62B | 12.3% |
| Solar (`$3,000` a kilowatt) | $2.2M | $0.19B | 3.9% |
| Radiator (`$1,000` a kilowatt) | $0.7M | $0.06B | 1.3% |
| **Total** | **$55.7M** | **$5.02B** | **100.0%** |

*Source: `data_center/models/space/default.json` (`physical.years."2036".cost_breakdown`); lines are rounded, the total is not their sum.*

![What The 90 Nodes Launched In 2036 Cost Over Five Years ($5.02B)](charts/dc_node_cost_shares.svg)

*[Open full-size chart](charts/dc_node_cost_shares.svg)*

Notice what the rocket is actually lifting. Of Neutron's `12.5 t` payload envelope (`12.43 t` loaded in 2036), the solar arrays take about 63%, the flight bus 20%, and the deployable radiator 9.5%. The 63 GPU modules themselves weigh only `841 kg` (6.7%), because orbit leaves behind Earth's heavy steel racks and liquid-chiller cabinets and builds the compute straight into the bus. The model flies one node a launch. Rocket Lab could divide it into smaller satellites, but each would need a bus of its own, and that weight comes out of the GPU modules.

**This is the flat point.** Halve solar and the radiator again and the cost against the ground barely budges, from **0.88x** to **0.85x**. The easy manufacturing savings are already taken. From here, compute drives the economics. Each generation packs more silicon, memory, and power into a module, and costs more. In the model a GPU module climbs from `$108,000` in 2027 to about `$549,000` in 2036, and delivers about 20 times the throughput ([one module, piece by piece](assumptions.md#what-a-gpu-package-costs-and-weighs)).

---

## Space vs. Ground

The same 2036 launches (**90 nodes, 5,670 GPU modules, 64.7 MW**, five years) in orbit and on Earth:

| Five-Year Cost, Same GPU Modules And Power | Ground | Orbit | Orbit Minus Ground |
|---|---:|---:|---:|
| **GPU modules** | $3.11B | $3.11B | **$0.00B** (same silicon) |
| **Building and racks vs. the flight bus** | $1.62B | $0.62B | **-$1.00B** |
| **Power, cooling, and upkeep vs. solar and radiator** | $1.00B | $0.26B | **-$0.74B** |
| **Launch** | $0.00B | $1.03B | **+$1.03B** |
| **Total (built and launched)** | **$5.73B** | **$5.02B** | **-$0.71B (0.88x)** |

*Source: `data_center/models/ground/default.json` (`comparison.component_deltas`); differences are taken before rounding. The ground side is an order-of-magnitude cost screen, not a site quote. It carries about `$0.48B` of upkeep, where orbit's side carries none, and it pays for its whole building inside five years; [the hedge](#the-one-hedge-the-feasibility-bear-case) tests both.*

![Orbit's Five-Year Cost Over The Ground's, By Case](charts/dc_ground_ratio_postures.svg)

*[Open full-size chart](charts/dc_ground_ratio_postures.svg)*

### Why It Differs From July (Six Decisions)

Six decisions separate today's base case from July 2026's feasibility study. They touch 19 of the model's 128 inputs; **the other 109 did not move**. The rocket was never the main lever. Taking solar and the radiator from July's cautious `$20,000` a kilowatt each to a production line's `$3,000` and `$1,000` did the heavy lifting. Solar panels and radiators are silicon, glass, stamped metal, tubes, and pumps; next to building a rocket, that is not the hard part ([what a square meter costs](assumptions.md#what-a-square-meter-costs)).

| What Changed From July | July's Feasibility Case | Today's Base Case | 2036 Margin If July's Value Goes Back |
|---|---:|---:|---:|
| Radiator, per kilowatt | $20,000 | $1,000 | 25.1% |
| Solar, per kilowatt | $20,000 | $3,000 | 26.6% |
| Pricing rule | 1.5x own cost | 1.5x ground cost | 33.3% |
| Neutron launch (2036) | $13.9M | $11.4M | 37.3% |
| GPU module price (2036) | $643,000 | $549,000 | 39.1% |
| GPU module weight (2036) | 6.6 kg | 13.4 kg | 40.5% |

*Each right-hand figure puts back that row alone (built and launched, against today's 39.6%). Put back solar and the radiator together and the margin is about 12%: that pair is the bet.*

---

## Why Rocket Lab

Everything in an orbital data center except the GPU modules is advanced assembly-line manufacturing, and that is the work Rocket Lab already does.

- **It goes from a provider to a requirer.** A launch provider waits on customers to finish payloads. With an orbital compute fleet of its own, Rocket Lab becomes its own anchor customer. You set your own cadence, keep the assembly lines running at full volume, amortize factories and pads across a predictable ramp, and drive every other line's cost down with it.
- **It builds almost everything around the GPU modules.** Bus, solar, optical links, avionics, and integration are already in-house, at the size of today's spacecraft ([the inventory](../research/rocket_lab/vertical_integration_stack_2026.md)). Two pieces are not products yet at a node's size: a large deployable radiator, and power electronics for hundreds of kilowatts. GPU modules and some networking are the main outside purchases.
- **It never needs a large share of AI demand.** The entire 2036 living fleet is about `191 MW`, just **0.2%** of a rough `100 GW` mid-2030s global AI capacity reference (`RLDC-MARKET-100GW-2036`). Even the 2040 fleet, at 300 launches a year, stays under 1% of it.

**What about Starship?** Starship will likely carry the majority of mass to orbit, and at a lower price per kilogram. For high-value AI compute, that matters far less than for bulk cargo. In 2036, launch is **20.4%** of a node while GPU modules are **62.1%**, and every competitor pays the same for the same compute. Take the extreme stress test and hand a rival its launch completely free (one 2036 launch, built and launched):

- At the same customer price, the free-launch rival earns a **54%** (`53.6%`) margin against Rocket Lab's **42%** (`41.6%`).
- If the rival passes its entire `$11.4M` launch saving straight to customers as a lower price, Rocket Lab matches that price and still keeps **34%** (`33.7%`).
- Even if the rival slashes price further until its own margin drops all the way back to **42%**, Rocket Lab matches and still keeps **27%** (`26.6%`).

Neutron does not need to beat Starship per kilogram. It only needs to be competitive, and once Neutron's booster lands, only the second stage is thrown away.

### What The Prices Already Count

| Line | How The Base Case Prices It | What That Leaves Out |
|---|---|---|
| **Compute: GPU modules, networking, and integration** | All-in (`$34.6M` a node) | Rocket Lab builds part of the networking and all integration: that margin is **not counted** |
| **Launch** | `$11.4M` at 90/yr: `$4.7M` Neutron + `$6.7M` Stage 2 (`RLDC-LAUNCH-COST-2036`) | Nothing: cadence scale is **already in it** |
| **Flight bus** | Our estimate of an outsider's rate, with no quote behind it (`$6.9M` a node) | Rocket Lab builds this: internal margin and post-2031 learning are **not counted** |
| **Solar and radiator** | Assembly-line cost (`$2.9M` a node combined) | Nothing: **no second margin claimed** |
| **Flying the fleet** | Not in the build-and-launch count | A **stated cost**, in the everything-counted table and [the hedge](#the-one-hedge-the-feasibility-bear-case) |

The radiator follows the design SpaceX showed with AI-1 in June 2026: a separate wing that runs hot and sheds heat from both sides. The model weighs it at `1.65 kg/kW`, a little over what AI-1's figures imply. It has not flown.

---

## The Plan By Date: The Build-Out, Year By Year

Looking at one launch year in isolation makes orbital compute look small. In 2036, that year's 90 launches alone bring in `$1.72B` a year built and launched (`$1.54B` everything counted). That misses the defining economic feature of the fleet: **recurring revenue stacks like enterprise subscriptions.**

Every launch cohort (one year's launches) earns for **five years**, piling directly on top of the four cohorts still operating in orbit. The model sells every hour a node works, at its launch-year price. In 2036, Neutron is still in the steep part of its ramp, so the five-year pipe is only **60% full** (`268` living nodes out of `450` at a steady `90/yr`).

Hold Neutron completely flat at `90` launches a year for five years and the recurring base grows on its own to **$8.6B a year** built and launched (**$7.7B a year** everything counted) at `1.5x` (`$9.7B` / `$8.7B` at `1.7x`).

And nothing in physics stops Neutron at 90 flights a year. The `150/yr` setting (`RLDC-CADENCE-CEILING-150`) is only an assumption about the pads and rockets of one ten-year window, not a ceiling on the business. Going past it takes more of both. Push the ramp out to **300 launches a year by 2040** (`122`, `164`, and `222` on the way), and the living fleet reaches **898 nodes** (`~651 MW`, `RLDC-FORWARD-WINDOW-2040`). At `1.5x` it brings in **$18.11B a year** built and launched (**$16.21B** everything counted). At `1.7x` it is **$20.53B** (**$18.37B** everything counted).

![How Orbital AI Revenue Stacks Like Enterprise Subscriptions (2031 to 2040)](charts/dc_recurring_cohort_stack.svg)

*Everything counted. [Open full-size chart](charts/dc_recurring_cohort_stack.svg)*

### Living Fleet Snapshot: Built And Launched (1.5x Base)

A node earns for five years and then retires.

| Year | Cumulative Launches | Living Fleet (Nodes) | Living Power | Revenue / Yr | Profit / Yr | Margin |
|---|---:|---:|---:|---:|---:|---:|
| 2030 | 19 | 19 | ~13 MW | $0.32B | $0.08B | 26.1% |
| 2033 | 90 | 85 | ~60 MW | $1.50B | $0.51B | 33.7% |
| **2036** | **301** | **268** | **~191 MW** | **$5.03B** | **$1.99B** | **39.6%** |
| *2040 (300/yr scale-out)* | *1,109* | *898* | *~651 MW* | *$18.11B* | *$7.58B* | *41.9%* |

*With everything counted (the 2036 estimates in `RLDC-ORBIT-UNCOUNTED-2036` carried on to 2040), the 2040 fleet keeps **31.4%** at `1.5x` and **39.5%** at `1.7x`. The 301 launches through FY2036 are the same Neutron ramp modeled for Communications; each application runs as if it had the ramp to itself, so headlines never add. 2040 leans even further on GPU generations nobody has announced, so read it as a direction, not a result (`RLDC-FORWARD-WINDOW-2040`).*

### Launches By Year (2027 To 2036, Built And Launched)

What each year's launches add, and what **that year's cohort alone** earns per year over its five-year life (at `1.5x` ground cost). Cadence is a scenario assumption, not Rocket Lab guidance:

| Launch Year | Launches (1 Node Each) | New MW | Living Fleet | Cohort Rev / Yr | Cohort Profit / Yr | Cost Over Ground |
|---|---:|---:|---:|---:|---:|---:|
| 2027 | 2 | 1.3 | 2 | $32M | $7M | 1.17x |
| 2028 | 3 | 2.0 | 5 | $51M | $12M | 1.14x |
| 2029 | 5 | 3.4 | 10 | $84M | $21M | 1.13x |
| 2030 | 9 | 6.2 | 19 | $151M | $43M | 1.08x |
| 2031 | 14 | 9.8 | 33 | $244M | $77M | 1.03x |
| 2032 | 22 | 15.5 | 53 | $395M | $135M | 0.99x |
| 2033 | 35 | 24.7 | 85 | $628M | $230M | 0.95x |
| 2034 | 51 | 36.4 | 131 | $946M | $367M | 0.92x |
| 2035 | 70 | 50.3 | 192 | $1.34B | $540M | 0.89x |
| **2036** | **90** | **64.7** | **268** | **$1.72B** | **$716M** | **0.88x** |

*Built and launched, orbit drops below the ground's cost in **2032** (`0.99x`). The earliest years are thin: launches cost `$25M` through 2029 and early fleet margins sit at `22%` to `24%` on `2` to `10` nodes (and even those are flattered by using full-line hardware prices from node one). Those years are tiny in the ramp: only 19 of the 301 launches fly by 2030.*

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

---

## The Engine: How The Numbers Are Built

Each launch year, the model picks the frontier GPU generation, fits as many flight-integrated GPU modules as Neutron's `12.5 t` sun-synchronous payload envelope can carry alongside solar, radiator, and bus mass, and tallies the five-year build-and-launch bill. It then prices what a ground operator pays for the exact same GPU modules and power, and sells orbital compute at `1.5x` that ground cost (`1.7x` in the Up case). In 2036, one node costs `$11.1M` a year over five years, the ground equivalent costs `$12.7M`, and the `1.5x` annual selling price is `$19.1M`. Each cohort locks its launch-year price for its five-year life, just as a multi-year capacity contract would.

![How Each 2036 Node's Cost and Margin Are Built](charts/dc_node_engine.svg)

*[Open full-size chart](charts/dc_node_engine.svg)*

The product is **orbital AI inference**, not frontier training.

### Core Assumptions

| Assumption | Status | Source Marker |
|---|---|---|
| 90 launches a year by 2036 | Scenario input, not Rocket Lab guidance | `RLDC-CADENCE-90` |
| 12.5 t to sun-synchronous orbit after a block upgrade | Scenario input, not a published guarantee | `RLDC-PAYLOAD-SSO-UPGRADE` |
| Five-year service life | Scenario input | `RLDC-SERVICE-LIFE-5Y` |
| One launch's payload, about 719 kW in 2036 (`63` GPU modules) | Derived model scale | `RLDC-NODE-POWER-400KW`* |
| GPU module costs 25% more and weighs 7.5% more each generation after Feynman | Investor-set (2026-12-25) | `RLDC-GPU-PACKAGE-PRICE`, `RLDC-GPU-PACKAGE-MASS` |
| Solar `$3,000` and radiator `$1,000` a kilowatt | Investor-set (2026-12-24), built up from parts | `RLDC-SOLAR-RADIATOR-COST` |
| A Neutron launch at `$11.4M` in 2036 | Investor-set (2026-12-24) | `RLDC-LAUNCH-COST-2036` |
| Radiator weight `1.65 kg/kW`, solar `11 kg/kW` | Investor-set (2026-07-14) | `RLDC-SOLAR-RADIATOR-MASS` |
| Selling price `1.5x` ground cost (investor range `1.5x` to `1.7x`; published files `1.2x` to `1.8x`) | Investor-set (2026-12-24, 2026-12-25) | `RLDC-PRICE-GROUND-BASIS`, `RLDC-PRICE-UP-CASE-1_7X` |
| No extra charge for secure or sovereign compute | Not priced | Narrative boundary |

*\*The ID's 400 kW is an older name.*

---

## The Upside Not Priced: Why A Customer Might Care

None of what makes orbital compute structurally different is priced into the revenue above:

- **No grid queue and no local permit fight:** no land, water, transmission substation, or local approval to wait for. (Launches and radio links still need licenses.)
- **Its own power:** once deployed, no utility bill or regional power cap.
- **Physical isolation:** sovereign, defense, and high-security workloads separated physically from terrestrial infrastructure.
- **Already in orbit:** direct optical links to satellites and space-based sensors.

**What would sharpen this next:** lighter flight hardware (solar, radiator, and bus mass still sit at July 2026 weights; cutting mass puts more earning GPU modules on every Neutron), a vendor quote for a large deployable radiator (`RLDC-SOLAR-RADIATOR-COST`), testing whether five-year orbital hardware remains valuable for seven years ([the structural case](structural_case.md)), and sharper 2036 ground construction costs and grid wait times (`RLDC-GROUND-COST-BASIS`).

---

## The One Hedge: The Feasibility (Bear) Case

This is the model as published until 2026-12-24, preserved whole. In it, solar and the radiator stay at `$20,000/kW` each. For solar, that is about what space panels sell for today. For the radiator, it is a cautious figure, well above our own count of its parts. A 2036 launch then costs **28% more** than the ground, built and launched (`RLDC-FEASIBILITY-CASE-1_28X`). Its inputs sit beside today's in [the six decisions](#why-it-differs-from-july-six-decisions):

| FY2036 (Built And Launched) | Base Case | Feasibility (Bear) Case |
|---|---:|---:|
| **Cost against the ground** | **0.88x** | **1.28x** |
| Living fleet revenue | $5.03B | $7.42B |
| Living fleet profit | $1.99B | $2.47B |
| Margin | 39.6% | 33.3% |
| **Profit if both charge the ground's 1.5x price** | **$1.99B (39.6%)** | **$0.70B (12.5%)** |

*Its higher revenue is its higher price, 28% above the ground's `1.5x` price on a 2036 launch, and its dearer GPU modules, 66 to a launch instead of 63. Held to the ground's price, with everything counted, it about breaks even (`-1.4%`). Older settings cost more, still under 2x the ground: `1.69x` with both at `$40,000/kW`, and `1.92x` with the pre-July heavy radiator as well (`RLDC-SOLAR-RADIATOR-COSTDOWN-SENSITIVITY`).*

Five things to hold against the **0.88x** base case:

1. **The headline counts building and launching only.** Adding estimated fleet operations (`$0.17B/yr` in 2036) and lost hours from eclipse shadow and panel fade (`10.5%`) moves a new 2036 launch to about **1.03x** (`RLDC-ORBIT-UNCOUNTED-2036`), and the 2036 fleet's margin to **28.7%**. Both are our own estimates. Failed GPUs are charged to neither side.
2. **The ground could be cheaper.** The reference charges its whole building and cooling plant to these five years, though a building lasts longer. Charge them for five years out of fifteen and the 2036 ground cohort drops from `$5.73B` to **`$4.78B`** (`RLDC-GROUND-COST-BASIS`): orbit reads **1.05x** built and launched and **1.24x** everything counted. At `1.5x` that lower ground cost, the 2036 fleet brings in **$4.18B** (**27.4%**) built and launched, or **$3.74B** (**14.3%**) everything counted. At `1.7x`, it is **$4.74B** (**35.9%**), or **$4.24B** (**24.4%**). The ground may also pay for part of its racks twice, once inside the GPU module and again by the megawatt: take that whole line out and the base case's 39.6% reads about 34%.
3. **Solar and radiator prices are built up from parts, not vendor quotes.** At the high end of both parts ranges (`$7,500` and `$3,000/kW`), orbit reads **0.95x**. [Our July 2026 research](../research/node_design/solar_radiator_cost_refresh_2026_07.md) read higher still: about `$20,000` for solar, from what space panels sell for, and about `$5,400` for the radiator. At those, orbit reads about **1.1x**.
4. **Rental prices may come in lower.** At `1.5x`, a 2036 GPU module rents for about `$35` an hour if every hour sells. Owning and running one costs the ground about `$23`. Our own [rental research](../research/economics/gpu_hour_rental_rates.md) expects `$8` to `$20` by 2036, which would not cover even that. If it is right, GPU modules must cost less than the model has them, on both sides, and revenue here falls with them.
5. **Nothing here has flown.** Not Neutron, not an orbital compute node, and not a hot-running radiator this large. Moving GPU heat into a hot thermal loop remains open engineering ([the AI-1 page](ai1_comparison.md#the-radiator-the-bet-we-now-share)).

---

## Source Snapshot

| Item | File | What It Is |
|---|---|---|
| Base case | [`data_center/models/space/default.json`](models/space/default.json) | The published model: formula, units and source for every number |
| Feasibility case | [`data_center/models/space/feasibility.json`](models/space/feasibility.json) | The same, for the bear case |
| Ground reference | [`data_center/models/ground/default.json`](models/ground/default.json) | The same 2036 launches costed on Earth |
| Settings | [`default.yaml`](../code/scenarios/default.yaml), [`feasibility.yaml`](../code/scenarios/feasibility.yaml), [`ground_default.yaml`](../code/scenarios/ground_default.yaml) | The inputs of each case, and of the ground both are held against |
| Assumptions ledger | [`data_center/assumptions.md`](assumptions.md) | Every default assumption and its source status |
| Structural case | [`data_center/structural_case.md`](structural_case.md) | The pitch: why Rocket Lab, and what the numbers leave out |
| AI-1 comparison | [`data_center/ai1_comparison.md`](ai1_comparison.md) | SpaceX's June 2026 design run through this same model |
