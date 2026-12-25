# Orbital AI Data Center: Conclusion

Space wins here because it turns construction into an assembly line. On the ground, every AI data center is its own building project: land, permits, water, a grid hookup and years of local work. In orbit it is a product. A node, one launch's worth of GPUs with the satellite hardware around them, comes off the line, rides a Neutron up, and the next one is already behind it.

By 2036 Neutron flies 90 times a year and carries up about 65 MW of new compute that year. The fleet in orbit then brings in **$5.0B a year** and keeps **$2.0B** of it, a **40% margin**. It charges what a ground operator would charge for the same GPUs and power, and it costs **12% less** to build and launch.

The reason is simple. Both sides buy the same GPUs, and in orbit the GPUs are more than three fifths of the bill. What is left on the ground is a building, racks, a power bill and cooling. What is left in orbit is a satellite bus, solar panels, a radiator and a launch. Put those on a production line, fly them at your own cadence, and together they cost less than what they replace.

This is the base case: what is reasonable once the hardware comes off a line. The more cautious [feasibility case](#the-one-hedge-the-feasibility-bear-case), with solar and the radiator still at $20,000 a kilowatt each, stays beside it at **1.28x** the ground.

## The Bottom Line (FY2036, Base Case)

| Metric (FY2036) | Figure | What It Means |
|---|---:|---|
| **Living fleet revenue** | **$5.03B a year** | 268 nodes in orbit, about 191 MW and 18,978 GPU packages; about 8.3x Rocket Lab's FY2025 revenue (`$602M`) |
| **Living fleet profit** | **$1.99B a year** | A **39.6% margin**, after the GPUs, the spacecraft and the launch |
| **The 2036 launches alone** | **$1.72B a year** (`$716M` profit) | 90 new nodes (`64.7 MW`), earning for five years |
| **Cost against the ground** | **0.88x** (`$5.02B` vs. `$5.73B`) | The same GPUs and power for five years (`RLDC-GROUND-ORBIT-RATIO-2036`) |
| **The GPUs' share of a node** | **62.1%** (`$34.6M` of `$55.7M`) | The same GPUs on both sides; the launch is **20.4%** (`$11.4M`) |
| **2040, at 300 launches a year** | **$18.1B a year** (`$7.6B` profit) | 898 nodes, about 651 MW (`RLDC-FORWARD-WINDOW-2040`) |

*Scope note: this is a bounded model built from source-linked assumptions, not a forecast or a DCF. The cost is building and launching. Flying the fleet, lost hours, insurance, financing and taxes sit outside it. Count the first two, on our own estimates, and 0.88x becomes about 1.03x, level with the ground ([the hedge](#the-one-hedge-the-feasibility-bear-case)).*

![Living Fleet Annual Revenue and Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

### The Price Is A Range

The base price is 1.5 times what the ground pays for the same GPUs and power. That is an assumption, not a quote. It leaves a ground operator a 33% margin, near the low end of what the big clouds earn and well above the small GPU clouds ([operating margins](../research/economics/operating_margins_and_revenue_multiple_2026.md)). Every row below is the same fleet at the same cost:

| Price, Times The Ground's Cost | Revenue (FY2036) | Profit | Margin |
|---|---:|---:|---:|
| 1.2, the low end | $4.02B | $0.98B | 24.5% |
| **1.5, the base** | **$5.03B** | **$1.99B** | **39.6%** |
| 1.8, the high end | $6.03B | $2.99B | 49.6% |

*Side note, hot and cold markets: the base is set from neither. GPU prices run in cycles, and a real shortage or a real glut can go past either end of this table. An H100 rented for `$7` to `$10` an hour or more in the 2023 shortage. The market then fell about 64 percent from peak to trough as supply caught up, and rose again in 2026 ([rental rates](../research/economics/gpu_hour_rental_rates.md)). A fleet that launches every year sells through both, so read the range, not one year.*

### Quick Links

- **This page:** [Where the cost sits](#where-the-cost-sits-the-gpus) | [Space vs. ground](#space-vs-ground) | [Why Rocket Lab](#why-rocket-lab) | [The build-out by year](#the-plan-by-date-the-build-out-year-by-year) | [How the numbers are built](#the-engine-how-the-numbers-are-built) | [Why a customer might care](#the-upside-not-priced-why-a-customer-might-care) | [The one hedge](#the-one-hedge-the-feasibility-bear-case) | [Source snapshot](#source-snapshot)
- **Companions and sources:** [The structural case (the pitch)](structural_case.md) | [The AI-1 comparison](ai1_comparison.md) | [Assumptions ledger](assumptions.md) | [Base case JSON](models/space/default.json) | [Feasibility case JSON](models/space/feasibility.json) | [Ground JSON](models/ground/default.json)

---

## Where The Cost Sits: The GPUs

Once everything else is on a production line, what is left is the cost of compute. Here is where the **$55.7M** a node costs in 2036 goes:

| 2036 Build And Launch Line | Per Node (5 Years) | 90 Nodes | Share |
|---|---:|---:|---:|
| **Compute (GPU packages, networking and cooling included)** | **$34.6M** | **$3.11B** | **62.1%** |
| Neutron launch | $11.4M | $1.03B | 20.4% |
| Spacecraft bus | $6.9M | $0.62B | 12.3% |
| Solar (`$3,000` a kilowatt) | $2.2M | $0.19B | 3.9% |
| Radiator (`$1,000` a kilowatt) | $0.7M | $0.06B | 1.3% |
| **Total** | **$55.7M** | **$5.02B** | **100.0%** |

*Source: `data_center/models/space/default.json` (`physical.years."2036".cost_breakdown`); lines are rounded, the total is not their sum.*

![What The 90 Nodes Launched In 2036 Cost Over Five Years ($5.02B)](charts/dc_node_cost_shares.svg)

*[Open full-size chart](charts/dc_node_cost_shares.svg)*

**This is the flat point.** Halve solar and the radiator again and the cost against the ground only moves from 0.88x to 0.85x. The easy savings are taken. From here it is mostly the GPUs, and each generation does more work and costs more: in the model a GPU package goes from $108,000 in 2027 to about $549,000 in 2036, and does about 20 times the work ([one package, piece by piece](assumptions.md#what-a-gpu-package-costs-and-weighs)).

---

## Space vs. Ground

The same 2036 launches (**90 nodes, 5,670 GPU packages, 64.7 MW**, five years) in orbit and on Earth:

| Five-Year Cost, Same GPUs And Power | Ground | Orbit | Orbit Minus Ground |
|---|---:|---:|---:|
| **GPUs** | $3.11B | $3.11B | **$0.00B** (the same GPUs) |
| **Building and racks vs. the satellite bus** | $1.62B | $0.62B | **-$1.00B** |
| **Power, cooling and upkeep vs. solar and radiator** | $1.00B | $0.26B | **-$0.74B** |
| **Launch** | $0.00B | $1.03B | **+$1.03B** |
| **Total** | **$5.73B** | **$5.02B** | **-$0.71B (0.88x)** |

*Source: `data_center/models/ground/default.json` (`comparison.component_deltas`); differences are taken before rounding. The ground's side is a rough cost screen, not a quote for a site. It carries about `$0.48B` of upkeep and repairs, where orbit's carries none, and it pays for its whole building in these five years. [The hedge](#the-one-hedge-the-feasibility-bear-case) has both.*

![Orbit's Five-Year Cost Over The Ground's, By Case](charts/dc_ground_ratio_postures.svg)

*[Open full-size chart](charts/dc_ground_ratio_postures.svg)*

### What Moved It From 1.28x

| Step (2036) | Orbit Over The Ground |
|---|---:|
| The feasibility case: solar and the radiator at `$20,000` a kilowatt each, a `$13.9M` launch | 1.28x |
| Only the launch moves, to `$11.4M` | 1.25x |
| Only solar and the radiator move, to `$3,000` and `$1,000` | 0.91x |
| All of those | 0.87x |
| **Those, and the base case's own GPU prices and weights** | **0.88x** |

The rocket was never the main thing. The solar panels and the radiator were. They are silicon, glass, sheet metal, tubes and pumps, and next to building a rocket that is not the hard part. The parts list behind both prices is in the [assumptions ledger](assumptions.md#what-a-square-meter-costs).

---

## Why Rocket Lab

Rocket Lab is a rocket company. It is also a manufacturing and assembly company, and everything here but the GPUs is manufacturing and assembly.

- **It builds the parts.** The bus, solar, links and integration are in-house work. A radiator this size is the one piece it does not make yet. The GPUs and some networking are the main outside purchases.
- **It sets its own cadence.** A launch company normally flies when its customers are ready. With its own fleet to fill, Rocket Lab plans the rate, spreads the factory and the pads over it, and the other costs fall with it.
- **It does not need a big share of anything.** The whole 2036 fleet is about 191 MW, two tenths of one percent of a rough 100 GW of AI capacity (`RLDC-MARKET-100GW-2036`).

**What about Starship?** It will probably carry most of what goes up, and more cheaply. But the launch is 20% of a 2036 node and the GPUs are 62%, and a rival pays the same for those. So take the hardest case: give that rival its launch for free. At the same price, its margin is 54% against 42%. If it gave the whole saving away in a lower price instead, Rocket Lab could match it and still keep 27%. Neutron only has to be competitive, and once its booster lands, only the second stage is thrown away.

### What The Prices Already Count

| Line | How The Base Case Prices It | What That Leaves Out |
|---|---|---|
| **Compute: GPUs, networking and integration** | All-in (`$34.6M` a node) | Rocket Lab builds part of the networking and all of the integration: that margin is **not counted** |
| **Launch** | `$11.4M` at 90 a year: `$4.7M` of Neutron and `$6.7M` of second stage (`RLDC-LAUNCH-COST-2036`) | Nothing: the cadence is **already in it** |
| **Bus** | Our estimate of an outsider's rate, with no quote behind it (`$6.9M` a node) | Rocket Lab builds this: that margin, and any learning after 2031, is **not counted** |
| **Solar and radiator** | A production line's cost (`$2.9M` a node together) | Nothing: **no second margin claimed** |
| **Flying the fleet** | Not priced | A **stated cost**, in [the hedge](#the-one-hedge-the-feasibility-bear-case) |

The radiator is the design SpaceX showed with AI-1 in June 2026: a separate wing that runs hot and sheds heat from both sides (`1.65 kg/kW`). It has not flown.

---

## The Plan By Date: The Build-Out, Year By Year

Launches climb from 2 in 2027 to 90 in 2036, and pass 100 the year after. Each launch carries one node. As launches get more frequent each one costs less, so the cost against the ground falls and the margin widens. After 2036 it goes flat: the model's launch price stops falling at `$10.9M`, the GPUs keep getting dearer on both sides, and a 2040 launch reads 0.87x.

### Living Fleet Snapshot (Every Three Years)

A node earns for five years and then retires.

| Year | Cumulative Launches | Living Fleet (Nodes) | Living Power | Revenue / Yr | Profit / Yr | Margin |
|---|---:|---:|---:|---:|---:|---:|
| 2030 | 19 | 19 | ~13 MW | $0.32B | $0.08B | 26.1% |
| 2033 | 90 | 85 | ~60 MW | $1.50B | $0.51B | 33.7% |
| **2036** | **301** | **268** | **~191 MW** | **$5.03B** | **$1.99B** | **39.6%** |
| *2040 (extrapolation)* | *1,109* | *898* | *~651 MW* | *$18.1B* | *$7.6B* | *41.9%* |

*The 301 launches through FY2036 are the same Neutron ramp modeled for Communications. Each application runs as if it had the ramp to itself, so their headlines never add. The 2040 row runs the same model on to 2040 and flies 300 launches that year, with 122, 164 and 222 on the way (`RLDC-FORWARD-WINDOW-2040`). It leans even further than 2036 does on GPU generations nobody has announced, so it shows a direction, not a result.*

### Launches By Year (2027 To 2036)

What each year's launches add, and what **they alone** earn a year for their five years. Cadence is a scenario input, not Rocket Lab guidance:

| Launch Year | Launches (1 Node Each) | New MW | Living Fleet | Revenue / Yr | Profit / Yr | Cost Over The Ground |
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

*Orbit passes the ground in 2032. The first few years are thin: a launch costs `$25M` through 2029, and the fleet's margin runs 22% to 24%. They are flattered as well, because the hardware prices are a full production line's from the first node. Those years are small: 19 of the 301 launches fly by 2030.*

**Nothing in physics stops at 90 a year.** The model's 150-a-year setting (`RLDC-CADENCE-CEILING-150`) is an assumption about one ten-year window, not a ceiling on the business. 2036 sits in the steep part of the climb.

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

---

## The Engine: How The Numbers Are Built

Each year the model picks the newest GPU generation, fits as many GPU packages as Neutron can lift with their solar, radiator and bus, and adds up what the node costs to build and launch. Then it works out what the ground pays for the same GPUs and power, and charges 1.5 times that. In 2036 a node costs `$11.1M` a year over its five years, the ground pays `$12.7M` for the same thing, and the price is `$19.1M`. Each launch keeps its first year's price for its five years, as a contract signed at launch would.

That price is about `$35` an hour for each GPU package, if every hour is sold. A B300 priced the same way would rent for about `$5.20` today, inside May 2026's on-demand range. The 2036 package costs about eight times as much. Our [rental research](../research/economics/gpu_hour_rental_rates.md) expects hourly prices to rise more slowly than that, to `$8` to `$20` by 2036. That would not cover even the ground's cost of a GPU this dear, so if it is right, GPUs must cost less than the model has them, on both sides.

![How Each 2036 Node's Cost and Margin Are Built](charts/dc_node_engine.svg)

*[Open full-size chart](charts/dc_node_engine.svg)*

The product is **AI inference in orbit**, not frontier training.

### Core Assumptions

| Assumption | Status | Source Marker |
|---|---|---|
| 90 launches a year by 2036 | Scenario input, not Rocket Lab guidance | `RLDC-CADENCE-90` |
| 12.5 t to sun-synchronous orbit after a block upgrade | Scenario input, not a published guarantee | `RLDC-PAYLOAD-SSO-UPGRADE` |
| Five-year service life | Scenario input | `RLDC-SERVICE-LIFE-5Y` |
| One node a launch, about 719 kW in 2036 | Derived model scale | `RLDC-NODE-POWER-400KW`* |
| A GPU package costs 25% more and weighs 7.5% more each generation after Feynman | Investor-set (2026-12-25) | `RLDC-GPU-PACKAGE-PRICE`, `RLDC-GPU-PACKAGE-MASS` |
| Solar `$3,000` and radiator `$1,000` a kilowatt | Investor-set (2026-12-24), built up from parts | `RLDC-SOLAR-RADIATOR-COST` |
| A launch at `$11.4M` in 2036 | Investor-set (2026-12-24) | `RLDC-LAUNCH-COST-2036` |
| Radiator weight of `1.65 kg/kW`, solar of `11 kg/kW` | Investor-set (2026-07-14) | `RLDC-SOLAR-RADIATOR-MASS` |
| The price is 1.5 times the ground's cost, 1.2 to 1.8 around it | Investor-set (2026-12-24) | `RLDC-PRICE-GROUND-BASIS` |
| No extra charge for secure or sovereign compute | Not priced | Narrative boundary |

*\*The ID's 400 kW is an older name.*

---

## The Upside Not Priced: Why A Customer Might Care

None of what makes orbit different is charged for:

- **No grid queue and no permit fight:** no land, water, transmission line or local approval to wait for.
- **Its own power:** no utility bill once it is up.
- **Physical isolation:** sovereign, defense and high-security work, physically apart from everything on the ground.
- **Already in space:** direct links to satellites and sensors.

**What would sharpen this next:** how much each launch weighs and carries, since lighter hardware means more GPUs and the GPUs are what earn; a vendor quote for the radiator (`RLDC-SOLAR-RADIATOR-COST`); and the ground's own costs and waiting time in 2036 (`RLDC-GROUND-COST-BASIS`).

---

## The One Hedge: The Feasibility (Bear) Case

This is the model as it was published until 2026-12-24, kept whole. The production line never gets there, and for a 2036 launch the customer pays 28% more than the ground would charge:

| FY2036 | Base Case | Feasibility (Bear) Case |
|---|---:|---:|
| Solar and radiator, a kilowatt | $3,000 and $1,000 | $20,000 each |
| A Neutron launch | $11.4M | $13.9M |
| A 2036 GPU package | $549,000, 13.4 kg | $643,000, 6.6 kg |
| The price | 1.5x the ground's cost | 1.5x its own cost |
| **Cost against the ground** | **0.88x** | **1.28x** |
| Living fleet revenue | $5.03B | $7.42B |
| Living fleet profit | $1.99B | $2.47B |
| Margin | 39.6% | 33.3% |
| **Profit if both charge the ground's price** | **$1.99B** | **$0.70B** (a 12.5% margin) |

*The feasibility case brings in more for two reasons. It charges more, to cover its own higher cost: 28% more than the ground would for a 2036 launch, 31% more across the fleet. And its GPU packages are dearer and more to a launch, 66 and not 63, which lifts the ground's price too (`RLDC-FEASIBILITY-CASE-1_28X`). If the hardware stays dear and the customer still pays the ground's price, the fleet keeps `$0.70B` a year, and about nothing once flying it and its lost hours are counted. Older settings read worse, still under 2x: about 1.69x with both at `$40,000` a kilowatt, and about 1.92x with the heavy radiator the model carried before July 2026 (`RLDC-SOLAR-RADIATOR-COSTDOWN-SENSITIVITY`).*

Four things to hold against the 0.88x:

1. **It counts building and launching.** Flying the fleet costs money, and a node loses hours to shadow and fading panels. Count both, on our own estimates, and orbit is about level with the ground, near **1.03x**, with a margin of about 31% on a 2036 launch (`RLDC-ORBIT-UNCOUNTED-2036`). The 2036 fleet would then bring in about `$4.5B` a year and keep about `$1.3B`. GPUs that fail are charged to neither side.
2. **The ground pays for its whole building in these five years.** A building lasts longer. Charge it for five years out of fifteen, and the ground costs `$4.78B` instead of `$5.73B`: orbit reads 1.05x built and launched, and about 1.24x with flying and lost hours counted too. At 1.5 times that lower cost, the 2036 fleet would bring in about `$4.2B` at a 27% margin (`RLDC-GROUND-COST-BASIS`).
3. **The hardware prices are built up from parts, not quoted.** At the dear end of both ranges (`$7,500` and `$3,000` a kilowatt) it reads 0.95x. [Our July 2026 research](../research/node_design/solar_radiator_cost_refresh_2026_07.md) read dearer still: about `$20,000` for solar, from what space panels sell for, and about `$5,400` for the radiator. At those it reads about 1.1x.
4. **Nothing here has flown.** Not Neutron, not a node, not a radiator this size running this hot. Getting a GPU's heat into a loop that hot is still open work ([the AI-1 page](ai1_comparison.md#the-radiator-the-bet-we-now-share)).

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
