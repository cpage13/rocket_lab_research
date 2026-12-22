# Data Center Conclusion

Can Rocket Lab turn Neutron into an assembly line for orbital AI inference? Not as a slogan, and not by chasing frontier-model training: as a vertically integrated machine where Rocket Lab is its own customer for the bus, solar, radiator and thermal stack, integration, launch, operations, and possibly communications, buying mainly GPUs and some networking from outside.

Under the baseline model, that machine looks strong enough to justify serious follow-on work. By **2036**, the modeled ramp deploys **90 launches and 90 new nodes a year** (about **68 MW** of newly deployed compute, 67.7 in the cohort table), every cohort earns a **33% margin** across its five-year life, and the modeled five-year build-and-launch program (orbital operations beyond build and launch are excluded and held at zero) runs at about **1.28x** the cost of an equivalent ground build. Read separately from that deployed-year headline, the living fleet in **2036** reaches **268 living nodes** (~200 MW) generating **$7.42B a year of revenue** ($2.47B of profit) at the same flat 33% margin.

![Modeled Annual Neutron Launches and New Nodes (2027 to 2036)](charts/dc_launches_ramp.svg)

*[Open full-size chart](charts/dc_launches_ramp.svg)*

## The Verdict Up Front

This is a bounded feasibility exercise built from visible, source-linked assumptions, not a precision forecast or a DCF.

- **2036 deployed cadence and scale:** The baseline model deploys **90 launches and 90 new nodes a year** (about **68 MW**, 67.7 in the cohort table) on a 12.5 t SSO block-upgrade envelope (`RLDC-CADENCE-90`, `RLDC-PAYLOAD-SSO-UPGRADE`), earning a **33% margin** (33.3% exact) from a flat **1.5x** revenue multiple across each cohort's five-year life ([the build-out ramp](#the-plan-by-date-the-build-out-year-by-year)).
- **2036 cohort earnings:** That single 2036 cohort (90 nodes) earns about **$2.52B a year** of revenue and about **$840M of profit a year** for five years ([year-by-year cohorts](#the-plan-by-date-the-build-out-year-by-year)).
- **2036 living-fleet run-rate (separate from the cohort above):** Adding every cohort still inside its five-year life gives **268 living nodes** (~200 MW), **$7.42B a year of revenue** (about $7.4B, about 12 times Rocket Lab's entire FY2025 revenue of $602M, [`hyperscaler_margins.md`](../research/economics/hyperscaler_margins.md), FY2025 revenue), and **$2.47B of annual profit** ([Fleet Snapshot](#the-runway-fleet-snapshot-and-beyond-2036)).
- **Space vs. ground cost gap (never a ground-cost-match claim):** Over five years, the same 2036 cohort costs about **$8.40B** in orbit against about **$6.56B** on the ground, about **1.28x**, meaning an orbital token would cost about **28% more** at the same margin ([Ground Reference](#space-vs-ground-where-the-cost-sits-and-the-levers)). Only the labeled full AI-1-equivalent bracket reads cheaper than the ground equivalent (about **0.91x**, [ai1_comparison.md](ai1_comparison.md)), while the conservative fallback posture stays under **2x** (about **1.69x** to **1.92x**, [The Conservative Exception](#the-one-hedge-the-conservative-exception)).

### Quick Links

- **This page:** [Why Rocket Lab's machine matters](#why-rocket-labs-machine-matters) | [The build-out ramp (2027 to 2036)](#the-plan-by-date-the-build-out-year-by-year) | [How the numbers are built](#the-engine-how-the-numbers-are-built) | [Core default assumptions](#core-default-assumptions) | [Space vs. ground and cost levers](#space-vs-ground-where-the-cost-sits-and-the-levers) | [Unpriced upside and customer value](#the-upside-not-priced-why-a-customer-might-care) | [Fleet snapshot and roadmap](#the-runway-fleet-snapshot-and-beyond-2036) | [The conservative exception](#the-one-hedge-the-conservative-exception) | [Source Snapshot](#source-snapshot)
- **Companions and sources:** [The structural case (the pitch)](structural_case.md) | [The AI-1 comparison (0.91x bracket)](ai1_comparison.md) | [Assumptions ledger](assumptions.md) | [Space promoted JSON](models/space/default.json) | [Ground promoted JSON](models/ground/default.json)

## Why Rocket Lab's Machine Matters

The interesting part is not "a data center in space" as a slogan: it is the manufacturing and launch machine Rocket Lab could build around it.

Rocket Lab is its own customer across almost the entire stack: integrate GPUs and networking on the ground, package them into orbital nodes, attach them to a Rocket Lab bus with solar, radiator, thermal, and communications, launch on Neutron, run operations, and improve the whole stack through repeated cadence. GPUs and some networking are the main outside purchases. Why that machine beats ground construction, and everything these numbers deliberately refuse to count in its favor (the learning curve, the captured supplier margin, the premium revenue lanes, and the runway past this table), is the subject of [the structural case](structural_case.md). This document is the numbers. The structural case is the pitch. Read them in either order.

In plain terms, the baseline numbers mean two concrete things:

- **33% full-cost margin:** Each year's nodes sell their computing at **1.5 times** their modeled five-year build-and-launch cost (orbital operations beyond build and launch, insurance, financing, taxes, and customer ground-station integration sit outside the model).
- **About 1.28x ground cost:** Building and launching the nodes (before unmodeled orbital operations) costs about a quarter more over five years than what the same computing power costs on the ground. With both sides priced at the same margin on equal useful work, a customer would pay about **28% more** per unit of orbital AI work than for the ground equivalent.

The baseline's thermal architecture follows the industry's direction rather than fighting it. SpaceX's June 2026 AI-1 reveal (an unflown satellite design) points to a deployed, double-sided, run-hot radiator, and this model semi-copies that design: a dedicated radiator wing, edge-on to the sun, not backed against the solar array where it would lose a radiating face. The default radiator is set within 10 percent of AI-1's implied mass. Run the model at full AI-1 equivalence on the same cost dials and it reads about **0.91x**, cheaper than the ground equivalent: that bracket lives in its own companion, [the AI-1 comparison](ai1_comparison.md).

## The Plan By Date: The Build-Out, Year By Year

The story is a steep S-curve ramp, not a flat launch rate: launches climb from 2 in 2027 to 90 in 2036, and the next year pushes past 100.

Each year deploys more nodes, and each year's cohort earns a fixed **1.5x** multiple on its own cost for its full five-year life at a constant **33% margin**. Growth comes from cadence and better GPUs, not from a moving margin. This is what each launch year deploys and what that year's nodes earn per year, on their own (launch cadence is a scenario assumption, not Rocket Lab guidance):

| Launch year | Launches (1 node each) | MW put up | Living fleet | Cohort rev/yr | Cohort profit/yr |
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
| 2036 | 90 | 67.7 | 268 | $2.52B | $840M |

![Newly Deployed Orbital Compute Power per Year (MW, 2027 to 2036)](charts/dc_deployed_mw.svg)

*[Open full-size chart](charts/dc_deployed_mw.svg)*

Read down the cohort columns, not across into a fleet total. Each cohort holds that revenue and profit every year for five years. The 2036 cohort alone (90 nodes) earns about **$2.52B a year** and about **$840M of profit a year**.

**Why the S-curve compounds fast:** The single-digit years (2027 to 2030) are the flat proving phase: small cohorts, small fleet. The steep middle begins once cadence climbs into the 20s and 30s (2032 and 2033), because each year's new cohort dwarfs the cohort retiring five years behind it. In 2033, the ramp launches 35 nodes and retires 3. In 2036, it launches 90 and retires 14. That gap between additions and retirements compounds the living fleet five-fold from 2032 to 2036 (53 nodes to 268), and it keeps compounding past 2036 for as long as the launch rate climbs.

Nothing in the system caps that rate: launch pads and rockets can both be built. The model's own brake is a launch-rate parameter scoped to this ten-year window's infrastructure (`RLDC-CADENCE-CEILING-150`), a horizon assumption rather than a ceiling. 2036 is the steep middle of the S, not the end.

**Beyond the 2036 horizon (a 2040 direction illustration):** The promoted space artifact ends at 2036 by choice of horizon, not because anything flattens. Extend the same default dials to 2040 (changing one dial, the model window, with nothing else moved) and the fleet reads **591 living nodes**, about **448 MW**, and about **$17.7B a year of revenue and $5.9B of profit** at the same margin, with cadence at **139 launches a year** and still rising (`RLDC-FORWARD-WINDOW-2040`). Because the 2036 node already flies an extrapolated silicon generation (the model's Gen+4), those four extra years lean further on extrapolated generations, so they illustrate the curve's direction rather than extend the promoted output. For scale, the 2036 living fleet's **$7.4B a year** is about **12 times** Rocket Lab's entire FY2025 revenue of **$602M**, and the 2040 illustration is about **29 times**.

Adding every cohort still alive produces the installed fleet tracked in the [Fleet Snapshot](#the-runway-fleet-snapshot-and-beyond-2036) below. That aggregate is a side effect of the cohort build-out, not the headline.

## The Engine: How The Numbers Are Built

Every dollar in this model builds from the bottom up out of five hardware and launch lines, priced at a flat 1.5x multiple matching comparable cloud and GPU operators.

![How Each 2036 Node's Cost and Margin Are Built](charts/dc_node_engine.svg)

*[Open full-size chart](charts/dc_node_engine.svg)*

Each node's build-and-launch cost is the sum of its parts: compute, bus, solar, radiator, and launch. Multiply by the fleet deployed or living in a given year and that is the annual cost. None of it is a top-down market estimate.

Revenue is tied directly to that cost, not guessed independently. The model prices at a flat **1.5x** of cost, the same every year since each cohort launches fresh, which produces the **33.3%** margin. The ground reference uses the same multiple so both sides target the same margin. With margins held equal, the **1.28x** orbital-to-ground cost gap is also the price gap, so an orbital token would cost about **28% more** than a comparable ground token.

The 1.5x multiple matches where comparable cloud and GPU operators actually run their margins (see [`research/economics/operating_margins_and_revenue_multiple_2026.md`](../research/economics/operating_margins_and_revenue_multiple_2026.md)). It remains a dial: changing it moves every margin together, but leaves the 1.28x cost gap untouched, since that ratio is set by cost alone.

**What the model is, and is not:** The modeled product is **orbital AI inference**, not frontier-model training, and none of this stack has been designed or iterated for space yet. The default translates public terrestrial hardware assumptions into a Neutron-centered orbital scenario, anchored by two investor-set **2026-07-14** dials:

- The **AI-1-class radiator** (deployed, double-sided, run hot, within 10 percent of AI-1's implied mass, at 1.65 kg/kW).
- **Solar and radiator cost dials of $20k/kW each**, reasoned from assembly-line manufacturing scale and in-house vertical integration rather than legacy one-off spacecraft procurement.

Engineering upside (thermal path, derating, packaging, and cadence learning) and production iteration historically surface gains no one anticipated, so costs coming down further would not be surprising. That upside is a future design argument, noted here and never a hidden input to the default.

**Vertical-integration bookkeeping (what is counted vs. uncounted):**

| Cost line | How the default prices it | What that means |
|---|---|---|
| **Bus, networking & integration** | Outsider buy-rates (though Rocket Lab builds them) | Captured supplier margin is **uncounted headroom** |
| **Solar and radiator** | $20k/kW each (already assumes own scale pricing) | **No second margin** claimed on top |
| **Neutron launch** | Around $13.9M in 2036 (includes cadence learning) | Cadence learning is **already in the dial** |
| **Operations** | Unmodeled at zero | A **stated risk**, never an upside |
| **GPUs** | Outside purchase | Clearest outside purchase in the stack |

The full counted-versus-uncounted inventory lives in [the structural case](structural_case.md).

### Core Default Assumptions

| Assumption | Status | Source marker |
|---|---|---|
| 90 launches/year target by 2036 | Scenario input, not Rocket Lab guidance | `RLDC-CADENCE-90` |
| 12.5 t SSO block-upgrade mass envelope | Scenario input, not a published guarantee | `RLDC-PAYLOAD-SSO-UPGRADE` |
| Five-year service life | Scenario input | `RLDC-SERVICE-LIFE-5Y` |
| ~750 kW node (~753 kW in 2036) | Derived model scale | `RLDC-NODE-POWER-400KW`* |
| Launch cost around $13.9M in 2036 | Scenario input | `RLDC-LAUNCH-COST-2036` |
| AI-1-class radiator: 1.65 kg/kW | Investor-set scenario (2026-07-14) | `RLDC-SOLAR-RADIATOR-MASS` |
| Solar and radiator $20k/kW each | Investor-set scenario (2026-07-14) | `RLDC-SOLAR-RADIATOR-COST` |
| Revenue multiple flat at 1.5x cost | Scenario input, no taper | `RLDC-REVENUE-MULTIPLE-1_5X` |
| No separate secure-compute premium | Central cost-multiple path | Narrative boundary |

*\*The ID's 400 kW is its historical pre-rebase name. The central output is a flat **33.3% margin**; the low and high revenue bands are sensitivity outputs, not the public default.*

## Space vs. Ground: Where The Cost Sits, And The Levers

A brand-new orbital build landing within about 1.3x of mature ground infrastructure, before any space-native design iteration, is the central finding.

As a sanity check (read beside the space model, never added to it), the ground reference builds the same **2036 cohort** on the ground: the same **90 nodes**, **5,940 GPU packages**, and **68 MW** of compute, over five years:

| Same 2036 cohort, five-year cost | Value |
|---|---:|
| Built on the ground | about **$6.56B** |
| Built and launched to orbit | about **$8.40B** |
| Orbital vs ground | about **1.28x** |

Orbital costs about a quarter more than ground for the same compute. The ground figure is a rough cost screen, not a site-specific quote, and the ground comparison never claims to match ground cost: the default reads above ground cost (**1.28x**), and only the labeled AI-1-equivalent bracket reads cheaper than the ground equivalent (**0.91x**).

![Orbital-to-Ground Five-Year Cost Ratio Across Modeled Postures](charts/dc_ground_ratio_postures.svg)

*[Open full-size chart](charts/dc_ground_ratio_postures.svg)*

**Where the $93M five-year node cost ($8.40B cohort across 90 nodes) sits in 2036:** Compute dominates at about **45%** ($42.4M/node, $3.82B cohort), followed by solar (about **16%**, $15.1M/node), radiator (about **16%**, $15.1M/node), launch (about **15%**, $13.9M/node), and bus (about **7%**, $6.9M/node). That is the split you want: dead-weight support systems no longer carry the cost story.

![2036 Cohort Five-Year Build & Launch Cost Share ($8.40B, 90 Nodes)](charts/dc_node_cost_shares.svg)

*[Open full-size chart](charts/dc_node_cost_shares.svg)*

Four separate levers move the space-vs-ground gap:

- **Launch is not where the leverage is:** Even halving Neutron's launch price moves the orbital-to-ground ratio only from about **1.28x** to about **1.18x**.
- **Full AI-1 equivalence (separate bracket, about 0.91x):** Pin today's silicon (about one GB300-class rack per 120 kW box, AI-1's yardstick), take AI-1's lighter solar and bus, and the same model on the same cost dials reads about **0.91x**, cheaper than the ground equivalent. The default deliberately does not claim that: it keeps our frontier-silicon path and our heavier solar and bus (see [the AI-1 comparison](ai1_comparison.md)).
- **Seven-year service life (unmodeled pricing lever):** The base case amortizes each node over five years. Building a node to last seven years (not assumed in the default) spreads the same build cost over seven years instead of five, about a **30% lower annual cost**. An operator can pass that through as roughly a **30% lower annual price** at the same margin and still recover the node, narrowing the token premium through pricing rather than cheaper hardware (the orbital build-cost ratio itself does not move). Reaching seven years asks little of Neutron or the flight: mainly a bit more on-orbit hardware (station-keeping and shielding), single-digit-percent on payload (see [`research/synthesis/orbital_lifetime_5v7yr_synthesis.md`](../research/synthesis/orbital_lifetime_5v7yr_synthesis.md)).
- **The separate sensitivities:** The same-margin token premium (about 28% more), the solar and radiator cost sensitivity ($40k/kW, about 1.69x), and the superseded co-mounted radiator posture (12 kg/kW plus $40k dials, about 1.92x) are separate claims, never mixed together.

## The Upside Not Priced: Why A Customer Might Care

At about 68 MW deployed in 2036 against a rough 100 GW market, Rocket Lab does not need to become a hyperscaler overnight, and none of space's unique customer advantages are priced into the default.

**Why the scale is not outlandish:** The 2036 deployed-year capacity is about **68 MW** (rounded elsewhere to about **70 MW/year**) against a rough **100 GW** market reference (`RLDC-MARKET-100GW-2036`). The modeled deployment is a small slice of expected AI capacity, not a market-share claim. Rocket Lab can start as a focused wedge, learn the node and operations stack at small scale, and scale into orbit as cadence and demand grow.

**Why a customer might tolerate the remaining cost gap:** The premium case is not "compute, but farther away." Space matters when a customer values what ground capacity cannot easily deliver:

- Relief from land, water, grid, permitting, and local-politics siting fights.
- Solar power once deployed.
- Physical separation for sovereign, defense, or high-security workloads.
- Purpose-built connectivity through laser, narrowband, or RF links.

The default prices none of these as a premium. They are reasons the market might tolerate the remaining cost gap, never hidden model inputs.

## The Runway: Fleet Snapshot And Beyond 2036

As cadence compounds, the installed living fleet climbs 4.47x from 2030 to 2033 (19 to 85 nodes; $0.47B to $2.26B a year, 4.79x) and 3.15x from 2033 to 2036 (85 to 268 nodes; $2.26B to $7.42B a year, 3.29x).

The living fleet counts only cohorts still inside their five-year window: nodes older than five years stop earning and drop out of the count, the power, and the revenue. Tracked every three years, the installed base grows like this:

| Year | Launched to date | Living fleet | Living power | Annual revenue | Annual profit |
|---|---:|---:|---:|---:|---:|
| 2030 | 19 | 19 | ~12 MW | $0.47B | $0.16B |
| 2033 | 90 | 85 | ~61 MW | $2.26B | $0.75B |
| 2036 | 301 | 268 | ~200 MW | $7.42B | $2.47B |

![Living Fleet Annual Revenue vs. Profit (2030, 2033, 2036)](charts/dc_living_fleet_economics.svg)

*[Open full-size chart](charts/dc_living_fleet_economics.svg)*

By 2036, **301 nodes** have launched (the exact same 301-launch Neutron cadence ramp modeled for Communications, where each application runs as if it had the ramp to itself so their headlines never add), and **268** are live: the 2027 to 2031 cohorts have aged past five years and no longer count toward power or revenue. Each living node carries about **750 kW**, and the whole fleet runs at the same flat **33% margin**. The point of this view is the slope, not the single-year total.

**Refinement roadmap (what sharpens the baseline next):**

- **Solar and radiator cost analysis:** Refreshed analysis in flight (`RLDC-SOLAR-RADIATOR-COST`).
- **Launch and payload sensitivities:** Launch-cost sensitivity (`RLDC-LAUNCH-COST-2036`) and payload-case comparisons (`RLDC-PAYLOAD-SSO-UPGRADE`).
- **Ground and market baselines:** Ground-scope refinement (`RLDC-GROUND-COST-BASIS`), GPU/package definition tracking, and market-scale updates (`RLDC-MARKET-100GW-2036`).
- **Thermal and resilience engineering:** Chip-to-coolant-to-panel model behind the run-hot radiator, long-life reliability, and radiation-shielding mass against the solar and radiator stack.

## The One Hedge: The Conservative Exception

Even if both of the model's key investor-set bets fail and the model drops back to its deliberately pessimistic prior posture, the orbital-to-ground cost ratio still stays under 2x.

The **1.28x** default rests on two investor-set assumptions, stated plainly here rather than hedged throughout:

- **First, the AI-1-class run-hot radiator (1.65 kg/kW from day one):** The physics lever is real (heat rejection scales with temperature to the fourth power), yet the chip-to-coolant-to-panel path at that temperature is engineering, not flight heritage.
- **Second, assembly-line solar and radiator pricing ($20k/kW each):** Reasoned from assembly-line scale, Rocket Lab's own silicon-array program, and internalized supplier margin. Solar's evidence is strong, while the radiator's is directional (no public $/kW data exists, and a refreshed cost analysis is running as a parallel research task).

If those assumptions fail, the model already carries the fallback:

| Posture | Assumptions changed | Orbital vs. ground |
|---|---|---:|
| **Baseline default** | AI-1 radiator (1.65 kg/kW) + $20k/kW solar & radiator | about **1.28x** |
| **Cost sensitivity** | Both cost dials returned to old $40k/kW | about **1.69x** |
| **Prior posture (conservative)** | Co-mounted radiator (12 kg/kW) + $40k dials (pre-2026-07-14) | about **1.92x** |

The assumptions ledger also keeps the broader stress cases visible (**$30-40k** central-cautious and **$60-100k** radiator stress). The claim is not that 1.28x is proven. The claim is that 1.28x is what the industry-validated architecture and assembly-line economics imply, and that even the deliberately pessimistic posture stays under **2x**.

## Source Snapshot

Three of the files below are named "default", which deserves one clarifying note: the scenario YAML is the single set of input dials, and promoting it produces the two model outputs, the space model and the ground reference. They are different models that share a filename, not copies.

| Item | File | What it is |
|---|---|---|
| Space model | [`data_center/models/space/default.json`](models/space/default.json) | Promoted orbital model: formula, units, source per cell |
| Ground reference | [`data_center/models/ground/default.json`](models/ground/default.json) | Same 2036 cohort costed on Earth (denominator of 1.28x) |
| Default scenario | [`code/scenarios/default.yaml`](../code/scenarios/default.yaml) | Single set of input dials driving both models |
| Assumptions ledger | [`data_center/assumptions.md`](assumptions.md) | Every default assumption and source status |
| Structural case | [`data_center/structural_case.md`](structural_case.md) | Companion pitch: why Rocket Lab and why numbers are a floor |
| AI-1 comparison | [`data_center/ai1_comparison.md`](ai1_comparison.md) | SpaceX June 2026 design run through this same model |
