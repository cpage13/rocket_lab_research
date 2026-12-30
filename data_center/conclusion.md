# Orbital AI Data Center: Conclusion

Think of Rocket Lab as an advanced manufacturing lab with rockets. That is why space can compete here: it turns construction into an assembly line.

On the ground, every AI data center is its own building project: land, permits, water, and a grid hookup that can take years. In orbit, it is a product. GPU modules, dense blocks of silicon and memory, are built straight into Rocket Lab's own satellites. They come off the line, ride a Neutron up, and the next launch is already behind them. We call one launch's worth a **node**: the GPU modules and the satellite around them. It sells AI inference: running models for customers, not training the largest new ones.

By 2036, in our scenario (not Rocket Lab's guidance), Neutron flies **90 times a year** and puts up **90 new nodes**, about **74 MW** of fresh compute. Build a node, launch it, and fly it for five years, and it costs what the same compute costs on the ground, to within 1 percent: **1.01x**. Launches before it cost more. Launches after it stay about level.

At the end of 2036 the fleet in orbit is **268 nodes**, the last five years of launches. It brings in **$5.31B a year** and keeps **$1.77B** of it, a **33.3% margin**. (What it sells during 2036 is less, about `$4.57B`, since that year's launches work for only part of it.) Nothing in it sells for less than `1.5x` what it costs, so every launch keeps at least a third. At `1.7x`, the high end of the investor's range, the fleet brings in **$6.01B** and keeps 41.2%.

This is the base case: solar and the radiator, priced and weighed the way a production line would build them, with enough solar to run every GPU module to its last day. The more cautious July 2026 [feasibility (bear) case](#the-one-hedge-the-feasibility-bear-case) stays whole beside it, at **1.28x** the ground on July's own count.

*From 2026-12-24 to 2026-12-29 this page said orbit was cheaper than the ground. That was wrong: [what changed](#what-changed-since-july).*

## Why Do This Instead Of Just Selling Launches?

Selling a launch is a good business. Dollar for dollar it is even the better one: a sold launch pays at once, a node over five years. So why build nodes at all?

Because nobody can promise you 90 customers a year. You can promise them to yourself.

**Customers come and go.** A launch provider waits for someone else's satellite to be ready. Falcon 9, the busiest rocket flying, climbed from 31 launches in 2021 to 165 in 2025 once reuse was routine and SpaceX's own Starlink filled the schedule (`COMM-051`: codes like this are rows in our [source ledger](../research/SOURCE_INDEX.md)). In 2026, to 7 December, it flew fewer than 50 times for anyone else. Rocket Lab's CEO expects about half of Neutron to fly for Rocket Lab itself in the long run, after quite some time of mostly customer launches (`RLDC-LAUNCH-OWNER-SHARE`).

**Launch prices should come down.** Today they are going up. Neutron's base price is `$70M`, and its first 16 launches are booked (`ELE-064`). Reuse has not lowered Falcon 9's list price either: `$67M` in 2022, `$74M` in 2026 ([our launch-price research](../research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md)). But what takes a launch's cost down to `$11.4M` for Rocket Lab takes it down for others too, and we expect the price to follow once they compete. So we assume a launch sold in 2036 keeps a 45% to 50% margin, close to the 50 or better Rocket Lab itself aims for (`RLDC-LAUNCH-SALE-MARGIN`). That is a price of about `$21M` to `$23M`.

**A full line pays for everything else.** With its own nodes to fly, Rocket Lab goes from a provider to a requirer, and sets its own cadence. The line does not stop. The pads, the factories, and the crews are spread over every launch, and each doubling of what it has built makes the next one cheaper. That is how a launch gets to `$11.4M`. At 25 a year it would cost `$17.00M` to `$18.80M` ([the Neutron study](../neutron/conclusion.md)).

**The compute has to sell too, but in a far bigger market.** The whole 2036 fleet is about 219 MW, or **0.22%** of a rough 100 GW of AI capacity in the mid-2030s (`RLDC-MARKET-100GW-2036`).

Here are the same 90 launches of 2036, sold or filled:

| The Same 90 Launches | Paid Up Front | Comes In | Profit |
|---|---:|---:|---:|
| Sell all 90, at a 45% to 50% margin | $1.03B | $1.86B to $2.05B, at once | $0.84B to $1.03B |
| Fill all 90 with its own nodes, at `1.5x` their cost | $5.54B | $8.80B, over five years | **$2.93B** |

The nodes' profit is after building them, launching them, and the `$0.33B` it takes to fly them. That is about three times what the sold launches make. It is also about what the same GPU modules would make on the ground at `1.5x` their cost there, `$3.05B`. But on the ground they would not fill a single rocket.

**It takes more money, and Rocket Lab might not have to put up all of it.** The nodes cost more than five times as much up front. Nearly two thirds of that, `$3.56B`, is GPU modules, and others already borrow to buy those. SpaceX announced `$40B` of debt for GPUs in October 2026. Banks typically lend 70% to 80% of what the GPUs are worth, once a strong customer has signed (`RLDC-GPU-LENDING`). Nobody has lent against GPUs in orbit, which a lender could not take back and sell. No interest is in our numbers.

**What would prove this wrong?** Two things. One is selling all 90 launches, every year, for more than about **$44M** each, a margin of about 74%. Above that the sold launches beat the nodes. That takes a dollar in year five to be worth a dollar today. Count the wait and the extra `$4.5B` at risk, and a lower price would do it. At today's `$70M`, launches would win easily. Our bet is that by 2036 competition leaves nobody that much. The other is compute that sells for only about **1.2x** what the ground pays, not `1.5x`.

So it is not one or the other. Rocket Lab would sell the launches it can, because that is direct cash, and fill the rest itself. Compute is one line of a diversified company. It does not keep the 85% margin of [the communications case](../communications/conclusion.md). What it does is keep the rocket flying.

---

## The Bottom Line (FY2036)

*Counted: the GPU modules, the satellite, the launch, flying it for five years, and the hours it spends in Earth's shadow. The bear case keeps July's own, shorter count.*

| Metric (FY2036) | Figure | What It Means |
|---|---:|---|
| **2036's launches** | **90 launches, ~74 MW** | 90 new nodes and 6,480 GPU modules, earning $1.76B a year for five years |
| **Living fleet revenue, at the end of 2036** | **$5.31B a year** | 268 nodes in orbit, about 219 MW. A pace about 9 times Rocket Lab's FY2025 revenue ($602M) |
| **Living fleet profit, at the end of 2036** | **$1.77B a year** | A **33.3% margin** after everything counted above |
| **Cost against the ground** | **1.01x** ($6.13B vs. $6.10B) | The same GPU modules doing the same work for five years (`RLDC-GROUND-ORBIT-RATIO-2036`) |
| **2040, at 300 launches a year** | **$18.8B a year** ($6.3B profit) | 898 nodes, about 753 MW (`RLDC-FORWARD-WINDOW-2040`) |

*Scope note: this is a ballpark built from source-linked assumptions, in constant dollars. It is not a forecast or a DCF. A node's cost is spread evenly over its five years. Not counted: insurance, financing, taxes, company overhead, lost launches, GPU modules that fail in orbit, and what the ground gets for its old ones.*

![Living Fleet Annual Revenue and Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

### The Price: Three Cases

Start with pure cost. Then add a margin worth building for. The investor this study is for set that at **1.5x to 1.7x** the cost, which keeps a third to two fifths of every sale. Nobody builds what they do not make money on.

So a node sells at `1.5x` whichever costs more, the ground or the node itself. When orbit is cheaper than the ground, the difference is Rocket Lab's to keep. When it is dearer, the price covers that too, and a launch still keeps a third.

- **Bear** is July's case. Solar and the radiator stay dear, and it charges `1.5x` its own cost.
- **Base** charges `1.5x`, the low end of the range.
- **Up** charges `1.7x`, the high end. Only the price moves (`RLDC-PRICE-UP-CASE-1_7X`).

| The Fleet At The End Of 2036, A Year | Price | Comes In | Kept |
|---|---|---:|---:|
| Bear | 1.5x its own cost | $7.42B | $2.47B, 33.3% |
| **Base** | **1.5x whichever costs more** | **$5.31B** | **$1.77B, 33.3%** |
| **Up** | **1.7x whichever costs more** | **$6.01B** | **$2.48B, 41.2%** |

**Why the base case brings in less than July:** July charged for its own expensive hardware, 1.92x what the ground pays. The base case sells the same kind of compute for far less, and keeps the same third.

**Good years and bad.** GPU compute runs in cycles. NVIDIA's H100 rented for `$7` to `$10` an hour in the 2023 shortage. The market then fell about 64% from peak to trough, and rose again in 2026 ([rental rates](../research/economics/gpu_hour_rental_rates.md)). In early 2026 the biggest clouds kept about 33% to 45% of their cloud revenue, after overhead, and the clouds that mainly rent out GPUs far less ([operating margins](../research/economics/operating_margins_and_revenue_multiple_2026.md)). A fleet that launches every year sells through good years and bad, so read the range, not one year.

### Quick Links

- **This page:** [Where the cost sits](#where-the-cost-sits-the-gpus) | [What the rocket lifts](#what-the-rocket-lifts) | [Why Rocket Lab](#why-rocket-lab) | [The build-out by year](#the-plan-by-date-the-build-out-year-by-year) | [The one hedge](#the-one-hedge-the-feasibility-bear-case) | [Core assumptions](#core-assumptions) | [Source snapshot](#source-snapshot)
- **Companions and sources:** [The structural case (the pitch)](structural_case.md) | [The AI-1 comparison](ai1_comparison.md) | [Assumptions ledger](assumptions.md)

---

## Where The Cost Sits: The GPUs

Once everything around the compute comes off a production line, what dominates the bill is the compute itself. Here is where the **$65.2M** a 2036 node costs goes:

| A 2036 Node, Five Years | Per Node | 90 Nodes | Share |
|---|---:|---:|---:|
| **Compute (GPU modules, networking, and integration)** | **$39.6M** | **$3.56B** | **60.6%** |
| Neutron launch | $11.4M | $1.03B | 17.5% |
| Spacecraft bus | $6.9M | $0.62B | 10.5% |
| Flying it: ground stations, crews, links | $3.7M | $0.33B | 5.7% |
| Solar | $2.9M | $0.26B | 4.4% |
| Radiator | $0.8M | $0.07B | 1.3% |
| **Total** | **$65.2M** | **$5.87B** | **100.0%** |

*Source: `data_center/models/space/default.json` (`physical.years."2036".cost_breakdown`); lines are rounded, the total is not their sum.*

To do the same work as the ground, the nodes also have to make up their hours in shadow. That adds `$0.27B`, and makes the `$6.13B` we [set against the ground](#space-vs-ground).

![What The 90 Nodes Launched In 2036 Cost Over Five Years](charts/dc_node_cost_shares.svg)

*[Open full-size chart](charts/dc_node_cost_shares.svg)*

**This is the flat point.** Halve what solar and the radiator cost again, and the cost against the ground barely budges, from **1.01x** to **0.98x**. The easy manufacturing savings are already taken. From here, compute drives the bill. (Their weight is another matter: every kilogram saved carries more compute.) Each generation packs more silicon, memory, and power into a module, and costs more. In the model a GPU module goes from `$108K` in 2027 to about `$549K` in 2036, and does about 20 times the work ([one module, piece by piece](assumptions.md#what-a-gpu-package-costs-and-weighs)).

### What The Rocket Lifts

The GPU modules are most of the bill and only 8% of the weight. Of the `12.5 t` we have Neutron lift, all 72 GPU modules weigh about one ton. Solar takes 39%, the radiator 33%, and the bus 20%.

That looks wrong until you look at one module. It weighs 13 kg. It is rated at `11.4 kW` and draws 85% of that on average, as it would on the ground. So it needs about 57 square meters of solar panel to feed it and 9 of radiator to cool it. Those sizes start from the proportions of SpaceX's AI-1 ([the AI-1 page](ai1_comparison.md#what-ai-1-says-about-size)). SpaceX has published no weight for either part, so we added it up ourselves, [part by part](assumptions.md#what-a-square-meter-weighs). Three things came out of it:

- **The panel is sized for its last day.** Solar panels fade in orbit, about 27% over five years on our estimate. So a node flies 17% more panel for each kilowatt than AI-1 does. Every GPU module still gets its average power on its last day, and no hour is lost to a fading panel.
- **The solar can be cheap and light.** A node works for five years, not fifteen. Plain silicon off a production line will do, and at AI-1's size the whole wing weighs **5 kg** a kilowatt, not July's 11.
- **The radiator can be small. It is not light.** Run it hot, let it shed heat from both sides, and it does not need to be big. But there is weight inside. July counted about a bare metal sheet, `1.65 kg` a kilowatt. Count the coolant, the pumps, the pipes, and the boom, and it is **5 kg**. (How hot is the first thing to [hold against this case](#six-things-to-hold-against-the-base-case).)

That comes to **72 GPU modules** a launch, or 821 kW of compute. Weight runs out before room does: with both wings folded, a node takes about 58 of the 80 cubic meters we allow in the fairing (`RLDC-FAIRING-VOLUME-80M3`).

---

## Space vs. Ground

Both sides buy the same GPU modules and do the same work. What is left on Earth is a building with its cooling, a network, a power bill, and upkeep. What is left in orbit is a bus (the satellite's own body), solar panels, a radiator, a launch, and flying it. Here are the 2036 launches, 6,480 GPU modules for five years, on both sides:

| Five Years Of The Same Work | Ground | Orbit |
|---|---:|---:|
| **GPU modules** | $3.56B | $3.56B |
| **A building and its network, or a satellite's bus** | $1.69B | $0.62B |
| **Power and upkeep, or solar, the radiator, and flying it** | $0.85B | $0.67B |
| **Launch** | none | $1.03B |
| **Hours in Earth's shadow, made up** | none | $0.27B |
| **Total** | **$6.10B** | **$6.13B (1.01x)** |

*Source: `data_center/models/ground/default.json` (`comparison.component_deltas`); lines are rounded, the totals are not their sums. The ground side is an order-of-magnitude cost screen, not a site quote. It pays for its whole building inside the five years; [the hedge](#the-one-hedge-the-feasibility-bear-case) tests that.*

![Orbit's Cost Over The Ground's, By Launch Year](charts/dc_ground_ratio.svg)

*[Open full-size chart](charts/dc_ground_ratio.svg)*

---

## Why Rocket Lab

Everything in an orbital data center except the GPU modules is advanced assembly-line manufacturing, and that is the kind of work Rocket Lab already does.

- **It builds almost everything around the GPU modules.** The bus, solar, optical links, avionics, and integration are already in-house, at the size of today's spacecraft ([the inventory](../research/rocket_lab/vertical_integration_stack_2026.md)). Two pieces are not products yet at a node's size: a large deployable radiator, and power electronics for hundreds of kilowatts. GPU modules and some networking are the main outside purchases.
- **Its own margin on the bus is not counted.** The bus is priced at our estimate of an outsider's rate, `$6.9M` a node, with no quote behind it. Rocket Lab builds its own, so part of that is its to keep. Solar and the radiator already sit at a line's own cost, so nothing is claimed twice ([the structural case](structural_case.md#what-the-numbers-refuse-to-count)).

**What about Starship?** It will probably carry most of what goes to orbit, and at a lower price a kilogram. For AI compute that matters far less than for bulk cargo. The launch is **17.5%** of what a 2036 node costs. The GPU modules are **60.6%**, and a rival has to buy those too. So take the hardest case, and hand a rival its ride for free. At the same price it keeps 45% against Rocket Lab's 33%. If it keeps only a third, as we do, it charges 17.5% less. That is the launch's whole share of the bill, and no ride is free. Neutron only has to be competitive, and once its booster lands, only the second stage is thrown away.

---

## The Plan By Date: The Build-Out, Year By Year

Look at one launch year alone and orbital compute looks small. The 90 launches of 2036 bring in `$1.76B` a year. But they earn it for **five years**, on top of the four years of launches already up there. **Recurring revenue stacks like enterprise subscriptions.**

In 2036 Neutron is still climbing, so the stack is only **60% full**: 268 nodes, where a steady 90 launches a year would keep 450. Hold the launches flat at 90 and the revenue still grows on its own, to **$8.8B a year**.

And nothing in physics stops Neutron at 90. Build more pads and rockets, climb to **300 launches a year by 2040** (`122`, `164`, and `222` on the way), and the fleet reaches **898 nodes**.

At `1.5x` that fleet brings in **$18.8B a year** and keeps 33.7%. At `1.7x` it brings in `$21.3B`. It leans on GPU generations nobody has announced. Read it as a direction, not a result (`RLDC-FORWARD-WINDOW-2040`).

![How Orbital AI Revenue Stacks Like Enterprise Subscriptions (2031 to 2040)](charts/dc_recurring_cohort_stack.svg)

*[Open full-size chart](charts/dc_recurring_cohort_stack.svg)*

### Launches By Year (2027 To 2036)

Each year's launches, and the fleet they add up to:

| Year | Launches That Year (Nodes In Orbit) | Cost Over The Ground's | These Launches Earn / Yr | The Fleet Earns / Yr |
|---|---:|---:|---:|---:|
| 2027 | 2 (2) | 1.31x | $42M | $42M |
| 2028 | 3 (5) | 1.27x | $66M | $108M |
| 2029 | 5 (10) | 1.26x | $107M | $215M |
| 2030 | 9 (19) | 1.21x | $185M | $400M |
| 2031 | 14 (33) | 1.16x | $287M | $687M |
| 2032 | 22 (53) | 1.12x | $449M | $1.09B |
| 2033 | 35 (85) | 1.08x | $691M | $1.72B |
| 2034 | 51 (131) | 1.05x | $1.01B | $2.62B |
| 2035 | 70 (192) | 1.02x | $1.39B | $3.83B |
| **2036** | **90 (268)** | **1.01x** | **$1.76B** | **$5.31B** |

*Every launch keeps a third at `1.5x`. The first years cost the most: a launch is `$25M` through 2029. They are flattered too, since the hardware's prices and weights are a full production line's from the first node. Only 19 of the 301 launches fly by 2030. Communications is modeled on the same ramp, each as if it had it to itself, so their headlines never add.*

**Before 2036 a node costs more than the ground, so it sells for more.** To keep its third, a 2031 launch has to charge 16% more than a ground operator would, and a 2035 launch 2% more. The early nodes need customers who want what [only orbit has](#the-upside-not-priced-why-a-customer-might-care). From 2037 the two stay about level.

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

---

## The Engine: How The Numbers Are Built

Each year the model picks the newest GPU generation. It sizes one satellite around each kilowatt: enough solar to feed it on its last day, enough radiator to cool it. It fits as many GPU modules as Neutron can lift that way. It adds up what that node costs to build, launch, and fly. Then it works out what the ground pays for the same work, and charges `1.5x` whichever is higher. In 2036 a node costs `$13.04M` a year over its five years, the ground pays `$12.97M` for the hours that node works, and the price is `$19.56M`. Each launch keeps its first year's price for its five years, as a contract signed at launch would.

The model checks itself before it publishes. It refuses if the panel ever gives less than the node draws on average, if a part has two sizes, if either side pays for one thing twice, or if a launch keeps less than a third.

![How Each 2036 Node's Cost and Margin Are Built](charts/dc_node_engine.svg)

*[Open full-size chart](charts/dc_node_engine.svg)*

---

## The Upside Not Priced: Why A Customer Might Care

A 2036 launch charges next to nothing for what makes orbital compute different. The launches before it already lean on it: they have to charge 2% to 31% more than a ground operator would. What a customer gets for it:

- **No grid queue and no local permit fight:** no land, water, transmission substation, or local approval to wait for. (Launches and radio links still need licenses.)
- **Its own power:** once deployed, no regional power cap.
- **Physical isolation:** sovereign, defense, and high-security workloads separated physically from terrestrial infrastructure.
- **Already in orbit:** direct optical links to satellites and space-based sensors.

**Saved for later:** a longer life, and refueling in orbit once that is cheap. Neither is in these numbers.

**What would sharpen this next:** a maker's quote for solar and for the radiator, how hot GPU makers will let the cooling water run, what a node is still worth after its five years, and what the ground costs, and how long it waits, in 2036.

---

## The One Hedge: The Feasibility (Bear) Case

This is the model as published until 2026-12-24, preserved whole, with the ground's bill as it stood then. In it, solar and the radiator stay at `$20,000/kW` each. For solar, that is about what space panels sell for today. For the radiator, it is a cautious figure, well above what we find its parts add up to. A 2036 launch then costs **28% more** than the ground (**1.28x**, `RLDC-FEASIBILITY-CASE-1_28X`). That is July's own count: building and launching alone, against a ground bill that paid for two things twice. On this page's count it would be about **1.48x**. At its own dearer price, that fleet still makes `$2.47B` a year, a 33.3% margin.

### What Changed Since July

Taking solar and the radiator from `$20,000` a kilowatt each to a production line's `$3,000` and `$1,000` did the heavy lifting ([what a square meter costs](assumptions.md#what-a-square-meter-costs)). The table has solar as flown, on a panel bigger than the one its price was set on.

| What Changed From July | July's Feasibility Case | Today's Base Case |
|---|---:|---:|
| Solar cost, per kilowatt, as flown | $20,000 | $3,511 |
| Radiator cost, per kilowatt | $20,000 | $1,000 |
| Solar weight, per kilowatt, as flown | 11 kg | 5.9 kg |
| Radiator weight, per kilowatt | 1.65 kg | 5 kg |
| Solar panel, sized for | full power, on its first day | average power, to its last day |
| Flying it, and the hours in shadow | left out | counted |
| Price | 1.5x its own cost | 1.5x the ground's or its own, whichever is higher |
| Neutron launch (2036) | $13.9M | $11.4M |
| GPU module price (2036) | $643K | $549K |
| GPU module weight (2036) | 6.6 kg | 13.4 kg |
| The ground's cooling, and power to its racks | paid for twice | paid for once |

*A correction. From 2026-12-24 to 2026-12-29 this page said orbit was cheaper than the ground: last 0.82x, or 0.97x with flying and lost hours added on. That was wrong. The solar panel was too small to feed its GPU modules from their third year on, and the ground's bill had its cooling, and the power to its racks, in it twice. Both are put right in the base case. The bear case keeps July's bill as it stood.*

### Six Things To Hold Against The Base Case

1. **The radiator needs hot water.** It runs at 70 C. Today's GPUs take water at 45 C (`THR-018`). We expect about 55 C by 2036, with low confidence. A radiator run at 55 C is bigger and heavier: a launch carries 66 GPU modules and costs 1.03x the ground. SpaceX has not said how hot AI-1 runs its water.
2. **Flying a node, its hours in shadow, and how fast its panel fades are our own estimates.** If flying costs as much as upkeep does on the ground, a 2036 launch comes to 1.04x (`RLDC-ORBIT-FLYING`, `RLDC-ORBIT-SHADOW`, `RLDC-SOLAR-PANEL-SIZE`). GPU modules that fail in orbit stay failed, and their lost hours are not counted ([how much that could be](assumptions.md#ground-reference-boundary)).
3. **The ground could be cheaper.** It is charged its whole building in these five years, though a building lasts longer. Over ten, orbit reads 1.13x. Three more things on its bill lean our way: repairs to its GPUs, a whole campus's network, and a building sized for full power. With all three out, orbit reads 1.19x ([the ledger](assumptions.md#ground-reference-boundary)).
4. **What solar and the radiator cost and weigh is built up from parts, not vendor quotes.** At the high end of both cost ranges (`$7,500` and `$3,000/kW`), orbit reads **1.10x**. [Our July 2026 research](../research/node_design/solar_radiator_cost_refresh_2026_07.md) read higher still: about `$20,000` for solar, from what space panels sell for, and about `$5,400` for the radiator. At those, orbit reads about **1.31x**. If solar weighed twice as much, a launch would carry 49 GPU modules and cost 1.14x the ground; if the radiator did, 51 GPU modules and 1.12x.
5. **Rental prices may come in lower.** A 2036 GPU module rents for about `$32` an hour if every hour it works sells. Owning and running one costs the ground about `$21`. Our own [rental research](../research/economics/gpu_hour_rental_rates.md) expects `$8` to `$20` by 2036, which would not cover even that. If it is right, GPU modules must cost less than the model has them, on both sides, and revenue here falls with them.
6. **Nothing here has flown.** Not Neutron, not an orbital compute node, and not a hot-running radiator this large. The `12.5 t` lift takes a block upgrade Rocket Lab has not announced. Without it, at about `9.7 t`, a launch would carry 52 GPU modules and cost 1.11x the ground (`RLDC-PAYLOAD-SSO-UPGRADE`). Moving GPU heat into a hot thermal loop remains open engineering ([the AI-1 page](ai1_comparison.md#the-radiator-the-bet-we-now-share)).

---

## Core Assumptions

| Assumption | Status | Source Marker |
|---|---|---|
| 90 launches a year by 2036 | Scenario input, not Rocket Lab guidance | `RLDC-CADENCE-90` |
| 12.5 t to sun-synchronous orbit after a block upgrade | Scenario input, not a published guarantee | `RLDC-PAYLOAD-SSO-UPGRADE` |
| A pad placed for sun-synchronous orbit, such as the West Coast, after a start in Virginia | Stated assumption, not a Rocket Lab plan, and not priced | `RLDC-LAUNCH-SITE` |
| Five-year service life | Scenario input | `RLDC-SERVICE-LIFE-5Y` |
| GPU module costs 25% more and weighs 7.5% more each generation after Feynman | Investor-set (2026-12-25) | `RLDC-GPU-PACKAGE-PRICE`, `RLDC-GPU-PACKAGE-MASS` |
| Solar `$3,000` and radiator `$1,000` a kilowatt, at AI-1's sizes | Investor-set (2026-12-24), built up from parts | `RLDC-SOLAR-RADIATOR-COST` |
| Solar `5 kg` and radiator `5 kg` a kilowatt, at AI-1's sizes | Investor-set (2026-12-29), built up from parts | `RLDC-SOLAR-RADIATOR-MASS` |
| GPU modules draw 85% of their rating on average, in orbit as on the ground | Scenario input | `RLDC-GROUND-UTILIZATION-0_85` |
| Enough solar to meet that draw on a node's last day | Investor-set (2026-12-29); how fast a panel fades is our estimate | `RLDC-SOLAR-PANEL-SIZE` |
| 4.3% of the year lost in Earth's shadow, with no battery for it | Investor-set (2026-12-29); how much is our calculation | `RLDC-ORBIT-SHADOW` |
| Flying costs `$0.9M` a megawatt a year | Our own estimate | `RLDC-ORBIT-FLYING` |
| A Neutron launch at `$11.4M` in 2036 | Investor-set (2026-12-24) | `RLDC-LAUNCH-COST-2036` |
| Selling price `1.5x` whichever costs more, the ground or the node (`1.7x` in the Up case) | Investor-set (2026-12-24, 2026-12-25, 2026-12-29) | `RLDC-PRICE-GROUND-BASIS`, `RLDC-PRICE-UP-CASE-1_7X` |

---

## Source Snapshot

| Item | File | What It Is |
|---|---|---|
| Base case | [`data_center/models/space/default.json`](models/space/default.json) | The published model: formula, units and source for every number |
| Feasibility case | [`data_center/models/space/feasibility.json`](models/space/feasibility.json) | The same, for the bear case |
| Ground reference | [`data_center/models/ground/default.json`](models/ground/default.json) | The same 2036 launches costed on Earth |
| Settings | [`default.yaml`](../code/scenarios/default.yaml), [`feasibility.yaml`](../code/scenarios/feasibility.yaml), [`ground_default.yaml`](../code/scenarios/ground_default.yaml), [`feasibility_ground.yaml`](../code/scenarios/feasibility_ground.yaml) | The inputs of each case, and of the ground each is held against |
| Every figure here | [`page_figures.tsv`](page_figures.tsv) | Where each dollar, ratio, percent, and count on this page comes from |
| Assumptions ledger | [`data_center/assumptions.md`](assumptions.md) | Every default assumption and its source status |
