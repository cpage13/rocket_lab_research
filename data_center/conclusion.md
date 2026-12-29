# Orbital AI Data Center: Conclusion

Think of Rocket Lab as an advanced manufacturing lab with rockets. That is why space can win here: it turns construction into an assembly line.

On the ground, every AI data center is its own building project: land, permits, water, and a grid hookup that can take years. In orbit, it is a product. GPU modules, dense blocks of silicon and memory, are built straight into Rocket Lab's own satellites. They come off the line, ride a Neutron up, and the next launch is already behind them. We call one launch's worth a **node**: the GPU modules, with the satellite hardware around them. It could fly as one satellite or be split into several.

By 2036, on this plan, Neutron flies **90 times a year** and puts up **90 new nodes**, about **80 MW** of fresh compute. A node costs **18% less** to build and launch than the same compute costs on the ground over the same five years (**0.82x**). Count flying the fleet too, and the hours a node loses to shadow and fading panels, and it comes in just under the ground (**0.97x**, `RLDC-ORBIT-UNCOUNTED-2036`).

The whole fleet in orbit that year is **268 nodes**, the last five years of launches. It charges what a ground operator would charge for the same GPU modules and power: `1.5x` what they cost the ground. Built and launched, it brings in **$6.22B a year** at a **43.7% margin**. With flying and lost hours counted, it is **$5.57B** at **33.3%**.

This is the base case: solar and the radiator, priced and weighed the way a production line would build them. The more cautious July 2026 [feasibility (bear) case](#the-one-hedge-the-feasibility-bear-case) stays whole beside it, at **1.28x** the ground.

## Why Do This Instead Of Just Selling Launches?

It is the first question a sharp reader should ask. Selling a launch is a good business. Dollar for dollar it is even the better trade: the money comes in at once. So why build nodes at all?

Because nobody can promise you 90 customers a year. You can promise them to yourself.

**Launch prices come down.** Today they are going up: Neutron's base price is `$70M`, and its first 16 launches are booked (`ELE-064`). But the reuse that takes a launch down to `$11.4M` for Rocket Lab takes it down for everyone. So we assume a launch sold in 2036 keeps a 45% to 50% margin, close to the 50% or better Rocket Lab itself aims for (`RLDC-LAUNCH-SALE-MARGIN`). That is a price of about `$21M` to `$23M`.

**Customers come and go.** A launch provider waits for someone else's satellite to be ready. The biggest rockets mostly fly for their owners: SpaceX's own Starlink filled more than 6 in 10 of Falcon 9's launches in 2026. Rocket Lab says it wants the same in the long run, with about half of Neutron for itself (`RLDC-LAUNCH-OWNER-SHARE`).

**A full line pays for everything else.** With its own nodes to fly, Rocket Lab goes from a provider to a requirer, and sets its own cadence. The line does not stop. The pads, the factories, and the crews are spread over every launch, and each doubling of what it has built makes the next one cheaper. That is how a launch gets to `$11.4M`. It is also how a rocket company pays for a bigger rocket one day, though only Neutron is in these numbers.

Here are the same 90 launches of 2036, sold or filled:

| The Same 90 Launches (Built And Launched) | Paid Up Front | Comes In | Profit |
|---|---:|---:|---:|
| Sell all 90, at a 45% to 50% margin | $1.03B | $1.86B to $2.05B, at once | $0.84B to $1.03B |
| Fill all 90 with our own nodes, at `1.5x` the ground's cost | $5.82B | $10.64B, over five years | **$4.82B** |

With flying and lost hours counted, the nodes make **$3.35B**. That is still three to four times what the sold launches make.

**It takes more money, and Rocket Lab would not have to put up all of it.** The nodes cost more than five times as much up front. Two thirds of that, `$3.86B`, is GPU modules, and others already borrow to buy those. SpaceX announced `$40B` of debt for GPUs in October 2026. Banks typically lend 70% to 80% of what the GPUs are worth, once a strong customer has signed (`RLDC-GPU-LENDING`). Nobody has done that yet for GPUs in orbit, and the interest is not in our numbers.

**What would prove this wrong?** Selling all 90 launches, every year, for more than about **$49M** each. That is a margin of about 77%, and it would beat the nodes with everything counted. At today's `$70M` launches would win easily. We do not think reusable rockets leave anyone that much. That is the bet.

So it is not one or the other. Rocket Lab sells the launches it can, because that is direct cash, and fills the rest itself. Compute is one line of a diversified company. It is not the 85% margin of [the communications case](../communications/conclusion.md), and we do not expect it to be most of Rocket Lab's revenue. It is what keeps the rocket flying.

---

## The Bottom Line (FY2036, Built And Launched)

*This page keeps two counts apart. "Built and launched" is the GPU modules, the spacecraft, and the launch: this table, and the published files. "Everything counted" adds flying the fleet and the lost hours: [the three cases](#from-pure-cost-to-price-three-cases) show both.*

| Metric (FY2036) | Figure | What It Means |
|---|---:|---|
| **2036's launches** | **90 launches, ~80 MW** | 90 new nodes and `7,020` GPU modules, earning `$2.13B` a year for five years |
| **Living fleet revenue** | **$6.22B a year** | 268 nodes in orbit, about 237 MW and `23,493` GPU modules; about 10x Rocket Lab's FY2025 revenue (`$602M`) |
| **Living fleet profit** | **$2.72B a year** | A **43.7% margin** after the GPU modules, the spacecraft, and the launch |
| **Cost against the ground** | **0.82x** (`$5.82B` vs. `$7.10B`) | The same GPU modules and power for five years (`RLDC-GROUND-ORBIT-RATIO-2036`) |
| **GPU modules' share of a node** | **66.3%** (`$42.8M` of `$64.7M`) | The same modules on both sides; the launch is **17.6%** (`$11.4M`) |
| **2040, at 300 launches a year** | **$22.6B a year** (`$10.2B` profit) | 898 nodes, about 811 MW (`RLDC-FORWARD-WINDOW-2040`) |

*Scope note: this is a ballpark built from source-linked assumptions, in constant dollars. It is not a forecast or a DCF. A node's cost is spread evenly over its five years. Insurance, financing, taxes, and company overhead sit outside both counts.*

![Living Fleet Annual Revenue and Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

### From Pure Cost To Price: Three Cases

Start with pure cost, add a realistic margin, and check the price against the ground. The ground is the floor: none of the three cases charges less than a ground operator would.

For the 2036 fleet, pure cost comes to **1.00x** what the ground pays for the same GPU modules and power. Building and launching it is 0.84 of that (`$3.50B` a year). Flying it adds 0.05 (`$0.21B`). The hours lost to shadow and fading panels, `10.5%` of them, add 0.11. The last two are our estimates. A brand-new 2036 launch reads 0.97x, because the older launches cost more.

Keeping **30% to 40%** of the price on top of that takes about `1.4x` to `1.7x`. The investor's range is **1.5x to 1.7x**. With everything counted, the whole fleet keeps 33.3% to 41.1% across it, and a new 2036 launch 35.1% to 42.8%. A 50% year would take `2.0x`.

- **Bear** is July's feasibility case. Solar and the radiator stay dear, and it charges `1.5x` its own cost, which is `1.97x` the ground's.
- **Base** charges `1.5x` what the ground pays, the low end of the range. At that price a ground operator keeps 33%, before overhead.
- **Up** charges `1.7x`, the high end. The launches and the costs are the base case's. Only the price moves (`RLDC-PRICE-UP-CASE-1_7X`).

| The 2036 Living Fleet, A Year (268 Nodes) | Price, Times The Ground's Cost | Built And Launched | Everything Counted |
|---|---:|---:|---:|
| Bear, at July's own price | 1.97 | $7.42B at 33.3% | $6.64B at 22.8% |
| Bear, at the ground's price | 1.5 | $5.65B at 12.5% | $5.06B at -1.4% |
| **Base** | **1.5** | **$6.22B at 43.7%** | **$5.57B at 33.3%** |
| **Up** | **1.7** | **$7.05B at 50.3%** | **$6.31B at 41.1%** |
| A glut: the published files' low price | 1.2 | $4.98B at 29.6% | $4.45B at 16.6% |
| A shortage: their high price | 1.8 | $7.47B at 53.1% | $6.68B at 44.4% |

**Why the base case brings in less than July and keeps more of it:** July charged for its own expensive hardware, 31% more than a ground operator would. The base case charges what the ground charges. It flies 78 GPU modules to a launch where July flew 66, and what the cheaper, lighter spacecraft saves becomes margin.

**Good years and bad.** GPU compute runs in cycles. An H100 rented for `$7` to `$10` an hour in the 2023 shortage. The market then fell about 64% from peak to trough, and rose again in 2026 ([rental rates](../research/economics/gpu_hour_rental_rates.md)). In early 2026 the biggest clouds kept about 33% to 45% of their cloud revenue, after overhead, and the clouds that mainly rent out GPUs far less ([operating margins](../research/economics/operating_margins_and_revenue_multiple_2026.md)). A fleet that launches every year sells through good years and bad, so read the range, not one year.

### Quick Links

- **This page:** [Why not just sell launches](#why-do-this-instead-of-just-selling-launches) | [Where the cost sits](#where-the-cost-sits-the-gpus) | [What the rocket lifts](#what-the-rocket-lifts) | [Space vs. ground](#space-vs-ground) | [Why Rocket Lab](#why-rocket-lab) | [The build-out by year](#the-plan-by-date-the-build-out-year-by-year) | [How the numbers are built](#the-engine-how-the-numbers-are-built) | [Why a customer might care](#the-upside-not-priced-why-a-customer-might-care) | [The one hedge](#the-one-hedge-the-feasibility-bear-case) | [Source snapshot](#source-snapshot)
- **Companions and sources:** [The structural case (the pitch)](structural_case.md) | [The AI-1 comparison](ai1_comparison.md) | [Assumptions ledger](assumptions.md) | [Base case JSON](models/space/default.json) | [Feasibility case JSON](models/space/feasibility.json) | [Ground JSON](models/ground/default.json)

---

## Where The Cost Sits: The GPUs

Once everything around the compute comes off a production line, what dominates the bill is the compute itself. Here is where the **$64.7M** it takes to build and launch a 2036 node goes:

| 2036 Build And Launch Line | Per Node (5 Years) | 90 Nodes | Share |
|---|---:|---:|---:|
| **Compute (GPU modules, networking, and integration)** | **$42.8M** | **$3.86B** | **66.3%** |
| Neutron launch | $11.4M | $1.03B | 17.6% |
| Spacecraft bus | $6.9M | $0.62B | 10.6% |
| Solar (`$3,000` a kilowatt) | $2.7M | $0.24B | 4.1% |
| Radiator (`$1,000` a kilowatt) | $0.9M | $0.08B | 1.4% |
| **Total** | **$64.7M** | **$5.82B** | **100.0%** |

*Source: `data_center/models/space/default.json` (`physical.years."2036".cost_breakdown`); lines are rounded, the total is not their sum.*

![What The 90 Nodes Launched In 2036 Cost Over Five Years ($5.82B)](charts/dc_node_cost_shares.svg)

*[Open full-size chart](charts/dc_node_cost_shares.svg)*

**This is the flat point.** Halve solar and the radiator again and the cost against the ground barely budges, from **0.82x** to **0.80x**. The easy manufacturing savings are already taken. From here, compute drives the economics. Each generation packs more silicon, memory, and power into a module, and costs more. In the model a GPU module goes from `$108,000` in 2027 to about `$549,000` in 2036, and does about 20 times the work ([one module, piece by piece](assumptions.md#what-a-gpu-package-costs-and-weighs)).

### What The Rocket Lifts

The GPU modules are two thirds of the bill and only 8% of the weight. Of Neutron's `12.5 t`, all 78 of them weigh about one ton. Solar takes 36%, the radiator 36%, and the bus 20%.

That looks wrong until you look at one module. It is power hungry. It weighs 13 kg and draws `11.4 kW`, so it needs about 48 square meters of solar panel to feed it and 9 of radiator to cool it. SpaceX's AI-1 gave us those sizes ([the AI-1 page](ai1_comparison.md#what-ai-1-says-about-size)), and they taught us two things about the weight:

- **The radiator can be small. It is not light.** Run it hot, let it shed heat from both sides, and it does not need to be big. But there is weight inside. July counted about a bare metal sheet, `1.65 kg` a kilowatt. Count the coolant, the pumps, the pipes, and the boom, and it is **5 kg**.
- **The solar can be cheap and light.** A node works for five years, not fifteen. Plain silicon off a production line will do, and the whole wing weighs **5 kg** a kilowatt, not July's 11.

SpaceX has published no weight for either part. Both weights are our own count, [part by part](assumptions.md#what-a-square-meter-weighs). Together they fall from 12.65 kg a kilowatt to 10, and that takes a launch from 63 GPU modules to **78**, or 890 kW of compute. Weight still runs out before room does: folded up, a node takes about 46 to 57 of the fairing's 80 cubic meters.

---

## Space vs. Ground

Both sides buy the same GPU modules. What is left on Earth is a building, racks, a power bill, and cooling. What is left in orbit is a bus (the satellite's own body), solar panels, a radiator, and a launch. Here are the same 2036 launches (**90 nodes, 7,020 GPU modules, 80.1 MW**, five years) on both sides:

| Five-Year Cost, Same GPU Modules And Power | Ground | Orbit | Orbit Minus Ground |
|---|---:|---:|---:|
| **GPU modules** | $3.86B | $3.86B | **$0.00B** (same silicon) |
| **Building and racks vs. the flight bus** | $2.00B | $0.62B | **-$1.38B** |
| **Power, cooling, and upkeep vs. solar and radiator** | $1.24B | $0.32B | **-$0.92B** |
| **Launch** | $0.00B | $1.03B | **+$1.03B** |
| **Total (built and launched)** | **$7.10B** | **$5.82B** | **-$1.28B (0.82x)** |

*Source: `data_center/models/ground/default.json` (`comparison.component_deltas`); differences are taken before rounding. The ground side is an order-of-magnitude cost screen, not a site quote. It carries about `$0.60B` of upkeep, where orbit's side carries none, and it pays for its whole building inside five years; [the hedge](#the-one-hedge-the-feasibility-bear-case) tests both.*

![Orbit's Five-Year Cost Over The Ground's, By Case](charts/dc_ground_ratio_postures.svg)

*[Open full-size chart](charts/dc_ground_ratio_postures.svg)*

---

## Why Rocket Lab

Everything in an orbital data center except the GPU modules is advanced assembly-line manufacturing, and that is the work Rocket Lab already does.

- **It builds almost everything around the GPU modules.** The bus, solar, optical links, avionics, and integration are already in-house, at the size of today's spacecraft ([the inventory](../research/rocket_lab/vertical_integration_stack_2026.md)). Two pieces are not products yet at a node's size: a large deployable radiator, and power electronics for hundreds of kilowatts. GPU modules and some networking are the main outside purchases.
- **Its own margin on the bus is not counted.** The bus is priced at our estimate of an outsider's rate, `$6.9M` a node, with no quote behind it. Rocket Lab builds its own, so part of that is its to keep. Solar and the radiator already sit at a line's own cost, so nothing is claimed twice ([the structural case](structural_case.md#what-the-numbers-refuse-to-count)).
- **It never needs a large share of AI demand.** The whole 2036 fleet is about 237 MW, **0.24%** of a rough 100 GW of AI capacity in the mid-2030s (`RLDC-MARKET-100GW-2036`). Even the 2040 fleet, at 300 launches a year, stays under 1% of it.

**What about Starship?** It will probably carry most of what goes to orbit, and at a lower price a kilogram. For AI compute that matters far less than for bulk cargo. The launch is **17.6%** of a 2036 node, the GPU modules are **66.3%**, and every rival pays the same for those. So take the hardest case, and hand a rival its launch for free (a 2036 launch, built and launched):

- At the same price, its margin is **55%** against Rocket Lab's **45%**.
- If it passes the whole `$11.4M` on to its customers, Rocket Lab can match the price and still keep **39%**.
- If it cuts further, until its own margin is back at 45%, Rocket Lab can match that and still keep **34%**.

Neutron only has to be competitive, and once its booster lands, only the second stage is thrown away.

---

## The Plan By Date: The Build-Out, Year By Year

Look at one launch year alone and orbital compute looks small. The 90 launches of 2036 bring in `$2.13B` a year, built and launched. But they earn it for **five years**, on top of the four years of launches already up there. **Recurring revenue stacks like enterprise subscriptions.**

In 2036 Neutron is still climbing, so the stack is only **60% full**: 268 nodes, where a steady 90 launches a year would keep 450. Hold the launches flat at 90 and the revenue still grows on its own, to **$10.6B a year** (`$9.5B` with everything counted).

And nothing in physics stops Neutron at 90. The model's 150-a-year setting (`RLDC-CADENCE-CEILING-150`) is an assumption about the pads and rockets of one ten-year window, not a ceiling on the business. Build more of both, climb to **300 launches a year by 2040** (`122`, `164`, and `222` on the way), and the fleet reaches **898 nodes**.

At `1.5x` what the ground pays, that fleet brings in **$22.57B a year** at 45.4%, built and launched, or **$20.20B** at 35.3% with everything counted. At `1.7x` it is `$25.58B` at 51.8%, or `$22.89B` at 42.9%. It leans on GPU generations nobody has announced, and it carries 2036's estimates forward. Read it as a direction, not a result (`RLDC-FORWARD-WINDOW-2040`).

![How Orbital AI Revenue Stacks Like Enterprise Subscriptions (2031 to 2040)](charts/dc_recurring_cohort_stack.svg)

*[Open full-size chart](charts/dc_recurring_cohort_stack.svg)*

### Launches By Year (2027 To 2036, Built And Launched)

Each year's launches, and the fleet they add up to. A node earns for five years and then retires:

| Year | Launches That Year (Nodes In Orbit) | These Launches Earn / Yr | The Fleet Earns / Yr |
|---|---:|---:|---:|
| 2027 | 2 (2) | $39M | $39M at 29.2% |
| 2028 | 3 (5) | $62M | $101M at 30.4% |
| 2029 | 5 (10) | $103M | $204M at 31.1% |
| 2030 | 9 (19) | $185M | $389M at 32.8% |
| 2031 | 14 (33) | $299M | $688M at 34.8% |
| 2032 | 22 (53) | $488M | $1.14B at 37.0% |
| 2033 | 35 (85) | $776M | $1.85B at 39.1% |
| 2034 | 51 (131) | $1.17B | $2.92B at 41.0% |
| 2035 | 70 (192) | $1.66B | $4.39B at 42.5% |
| **2036** | **90 (268)** | **$2.13B** | **$6.22B at 43.7%** |

*At `1.5x` what the ground pays. The launches are a scenario, not Rocket Lab guidance. Orbit starts at 1.06x the ground's cost in 2027 and drops below it in **2030** (0.98x). The first years are thin: a launch costs `$25M` through 2029. They are flattered too, since the hardware's prices and weights are a full production line's from the first node. Only 19 of the 301 launches fly by 2030. Communications is modeled on the same ramp, each as if it had it to itself, so their headlines never add.*

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

---

## The Engine: How The Numbers Are Built

Each year the model picks the newest GPU generation and fits as many GPU modules as Neutron can lift with their solar, radiator, and bus. It adds up what that node costs to build and launch. Then it works out what the ground pays for the same GPU modules and power, and charges `1.5x` that. In 2036 a node costs `$12.9M` a year over its five years, the ground pays `$15.8M` for the same thing, and the price is `$23.7M`. Each launch keeps its first year's price for its five years, as a contract signed at launch would.

![How Each 2036 Node's Cost and Margin Are Built](charts/dc_node_engine.svg)

*[Open full-size chart](charts/dc_node_engine.svg)*

The product is **orbital AI inference**, not frontier training.

### Core Assumptions

| Assumption | Status | Source Marker |
|---|---|---|
| 90 launches a year by 2036 | Scenario input, not Rocket Lab guidance | `RLDC-CADENCE-90` |
| 12.5 t to sun-synchronous orbit after a block upgrade | Scenario input, not a published guarantee | `RLDC-PAYLOAD-SSO-UPGRADE` |
| A pad placed for sun-synchronous orbit, such as the West Coast, after a start in Virginia | Stated assumption, not a Rocket Lab plan, and not priced | `RLDC-LAUNCH-SITE` |
| Five-year service life | Scenario input | `RLDC-SERVICE-LIFE-5Y` |
| One launch's payload, about 890 kW in 2036 (`78` GPU modules) | Derived model scale | `RLDC-NODE-POWER-400KW`* |
| GPU module costs 25% more and weighs 7.5% more each generation after Feynman | Investor-set (2026-12-25) | `RLDC-GPU-PACKAGE-PRICE`, `RLDC-GPU-PACKAGE-MASS` |
| Solar `$3,000` and radiator `$1,000` a kilowatt | Investor-set (2026-12-24), built up from parts | `RLDC-SOLAR-RADIATOR-COST` |
| Solar `5 kg` and radiator `5 kg` a kilowatt | Investor-set (2026-12-29), built up from parts | `RLDC-SOLAR-RADIATOR-MASS` |
| A Neutron launch at `$11.4M` in 2036 | Investor-set (2026-12-24) | `RLDC-LAUNCH-COST-2036` |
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

**Saved for later:** a longer life (at seven years the cost against the ground reads 0.78x, before extra shielding), and refueling in orbit, once that is cheap. We have not tested whether refueling pays.

**What would sharpen this next:** a maker's price and weight for either wing (`RLDC-SOLAR-RADIATOR-COST`, `RLDC-SOLAR-RADIATOR-MASS`); how hot GPU makers will let the cooling water run; what a node is still worth after its five years ([the structural case](structural_case.md)); and what the ground costs, and how long it waits, in 2036 (`RLDC-GROUND-COST-BASIS`).

---

## The One Hedge: The Feasibility (Bear) Case

This is the model as published until 2026-12-24, preserved whole. In it, solar and the radiator stay at `$20,000/kW` each. For solar, that is about what space panels sell for today. For the radiator, it is a cautious figure, well above our own count of its parts. A 2036 launch then costs **28% more** than the ground, built and launched (`RLDC-FEASIBILITY-CASE-1_28X`):

| FY2036 (Built And Launched) | Base Case | Feasibility (Bear) Case |
|---|---:|---:|
| **Cost against the ground** | **0.82x** | **1.28x** |
| Living fleet revenue | $6.22B | $7.42B |
| Living fleet profit | $2.72B | $2.47B |
| Margin | 43.7% | 33.3% |
| **Profit if both charge the ground's 1.5x price** | **$2.72B (43.7%)** | **$0.70B (12.5%)** |

*Older settings cost more, still under 2x the ground: `1.69x` with both at `$40,000` a kilowatt, and `1.92x` with the heavy radiator the model carried before July 2026 as well (`RLDC-SOLAR-RADIATOR-COSTDOWN-SENSITIVITY`).*

### What Changed Since July (Eight Decisions)

Eight decisions separate the two cases. They touch 22 of the model's 128 inputs; **the other 106 did not move**. Taking solar and the radiator from `$20,000` a kilowatt each to a production line's `$3,000` and `$1,000` did the heavy lifting ([what a square meter costs](assumptions.md#what-a-square-meter-costs)).

| What Changed From July | July's Feasibility Case | Today's Base Case | 2036 Margin If July's Value Goes Back |
|---|---:|---:|---:|
| Radiator price, per kilowatt | $20,000 | $1,000 | 29.2% |
| Solar price, per kilowatt | $20,000 | $3,000 | 30.8% |
| Pricing rule | 1.5x own cost | 1.5x ground cost | 33.3% |
| Solar weight, per kilowatt | 11 kg | 5 kg | 34.4% |
| Neutron launch (2036) | $13.9M | $11.4M | 41.9% |
| GPU module price (2036) | $643,000 | $549,000 | 43.0% |
| GPU module weight (2036) | 6.6 kg | 13.4 kg | 44.5% |
| Radiator weight, per kilowatt | 1.65 kg | 5 kg | 48.9% |

*Each right-hand figure puts back that row alone (built and launched, against today's 43.7%). Put back both prices together and the margin is 16.3%: that pair is the bet. Put back both weights together and it is 39.6%.*

### Six Things To Hold Against The Base Case

1. **The radiator needs hot water.** 78 GPU modules a launch counts on cooling water going in at about 62 C on one of our two designs, and 76 C or more on the other. Today's GPU modules take 45 C (`THR-018`). We expect about 55 C by 2036, with low confidence. At 55 C a launch carries 68 to 76 GPU modules, and the 2036 fleet brings in `$5.40B` to `$6.05B`, built and launched. SpaceX has not said how hot AI-1 runs its water.
2. **It counts building and launching.** Flying the fleet costs money (`$0.21B` in 2036), and a node loses about `10.5%` of its hours to shadow and fading panels. Count both, and a new 2036 launch reads about **0.97x** and the fleet keeps **33.3%** (`RLDC-ORBIT-UNCOUNTED-2036`). Both are our own estimates. Failed GPUs are charged to neither side.
3. **The ground could be cheaper.** The reference charges its whole building and cooling plant to these five years, though a building lasts longer. Charge five years out of fifteen, and the ground costs **`$5.92B`** and not `$7.10B` (`RLDC-GROUND-COST-BASIS`). Orbit then reads **0.98x** built and launched, and **1.17x** with everything counted. At `1.5x` that cheaper ground, the fleet keeps 32.4%, or 19.8% with everything counted; at `1.7x`, 40.3% or 29.3%. The ground may also pay for part of its racks twice: take that whole line out, and the base case's 43.7% reads about 39% ([the ledger](assumptions.md#ground-reference-boundary)).
4. **Solar and radiator prices and weights are built up from parts, not vendor quotes.** At the high end of both price ranges (`$7,500` and `$3,000/kW`), orbit reads **0.89x**. [Our July 2026 research](../research/node_design/solar_radiator_cost_refresh_2026_07.md) read higher still: about `$20,000` for solar, from what space panels sell for, and about `$5,400` for the radiator. At those, orbit reads about **1.06x**. If either wing weighed twice our count, a launch would carry 54 GPU modules, not 78, and the fleet would keep 35.9%.
5. **Rental prices may come in lower.** At `1.5x`, a 2036 GPU module rents for about `$35` an hour if every hour sells. Owning and running one costs the ground about `$23`. Our own [rental research](../research/economics/gpu_hour_rental_rates.md) expects `$8` to `$20` by 2036, which would not cover even that. If it is right, GPU modules must cost less than the model has them, on both sides, and revenue here falls with them.
6. **Nothing here has flown.** Not Neutron, not an orbital compute node, and not a hot-running radiator this large. Moving GPU heat into a hot thermal loop remains open engineering ([the AI-1 page](ai1_comparison.md#the-radiator-the-bet-we-now-share)).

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
