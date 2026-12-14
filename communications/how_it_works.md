# The Iridium Model: How It Works

How do you turn 8 MHz of L-band spectrum into 92.4 co-channel beams per satellite, 1,478.4 Mbps at the small terminal's peak, and $10,102.8M in modeled FY2036 revenue? This companion page walks through every physical and financial gear behind the [conclusion](conclusion.md), from the radio dial and Neutron's fairing down to the 2,000 drawn markets.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#dbeafe", "primaryBorderColor": "#1f6feb", "primaryTextColor": "#0f172a", "lineColor": "#475569"}}}%%
flowchart LR
    SPEC["8 MHz Exclusive L-Band (1.6 GHz)"] --> BUS["15.4 m^2 Flatellite (16 per upgraded Neutron)"]
    BUS --> BEAMS["92.4 Co-Channel Beams (1,478.4 / 1,848 Mbps peak)"]
    BEAMS --> GRID["World Population Grid (Useful Beams Over People)"]
    GRID --> ENG["Engineering Case (Each People Class Alone + IoT Capacity)"]
    ENG --> PC["Product Case (2,000 Drawn Markets, 4 Classes Together)"]
```

### Quick Links

- **Back to the verdict:** [conclusion.md](conclusion.md) | [Source Snapshot](conclusion.md#source-snapshot) | [assumptions.md](assumptions.md)
- **The physics and hardware:** [Spectrum holding](#the-spectrum-holding) | [Satellite and panel](#the-satellite-and-its-154-square-meter-panel) | [Capacity chain](#how-capacity-arises) | [Devices and phones](#who-uses-it-the-devices) | [IoT's room and market](#iots-room-and-what-the-market-buys) | [Orbit and coverage floor](#orbit-and-the-coverage-floor)
- **The money and demand model:** [Fleet costs and engineering economics](#fleet-costs-and-engineering-economics) | [How the product case models demand](#how-the-product-case-models-demand)

## The Spectrum Holding

Two completely different physical levers hide inside "8 MHz of L-band at 1.6 GHz": frequency buys reach, and bandwidth buys capacity.

Frequency (about 1.6 GHz) is where the signal sits on the dial, giving the link its weather and foliage reach. Bandwidth is the width of spectrum held, which sets how much data fits through the pipe.

| Holding | Width | Status |
|---|---|---|
| Exclusive (1618.725 to 1626.5 MHz) | 7.775 MHz | Owned: licensed to Iridium alone, modeled as 8.0 (COMM-611) |
| Shared with Globalstar | 0.95 MHz | Usable today under coordination |
| Full span the satellites tune (1616 to 1626.5 MHz) | 10.5 MHz | Refused by the FCC on 2026-04-23 (DA 26-398). No review of that part found as of 2026-11-16 (COMM-657) |

If the full 10.5 MHz were ever authorized, people served and each class's revenue would jump by about 31 percent (10.5 / 8 = 1.3125), while the fleet and its cost would not move. Because the saturation curve is computed at 8 MHz, this is a linear note, not a model run.

## The Satellite And Its 15.4 Square Meter Panel

One modeled satellite pushes 1,478.4 Mbps at the small terminal's peak, about 560 times today's roughly 2.64 Mbps Iridium voice payload (a tensioned estimate), and with the assumed block upgrade 16 of them pack inside a single Neutron launch.

Each spacecraft is a flat-panel phased array with digital beamforming, Ka feeder links, and laser crosslinks between satellites so traffic routes in space and L-band is spent entirely on users. Its body is the Flatellite panel Rocket Lab drew: at most **15.4 square meters** (about 4.1 by 4.0 meters), sized to Neutron's 4.79 meter usable fairing band (COMM-711).

**Sixteen fit on one Neutron launch**, assuming Neutron's block upgrade from the first launch (COMM-713). On the polar shell, Neutron lifts 10.1 t to a 500 km polar orbit with the booster landing downrange (NTR-004). Sixteen sits at the top of the 14 to 16 range carried by the upgrade's assumed +15 to +30 percent lift gain, against about 12 without the upgrade (COMM-712).

| Per satellite | Today's Iridium (66 satellites) | Modeled satellite |
|---|---|---|
| Beams | 48, at a 12:1 reuse (COMM-640, COMM-729) | 92.4 co-channel beams, each using the whole 8 MHz |
| Peak throughput | About 2.64 Mbps of voice payload | 1,478.4 Mbps for the small terminal, 1,848 Mbps for the mounted terminal |

At the small terminal's peak, that is about 560 times today's per-satellite payload. Today's incumbent figure is reproducible, but rests on a single-lineage input (COMM-639), so treat the comparison as a tensioned estimate, not a certified fleet total.

Rocket Lab's own letter to the FCC targets an even bigger leap: more than 1,000 beams a satellite sharing the band at a 3:1 reuse (COMM-729). That equals more than 333 beams each using the whole band, 3.6 times the modeled 92.4, for a roughly three-order-of-magnitude (thousandfold) increase in single-satellite capacity (COMM-729). That is Rocket Lab's stated plan, on a satellite whose size the letter does not give, not a modeled number.

**Why a 15.4 square meter panel works.** At 1.6 GHz, frequency does the work of area. A panel this size has the gain and cell size of a much larger array at cellular frequencies, which is why the design favors many small satellites rather than a few large ones.

The saturation curve is computed at a 25 m^2 reference panel, and the model scales people, useful beams, and capacity by area: 15.4 / 25 = 0.616 (ADR 005). Below the reference panel, every class carries at least what this rule gives. Computed at 15.4 m^2 directly (measured on the earlier 53 degree shell), the small terminal carries up to about 1.8 percent more people, and the mounted terminal matches the rule exactly. Each beam's rate stays at its reference-panel value, so the link effect of another panel is not modeled.

## How Capacity Arises

Every satellite peaks at 1,478.4 Mbps (small terminal) or 1,848 Mbps (mounted terminal) in a short chain from 8 MHz, then meets one blunt geographic fact: beams over oceans and empty land carry no one.

| Link | Small terminal | Mounted terminal | Status |
|---|---|---|---|
| Spectrum held (a width) | 8 MHz | 8 MHz | Fact: 7.775 MHz exclusive, rounded (COMM-611) |
| Spectral efficiency | 2.0 bits per hertz | 2.5 bits per hertz | Estimate: the central value of 1.5 to 2.5 and of 2 to 3 |
| One beam | 16 Mbps | 20 Mbps | Width times efficiency |
| Beams per satellite | 92.4 | 92.4 | Co-channel beams, each using the whole 8 MHz: 150 on the 25 m^2 reference panel (reuse calibration, an estimate, COMM-410, COMM-411), times 15.4 / 25 = 0.616 |
| Satellite's peak | 1,478.4 Mbps | 1,848 Mbps | Beams times one beam |
| Beam's downlink pool | 10.72 Mbps | 13.4 Mbps | One beam times the downlink share, 0.67 |

**What spectral efficiency means in plain terms.** Bandwidth sets how many times per second the wave can change state: about 8 million per second on 8 MHz. Push faster and the signal spills outside the owned lane.

Signal quality sets how many distinguishable amplitude-and-phase states each change carries, the way a clean wire carries four voltage levels where a noisy one carries only two. Throughput is the product of both. A better antenna does not widen the spectrum: it cleans the signal so each change carries more bits, giving the mounted terminal more speed per beam than the small terminal.

**Downlink versus uplink.** The band is time-shared between both directions. The downlink holds 67 percent of the frame (the downlink share, ADR 008), and published rates are downlink rates. The uplink holds the rest, and IoT rides that uplink.

**From beams to people.** Computed once on a world population grid, the saturation curve counts only **useful beams**: beams lit over places where people live. Beams over oceans and empty land carry no one. Each class's people at a fleet equal the curve's capacity there, times the downlink share and panel factor, divided by the class's busy-hour load per person (50 kbps for the small terminal, 500 kbps for the mounted terminal).

**Saturation numbers, not caps.** As the fleet grows, satellites overlap over the same populated areas, so each added satellite reaches fewer new people. Each class's **saturation number** marks the knee where the curve flattens, where a 1 percent bigger fleet adds less than 0.1 percent more capacity: 26,171 satellites for the small terminal. The mounted terminal's curve has not flattened by 55,407 satellites, as far as the curve measures. These are spectrum bounds reported beside the launch cadence, never caps on the build. Inside the horizon, launch cadence binds every class, reaching 4,288 satellites in FY2036.

## Who Uses It: The Devices

Rocket Lab does not have to wait on phone chipmakers to open this network: it leads with two purpose-built terminals it can build and ship without anyone's permission.

| | Small terminal | Mounted terminal |
|---|---|---|
| Who | A person who wants connectivity anywhere: a laptop in the field, a cabin, or a boat | A vehicle, ship, aircraft, or fixed site |
| Antenna | Small flat antenna, or a USB device on a laptop (about 10 dBi, self-orienting) | Mounted antenna (15 dBi) |
| Price | $10 a month | $50 a month |
| Speed while active | 2 Mbps (about 10 Mbps off-peak) | 5 Mbps (about 13.4 Mbps off-peak) |
| Users active at once | 2.5 percent at the busy hour, 0.5 percent off-peak | 10 percent at the busy hour, 2 percent off-peak |
| Data a month (engineering case) | 5.4 GB ("about five gigabytes a month") | 54 GB |

Users can expect these speeds most of the time, though congestion can lower them. Monthly data counts 4 busy hours a day across a 30-day month: 180 MB a day for the small terminal and 1,800 MB for the mounted terminal. At the same prices, the product case raises allowances as the fleet grows, reaching 9 GB and 90 GB a month by FY2036 (the investor's usage, 2026-10-12).

One design note makes the small terminal work in practice. Antenna gain is directional, so it uses a self-orienting mount (a fixed tilt or a few switched elements, no user pointing, no moving parts). A bare flat antenna lying face-up earns these rates only with a satellite high overhead. The mount makes these speeds typical rather than best-case.

**Why phones wait their turn.** The network can also carry phones and voice, once a phone has a chip speaking Iridium's band. That band is now a 3GPP standard band (Release 19). On 2026-11-17, Iridium activated NTN Direct, its standards-based narrowband IoT and direct-to-device service, with initial availability qualified and authorization country by country (COMM-728).

Its first certified device is an IoT module, Nordic Semiconductor's nRF9151, not a phone chip (COMM-666, COMM-728). Qualcomm and Iridium built a phone chip earlier, and the partnership ended in 2023 with no phone makers signing on (COMM-666, COMM-670). So phones stay in their own later model: "This phone is its own model. We'll keep it out for now" (the investor, 2026-10-07). The engineering model still sizes a phone class at its $15 floor: sold alone, the FY2036 fleet would serve 16,748,681 phones for $3,014.8M a year, at a 48.4 percent own margin.

## IoT's Room And What The Market Buys

In FY2036, the uplink has room for 9,248,069,754 minimal-packet devices alone at 48 messages a day. The product case's devices send far more (384 messages a day), and its 197,366,971 minimal-packet and 66,122,192 data IoT devices still use less than two fifths of the room off-peak (38.9 percent).

The investor stated the priority directly: "To be clear, the reason to keep IoT in there is that it is primarily an IoT network. That is its thing, right?" (2026-10-06).

Iridium already launched an early version on today's fleet on 2026-11-17: NTN Direct, standards-based narrowband IoT on a 3GPP Release 19 band, with initial availability qualified and authorization country by country (COMM-728). Devices already built on Nordic Semiconductor's nRF9151 module are set to join through a firmware update planned for January 2027 (COMM-728). Rocket Lab tells the FCC it can carry the service to more customers (COMM-728). The IoT room below uses the same narrowband standard (COMM-654, COMM-714).

**How IoT's room scales.** IoT devices send small messages up to the satellite on the uplink, the third of the frame left after the downlink. They use the beams lit over places people live (the phone class's beams, since IoT antennas are low gain):

| Year | Message payload a second | Access attempts a second | Message channels open at once |
|---|---|---|---|
| FY2031 | 4.9 Gbps | 0.8 million | 10.1 million |
| FY2033 | 11.9 Gbps | 2.0 million | 24.3 million |
| FY2035 | 23.8 Gbps | 4.0 million | 48.8 million |
| FY2036 | 30.9 Gbps | 5.1 million | 63.5 million |

- **Payload:** Counts a 20 percent MAC efficiency (COMM-659).
- **Access attempts:** Counts 57 devices a random-access window, the cautious end of 57 to 1,650 (COMM-654), at an assumed one window a second.
- **Channels:** 3.75 kHz narrowband tones (COMM-714). A minimal-packet message holds one tone for 4 to 7 seconds (COMM-719), and the capacity table below counts the cautious 7 seconds.

**Engineering capacity, each class alone (a capacity, not a forecast, never added):**

| Year | Minimal-packet IoT alone (48 messages of 340 bytes a day) | Data IoT alone (4 bursts of 100 KB a day, beside the 48 messages) |
|---|---|---|
| FY2031 | 1,468,547,684 | 127,433,746 |
| FY2033 | 3,546,673,239 | 307,763,829 |
| FY2035 | 7,113,747,360 | 617,297,952 |
| FY2036 | 9,248,069,754 | 802,504,535 |

Access attempts bind minimal-packet IoT, while payload binds data IoT. Below the 375-satellite coverage floor the model publishes no capacity, since IoT needs the floor's coverage (95 percent of the band where people live, at every instant).

**What the product case sells.** Product-case devices send far heavier traffic (384 messages a day for minimal-packet IoT and 13 bursts for data IoT by FY2036), so never divide these counts by the engineering capacity above:

| Year | Minimal-packet IoT devices | Data IoT devices | IoT revenue a year |
|---|---|---|---|
| FY2031 | 29,229,100 | 14,614,550 | $1,403.0M |
| FY2033 | 76,993,078 | 30,189,799 | $3,296.9M |
| FY2035 | 154,928,358 | 53,015,600 | $6,263.0M |
| FY2036 | 197,366,971 | 66,122,192 | $7,910.7M |

**Key:** Blue, upper line: off-peak uplink use (23.4 to 38.9 percent). Orange, lower line: busy-hour uplink use (dropping to 3.6 percent in FY2033 when data IoT moves bursts outside busy hours).

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1f6feb, #e8590c"}}}}%%
xychart-beta
    title "IoT Uplink Used: Off-Peak (Blue, Upper) vs. Busy Hours (Orange, Lower), Percent"
    x-axis ["FY2031", "FY2033", "FY2035", "FY2036"]
    y-axis "Percent of Uplink" 0 --> 50
    line [23.4, 31.9, 36.7, 38.9]
    line [23.4, 3.6, 7.0, 8.0]
```

| Year | Used in the busy hours | Used off-peak |
|---|---|---|
| FY2031 | 23.4 percent | 23.4 percent |
| FY2033 | 3.6 percent | 31.9 percent |
| FY2035 | 7.0 percent | 36.7 percent |
| FY2036 | 8.0 percent | 38.9 percent |

**Upside left out:** IoT's room counts only beams over places people live. Beams over oceans and empty land, where ships, buoys, and remote sensors sit, are excluded.

## Orbit And The Coverage Floor

Keeping Iridium's pole-to-pole reach carries a real trade-off: flying a polar shell puts the coverage floor at 375 satellites, a supported conservative scenario, and cuts the people each satellite serves by about a fifth in FY2036 compared with the 53 degree shell of the 2026-10-13 artifact.

The orbit is the investor's (2026-12-13): a polar shell at about **450 kilometers** and **86.4 degrees** inclination, matching Iridium NEXT's inclination (COMM-635) and keeping the pole-to-pole service Rocket Lab told the FCC it will maintain (COMM-730).

The project's coverage simulation needs 375 satellites in a polar shell to cover 95 percent of the band within 55 degrees of latitude at the worst instant, at a 25 degree mask, where a 53 degree shell needs 341 (COMM-727), and a search of every integer phasing found no smaller polar shell.

Three honest bounds sit on that simulation:

- It was run for a 90 degree shell, not 86.4.
- It measured only the band within 55 degrees of latitude. Polar planes converge toward the poles, so the caps above the band are covered at least as densely (an inference, not simulated).
- The metric is geographic rather than population-weighted.

So 375 is a supported conservative scenario, and the exact floor is an engineering decision. The promoted artifact carries this orbit posture as a labeled scenario block with those bounds attached. Nothing is sold below the 375-satellite **coverage floor**, which the ramp clears in FY2031 with 528 satellites flying.

**Polar shell vs. the 53 degree shell of the 2026-10-13 artifact:**

| Effect of flying polar | Modeled value | Why |
|---|---|---|
| People served per satellite (FY2031) | About a quarter fewer (25 to 26 percent) | More satellites spend time over high latitudes |
| People served per satellite (FY2036) | About a fifth fewer (20 to 22 percent) | Same polar geometry effect |
| FY2036 break-even price (fleet cost a seat) | 24 to 28 percent higher: $6.57 small terminal, $47.19 mounted terminal, $7.73 phone class | Fewer people per satellite at the same fleet cost |
| Product case context prices (the lower prices it tries beside the case, never the case's own) | Reach $7 small terminal, hold $50 mounted terminal | Design keeps every context price at or above break-even |

## Fleet Costs And Engineering Economics

At $1.0M per satellite and $13.0M per Neutron launch, putting one satellite in orbit costs $1.8125M, or $0.3625M a year over its five-year life.

The cost model is deliberately flat (an investor simplification, 2026-07-09):

| Cost line | Value | Basis |
|---|---|---|
| Satellite build | $1.0M each | Just below the prior 1.05 dial and the about-$1.2M Starlink V3 hardware anchor (COMM-080) |
| Launch, flat at any cadence | $13.0M | Just below the shared curve's grounded $13.5M high-cadence floor |
| A satellite in orbit | $1.8125M | $1.0M plus $13.0M over 16 |
| A satellite-year | $0.3625M | Over its five-year life |
| Spent through FY2031 | $957.0M | 33 launches, 528 satellites |
| Spent through FY2036 | $8,729.0M | 301 launches |
| The fleet's cost a year | $191.4M in FY2031 to $1,554.4M in FY2036 | The fleet flying times $0.3625M |

Every margin here is a full-cost margin: revenue less annualized fleet build, launch, and replacement cost, over revenue. Operations cost is held at zero by explicit assumption, a line to research and add later, stated in every model output. For scale, Iridium spends about $376M a year of real operating cost today (revenue $871.7M minus operational EBITDA $495.3M, COMM-615, COMM-616). Charging $376M in FY2036 brings the product case's margin to 80.9 percent, and the terminals-only view (the table below) to 11.9 percent.

**What happens when terminals try to carry the fleet alone?** Sold to one class alone at flat prices, revenue rises every year while usage stays fixed, and monthly seat costs climb because each added satellite reaches fewer new people (the investor's yes, 2026-10-12):

| Standalone terminal metric | Small terminal ($10 a month) | Mounted terminal ($50 a month) |
|---|---|---|
| Monthly fleet cost per seat (FY2031 to FY2036) | $5.14 to $6.57 | $40.79 to $47.19 |
| Own margin (FY2031 to FY2036, polar shell) | 48.6 to 34.3 percent | 18.4 to 5.6 percent |
| Steady state (7,200 satellites, beyond the horizon) and the 53 degree shell of the 2026-10-13 artifact | 7,200 is past its crossing (about 6,006), so its last satellites would not pay | 5.6 percent in FY2036 and -5.5 percent at 7,200, against 26.5 and 16.3 percent on the 53 degree shell |
| Where next satellite stops paying (curve row) | About 6,006 satellites | About 3,025 satellites (first interval below cost 3,025 to 3,969, crossed in FY2035 at 3,072) |

Because marginal crossings come from separately computed curve rows, each crossing sits within one row's spacing and people added need not fall at every step. The product case is what carries the investor's test: "With more scale, more time, and more satellites, your service should improve and your cost should come down. ... It should also do so in a way where revenue increases" (2026-10-06).

**Combining both terminals in today's mix.** Splitting the beams 75.7 percent to the small terminal and 24.3 percent to the mounted terminal matches Iridium's 402,000 voice-and-data and 16,100 broadband customers today as busy-hour beams (COMM-617). The product case publishes that split and, in the typical market, sells these same terminal seats in every reported year (each class's share rounded down):

| Year | Small terminal seats | Mounted terminal seats | Revenue a year | Margin |
|---|---|---|---|---|
| FY2031 | 2,350,278 | 94,881 | $339.0M | 43.5 percent |
| FY2033 | 5,740,161 | 239,597 | $832.6M | 40.8 percent |
| FY2035 | 11,430,767 | 501,853 | $1,672.8M | 33.4 percent |
| FY2036 | 14,937,408 | 666,115 | $2,192.2M | 29.1 percent |

This terminals-only view stays under 50 percent in every reported year. Because it omits IoT (sold only in the product case) and the phone, it is not the whole business the investor's 50 percent floor names, so it is published without being tested against that floor.

## How The Product Case Models Demand

How do you model demand when no market research pins down how buyers react? Built separately on the engineering artifact (ADR 012) without feeding back into it, the product case draws 2,000 markets and picks the IoT usage with the most median revenue among options usable in at least three quarters of them.

1. **Demand:** Starts from Iridium today: 402,000 voice-and-data customers at $47 a month, 16,100 broadband at $259, and 1,998,000 IoT devices at $7.78 (COMM-617, COMM-618). A demand curve scales customers with network size (5.8 times today's terminal network in FY2031, 37.3 times in FY2036), price, and service.
2. **Markets:** Draws 2,000 markets, pulling each customer response over a stated range (COMM-723).
3. **The usable test:** An offer works in a market when four tests hold in every reported year: whole-business margin at least 50 percent, terminals filling at least three quarters of busy-hour beams, IoT fitting its room, and rising revenue (COMM-725).
4. **The pick:** Prices stay at the investor's flat levels, so the pick selects only IoT usage. It scales minimal-packet IoT on a straight line from one times its usage path in FY2031 to four times by FY2036 (48, 158, 326, and 384 messages a day) while holding data IoT at its path. It is usable in 1,698 of 2,000 drawn markets (84.9 percent).

The four classes side by side in the **typical market** (central market, each response at the middle of its range):

| Year | Small terminal ($10) | Mounted terminal ($50) | Minimal-packet IoT ($2) | Data IoT ($4) |
|---|---|---|---|---|
| FY2031 | 2,350,278 ($282.0M) | 94,881 ($56.9M) | 29,229,100 ($701.5M) | 14,614,550 ($701.5M) |
| FY2033 | 5,740,161 ($688.8M) | 239,597 ($143.8M) | 76,993,078 ($1,847.8M) | 30,189,799 ($1,449.1M) |
| FY2035 | 11,430,767 ($1,371.7M) | 501,853 ($301.1M) | 154,928,358 ($3,718.3M) | 53,015,600 ($2,544.7M) |
| FY2036 | 14,937,408 ($1,792.5M) | 666,115 ($399.7M) | 197,366,971 ($4,736.8M) | 66,122,192 ($3,173.9M) |

Every year, customers receive more service at the same flat monthly price, pushing unit prices down (data IoT also sends 48 messages a day in every year):

| Year | Small terminal | Mounted terminal | Minimal-packet IoT | Data IoT |
|---|---|---|---|---|
| FY2031 | 5.4 GB a month ($1.85 a GB) | 54 GB ($0.93 a GB) | 48 messages a day (0.14 cents a message) | 8 bursts a day ($0.16 a MB) |
| FY2033 | 6.7 GB ($1.49 a GB) | 67 GB ($0.75 a GB) | 158 messages (0.042 cents) | 10 bursts ($0.13 a MB) |
| FY2035 | 8.1 GB ($1.23 a GB) | 81 GB ($0.62 a GB) | 326 messages (0.020 cents) | 12 bursts ($0.11 a MB) |
| FY2036 | 9 GB ($1.11 a GB) | 90 GB ($0.56 a GB) | 384 messages (0.017 cents) | 13 bursts ($0.10 a MB) |

Annual totals pass the believability test (more satellites deliver better service, lower unit cost, and rising revenue, though margin may fall):

| Year | Revenue a year | Margin | Profit a year | The fleet's cost per GB carried |
|---|---|---|---|---|
| FY2031 | $1,742.0M | 89.0 percent | $1,550.6M | $0.88 |
| FY2033 | $4,129.5M | 88.1 percent | $3,636.5M | $0.74 |
| FY2035 | $7,935.8M | 86.0 percent | $6,822.2M | $0.68 |
| FY2036 | $10,102.8M | 84.6 percent | $8,548.4M | $0.65 |

**How firm the headline is across 2,000 drawn markets.** The $10,102.8M typical market sits right near the middle of the distribution (48.5th percentile of usable markets, 48th of all 2,000).

**Key:** Blue bars show FY2036 annual revenue: the 1,698 usable drawn markets' 10th percentile ($6,024.9M), median ($10,299.9M), and 90th percentile ($18,606.4M), and beside them the typical market ($10,102.8M, each response at the middle of its range, at their 48.5th percentile).

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#1f6feb"}}}}%%
xychart-beta
    title "FY2036 Product-Case Revenue: The Typical Market Beside the Usable Drawn Markets ($M)"
    x-axis ["10th Pct", "Typical Market", "Usable Median", "90th Pct"]
    y-axis "USD Millions" 0 --> 20000
    bar [6024.9, 10102.8, 10299.9, 18606.4]
```

Over all 2,000 drawn markets, FY2036 revenue spans $5,086.7M (10th percentile) through $10,395.0M (median) to $21,839.1M (90th). In 163 of the 2,000 markets, the pick sells IoT past its room in some year. Both terminals sell every seat in the typical market every reported year, and in FY2036 across usable markets the small terminal sells every seat in 91.6 percent and the mounted terminal in 90.3 percent.

**Where IoT starts.** Minimal-packet IoT takes Iridium's one reported commercial IoT segment whole: 1,998,000 devices at $7.78 a month (COMM-617, COMM-618). Data IoT starts beside it at the investor's proportion (half the count at double the price): 999,000 devices at $15.56 (COMM-726). Together, they start from twice Iridium's IoT revenue today ($373.1M a year against $186.5M). Iridium sells data services today too (Certus), and data IoT stands as its own device class beside them.

**What lower prices would do (context only, never the case).** The model also tests lowering the small terminal's price by FY2036 down to $7, while holding the mounted terminal at $50 (since $45 sits under break-even). Lower prices make more markets usable but earn less: at $7 (with each IoT class at its usage path), 1,851 of 2,000 drawn markets are usable, yet median revenue summed over the four reported years drops from the pick's $24,358.1M to $20,566.2M. The pick sits on that frontier: no choice both works in more markets and earns more.
