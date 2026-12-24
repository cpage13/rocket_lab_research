# The Iridium Model: Conclusion

Rocket Lab closed its acquisition of Iridium in December 2026, gaining one of the rarest assets in satellite communications: globally coordinated L-band spectrum that cuts straight through rain, clouds, and trees. Today, Iridium serves the entire planet on just 66 aging satellites built for expensive, slow voice and narrowband links.

Rebuilding that network on Neutron with thousands of modern flat-panel satellites turns it into a global IoT, AI-agent, and compact-terminal utility (not a video-streaming rival). In the typical modeled market, annual revenue climbs from under a billion dollars today to **$10.1B a year** by FY2036 at an **85% margin**, driven roughly four-fifths by IoT devices.

## The Verdict Up Front (FY2036 Promoted Baseline)

Two separate models stand side by side and never add: **the product case** models what the network sells across four classes in the typical market (tested across 2,000 drawn markets), while **the engineering case** fills the entire fleet with one terminal class at a time and reports IoT strictly as capacity.

| Metric (FY2036, Promoted Default) | Figure | Context |
|---|---:|---|
| **Product case annual revenue** | **$10,102.8M / yr** | Typical market, investor prices flat (~11.6x Iridium's FY2025 book of `$871.7M`, `COMM-615`) |
| **Product case annual profit & margin** | **$8,548.4M / yr (84.6%)** | After `$1,554.4M/yr` annualized build, launch, and 5-yr replacement cost |
| **IoT share of revenue** | **78.3%** (~four fifths) | Uses 38.9% off-peak payload uplink (8.0% busy-hour, 18.0% access, 10.1% tone) |
| **Active fleet & opening year** | **4,288 satellites** | Opens FY2031 at 528 sats (above 375-sat coverage floor); 16/launch on Neutron |
| **Engineering case: small terminal alone** | **19.7M people** (`$2,366.8M/yr`) | `$10/mo`, 34.3% own margin (whole fleet given to this class alone) |
| **Engineering case: mounted terminal alone** | **2.7M people** (`$1,647.1M/yr`) | `$50/mo`, 5.6% own margin (whole fleet given to this class alone) |
| **IoT capacity ceiling (access-limited)** | **9.2B minimal-packet devices** | At 48 messages/day alone (capacity ceiling, never a forecast) |

*Acquisition & spectrum basis: FCC consent 2026-12-15, deal closed 2026-12-17 (`COMM-601`, `COMM-606`); L-band near 1.6 GHz (`7.775 MHz` exclusive plus `0.95 MHz` shared in the US, modeled worldwide as `8 MHz`, `COMM-611`; propagation `COMM-426`, `COMM-563`, `COMM-627`). On today's 66-satellite fleet, Iridium's broadband customers paid `$259/mo` on average in FY2025, with Certus broadband peaking at `704 kbps` down (`COMM-618`, `COMM-620`). Left out as unpriced upside: satellite-to-satellite relay, assured PNT, government contracts, open-ocean and empty-land IoT, phones and voice (held for a separate later model), and Rocket Lab's >1,000 beams/satellite plan (`COMM-729`; see [the upside not priced](#the-upside-not-priced)).*

![Product Case Revenue vs. Annual Fleet Cost (FY2031 to FY2036)](charts/comms_product_revenue_vs_cost.svg)

*[Open full-size chart](charts/comms_product_revenue_vs_cost.svg)*

### Quick Links

- **This page:** [Why this spectrum matters](#why-this-spectrum-matters) | [The plan by date](#the-plan-by-date-building-the-fleet) | [What it would earn](#what-it-would-earn-two-cases-side-by-side) | [How it works at a glance](#how-it-works-at-a-glance) | [Upside not priced](#the-upside-not-priced) | [The runway](#the-runway) | [What would change the verdict](#what-would-change-the-verdict) | [Alternatives](#alternatives-one-line-each) | [Structural context](#structural-context) | [Source Snapshot](#source-snapshot)
- **Deep dive ([how_it_works.md](how_it_works.md)):** [Spectrum](how_it_works.md#the-spectrum-holding) | [Satellite and panel](how_it_works.md#the-satellite-and-its-154-square-meter-panel) | [Capacity chain](how_it_works.md#how-capacity-arises) | [Devices and phones](how_it_works.md#who-uses-it-the-devices) | [IoT's room](how_it_works.md#iots-room-and-what-the-market-buys) | [Orbit and floor](how_it_works.md#orbit-and-the-coverage-floor) | [Costs and engineering](how_it_works.md#fleet-costs-and-engineering-economics) | [Product-case method](how_it_works.md#how-the-product-case-models-demand)

## Why This Spectrum Matters

Near 1.6 GHz, the signal buys reach and dependability, while the modest width held keeps it off bulk video: a link built for AI agents and IoT right where traffic is shifting.

At that frequency, transmissions hold through rain and clouds, tolerate foliage, and reach places where higher frequencies struggle (COMM-426, COMM-563, COMM-627). Difficult-environment performance is a relative advantage over higher-frequency satellite links, not a guarantee through every wall.

Because the width held is modest, this service never chases high-bandwidth video streaming. It delivers a decent, reliable link: not high-end broadband, and nowhere near dial-up, carrying voice, text, maps, photos, and music.

That profile fits two fast-growing workloads. Interaction is shifting toward AI agents, where a prompt to the cloud is small and the answer coming back is small. IoT works the same way: sensors, vehicles, and machines that need a dependable connection everywhere while sending little data. Reliable, everywhere, low power, low cost: it is an IoT network first, serving people on small self-orienting terminals and mounted antennas beside it, and able to carry phones and voice later.

Here is the leap from today's Iridium to the modeled Neutron rebuild:

| Metric | Today's Iridium | Modeled Neutron rebuild (FY2036) | Deep dive |
|---|---|---|---|
| Satellites flying | 66 satellites | 4,288 satellites | [Plan by date](#the-plan-by-date-building-the-fleet) |
| Peak per-satellite payload | ~2.64 Mbps voice (COMM-639) | 1,478.4 Mbps small; 1,848 Mbps mounted | [Panel](how_it_works.md#the-satellite-and-its-154-square-meter-panel) |
| Broadband / mounted link | 704 kbps peak; $259/mo avg (FY2025) | 5 Mbps active at $50/mo | [Devices](how_it_works.md#who-uses-it-the-devices) |
| Annual revenue book | $871.7M in FY2025 (COMM-615) | $10,102.8M (product case, typical) | [What it earns](#what-it-would-earn-two-cases-side-by-side) |

- **Payload note:** 1,478.4 Mbps is about 560 times today's about 2.64 Mbps voice payload (a tensioned estimate on a single-lineage input, COMM-639).
- **Broadband and revenue notes:** Certus peaks at 704 kbps down (COMM-620), and Iridium's broadband customers paid $259 a month on average in FY2025 (COMM-618). The FY2036 product-case revenue ($10,102.8M in the typical market, at the investor's prices held flat) replaces today's book rather than adding to it.

## The Plan By Date: Building The Fleet

Service opens in FY2031 with 528 satellites flying, and climbs to 4,288 satellites by FY2036.

Read these years as a shape, not a dated plan. The launch ramp is a modeling scenario (14 launches in FY2031, climbing to 90 in FY2036), not Rocket Lab guidance. Like the data-center model, it asks the all-in question: what happens if Rocket Lab goes pedal to the metal and puts every Neutron launch on the shared cadence ramp toward communications, 16 satellites to a launch with Neutron's assumed block upgrade? In practice, the manifest is shared.

The ramp flies 2, 3, 5, 9, and 14 launches from FY2027 to FY2031, then 22, 35, 51, 70, and 90 from FY2032 to FY2036, 301 launches in all. Because each satellite lives five years, the living fleet equals 16 satellites times the trailing five years of upgraded Neutron launches (for example, 33 trailing launches x 16 = 528 in FY2031, and 268 trailing launches x 16 = 4,288 in FY2036, with 224 replacements already inside FY2036's launches).

- **First sales in FY2031:** The fleet crosses the 375-satellite coverage floor that year, the first year anything is sold ([orbit and floor](how_it_works.md#orbit-and-the-coverage-floor)).
- **Replacements inside the ramp:** The first satellites retire in FY2032. In FY2036, the fleet replaces 224 satellites ($406.0M) and still grows.
- **Shared ramp with the data center:** The data-center model flies the same 301 launches through FY2036. Each application runs as if it had every launch to itself, so their headlines never add.

Annual launches, flying fleet, and annualized fleet cost:

| Year | Neutron launches | Satellites flying | Annual fleet cost |
|---|---:|---:|---:|
| FY2031 | 14 | 528 | $191.4M |
| FY2033 | 35 | 1,360 | $493.0M |
| FY2035 | 70 | 3,072 | $1,113.6M |
| FY2036 | 90 | 4,288 | $1,554.4M |

![Modeled Satellites Flying: Today vs. Neutron Rebuild](charts/comms_fleet_growth.svg)

*[Open full-size chart](charts/comms_fleet_growth.svg)*

The product case, typical market:

| Year | Revenue a year | Margin | IoT share of revenue |
|---|---:|---:|---:|
| FY2031 | $1,742.0M | 89.0% | 80.5% |
| FY2033 | $4,129.5M | 88.1% | 79.8% |
| FY2035 | $7,935.8M | 86.0% | 78.9% |
| FY2036 | $10,102.8M | 84.6% | 78.3% |

In the engineering case, each terminal class fills the entire fleet alone, so the two never stack or sum.

![Engineering Case Standalone Revenue: Each Terminal Class Alone](charts/comms_engineering_terminals.svg)

*[Open full-size chart](charts/comms_engineering_terminals.svg)*

The small terminal alone, at $10 a month:

| Year | People | Revenue a year | Own margin |
|---|---:|---:|---:|
| FY2031 | 3,103,303 | $372.4M | 48.6% |
| FY2033 | 7,579,298 | $909.5M | 45.8% |
| FY2035 | 15,093,162 | $1,811.2M | 38.5% |
| FY2036 | 19,723,324 | $2,366.8M | 34.3% |

The mounted terminal alone, at $50 a month:

| Year | People | Revenue a year | Own margin |
|---|---:|---:|---:|
| FY2031 | 391,019 | $234.6M | 18.4% |
| FY2033 | 987,409 | $592.4M | 16.8% |
| FY2035 | 2,068,197 | $1,240.9M | 10.3% |
| FY2036 | 2,745,142 | $1,647.1M | 5.6% |

Four pairs of numbers never add:

- **The engineering case and the product case:** They answer different questions and stand side by side.
- **People and devices:** Terminals serve people. IoT counts devices.
- **IoT and government:** Government stays out of revenue in both models.
- **The two applications:** The data-center model's all-in case flies the same 301 launches through FY2036, so their headlines never add.

## What It Would Earn: Two Cases Side By Side

In the typical market, the product case earns $10,102.8M a year in FY2036 at an 84.6 percent margin ($8,548.4M of profit after the fleet's $1,554.4M cost), beside $2,192.2M at 29.1 percent for the engineering view of the terminals. One difference drives the entire gap: IoT.

The engineering view of the terminals below is the engineering case with both terminals sharing the fleet in a beam split modeled from Iridium's year-end 2025 customer counts (75.7 percent small terminal and 24.3 percent mounted terminal, giving 14,937,408 and 666,115 seats rather than the 19.7 million people the small terminal alone would serve in FY2036, above), the exact same terminal seats the product case sells in the typical market ([combining both terminals](how_it_works.md#fleet-costs-and-engineering-economics)).

Four classes build the product case's $10,102.8M in FY2036 (each class rounded; revenue adds across the four classes inside the product case, while people and devices never add):

| Class | Monthly price | FY2036 people or devices | FY2036 revenue |
|---|---:|---:|---:|
| Small terminal | $10 | 14,937,408 people | $1,792.5M |
| Mounted terminal | $50 | 666,115 people | $399.7M |
| Minimal-packet IoT | $2 | 197,366,971 devices | $4,736.8M |
| Data IoT | $4 | 66,122,192 devices | $3,173.9M |

![FY2036 Product-Case Revenue Breakdown ($10,102.8M Total)](charts/comms_fy2036_revenue_mix.svg)

*[Open full-size chart](charts/comms_fy2036_revenue_mix.svg)*

That $10,102.8M typical-market headline sits a little below the $10,299.9M median of the markets where the case works ([drawn-market spreads](how_it_works.md#how-the-product-case-models-demand)). Here are the two cases side by side in FY2036 (never added):

| FY2036 | Engineering view of terminals | Product case (typical market) |
|---|---|---|
| Small terminal | 14,937,408 seats ($1,792.5M) | 14,937,408 seats ($1,792.5M) |
| Mounted terminal | 666,115 seats ($399.7M) | 666,115 seats ($399.7M) |
| Minimal-packet IoT | Capacity only: 9,248,069,754 devices* | 197,366,971 devices ($4,736.8M)** |
| Data IoT | Capacity only: 802,504,535 devices* | 66,122,192 devices ($3,173.9M)** |
| **Revenue a year** | **$2,192.2M** | **$10,102.8M** |
| **Margin** | **29.1%** | **84.6%** |

*\*Engineering IoT capacities are each class alone: 48 messages a day for minimal-packet IoT, or 4 bursts a day for data IoT. \*\*Product-case IoT sells both together ($7,910.7M combined) at heavier usage: 384 messages a day for minimal-packet IoT and 13 bursts a day for data IoT.*

**Why modeled prices drop far below today's Iridium rates.** Each modeled price sits far below today's Iridium price for its kind of customer, because today's rates ration scarce supply: in FY2025, $47 a month for voice and data, $259 for broadband, and $7.78 for IoT (COMM-618). Iridium's Certus broadband peaks at 704 kbps down (COMM-620), yet its broadband customers paid $259 a month on average in FY2025 (COMM-618), whereas the modeled mounted terminal gets 5 Mbps while active for $50.

The investor set every price and held them flat as service improves: $10 for the small terminal and $50 for the mounted terminal (2026-10-07: "Yes, let's use the $10 and $50. Let's do that"), and $2 for minimal-packet IoT and $4 for data IoT (2026-12-13: "move IoT pricing down to more realistic scale prices"). As the investor put it: "The prices will not go down, but they will not go up" (2026-10-06 19:38). Inflation makes a flat price cheaper in real terms over time, and inflation is not modeled.

**Clearing the 50 percent margin floor.** The investor set a clear bar: "I think about a 50% floor for margin ... You wouldn't want to go below that for sure" (2026-10-07). The product case enforces that whole-business floor (alongside at least 75 percent busy-hour terminal fill) in each of the four reported years (FY2031, FY2033, FY2035, FY2036). Of 2,000 drawn markets, 1,698 passed the full usability test in every reported year, separate from the typical market, which clears the floor comfortably at 84.6 percent in FY2036.

Each class alone stays at or above break-even in every reported year. In the product case, either IoT class alone covers the entire fleet's FY2036 cost ($4,736.8M and $3,173.9M against $1,554.4M). In the engineering case, each terminal's own margin stays positive (5.6 to 48.6 percent) and is published without being tested against 50 percent.

**Against the acquisition price and government revenue.** The spectrum position comes with the about $8.0B acquisition (COMM-602). In FY2036, the fleet that modernizes it costs $1,554.4M a year against $10,102.8M in product-case revenue. As the old fleet retires, this modernized book replaces Iridium's existing one, $871.7M in FY2025 (COMM-615): never sum the two books, and never sum people and devices.

Government revenue sits outside both models. For scale, Iridium's U.S. Space Force EMSS contract was $738.5M over seven years (signed September 2019, ended September 2026), averaging about $105.5M a year and stepping to $110.5M in its final year (COMM-619). It is named so readers can extrapolate, and IoT and government are never added.

## How It Works At A Glance

How does 8 MHz of L-band turn into $10,102.8M in the product case's FY2036 revenue? Follow the signal from the radio spectrum through Neutron's fairing to the two models below, or jump straight into any section of [how_it_works.md](how_it_works.md).

![From 8 MHz Modeled L-Band to Both Models](charts/comms_signal_chain.svg)

*[Open full-size chart](charts/comms_signal_chain.svg)*

| Engine layer | Core takeaway | Deep dive |
|---|---|---|
| Spectrum holding | US: 7.775 MHz excl. + 0.95 shared (modeled 8.0 worldwide, COMM-611); US 10.5 MHz full-access bid dismissed 2026-04-23 | [Spectrum](how_it_works.md#the-spectrum-holding) |
| Satellite and panel | 15.4 m^2 Flatellite, 16 per upgraded Neutron (~560x today's voice payload*) | [Panel](how_it_works.md#the-satellite-and-its-154-square-meter-panel) |
| Capacity chain | 1,478.4 / 1,848 Mbps peak, 67% downlink, population-grid useful beams | [Capacity](how_it_works.md#how-capacity-arises) |
| Terminals and phones | Purpose-built terminals ship first; phones wait on chip support ($15 floor) | [Devices](how_it_works.md#who-uses-it-the-devices) |
| IoT room and sales | 9.2B min-IoT room at 48 msg/day; product case uses 38.9% off-peak payload at 384 + data IoT | [IoT](how_it_works.md#iots-room-and-what-the-market-buys) |
| Polar orbit and floor | ~450 km at 86.4 deg, 375 floor; serves ~20% fewer than 53-deg shell in FY36** | [Orbit](how_it_works.md#orbit-and-the-coverage-floor) |
| Costs and engineering | $1.8125M/sat in orbit ($0.3625M/yr); zero modeled ops (Iridium ~$376M in FY2025) | [Costs](how_it_works.md#fleet-costs-and-engineering-economics) |
| Product-case method | 2,000 draws, 1,698 usable (84.9%); FY36 usable P10-P90 spread $6,024.9M to $18,606.4M | [Demand](how_it_works.md#how-the-product-case-models-demand) |

*\*Notes: The US petition for full 10.5 MHz access was dismissed on 2026-04-23 (DA 26-398, COMM-657), with no review of that part found as of 2026-11-16. The ~560x payload multiple is a tensioned estimate. The 9.2 billion minimal-packet figure is that class alone (a capacity, not a forecast). The 375-satellite floor is a supported conservative scenario; the usable FY2036 spread spans the 10th percentile ($6,024.9M) to the 90th percentile ($18,606.4M). \*\*The comparison with the 53 degree shell is in the [assumptions ledger](assumptions.md#the-engineering-case-key-sourced-and-derived-dials), Orbit row.*

## The Upside Not Priced

None of the headline numbers count ships on the open ocean, assured timing beside GPS, relays for other satellites, government contracts, phones and voice as their own later model, or Rocket Lab's own plan for more than 1,000 beams a satellite.

- **IoT over oceans and empty land:** IoT's room counts only beams over places people live, leaving out ships, buoys, and remote sensors elsewhere.
- **The full 10.5 MHz span:** The US petition for full access was dismissed by the FCC on 2026-04-23 (DA 26-398, COMM-657), with no review of that part found as of 2026-11-16. If ever authorized, people and class revenue rise about 31 percent while the fleet and its cost stay unmoved.
- **Rocket Lab's next-generation plan:** Rocket Lab's FCC filing targets more than 1,000 beams a satellite at a 3:1 reuse, equal to more than 333 beams each using the whole band against the modeled satellite's 92.4 (COMM-729). That stated plan is not modeled.
- **Phones and voice:** Held for a separate later model once a phone chip speaks the band ([phone details](how_it_works.md#who-uses-it-the-devices)).
- **Government:** Left out of revenue, with the $738.5M EMSS contract noted above.
- **Positioning, navigation, and timing (PNT), assured beside GPS:** Iridium's PNT service already operates on today's fleet (COMM-732). FrontierSI, announcing its 2025 market report, says Iridium PNT remains the only fully operational commercial LEO PNT service as of the end of 2025 (COMM-732). Rocket Lab tells the FCC it will bring the service to more users, critical infrastructure, and government applications including systems that depend on resilient timing (COMM-732). PNT waits for its own future model.
- **Relay for other satellites:** Other low-orbit satellites could relay data through Iridium's L-band network instead of waiting to pass over a ground station. The FCC has already authorized such communications through Iridium's system, and the United States has proposed recognizing them internationally at the 2027 World Radiocommunication Conference (COMM-733). Rocket Lab says it is interested in exploring them (COMM-733). Relay also waits for a separate future model.

## The Runway

The ramp's fleet reaches 4,288 satellites in FY2036, and at 90 Neutron launches a year held it would settle at 7,200 beyond the horizon, still far below the small terminal's 26,171-satellite saturation number.

Inside the horizon, launch cadence binds every class, not spectrum. Standalone terminal economics hit their limit much earlier than physics, while IoT's room keeps expanding with the fleet:

| Class | Added satellite stops paying (standalone) | Horizon status (FY2036: 4,288; steady: 7,200) |
|---|---|---|
| Small terminal | About 6,006 satellites | Above FY2036; crossed before 7,200 steady state |
| Mounted terminal | About 3,025 satellites | Crossed in FY2035 (3,072 flying); 7,200 sits past it |
| IoT (product case) | Not computed (room grows with fleet) | Typical market uses 38.9% off-peak in FY2036 |

Because the 7,200 steady state sits past both 6,006 and 3,025, its last satellites would not pay for a terminal class alone.

## What Would Change The Verdict

If reality diverges from this model, the break starts in one of ten places, starting with the 150-beam reuse estimate, the widest physical error bar.

- **The reuse calibration:** Fitting 150 beams onto a reference panel is the widest physical error bar and needs real antenna, interference, and traffic engineering.
- **Saturation curve simplifications:** Assumes fluid beams with idealized footprints on one shell, everyone at the busy hour at once, every seat taken up, no terrain blockage, and no interference from other systems. The terminals' -20 dB pattern floor is an estimate, optimistic for the small terminal.
- **User usage:** People scale inversely with each class's busy-hour load (active speed times the share of users active).
- **The downlink share:** People scale directly with the 0.67 downlink share, while IoT's room scales with the uplink's share.
- **The panel:** The linear area rule leaves the link effect of a smaller panel unmodeled.
- **The orbit metric:** A population-weighted coverage target and an operational availability requirement could move the coverage floor from 375.
- **IoT's access:** The random-access window rate (assumed at one a second, with no source) and a message's tone time (4 to 7 seconds, COMM-719) set how many devices the room holds.
- **The market:** The product case's three response ranges are modeling choices that no market research grounds (COMM-723). For scale, IoT Analytics counts 7.5 million satellite IoT connections worldwide in 2024 and projects more than $4.7B of connectivity and equipment revenue by 2030, as Rocket Lab's letter to the FCC cites it (COMM-731), against the product case's FY2031 typical market of 29,229,100 minimal-packet and 14,614,550 data IoT devices for $1,403.0M a year.
- **Operations cost:** Operations cost is held at zero by explicit assumption. A real operating line lowers every margin, with Iridium's own about $376M in FY2025 as the scale hint ([cost sensitivity](how_it_works.md#fleet-costs-and-engineering-economics)).
- **The manifest share:** Dedicating every Neutron launch to communications is a modeling scenario.

## Alternatives, One Line Each

Change the block upgrade, panel size, spectrum width, or IoT pricing, and the headline moves like this:

| Alternative | Effect on modeled numbers |
|---|---|
| A reader haircut | Lower price divides revenue; smaller market divides both. Re-derive margin against fleet cost; phone keeps $15 floor. |
| Without block upgrade | ~12 sats/launch on polar lift (NTR-004): 12/16 of default, 3,216 satellites in FY2036. |
| 14.0 m^2 panel (COMM-711) | Scales with panel area (~0.909 times default); below reference panel every class carries at least this much. |
| Full 10.5 MHz span | US full-access petition dismissed 2026-04-23 (DA 26-398, COMM-657).* If ever authorized: ~31% more people and class revenue (10.5/8 = 1.3125), cost unmoved. |
| IoT at $3 and $6 (pre-12-13) | Pick shifts to 8x min-IoT usage (vs. 4x): FY2036 typical reaches $10,999.1M at 85.9% margin.** |

*\*No review of that part found as of 2026-11-16. \*\*At the investor's pre-2026-12-13 IoT prices ($3 and $6), FY2036 sells 156,473,470 minimal-packet and 44,081,461 data IoT devices, with 1,784 of 2,000 drawn markets usable: a side run kept in the [assumptions ledger](assumptions.md#alternatives-one-line-each), in no promoted file. Never divide a margin on a haircut; re-derive it against the same fleet cost.*

## Structural Context

This model exists because Rocket Lab has acquired Iridium (closed 2026-12-17). With the close, Rocket Lab stops being a greenfield entrant and becomes an incumbent MSS operator.

With the close, Rocket Lab steps into owned, globally coordinated spectrum, an operating fleet, ground infrastructure, and about 2.7 million customers (IoT devices among them) at Iridium's third-quarter 2026 count (COMM-617, see [`research/rocket_lab/iridium_acquisition.md`](../research/rocket_lab/iridium_acquisition.md)). This model sizes what a modern rebuild of that network could deliver. For the broader argument on why Rocket Lab, almost alone, owns the parts, the rocket, and the production lines, read the data center's [structural case](../data_center/structural_case.md). This document holds the Iridium numbers.

This is a feasibility model, not a precision forecast, a DCF, Rocket Lab guidance, a demand forecast, a completed spacecraft design, or investment advice. Every number here comes from the promoted artifacts, the assumptions ledger, a cited research claim, a setting the investor made, or simple arithmetic on them.

Read these figures as conditional model outputs, not measured performance from a finished spacecraft, with the reuse calibration first in line to move under real engineering. The strongest conclusion is physical: narrow, reliable L-band can support a useful IoT and MSS product at the modeled rates if reuse, the curve's simplifications, the panel, the downlink share, and IoT's access assumptions close in engineering. The deployment schedule and the economics are scenario layers built on top of that physical case, and their settings are stated where they bite.

## Source Snapshot

Three promoted JSON files (stamped 2026-12-13), two scenarios, the companion technical guide, and the `COMM-*` source ledger back the numbers on this page. The $3 and $6 side run and the comparison with the 53 degree shell are in no promoted file: the [assumptions ledger](assumptions.md) holds them.

| Item | File | What it is |
|---|---|---|
| Iridium model | [`communications/models/iridium/default.json`](models/iridium/default.json) | Engineering case (`iridium-v7`, stamp 2026-12-13) |
| Saturation curve | [`communications/models/iridium/saturation_curve.json`](models/iridium/saturation_curve.json) | Useful beams at 25 m^2 panel (`saturation-v2`, 2026-12-13) |
| Product case | [`communications/models/product_case/default.json`](models/product_case/default.json) | 4 classes and 2,000-market spreads (`product-case-v1`, 2026-12-13) |
| How it works | [`communications/how_it_works.md`](how_it_works.md) | Companion technical and modeling guide |
| Scenarios | [`iridium.yaml`](../code/scenarios/iridium.yaml), [`product_case.yaml`](../code/scenarios/product_case.yaml) | Settings each model reads |
| Assumptions | [`communications/assumptions.md`](assumptions.md) | Every default assumption and source status |
| Design | [`communications/design.md`](design.md) | Model architecture and promotion flow |
| Evidence | [`research/SOURCE_INDEX.md`](../research/SOURCE_INDEX.md) | `COMM-*` source ledger and research wiki |
