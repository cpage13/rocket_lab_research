# The Iridium Model: Conclusion

Iridium holds one of the rarest assets in satellite communications: an exclusive, globally coordinated slice of L-band spectrum near 1.6 GHz that holds through rain and clouds, tolerates foliage, and reaches places where higher frequencies struggle (COMM-426, COMM-563, COMM-627). Today, Iridium serves that entire global footprint on just 66 satellites. Its broadband customers pay $259 a month on average, and its Certus broadband peaks at 704 kbps down (COMM-618, COMM-620).

Rocket Lab acquired Iridium on 2026-12-17, after the FCC's consent of 2026-12-15 (COMM-601, COMM-606). What happens if Neutron rebuilds that network at 16 flat-panel satellites per launch (with Neutron's assumed block upgrade) until 4,288 are flying in FY2036? Not a video-streaming rival: a global link for IoT sensors, vehicles, and machines that send little data from everywhere, AI agents trading small prompts and small answers, and people connecting a laptop in the field, a cabin, a boat, or a vehicle.

**Key:** Blue bars show satellites flying in the modeled all-in launch ramp against Iridium's 66 today.

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1f6feb"}}}}%%
xychart-beta
    title "Modeled Satellites Flying: Today (66) vs. Neutron Rebuild (FY2031 to FY2036)"
    x-axis ["Today", "FY2031", "FY2033", "FY2035", "FY2036"]
    y-axis "Satellites" 0 --> 4500
    bar [66, 528, 1360, 3072, 4288]
```

## The Verdict Up Front

Two separate models stand side by side and never add: **the product case** models what the network would sell across four classes in the typical market (beside 2,000 drawn markets), while **the engineering case** (the Iridium model) fills the entire fleet with each people class, each class alone, and reports IoT only as capacity.

- **4,288 satellites in FY2036** (opening for service in FY2031 with 528 flying), costing **$1,554.4M a year** to build, launch, and replace ([the plan by date](#the-plan-by-date-building-the-fleet), [fleet costs](how_it_works.md#fleet-costs-and-engineering-economics)).
- **$10,102.8M a year in FY2036 at an 84.6 percent margin** in the product case's typical market, at the investor's prices held flat (against Iridium's $871.7M book today, COMM-615), about four fifths from IoT ([what it would earn](#what-it-would-earn-two-cases-side-by-side), [demand method](how_it_works.md#how-the-product-case-models-demand)).
- In FY2036 the fleet would serve **19.7 million people ($2,366.8M a year, 34.3 percent own margin)** on the small terminal alone, or **2.7 million people ($1,647.1M, 5.6 percent own margin)** on the mounted terminal alone, in the engineering case ([each terminal alone](#the-plan-by-date-building-the-fleet), [engineering economics](how_it_works.md#fleet-costs-and-engineering-economics)).
- **9.2 billion minimal-packet devices** at 48 messages a day of FY2036 uplink capacity (that class alone: a capacity, not a forecast). The product case's devices send more (384 messages a day) and use less than two fifths of it in the typical market: 38.9 percent of the uplink off-peak ([IoT's room and market](how_it_works.md#iots-room-and-what-the-market-buys)).
- **The modeled numbers leave out:** relay for other satellites (satellite to satellite, network to network), assured positioning, navigation and timing beside GPS (PNT), government contracts, IoT over the open ocean and empty land, phones and voice (held for their own later model), and Rocket Lab's own plan for more than 1,000 beams a satellite (COMM-729). All of it is upside these numbers do not price ([the upside not priced](#the-upside-not-priced)).

### Quick Links

- **This page:** [Why this spectrum matters](#why-this-spectrum-matters) | [The plan by date](#the-plan-by-date-building-the-fleet) | [What it would earn](#what-it-would-earn-two-cases-side-by-side) | [How it works at a glance](#how-it-works-at-a-glance) | [Upside not priced](#the-upside-not-priced) | [The runway](#the-runway) | [What would change the verdict](#what-would-change-the-verdict) | [Alternatives](#alternatives-one-line-each) | [Structural context](#structural-context) | [Source Snapshot](#source-snapshot)
- **Deep dive ([how_it_works.md](how_it_works.md)):** [Spectrum](how_it_works.md#the-spectrum-holding) | [Satellite and panel](how_it_works.md#the-satellite-and-its-154-square-meter-panel) | [Capacity chain](how_it_works.md#how-capacity-arises) | [Devices and phones](how_it_works.md#who-uses-it-the-devices) | [IoT's room](how_it_works.md#iots-room-and-what-the-market-buys) | [Orbit and floor](how_it_works.md#orbit-and-the-coverage-floor) | [Costs and engineering](how_it_works.md#fleet-costs-and-engineering-economics) | [Product-case method](how_it_works.md#how-the-product-case-models-demand)

## Why This Spectrum Matters

Near 1.6 GHz, the signal buys reach and dependability, while the modest width held keeps it off bulk video: a link built for AI agents and IoT right where traffic is shifting.

At that frequency, transmissions hold through rain and clouds, tolerate foliage, and reach places where higher frequencies struggle (COMM-426, COMM-563, COMM-627). Difficult-environment performance is a relative advantage over higher-frequency satellite links, not a guarantee through every wall.

Because the width held is modest, this service never chases high-bandwidth video streaming. It delivers a decent, reliable link: not high-end broadband, and nowhere near dial-up, carrying voice, text, maps, photos, and music.

That profile fits two fast-growing workloads. Interaction is shifting toward AI agents, where a prompt to the cloud is small and the answer coming back is small. IoT works the same way: sensors, vehicles, and machines that need a dependable connection everywhere while sending little data. Reliable, everywhere, low power, low cost: it is an IoT network first, serving people on small self-orienting terminals and mounted antennas beside it, and able to carry phones and voice later.

Here is the leap from today's Iridium to the modeled Neutron rebuild:

| Metric | Today's Iridium | Modeled Neutron rebuild | Deep dive |
|---|---|---|---|
| Satellites flying | 66 satellites | 4,288 satellites in FY2036 | [The plan by date](#the-plan-by-date-building-the-fleet) |
| Peak per-satellite payload | About 2.64 Mbps voice payload (COMM-639) | 1,478.4 Mbps small terminal (about 560 times, a tensioned estimate on a single-lineage input, COMM-639), 1,848 Mbps mounted | [Satellite and panel](how_it_works.md#the-satellite-and-its-154-square-meter-panel) |
| Broadband vs. mounted terminal | Certus peaks at 704 kbps down (COMM-620), and broadband customers pay $259 a month on average (COMM-618) | 5 Mbps while active at $50 a month | [Devices](how_it_works.md#who-uses-it-the-devices) |
| Annual revenue book | $871.7M today (COMM-615) | $10,102.8M in FY2036 (product case, typical market, at the investor's prices held flat, replaces old book) | [What it would earn](#what-it-would-earn-two-cases-side-by-side) |

## The Plan By Date: Building The Fleet

Service opens in FY2031 with 528 satellites flying, and climbs to 4,288 satellites by FY2036.

Read these years as a shape, not a dated plan. The launch ramp is a modeling scenario (14 launches in FY2031, climbing to 90 in FY2036), not Rocket Lab guidance. Like the data-center model, it asks the all-in question: what happens if Rocket Lab goes pedal to the metal and puts every Neutron launch on the shared cadence ramp toward communications, 16 satellites to a launch with Neutron's assumed block upgrade? In practice, the manifest is shared.

The ramp flies 2, 3, 5, 9, and 14 launches from FY2027 to FY2031, then 22, 35, 51, 70, and 90 from FY2032 to FY2036, 301 launches in all. Because each satellite lives five years, the living fleet equals the last five years of launches.

- **First sales in FY2031:** The fleet crosses the 375-satellite coverage floor that year, the first year anything is sold ([orbit and floor](how_it_works.md#orbit-and-the-coverage-floor)).
- **Replacements inside the ramp:** The first satellites retire in FY2032. In FY2036, the fleet replaces 224 satellites ($406.0M) and still grows.
- **Shared ramp with the data center:** The data-center model flies the same 301 launches through FY2036. Each application runs as if it had every launch to itself, so their headlines never add.

Annual launches, flying fleet, and annualized fleet cost:

| Year | Neutron launches that year | Satellites flying | The fleet's cost a year |
|---|---|---|---|
| FY2031 | 14 | 528 | $191.4M |
| FY2033 | 35 | 1,360 | $493.0M |
| FY2035 | 70 | 3,072 | $1,113.6M |
| FY2036 | 90 | 4,288 | $1,554.4M |

**Key:** Blue bars show annual product-case revenue in the typical market, orange line shows annual fleet cost.

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1f6feb, #e8590c"}}}}%%
xychart-beta
    title "Product Case Revenue (Blue Bars) vs. Fleet Cost (Orange Line), $M"
    x-axis ["FY2031", "FY2033", "FY2035", "FY2036"]
    y-axis "USD Millions" 0 --> 11000
    bar [1742.0, 4129.5, 7935.8, 10102.8]
    line [191.4, 493.0, 1113.6, 1554.4]
```

| Year | Revenue a year | Margin | IoT's share of revenue |
|---|---|---|---|
| FY2031 | $1,742.0M | 89.0 percent | 80.5 percent |
| FY2033 | $4,129.5M | 88.1 percent | 79.8 percent |
| FY2035 | $7,935.8M | 86.0 percent | 78.9 percent |
| FY2036 | $10,102.8M | 84.6 percent | 78.3 percent |

In the engineering case, each terminal class fills the entire fleet alone, so the two never stack or sum.

**Key:** Blue, upper line: the small terminal alone at $10 a month ($372.4M to $2,366.8M). Orange, lower line: the mounted terminal alone at $50 a month ($234.6M to $1,647.1M).

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1f6feb, #e8590c"}}}}%%
xychart-beta
    title "Engineering Case Standalone Revenue: Small (Blue, Upper) vs. Mounted (Orange, Lower), $M"
    x-axis ["FY2031", "FY2033", "FY2035", "FY2036"]
    y-axis "USD Millions" 0 --> 2500
    line [372.4, 909.5, 1811.2, 2366.8]
    line [234.6, 592.4, 1240.9, 1647.1]
```

The small terminal alone, at $10 a month:

| Year | People | Revenue a year | Own margin |
|---|---|---|---|
| FY2031 | 3,103,303 | $372.4M | 48.6 percent |
| FY2033 | 7,579,298 | $909.5M | 45.8 percent |
| FY2035 | 15,093,162 | $1,811.2M | 38.5 percent |
| FY2036 | 19,723,324 | $2,366.8M | 34.3 percent |

The mounted terminal alone, at $50 a month:

| Year | People | Revenue a year | Own margin |
|---|---|---|---|
| FY2031 | 391,019 | $234.6M | 18.4 percent |
| FY2033 | 987,409 | $592.4M | 16.8 percent |
| FY2035 | 2,068,197 | $1,240.9M | 10.3 percent |
| FY2036 | 2,745,142 | $1,647.1M | 5.6 percent |

Four pairs of numbers never add:

- **The engineering case and the product case:** They answer different questions and stand side by side.
- **People and devices:** Terminals serve people. IoT counts devices.
- **IoT and government:** Government stays out of revenue in both models.
- **The two applications:** The data-center model's all-in case flies the same 301 launches through FY2036, so their headlines never add.

## What It Would Earn: Two Cases Side By Side

In the typical market, the product case earns $10,102.8M a year in FY2036 at an 84.6 percent margin ($8,548.4M of profit after the fleet's $1,554.4M cost), beside $2,192.2M at 29.1 percent for the engineering view of the terminals. One difference drives the entire gap: IoT.

The engineering view of the terminals below is the engineering case with both terminals sharing the fleet in today's Iridium beam mix (75.7 percent small terminal and 24.3 percent mounted terminal, giving 14,937,408 and 666,115 seats rather than the 19.7 million people the small terminal alone would serve in FY2036, above), the exact same terminal seats the product case sells in the typical market ([combining both terminals](how_it_works.md#fleet-costs-and-engineering-economics)).

Four classes build the product case's $10,102.8M in FY2036 (each class rounded, revenue adds across the four classes inside the product case, while people and devices never add):

| Class | Monthly price | FY2036 people or devices | FY2036 revenue a year |
|---|---|---|---|
| Small terminal | $10 | 14,937,408 people | $1,792.5M |
| Mounted terminal | $50 | 666,115 people | $399.7M |
| Minimal-packet IoT | $2 | 197,366,971 devices | $4,736.8M |
| Data IoT | $4 | 66,122,192 devices | $3,173.9M |

```mermaid
%%{init: {"themeVariables": {"pie1": "#1f6feb", "pie2": "#8250df", "pie3": "#e8590c", "pie4": "#1a7f37"}}}%%
pie showData
    title FY2036 Product-Case Revenue by Class ($M, Typical Market)
    "Small terminal ($10/mo)" : 1792.5
    "Mounted terminal ($50/mo)" : 399.7
    "Minimal-packet IoT ($2/mo)" : 4736.8
    "Data IoT ($4/mo)" : 3173.9
```

That $10,102.8M typical-market headline sits a little below the $10,299.9M median of the markets where the case works ([drawn-market spreads](how_it_works.md#how-the-product-case-models-demand)). Here are the two cases side by side in FY2036 (never added):

| FY2036 | Engineering view of the terminals | Product case (typical market) |
|---|---|---|
| Small terminal | 14,937,408 seats ($1,792.5M) | The same |
| Mounted terminal | 666,115 seats ($399.7M) | The same |
| IoT | Capacity only: 9,248,069,754 minimal-packet devices at 48 messages a day, or 802,504,535 data IoT devices at 4 bursts a day, each class alone | 197,366,971 minimal-packet devices at 384 messages a day and 66,122,192 data IoT devices at 13 bursts a day ($7,910.7M) |
| Revenue a year | $2,192.2M | $10,102.8M |
| Margin | 29.1 percent | 84.6 percent |

**Why modeled prices drop far below today's Iridium rates.** Each modeled price sits far below today's Iridium price for its kind of customer, because today's rates ration scarce supply: $47 a month for voice and data, $259 for broadband, and $7.78 for IoT (COMM-618). Iridium's Certus broadband peaks at 704 kbps down (COMM-620), yet its broadband customers pay $259 a month on average (COMM-618), whereas the modeled mounted terminal gets 5 Mbps while active for $50.

The investor set every price and held them flat as service improves: $10 for the small terminal and $50 for the mounted terminal (2026-10-07: "Yes, let's use the $10 and $50. Let's do that"), and $2 for minimal-packet IoT and $4 for data IoT (2026-12-13: "move IoT pricing down to more realistic scale prices"). As the investor put it: "The prices will not go down, but they will not go up" (2026-10-06 19:38). Inflation makes a flat price cheaper in real terms over time, and inflation is not modeled.

**Clearing the 50 percent margin floor.** The investor set a clear bar: "I think about a 50% floor for margin ... You wouldn't want to go below that for sure" (2026-10-07). The product case enforces that whole-business floor every year through its usable test and clears it comfortably at 84.6 percent in FY2036.

Each class alone stays at or above break-even in every reported year. In the product case, either IoT class alone covers the entire fleet's FY2036 cost ($4,736.8M and $3,173.9M against $1,554.4M). In the engineering case, each terminal's own margin stays positive (5.6 to 48.6 percent) and is published without being tested against 50 percent.

**Against the acquisition price and government revenue.** The spectrum position comes with the about $8.0B acquisition (COMM-602). In FY2036, the fleet that modernizes it costs $1,554.4M a year against $10,102.8M in product-case revenue. As the old fleet retires, this modernized book replaces today's $871.7M-a-year Iridium book (COMM-615): never sum the two books, and never sum people and devices.

Government revenue sits outside both models. For scale, Iridium's U.S. Space Force EMSS contract was $738.5M over seven years (signed September 2019, ended September 2026), averaging about $105.5M a year and stepping to $110.5M in its final year (COMM-619). It is named so readers can extrapolate, and IoT and government are never added.

## How It Works At A Glance

How does 8 MHz of L-band turn into $10,102.8M in modeled FY2036 revenue? Follow the signal from the radio spectrum through Neutron's fairing to the two models below, or jump straight into any section of [how_it_works.md](how_it_works.md).

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#dbeafe", "primaryBorderColor": "#1f6feb", "primaryTextColor": "#0f172a", "lineColor": "#475569"}}}%%
flowchart LR
    S["8 MHz L-Band (1.6 GHz)"] --> SAT["Flatellite (15.4 m^2, 92.4 beams, 16 per upgraded Neutron)"]
    SAT --> DL["Downlink (67% of frame)"]
    SAT --> UL["Uplink (rest of frame)"]
    DL --> TERM["Terminals (Small $10, Mounted $50, Phone later)"]
    UL --> IOT["IoT Uplink Room (Minimal-Packet $2, Data IoT $4)"]
    TERM --> ENG["Engineering Case: Each Class Alone (FY2036: $2,366.8M or $1,647.1M)"]
    TERM --> PROD["Product Case: 4 Classes Together (FY2036: $10,102.8M, 84.6% margin)"]
    IOT --> PROD
```

| Engine layer | Core takeaway | Deep dive |
|---|---|---|
| Spectrum holding | 7.775 MHz exclusive (modeled as 8.0, COMM-611), 10.5 MHz FCC request refused on 2026-04-23, no review of that part found as of 2026-11-16 | [The Spectrum Holding](how_it_works.md#the-spectrum-holding) |
| Satellite and panel | 15.4 m^2 Flatellite, 16 per Neutron with the assumed block upgrade, about 560 times today's voice payload, a tensioned estimate | [The Satellite And Its Panel](how_it_works.md#the-satellite-and-its-154-square-meter-panel) |
| Capacity chain | 1,478.4 / 1,848 Mbps peak, 67 percent downlink, population-grid useful beams | [How Capacity Arises](how_it_works.md#how-capacity-arises) |
| Terminals and phones | Purpose-built small and mounted terminals ship first, while phones wait on chip support ($15 floor) | [Who Uses It: The Devices](how_it_works.md#who-uses-it-the-devices) |
| IoT's room and sales | 9.2 billion minimal-packet devices at 48 messages a day, that class alone (a capacity, not a forecast). The product case's devices, at 384, use 38.9 percent off-peak in FY2036 | [IoT's Room And What The Market Buys](how_it_works.md#iots-room-and-what-the-market-buys) |
| Polar orbit and floor | About 450 kilometers at 86.4 degrees keeps pole-to-pole reach, a 375 floor (a supported conservative scenario), serves about a fifth fewer in FY2036 than the 53 degree shell | [Orbit And The Coverage Floor](how_it_works.md#orbit-and-the-coverage-floor) |
| Costs and engineering | $1.8125M per satellite in orbit ($0.3625M a year), zero modeled ops cost (Iridium spends about $376M a year) | [Fleet Costs And Engineering Economics](how_it_works.md#fleet-costs-and-engineering-economics) |
| Product-case method | 2,000 drawn markets, pick usable in 1,698 (84.9 percent), usable FY2036 spread $6,024.9M (10th percentile) to $18,606.4M (90th) | [How The Product Case Models Demand](how_it_works.md#how-the-product-case-models-demand) |

## The Upside Not Priced

None of the headline numbers count ships on the open ocean, assured timing beside GPS, relays for other satellites, government contracts, phones and voice as their own later model, or Rocket Lab's own plan for more than 1,000 beams a satellite.

- **IoT over oceans and empty land:** IoT's room counts only beams over places people live, leaving out ships, buoys, and remote sensors elsewhere.
- **The full 10.5 MHz span:** Refused by the FCC on 2026-04-23 (DA 26-398), with no review of that part found as of 2026-11-16. If ever authorized, people and class revenue rise about 31 percent while the fleet and its cost stay unmoved.
- **Rocket Lab's next-generation plan:** Rocket Lab's FCC filing targets more than 1,000 beams a satellite at a 3:1 reuse, equal to more than 333 beams each using the whole band against the modeled satellite's 92.4 (COMM-729). That stated plan is not modeled.
- **Phones and voice:** Held for a separate later model once a phone chip speaks the band ([phone details](how_it_works.md#who-uses-it-the-devices)).
- **Government:** Left out of revenue, with the $738.5M EMSS contract noted above.
- **Positioning, navigation, and timing (PNT), assured beside GPS:** Iridium's PNT service already operates on today's fleet (COMM-732). FrontierSI, announcing its 2025 market report, says Iridium PNT remains the only fully operational commercial LEO PNT service as of the end of 2025 (COMM-732). Rocket Lab tells the FCC it will bring the service to more users, critical infrastructure, and government applications including systems that depend on resilient timing (COMM-732). PNT waits for its own future model.
- **Relay for other satellites:** Other low-orbit satellites could relay data through Iridium's L-band network instead of waiting to pass over a ground station. The FCC has already authorized such communications through Iridium's system, and the United States has proposed recognizing them internationally at the 2027 World Radiocommunication Conference (COMM-733). Rocket Lab says it is interested in exploring them (COMM-733). Relay also waits for a separate future model.

## The Runway

The ramp's fleet reaches 4,288 satellites in FY2036, and at 90 Neutron launches a year held it would settle at 7,200 beyond the horizon, still far below the small terminal's 26,171-satellite saturation number.

Inside the horizon, launch cadence binds every class, not spectrum. Standalone terminal economics hit their limit much earlier than physics, while IoT's room keeps expanding with the fleet:

| Class | Where an added satellite stops paying (standalone at full price) | Horizon status (FY2036 is 4,288, steady state is 7,200) |
|---|---|---|
| Small terminal | About 6,006 satellites | Above FY2036 (4,288), crossed before the 7,200 steady state |
| Mounted terminal | About 3,025 satellites | Crossed inside the horizon in FY2035 (3,072 flying), and 7,200 steady state sits past it |
| IoT (product case) | Not computed for IoT: its room keeps growing with the fleet | Typical market uses less than two fifths in FY2036 (38.9 percent off-peak) |

Because the 7,200 steady state sits past both 6,006 and 3,025, its last satellites would not pay for a terminal class alone.

## What Would Change The Verdict

If reality diverges from this model, the break starts in one of ten places, starting with the 150-beam reuse estimate, the widest physical error bar.

| Risk | What could break and what it moves |
|---|---|
| **The reuse calibration** | Fitting 150 beams onto a reference panel is the widest physical error bar and needs real antenna, interference, and traffic engineering. |
| **Saturation curve simplifications** | Assumes fluid beams with idealized footprints on one shell, everyone at the busy hour at once, every seat taken up, no terrain blockage, and no interference from other systems. The terminals' -20 dB pattern floor is an estimate, optimistic for the small terminal. |
| **User usage** | People scale inversely with each class's busy-hour load (active speed times the share of users active). |
| **The downlink share** | People scale directly with the 0.67 downlink share, while IoT's room scales with the uplink's share. |
| **The panel** | The linear area rule leaves the link effect of a smaller panel unmodeled. |
| **The orbit metric** | A population-weighted coverage target and an operational availability requirement could move the coverage floor from 375. |
| **IoT's access** | The random-access window rate (assumed at one a second, with no source) and a message's tone time (4 to 7 seconds, COMM-719) set how many devices the room holds. |
| **The market** | The product case's three response ranges are modeling choices that no market research grounds (COMM-723). For scale, IoT Analytics counts 7.5 million satellite IoT connections worldwide in 2024 and projects more than $4.7B of connectivity and equipment revenue by 2030, as Rocket Lab's letter to the FCC cites it (COMM-731), against the product case's FY2031 typical market of 29,229,100 minimal-packet and 14,614,550 data IoT devices for $1,403.0M a year. |
| **Operations cost** | Operations cost is held at zero by explicit assumption. A real operating line lowers every margin, with Iridium's own about $376M a year as the scale hint ([cost sensitivity](how_it_works.md#fleet-costs-and-engineering-economics)). |
| **The manifest share** | Dedicating every Neutron launch to communications is a modeling scenario. |

## Alternatives, One Line Each

Change the block upgrade, panel size, spectrum width, or IoT pricing, and the headline moves like this:

| Alternative | Effect on the modeled numbers |
|---|---|
| A cut a reader applies | Lower price divides revenue and leaves people, and a smaller market divides both. Re-derive every margin against the same fleet cost, never divide the margin. The phone class keeps its $15 floor. |
| Without the block upgrade | About 12 satellites a launch at the polar shell's lift (NTR-004): the fleet is 12 / 16 of the default, 3,216 satellites in FY2036. |
| A 14.0 m^2 panel with clearance (COMM-711) | People scale with panel area, giving about 0.909 times the default. Below the reference panel every class carries at least what this gives. |
| The full 10.5 MHz span | Refused by the FCC on 2026-04-23 (DA 26-398), no review of that part found as of 2026-11-16. If ever authorized: about 31 percent more people and class revenue (10.5 / 8 = 1.3125), fleet and cost unmoved. |
| IoT at $3 and $6 (the investor's prices before 2026-12-13) | The pick shifts to eight times minimal-packet IoT's usage path instead of four: FY2036 typical market reaches $10,999.1M at 85.9 percent margin, with 156,473,470 minimal-packet and 44,081,461 data IoT devices, and 1,784 of 2,000 drawn markets usable. |

## Structural Context

This model exists because Rocket Lab has acquired Iridium (closed 2026-12-17). With the close, Rocket Lab stops being a greenfield entrant and becomes an incumbent MSS operator.

With the close, Rocket Lab steps into owned, globally coordinated spectrum, an operating fleet, ground infrastructure, and about 2.7 million customers (IoT devices among them) at Iridium's third-quarter 2026 count (COMM-617, see [`research/rocket_lab/iridium_acquisition.md`](../research/rocket_lab/iridium_acquisition.md)). This model sizes what a modern rebuild of that network could deliver. For the broader argument on why Rocket Lab, almost alone, owns the parts, the rocket, and the production lines, read the data center's [structural case](../data_center/structural_case.md). This document holds the Iridium numbers.

This is a feasibility model, not a precision forecast, a DCF, Rocket Lab guidance, a demand forecast, a completed spacecraft design, or investment advice. Every number here comes from the promoted artifacts, a cited research claim, a setting the investor made, or simple arithmetic on them.

Read these figures as conditional model outputs, not measured performance from a finished spacecraft, with the reuse calibration first in line to move under real engineering. The strongest conclusion is physical: narrow, reliable L-band can support a useful IoT and MSS product at the modeled rates if reuse, the curve's simplifications, the panel, the downlink share, and IoT's access assumptions close in engineering. The deployment schedule and the economics are scenario layers built on top of that physical case, and their settings are stated where they bite.

## Source Snapshot

Three promoted JSON files (stamped 2026-12-13), two scenarios, the companion technical guide, and the `COMM-*` source ledger back every number on this page.

| Item | File | What it is |
|---|---|---|
| The Iridium model (the engineering case) | [`communications/models/iridium/default.json`](models/iridium/default.json) | Each people class's people, revenue, and own margin per year, IoT's room and capacity, and the readings (schema `iridium-v7`, stamp 2026-12-13) |
| The saturation curve | [`communications/models/iridium/saturation_curve.json`](models/iridium/saturation_curve.json) | The useful beams each fleet keeps lit over places people live, per class, at the 25 m^2 reference panel (schema `saturation-v2`, stamp 2026-12-13) |
| The product case | [`communications/models/product_case/default.json`](models/product_case/default.json) | The four classes per reported year in the typical market, the spreads over 2,000 drawn markets, and the checks (schema `product-case-v1`, stamp 2026-12-13) |
| How it works (companion page) | [`communications/how_it_works.md`](how_it_works.md) | The full technical and modeling engine behind this conclusion: spectrum, satellite, capacity, devices, IoT room, polar orbit, costs, and product-case method |
| The scenarios | [`code/scenarios/iridium.yaml`](../code/scenarios/iridium.yaml), [`code/scenarios/product_case.yaml`](../code/scenarios/product_case.yaml) | The settings each model reads |
| Assumptions ledger | [`communications/assumptions.md`](assumptions.md) | Every default assumption, its source status, and where it comes from |
| Design | [`communications/design.md`](design.md) | The application's architecture and how the models are built |
| Evidence | [`research/SOURCE_INDEX.md`](../research/SOURCE_INDEX.md) | The `COMM-*` source ledger and the research wiki |
