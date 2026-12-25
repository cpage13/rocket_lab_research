# Orbital AI Data Center: Conclusion

Rocket Lab is an advanced, large-scale manufacturing company that makes rockets. Space wins here because it turns construction into an assembly line. On the ground, every AI data center is its own building project: land, permits, water, and a grid hookup that can take years. In orbit, it is a product. GPU modules, dense blocks of silicon and memory, are built straight into Rocket Lab's own satellites on an assembly line. They ride a Neutron up, and the next launch is already behind them.

By 2036, on this plan, Neutron flies **90 times a year** and puts up **90 new nodes**, about **65 MW** of fresh compute. A node is one launch's worth of GPU modules with the satellite hardware around them. It costs **12% less** to build and launch than the same compute costs on the ground over the same five years (**0.88x**). Count flying the fleet too, and the hours a node loses to shadow and fading panels, and it is about level with the ground (**1.03x**, `RLDC-ORBIT-UNCOUNTED-2036`).

The whole fleet in orbit that year is **268 nodes**, the last five years of launches. It charges what a ground operator would charge for the same GPU modules and power: `1.5x` what they cost the ground. Built and launched, it brings in **$5.03B a year** at a **39.6% margin**. With flying and lost hours counted, it is **$4.50B** at **28.7%**.

The reason is simple. Both sides buy the same GPU modules, and in orbit those modules are more than three fifths of the bill (**62.1%**). What is left on Earth is a building, racks, a power bill, and cooling. What is left in orbit is a bus (the satellite's own body), solar panels, a radiator, and a launch, flown at Rocket Lab's own cadence. Built and launched, that costs less than what it replaces.

This is the base case: moving from feasibility to reasonability once hardware comes off a production line. The more cautious July 2026 [feasibility (bear) case](#the-one-hedge-the-feasibility-bear-case), with solar and the radiator still at `$20,000` a kilowatt each, stays whole beside it at **1.28x** the ground.

## The Bottom Line (FY2036, Built And Launched)

*This page keeps two counts apart. "Built and launched" is the GPU modules, the spacecraft, and the launch: this table, and the published files. "Everything counted" adds flying the fleet and the lost hours: [the three cases](#from-pure-cost-to-price-three-cases) show both.*

| Metric (FY2036) | Figure | What It Means |
|---|---:|---|
| **2036 deployed scale** | **90 launches, ~65 MW** | 90 new nodes and `5,670` GPU modules, earning `$1.72B` a year for five years |
| **Living fleet revenue** | **$5.03B a year** | 268 nodes in orbit, about 191 MW and `18,978` GPU modules; about 8.3x Rocket Lab's FY2025 revenue (`$602M`) |
| **Living fleet profit** | **$1.99B a year** | A **39.6% margin** after the GPU modules, the spacecraft, and the launch |
| **Cost against the ground** | **0.88x** (`$5.02B` vs. `$5.73B`) | The same GPU modules and power for five years (`RLDC-GROUND-ORBIT-RATIO-2036`) |
| **GPU modules' share of a node** | **62.1%** (`$34.6M` of `$55.7M`) | The same modules on both sides; the launch is **20.4%** (`$11.4M`) |
| **2040, at 300 launches a year** | **$18.1B a year** (`$7.6B` profit) | 898 nodes, about 651 MW (`RLDC-FORWARD-WINDOW-2040`) |

*Scope note: this is a bounded model built from source-linked assumptions, not a forecast or a DCF. Insurance, financing, taxes, and company overhead sit outside both counts.*

![Living Fleet Annual Revenue and Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

### From Pure Cost To Price: Three Cases

Start with pure cost, add a realistic margin, and check the price against the ground. The ground is the floor: none of the three cases charges less than a ground operator would.

For the 2036 fleet, pure cost comes to **1.07x** what the ground pays for the same GPU modules and power. (A brand-new 2036 launch reads 1.03x: the older launches cost more.)

| The 2036 Fleet's Pure Cost, A Year | Times The Ground's Cost |
|---|---:|
| Build and launch (`$3.04B`) | 0.91 |
| Fly the fleet (`$0.17B`, an estimate) | + 0.05 |
| Hours lost to shadow and fading panels (`10.5%`, an estimate) | + 0.11 |
| **Everything counted** | **1.07** |

Keeping **30% to 40%** of the price on top of that takes about **1.5x to 1.7x**, the investor's range. With everything counted, the whole fleet keeps 28.7% to 37.0% across it, and a new 2036 launch 31.0% to 39.1%. A 50% year would take `2.14x`.

- **Bear** is July's feasibility case. Solar and the radiator stay dear, and it charges `1.5x` its own cost, which is `1.97x` the ground's.
- **Base** charges `1.5x` what the ground pays, the low end of the range. At that price a ground operator keeps 33%, before overhead.
- **Up** charges `1.7x`, the high end. The launches and the costs are the base case's. Only the price moves (`RLDC-PRICE-UP-CASE-1_7X`).

| The 2036 Living Fleet, A Year (268 Nodes) | Price, Times The Ground's Cost | Built And Launched | Everything Counted |
|---|---:|---:|---:|
| Bear, at July's own price | 1.97 | $7.42B at 33.3% | $6.64B at 22.8% |
| Bear, at the ground's price | 1.5 | $5.65B at 12.5% | $5.06B at -1.4% |
| **Base** | **1.5** | **$5.03B at 39.6%** | **$4.50B at 28.7%** |
| **Up** | **1.7** | **$5.70B at 46.7%** | **$5.10B at 37.0%** |
| A glut: the published files' low price | 1.2 | $4.02B at 24.5% | $3.60B at 10.8% |
| A shortage: their high price | 1.8 | $6.03B at 49.6% | $5.40B at 40.5% |

**Why the base case brings in less than July and keeps more of it:** July charged for its own expensive hardware, 31% more than a ground operator would. It also flew dearer GPU modules, 66 to a launch and not 63, so even at the ground's price it brings in more. The base case charges what the ground charges, and what the cheaper spacecraft saves becomes margin.

**Good years and bad.** GPU compute runs in cycles. An H100 rented for `$7` to `$10` an hour in the 2023 shortage. The market then fell about 64% from peak to trough, and rose again in 2026 ([rental rates](../research/economics/gpu_hour_rental_rates.md)). In early 2026 the biggest clouds kept about 33% to 45% of their cloud revenue, after overhead, and the clouds that mainly rent out GPUs far less ([operating margins](../research/economics/operating_margins_and_revenue_multiple_2026.md)). A fleet that launches every year sells through good years and bad, so read the range, not one year.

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

Look at what the rocket is actually lifting. Of Neutron's `12.5 t`, the solar arrays take about 63%, the bus 20%, and the radiator 9.5%. The 63 GPU modules weigh only `841 kg`, under 7%, because Earth's heavy steel racks and chillers stay behind. (Rocket Lab could split a node into smaller satellites, but each would need a bus of its own.)

**This is the flat point.** Halve solar and the radiator again and the cost against the ground barely budges, from **0.88x** to **0.85x**. The easy manufacturing savings are already taken. From here, compute drives the economics. Each generation packs more silicon, memory, and power into a module, and costs more. In the model a GPU module goes from `$108,000` in 2027 to about `$549,000` in 2036, and does about 20 times the work ([one module, piece by piece](assumptions.md#what-a-gpu-package-costs-and-weighs)).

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

- **It goes from a provider to a requirer.** A launch provider waits on customers to finish their payloads. With a compute fleet of its own, Rocket Lab is its own anchor customer. You set your own cadence, keep the lines running full, spread the factories and pads over every launch, and the other costs fall with it.
- **It builds almost everything around the GPU modules.** The bus, solar, optical links, avionics, and integration are already in-house, at the size of today's spacecraft ([the inventory](../research/rocket_lab/vertical_integration_stack_2026.md)). Two pieces are not products yet at a node's size: a large deployable radiator, and power electronics for hundreds of kilowatts. GPU modules and some networking are the main outside purchases.
- **It never needs a large share of AI demand.** The whole 2036 fleet is about 191 MW, **0.2%** of a rough 100 GW of AI capacity in the mid-2030s (`RLDC-MARKET-100GW-2036`). Even the 2040 fleet, at 300 launches a year, stays under 1% of it.

**What about Starship?** It will probably carry most of what goes to orbit, and at a lower price a kilogram. For AI compute that matters far less than for bulk cargo. The launch is **20.4%** of a 2036 node, the GPU modules are **62.1%**, and every rival pays the same for those. So take the hardest case, and hand a rival its launch for free (a 2036 launch, built and launched):

- At the same price, its margin is **54%** against Rocket Lab's **42%**.
- If it passes the whole `$11.4M` on to its customers, Rocket Lab can match the price and still keep **34%**.
- If it cuts further, until its own margin is back at 42%, Rocket Lab can match that and still keep **27%**.

Neutron only has to be competitive, and once its booster lands, only the second stage is thrown away.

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

Look at one launch year alone and orbital compute looks small. The 90 launches of 2036 bring in `$1.72B` a year, built and launched. But they earn it for **five years**, on top of the four years of launches already up there. **Recurring revenue stacks like enterprise subscriptions.**

In 2036 Neutron is still climbing, so the stack is only **60% full**: 268 nodes, where a steady 90 launches a year would keep 450. Hold the launches flat at 90 and the revenue still grows on its own, to **$8.6B a year** (`$7.7B` with everything counted).

And nothing in physics stops Neutron at 90. The model's 150-a-year setting (`RLDC-CADENCE-CEILING-150`) is an assumption about the pads and rockets of one ten-year window, not a ceiling on the business. Build more of both, climb to **300 launches a year by 2040** (`122`, `164`, and `222` on the way), and the fleet reaches **898 nodes**:

| The 2040 Fleet, A Year | Built And Launched | Everything Counted |
|---|---:|---:|
| At `1.5x` what the ground pays | **$18.11B** at 41.9% | **$16.21B** at 31.4% |
| At `1.7x` | **$20.53B** at 48.7% | **$18.37B** at 39.5% |

*2040 leans on GPU generations nobody has announced, and it carries 2036's flying and lost-hours estimates forward. Read it as a direction, not a result (`RLDC-FORWARD-WINDOW-2040`).*

![How Orbital AI Revenue Stacks Like Enterprise Subscriptions (2031 to 2040)](charts/dc_recurring_cohort_stack.svg)

*[Open full-size chart](charts/dc_recurring_cohort_stack.svg)*

### Launches By Year (2027 To 2036, Built And Launched)

Each year's launches, and the fleet they add up to. A node earns for five years and then retires:

| Year | Launches (1 Node Each) | These Launches Earn / Yr | Nodes In Orbit | The Fleet Earns / Yr | Fleet Margin | Cost Over The Ground |
|---|---:|---:|---:|---:|---:|---:|
| 2027 | 2 | $32M | 2 | $32M | 22.0% | 1.17x |
| 2028 | 3 | $51M | 5 | $83M | 23.4% | 1.14x |
| 2029 | 5 | $84M | 10 | $167M | 24.1% | 1.13x |
| 2030 | 9 | $151M | 19 | $318M | 26.1% | 1.08x |
| 2031 | 14 | $244M | 33 | $562M | 28.5% | 1.03x |
| 2032 | 22 | $395M | 53 | $925M | 31.2% | 0.99x |
| 2033 | 35 | $628M | 85 | $1.50B | 33.7% | 0.95x |
| 2034 | 51 | $946M | 131 | $2.36B | 36.1% | 0.92x |
| 2035 | 70 | $1.34B | 192 | $3.55B | 38.0% | 0.89x |
| **2036** | **90** | **$1.72B** | **268** | **$5.03B** | **39.6%** | **0.88x** |

*At `1.5x` what the ground pays. The launches are a scenario, not Rocket Lab guidance. Orbit drops below the ground's cost in **2032**. The first years are thin: a launch costs `$25M` through 2029, and they are flattered too, since the hardware prices are a full production line's from the first node. Only 19 of the 301 launches fly by 2030. Communications is modeled on the same ramp, each as if it had it to itself, so their headlines never add.*

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

---

## The Engine: How The Numbers Are Built

Each year the model picks the newest GPU generation and fits as many GPU modules as Neutron can lift with their solar, radiator, and bus. It adds up what that node costs to build and launch. Then it works out what the ground pays for the same GPU modules and power, and charges `1.5x` that. In 2036 a node costs `$11.1M` a year over its five years, the ground pays `$12.7M` for the same thing, and the price is `$19.1M`. Each launch keeps its first year's price for its five years, as a contract signed at launch would.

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

**What would sharpen this next:** lighter hardware, since every kilogram saved carries more GPU modules; a vendor quote for the radiator (`RLDC-SOLAR-RADIATOR-COST`); what a node is still worth after its five years ([the structural case](structural_case.md)); and what the ground costs, and how long it waits, in 2036 (`RLDC-GROUND-COST-BASIS`).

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

*Older settings cost more, still under 2x the ground: `1.69x` with both at `$40,000` a kilowatt, and `1.92x` with the heavy radiator the model carried before July 2026 as well (`RLDC-SOLAR-RADIATOR-COSTDOWN-SENSITIVITY`).*

Five things to hold against the **0.88x** base case:

1. **It counts building and launching.** Flying the fleet costs money (`$0.17B` in 2036), and a node loses about `10.5%` of its hours to shadow and fading panels. Count both, and a new 2036 launch reads about **1.03x** and the fleet keeps **28.7%** (`RLDC-ORBIT-UNCOUNTED-2036`). Both are our own estimates. Failed GPUs are charged to neither side.
2. **The ground could be cheaper.** The reference charges its whole building and cooling plant to these five years, though a building lasts longer. Charge five years out of fifteen, and the ground costs **`$4.78B`** and not `$5.73B` (`RLDC-GROUND-COST-BASIS`). Orbit then reads **1.05x** built and launched, and **1.24x** with everything counted. At `1.5x` that cheaper ground, the fleet keeps 27.4%, or 14.3% with everything counted; at `1.7x`, 35.9% or 24.4%. The ground may also pay for part of its racks twice: take that whole line out, and the base case's 39.6% reads about 34% ([the ledger](assumptions.md#ground-reference-boundary)).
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
