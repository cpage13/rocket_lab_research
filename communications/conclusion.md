# The Iridium Model: Conclusion

## What This Is

Rocket Lab has agreed to acquire Iridium, with closing expected in mid-2027
subject to the transaction's conditions (COMM-601, COMM-606). With it comes a
rare asset: a globally coordinated slice of L-band spectrum near 1.6 GHz that
Iridium holds exclusively. This document is the feasibility verdict on
modernizing that spectrum with a Neutron-launched fleet.

Start with what the spectrum is good at. L-band near 1.6 GHz propagates well:
it holds through rain and clouds, tolerates foliage, and reaches where higher
frequencies struggle (COMM-426, COMM-563, COMM-627). The width held is modest,
so this is not competing with high-bandwidth video streaming. What it delivers
is a decent, reliable link: not high-end broadband, but nowhere near dial-up.
That carries voice, text, maps, photos, and music. Difficult-environment
performance is a relative advantage over higher-frequency satellite links,
not a guarantee through every wall.

That profile fits where usage is going. Interaction is shifting toward AI
agents. A prompt to the cloud is small. The answer coming back is small.
Agent traffic needs reliability and reach, not continuous bulk download. The
same is true for IoT: sensors, vehicles, and machines that need a dependable
connection everywhere and send little data. Reliable, everywhere, low power,
low cost. That is the product. It is first an IoT network. It also serves
people on small self-orienting terminals and on mounted antennas. It can carry
phones and voice later.

Two models answer the question. They stand side by side, and their numbers
never add:

- **The engineering case** (the Iridium model) asks what the fleet can carry.
  It sells every seat of each people class, each class alone. It publishes IoT
  as a capacity, never as sales.
- **The product case** asks what the network would sell. It sells four classes
  at the investor's prices, held flat: the small terminal, the mounted
  terminal, minimal-packet IoT and data IoT. Its headline is the typical market
  (each response at the middle of its range), read beside 2,000 drawn markets.

## The Verdict At A Glance

The answer, in short:

- **The fleet.** In this case every Neutron launch carries 16 of these
  satellites. The fleet passes the 375-satellite coverage floor in FY2031, with
  528 satellites flying. By FY2036 it flies 4,288 satellites. Building,
  launching and replacing them costs $1,554.4M a year by then.
- **The product case.** At the investor's prices the network would earn
  **$10,102.8M a year in FY2036**. Less the fleet's $1,554.4M, that is
  $8,548.4M of profit, an **84.6 percent margin**. About four fifths of the
  revenue is IoT. This is the typical market. It sits a little below the
  median of the markets where the case works ($10,299.9M).
- **The engineering case.** Each people class could fill the whole fleet
  alone. In FY2036 the small terminal alone would serve 19.7 million people
  for $2,366.8M a year, at a 34.3 percent own margin. The mounted terminal
  alone would serve 2.7 million for $1,647.1M, at 5.6 percent.
- **IoT's room is large.** In FY2036 the fleet's IoT uplink fits 9.2 billion
  minimal-packet devices at 48 messages a day (that class alone: a capacity,
  not a forecast). The product case's devices send more (384 messages a day),
  and in the typical market they use less than two fifths of the room: 38.9
  percent of the uplink off-peak.

The fleet by year, a shape and not a dated plan: the ramp is a scenario (14
launches in FY2031, 90 in FY2036), not Rocket Lab guidance. Each satellite
lives five years, so the fleet flying is the last five years' launches, 16
satellites to a launch:

| Year | Neutron launches that year | Satellites flying | The fleet's cost a year |
|---|---|---|---|
| FY2031 | 14 | 528 | $191.4M |
| FY2033 | 35 | 1,360 | $493.0M |
| FY2035 | 70 | 3,072 | $1,113.6M |
| FY2036 | 90 | 4,288 | $1,554.4M |

The product case, in the typical market:

| Year | Revenue a year | Margin | IoT's share of revenue |
|---|---|---|---|
| FY2031 | $1,742.0M | 89.0 percent | 80.5 percent |
| FY2033 | $4,129.5M | 88.1 percent | 79.8 percent |
| FY2035 | $7,935.8M | 86.0 percent | 78.9 percent |
| FY2036 | $10,102.8M | 84.6 percent | 78.3 percent |

The engineering case, each terminal alone. Each table is the whole fleet sold
to that one class, so the two never add.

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

Four things never add:

- The engineering case and the product case. They answer different questions.
  Read them side by side.
- People and devices.
- IoT and government.
- The two applications. The data-center model's all-in case flies the same 301
  launches through FY2036. Each application runs as if it had all of those
  launches to itself, so their headlines never add.

## Source Snapshot

| Item | File | What it is |
|---|---|---|
| The Iridium model (the engineering case) | [`communications/models/iridium/default.json`](models/iridium/default.json) | Each people class's people, revenue and own margin per year, IoT's room and capacity, and the readings (schema `iridium-v7`, stamp 2026-12-13) |
| The saturation curve | [`communications/models/iridium/saturation_curve.json`](models/iridium/saturation_curve.json) | The useful beams each fleet keeps lit over places people live, per class, at the 25 m^2 reference panel (schema `saturation-v2`, stamp 2026-12-13) |
| The product case | [`communications/models/product_case/default.json`](models/product_case/default.json) | The four classes per reported year in the typical market, the spreads over 2,000 drawn markets, and the checks (schema `product-case-v1`, stamp 2026-12-13) |
| The scenarios | [`code/scenarios/iridium.yaml`](../code/scenarios/iridium.yaml), [`code/scenarios/product_case.yaml`](../code/scenarios/product_case.yaml) | The settings each model reads |
| Assumptions ledger | [`communications/assumptions.md`](assumptions.md) | Every default assumption, its source status, and where it comes from |
| Design | [`communications/design.md`](design.md) | The application's architecture and how the models are built |
| Evidence | [`research/SOURCE_INDEX.md`](../research/SOURCE_INDEX.md) | The `COMM-*` claim ledger and the research wiki |

## What We Have: The Spectrum

Two different quantities hide in "8 MHz of L-band at 1.6 GHz", and the model
rests on keeping them apart. The frequency (about 1.6 GHz) is where the
signal sits on the dial: it sets reach, and reach is the product story. The
bandwidth is the width held: it sets capacity.

| Holding | Width | Status |
|---|---|---|
| Exclusive (1618.725 to 1626.5 MHz) | 7.775 MHz | Owned: licensed to Iridium alone; the model holds 8.0 (COMM-611) |
| Shared with Globalstar | 0.95 MHz | Usable today under coordination |
| The full span the satellites tune (1616 to 1626.5 MHz) | 10.5 MHz | Refused by the FCC on 2026-04-23 (DA 26-398); no review of that part found as of 2026-11-16 (COMM-657) |

The full 10.5 MHz, if it were ever authorized, would raise people and each
class's revenue by about 31 percent (10.5 / 8 = 1.3125). The fleet and its cost would not move. The
saturation curve is computed at 8 MHz, so this is a linear note, not a model
run.

## What We Build: The Satellite

Each modeled satellite is a flat-panel phased array with digital beamforming,
laser crosslinks between satellites (so traffic routes in space and the L-band
is spent entirely on users), and Ka feeder links. The panel is the Flatellite
body Rocket Lab drew: at most **15.4 square meters**, about 4.1 by 4.0 meters,
sized to Neutron's 4.79 meter usable fairing band (COMM-711). **Sixteen fit on
one Neutron launch** with the Neutron block upgrade assumed from the first
launch (COMM-713). On the polar shell Neutron's lift is 10.1 t to a 500 km
polar orbit with the booster landing downrange (NTR-004): 16 is the top of
what the upgrade's assumed +15 to +30 percent lift carries there
(14 to 16), and about 12 fit without it (COMM-712).

| Per satellite | Today's Iridium (66 satellites) | The modeled satellite |
|---|---|---|
| Beams | 48, at a 12:1 reuse (COMM-640, COMM-729) | 92.4 co-channel beams, each using the whole 8 MHz |
| Peak throughput | about 2.64 Mbps of voice payload | 1,478.4 Mbps for the small terminal, 1,848 Mbps for the mounted terminal |

That is about 560 times today's per-satellite payload, at the small
terminal's peak. The incumbent figure is reproducible but rests on a
single-lineage input (COMM-639), so read the comparison as a tensioned
estimate, not a certified fleet total.

Rocket Lab's own plan for its next generation, in its letter to the FCC, is
more than 1,000 beams a satellite sharing the band at a 3:1 reuse, the
equivalent of more than 333 beams each using the whole band, 3.6 times the
modeled satellite's 92.4, and a roughly three-order-of-magnitude
(thousandfold) increase in single-satellite capacity (COMM-729). That is
Rocket Lab's stated plan, on a satellite whose size the letter does not give,
not a modeled number.

## How The Capacity Arises

The chain is short, and every link carries a labeled status:

| Link | Small terminal | Mounted terminal | Status |
|---|---|---|---|
| Spectrum held (a width) | 8 MHz | 8 MHz | Fact: 7.775 MHz exclusive, rounded (COMM-611) |
| Spectral efficiency | 2.0 bits per hertz | 2.5 bits per hertz | Estimate: the central value of 1.5 to 2.5 and of 2 to 3 |
| One beam | 16 Mbps | 20 Mbps | The width times the efficiency |
| Beams per satellite | 92.4 | 92.4 | Co-channel beams, each using the whole 8 MHz: 150 on the 25 m^2 reference panel (the reuse calibration, an estimate, COMM-410, COMM-411), times 15.4 / 25 = 0.616 |
| The satellite's peak | 1,478.4 Mbps | 1,848 Mbps | The beams times one beam |
| A beam's downlink pool | 10.72 Mbps | 13.4 Mbps | One beam times the downlink share, 0.67 |

The band is time-shared between the two directions. The downlink holds 67
percent of the frame (the downlink share, ADR 008). The uplink holds the rest,
and IoT rides the uplink. The published rates are downlink rates.

A fleet does not use every beam. The saturation curve, computed once on a
world population grid, counts the useful beams: the beams a fleet keeps lit
over places people live. Beams over oceans and empty land carry no one. Each
class's people at a fleet are the curve's capacity there, times the downlink
share and the panel factor, over the class's busy-hour load per person (50
kbps for the small terminal, 500 kbps for the mounted terminal).

As the fleet grows, satellites overlap over the same places, and each added
satellite adds fewer people. Each class's **saturation number** marks where
the curve flattens, where a 1 percent bigger fleet adds less than 0.1 percent
more capacity: 26,171 satellites for the small terminal. The mounted
terminal's curve has not flattened by 55,407 satellites, as far as the curve
measures. These are spectrum bounds, reported beside the launch cadence. They
are never caps on the build. Inside the horizon the launch cadence binds every
class: the fleet reaches 4,288 in FY2036.

What spectral efficiency means, in plain terms: the width sets how many times
per second the wave may change state (about 8 million per second on 8 MHz;
change it faster and the signal spreads outside the owned lane), and the
link's signal quality sets how many distinguishable amplitude-and-phase
states each change can carry, the way a clean wire can carry four voltage
levels where a noisy one carries only two. Throughput is the product of the
two. A better antenna does not widen the spectrum: it cleans the signal, so
each change carries more bits. That one fact is why the mounted terminal,
with the better antenna, carries more in each beam than the small terminal.

## Who Uses It: The Devices

The service is device-diverse by design, and it leads with hardware Rocket Lab
can build and ship without anyone's permission:

| | Small terminal | Mounted terminal |
|---|---|---|
| Who | A person who wants connectivity anywhere: a laptop in the field, a cabin, a boat | A vehicle, ship, aircraft, or fixed site |
| Antenna | A small flat antenna, or a USB device on a laptop; about 10 dBi, self-orienting | A mounted antenna; 15 dBi |
| Price | $10 a month | $50 a month |
| Speed while active | 2 Mbps; about 10 Mbps off-peak | 5 Mbps; about 13.4 Mbps off-peak |
| Users active at once | 2.5 percent at the busy hour; 0.5 percent off-peak | 10 percent at the busy hour; 2 percent off-peak |
| Data a month (the engineering case) | 5.4 GB, "about five gigabytes a month" | 54 GB |

These are what a user can expect most of the time; congestion can lower the
rates. The data a month counts 4 busy hours a day and a 30-day month: 180 MB a
day for the small terminal and 1,800 MB for the mounted terminal. The product
case raises it as the network grows, at the same prices: to 9 GB and 90 GB a
month by FY2036 (the investor's usage, 2026-10-12).

One design note travels with the small terminal: antenna gain is directional,
so it is specified with a self-orienting mount (a fixed tilt or a few switched
elements, no user pointing, no moving parts). A bare flat antenna lying face-up
earns these rates only with a satellite high overhead. The mount is what makes
the rates typical rather than best-case.

**Phones and voice.** The network can also carry phones and voice. A phone
needs a chip that speaks Iridium's band. The band is now a 3GPP standard band
(Release 19), and Iridium activated NTN Direct, its standards-based narrowband
IoT and direct-to-device service, on 2026-11-17, with initial availability qualified and
authorization country by country (COMM-728). Its first certified device is an
IoT module, Nordic Semiconductor's nRF9151, not a phone chip (COMM-666,
COMM-728). Qualcomm and Iridium built a phone chip, and the partnership ended
in 2023 with no phone adoption (COMM-666, COMM-670). So the phone is its own,
later model.
The investor: "This phone is its own model. We'll keep it out for now"
(2026-10-07). The engineering model still sizes a phone class at its $15
floor. Sold alone, the FY2036 fleet would serve 16,748,681 phones for $3,014.8M
a year, at a 48.4 percent own margin.

## IoT: The Network's Focus

The investor: "To be clear, the reason to keep IoT in there is that it is
primarily an IoT network. That is its thing, right?" (2026-10-06).

Iridium activated this kind of service on today's fleet on 2026-11-17: NTN
Direct, standards-based narrowband IoT on a 3GPP Release 19 band, with initial
availability and authorization country by country; devices already built on
Nordic Semiconductor's nRF9151 module are to join through a firmware update
planned for January 2027 (COMM-728). Rocket Lab tells the FCC it can carry the
service to more customers (COMM-728). The IoT room below is built on the same
narrowband standard (COMM-654, COMM-714).

**IoT's room.** IoT devices send small messages up to the satellite. They ride
the uplink, the third of the frame the downlink leaves, on the beams the fleet
lights over places people live (the phone class's beams, since IoT antennas
are low gain). The room grows with the fleet:

| Year | Message payload a second | Access attempts a second | Message channels open at once |
|---|---|---|---|
| FY2031 | 4.9 Gbps | 0.8 million | 10.1 million |
| FY2033 | 11.9 Gbps | 2.0 million | 24.3 million |
| FY2035 | 23.8 Gbps | 4.0 million | 48.8 million |
| FY2036 | 30.9 Gbps | 5.1 million | 63.5 million |

The payload counts a 20 percent MAC efficiency (COMM-659). The access attempts
count 57 devices a random-access window, the cautious end of 57 to 1,650
(COMM-654), at an assumed one window a second. The channels are 3.75 kHz
narrowband tones (COMM-714). A minimal-packet message holds one for 4 to 7
seconds (COMM-719); the capacity below counts the cautious 7.

**What the room holds, each class alone: a capacity, not a forecast.** At its
engineering usage, each IoT class alone fits this many devices. Each class is
given the whole room, so the two never add:

| Year | Minimal-packet IoT alone (48 messages of 340 bytes a day) | Data IoT alone (4 bursts of 100 KB a day, beside the 48 messages) |
|---|---|---|
| FY2031 | 1,468,547,684 | 127,433,746 |
| FY2033 | 3,546,673,239 | 307,763,829 |
| FY2035 | 7,113,747,360 | 617,297,952 |
| FY2036 | 9,248,069,754 | 802,504,535 |

Access attempts bind minimal-packet IoT. Payload binds data IoT. Below the
375-satellite coverage floor the model publishes no capacity, since IoT needs
the floor's coverage (95 percent of the band where people live, at every
instant).

**What the market would buy: the product case.** The product case sells IoT at
its own, heavier usage (384 messages a day for minimal-packet IoT and 13 bursts
for data IoT by FY2036), so its devices are never divided by the capacity
above:

| Year | Minimal-packet IoT devices | Data IoT devices | IoT revenue a year |
|---|---|---|---|
| FY2031 | 29,229,100 | 14,614,550 | $1,403.0M |
| FY2033 | 76,993,078 | 30,189,799 | $3,296.9M |
| FY2035 | 154,928,358 | 53,015,600 | $6,263.0M |
| FY2036 | 197,366,971 | 66,122,192 | $7,910.7M |

In the typical market those devices use a part of the uplink room:

| Year | Used in the busy hours | Used off-peak |
|---|---|---|
| FY2031 | 23.4 percent | 23.4 percent |
| FY2033 | 3.6 percent | 31.9 percent |
| FY2035 | 7.0 percent | 36.7 percent |
| FY2036 | 8.0 percent | 38.9 percent |

Data IoT sends its bursts outside the busy hours from FY2033, so the busy-hour
use drops that year.

**Upside the model leaves out.** IoT's room counts only the beams over places
people live. Beams over oceans and empty land, where ships, buoys, and remote
sensors sit, are not counted.

## The Fleet: Orbit And The Coverage Floor

The orbit is the investor's (2026-12-13): about **450 kilometers at 86.4 degrees**
inclination, Iridium NEXT's (COMM-635), a polar shell. It carries Iridium's
pole-to-pole service, which Rocket Lab's letter to the FCC says it will keep
(COMM-730). The project's coverage simulation needs 375 satellites in a polar
shell to cover 95 percent of the band within 55 degrees of latitude at the
worst instant, at a 25 degree mask, where a 53 degree shell needs 341
(COMM-727), and a search of every integer phasing found no smaller polar shell.
The honest bounds on that simulation: it was run for a 90 degree shell, not
86.4; it measured only the band within 55 degrees of latitude, and a polar
shell's planes converge toward the poles, so the caps above the band are
covered at least as densely (an inference, not simulated); and the metric is
geographic rather than population-weighted. So 375 is a supported conservative
scenario and the exact floor is an engineering decision. The promoted artifact
carries this orbit posture as a labeled scenario block with those bounds
attached.

On the polar shell each satellite serves fewer people at the reported fleets
than on the 53 degree shell of the 2026-10-13 artifact: about a quarter fewer
in FY2031 (25 to 26 percent) and about a fifth fewer in FY2036 (20 to 22
percent), because the shell spends more of its satellites over the high
latitudes. So each class's break-even price, the fleet's cost a seat, is 24 to
28 percent higher in FY2036: $6.57 a month for the small terminal, $47.19 for
the mounted terminal and $7.73 for the phone class. On the polar network the
product case's context prices (the lower prices it tries beside the case,
never the case's own) reach $7 for the small terminal and hold the mounted
terminal at $50, the design's rule keeping every context price at or above
break-even.

375 satellites is the **coverage floor**. Nothing is sold in a year whose
fleet is below it. The ramp passes it in FY2031, with 528 satellites flying.

## How It Deploys

The deployment question is the same all-in question the data-center model
answers: what happens if you go pedal to the metal? Every Neutron launch on the
shared cadence ramp flies communications satellites, 16 to a launch. The ramp
flies 2, 3, 5, 9 and 14 launches from FY2027 to FY2031, then 22, 35, 51, 70 and
90 from FY2032 to FY2036. Each satellite lives five years, so the fleet flying
is the last five years' launches: 528 satellites in FY2031, 4,288 in FY2036.

- The fleet passes the 375-satellite coverage floor in FY2031, the first year
  anything is sold.
- Through FY2036 the ramp flies 301 launches. The first satellites retire in
  FY2032. In FY2036 the fleet replaces 224 satellites ($406.0M) and still
  grows.
- The data-center model flies the same 301 launches. Each application runs as
  if it had the ramp to itself, so their headlines never add.

The all-in share is a modeling scenario and is stated as one. In practice the
manifest is shared.

## What It Means For The Business

### What The Fleet Costs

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

The margin is a full-cost margin: revenue less the fleet's annualized build,
launch, and replacement cost, over revenue. Operations cost is held at zero by
explicit assumption, a line to research and add later, stated in every model
output. For scale, Iridium spends about $376M a year of real operating cost
today (revenue $871.7M minus operational EBITDA $495.3M, COMM-615, COMM-616).
Charged that much in FY2036, the product case's margin would read 80.9 percent,
and the engineering view of the terminals (below) 11.9 percent.

### The Engineering Case: Every Seat Sold

The engineering case sells every seat each people class's fleet carries, at
the class's flat price. The tables at the top show each terminal alone.
Stated plainly (the investor's yes, 2026-10-12):

- Revenue rises every year in each class.
- The fleet's cost a seat rises, because each added satellite reaches fewer
  new people. A month, it rises from $5.14 to $6.57 for the small terminal and
  from $40.79 to $47.19 for the mounted terminal (FY2031 to FY2036).
- Each seat gets its class's set usage in every year. The service that
  improves with scale is the product case's.

So each own margin falls as the fleet grows: 48.6 to 34.3 percent for the
small terminal, 18.4 to 5.6 percent for the mounted terminal. On the polar
shell the mounted terminal's own margin is 5.6 percent in FY2036 and -5.5
percent at the 7,200 steady state beyond the horizon, against 26.5 and 16.3
percent on the 53 degree shell of the 2026-10-13 artifact. The investor's
test is carried by the product case: "With more scale, more time, and more
satellites, your service should improve and your cost should come down. ... It
should also do so in a way where revenue increases" (2026-10-06).

**Where the next satellite stops paying.** Sold to one class alone at full
price, an added satellite earns more than it costs until the fleet reaches
about 6,006 satellites for the small terminal and about 3,025 for the mounted
terminal. These are rows of the curve: each crossing lies within a row's
spacing. Past them an added satellite earns less than it costs. The FY2036
fleet (4,288) is below the small terminal's and past the mounted terminal's:
the mounted terminal's first interval below cost, 3,025 to 3,969 satellites,
lies inside the horizon, where FY2035 flies 3,072. Each step compares two
separately computed fleets, so the people added need not fall at every step.

**The terminals as one business.** To read the two terminals together, split
the beams in today's mix: 75.7 percent to the small terminal and 24.3 percent
to the mounted terminal. That is Iridium's 402,000 voice-and-data and 16,100
broadband customers today, as busy-hour beams (COMM-617). The product case's
artifact publishes the share, and its terminals sell these same seats. Each
class's seats are its share of its people, rounded down:

| Year | Small terminal seats | Mounted terminal seats | Revenue a year | Margin |
|---|---|---|---|---|
| FY2031 | 2,350,278 | 94,881 | $339.0M | 43.5 percent |
| FY2033 | 5,740,161 | 239,597 | $832.6M | 40.8 percent |
| FY2035 | 11,430,767 | 501,853 | $1,672.8M | 33.4 percent |
| FY2036 | 14,937,408 | 666,115 | $2,192.2M | 29.1 percent |

This view is under 50 percent in every reported year. It leaves out IoT, which only
the product case sells, and the phone. So it is not the whole business the
investor's 50 percent floor names. It is published, never tested against the
floor.

### The Product Case: What The Network Would Sell

The product case is its own model, built on the engineering artifact
(ADR 012). It never feeds the engineering model. In brief:

1. **Demand.** Each class's customers start from Iridium today: 402,000
   voice-and-data customers at $47 a month, 16,100 broadband at $259, and
   1,998,000 IoT devices at $7.78 (COMM-617, COMM-618). A demand curve grows
   them with the network's scale (5.8 times today's terminal network in
   FY2031, 37.3 times in FY2036), with the price, and with the service.
2. **Markets.** No market research sets how strongly customers respond. So
   the case draws 2,000 markets, each response drawn over a stated range
   (COMM-723).
3. **The usable test.** A choice is usable in a market when, in every reported
   year, the whole business earns at least a 50 percent margin, at least three
   quarters of the terminals' busy-hour beams are filled, IoT fits its room,
   and revenue rises (COMM-725).
4. **The pick.** The prices are the investor's, held flat. The pick chooses
   only each IoT class's usage: the most median revenue among the usages
   usable in at least three quarters of the markets. It takes minimal-packet
   IoT to four times its usage path by FY2036, on a straight line from one
   times in FY2031 (48, 158, 326 and 384 messages a day), and data IoT at its
   path. It is usable in 1,698 of 2,000 markets (84.9 percent).

The headline is the central market: each response at the middle of its range,
the typical market. The four classes side by side (customers or devices;
revenue a year):

| Year | Small terminal ($10) | Mounted terminal ($50) | Minimal-packet IoT ($2) | Data IoT ($4) |
|---|---|---|---|---|
| FY2031 | 2,350,278; $282.0M | 94,881; $56.9M | 29,229,100; $701.5M | 14,614,550; $701.5M |
| FY2033 | 5,740,161; $688.8M | 239,597; $143.8M | 76,993,078; $1,847.8M | 30,189,799; $1,449.1M |
| FY2035 | 11,430,767; $1,371.7M | 501,853; $301.1M | 154,928,358; $3,718.3M | 53,015,600; $2,544.7M |
| FY2036 | 14,937,408; $1,792.5M | 666,115; $399.7M | 197,366,971; $4,736.8M | 66,122,192; $3,173.9M |

What each customer gets, and the price per unit, at the same monthly prices:

| Year | Small terminal | Mounted terminal | Minimal-packet IoT | Data IoT |
|---|---|---|---|---|
| FY2031 | 5.4 GB a month; $1.85 a GB | 54 GB; $0.93 a GB | 48 messages a day; 0.14 cents a message | 8 bursts a day; $0.16 a MB |
| FY2033 | 6.7 GB; $1.49 a GB | 67 GB; $0.75 a GB | 158 messages; 0.042 cents | 10 bursts; $0.13 a MB |
| FY2035 | 8.1 GB; $1.23 a GB | 81 GB; $0.62 a GB | 326 messages; 0.020 cents | 12 bursts; $0.11 a MB |
| FY2036 | 9 GB; $1.11 a GB | 90 GB; $0.56 a GB | 384 messages; 0.017 cents | 13 bursts; $0.10 a MB |

Data IoT also sends 48 messages a day in every year.

The year, with the believability test (more satellites: better service, lower
unit cost, rising revenue; the margin may fall):

| Year | Revenue a year (margin) | Profit a year | The fleet's cost per GB carried |
|---|---|---|---|
| FY2031 | $1,742.0M (89.0 percent) | $1,550.6M | $0.88 |
| FY2033 | $4,129.5M (88.1 percent) | $3,636.5M | $0.74 |
| FY2035 | $7,935.8M (86.0 percent) | $6,822.2M | $0.68 |
| FY2036 | $10,102.8M (84.6 percent) | $8,548.4M | $0.65 |

**How firm the headline is.** The headline is the typical market, and it sits
a little below the median of the markets where the case is usable. In FY2036
the usable markets' revenue runs from $6,024.9M at the 10th percentile through
$10,299.9M at the median to $18,606.4M at the 90th. The headline's $10,102.8M
sits at the 48.5th percentile. Over all 2,000 markets the median is $10,395.0M
($5,086.7M to $21,839.1M at the 10th and 90th), with the headline at the 48th.
In 163 of the 2,000, the pick sells IoT past its room in some year. Both
terminals sell every seat in the typical market in every reported year.
Across the usable markets in FY2036, the small terminal sells every seat in
91.6 percent of them and the mounted terminal in 90.3 percent.

**Where IoT starts.** Iridium reports one commercial IoT segment: 1,998,000
devices at $7.78 a month (COMM-617, COMM-618). Minimal-packet IoT takes it
whole as its start. Data IoT starts beside it at the investor's proportion,
half the count at double the price: 999,000 devices at $15.56 (COMM-726). So
the two IoT classes start from twice Iridium's IoT revenue today: $373.1M a
year against $186.5M. Iridium sells data services today too (Certus); data IoT
is a device class of its own beside them.

**What lower prices would do.** This is context, never the case. The model
also tries the small terminal's price falling by FY2036, to as low as $7. The
mounted terminal stays at $50, since its next step down, $45, is under its
break-even. Lower prices make more markets usable and earn less. At $7 (with
each IoT class at its usage path), 1,851 of 2,000 markets are usable, but the
median revenue summed over the four reported years falls to $20,566.2M, from
the pick's $24,358.1M. The pick sits on that trade-off: no choice is both
usable in more markets and earns more.

### The Two Cases Side By Side

The two cases agree on the terminals. In every reported year the product case
sells every terminal seat in the typical market: the same seats the
engineering view of the terminals sells. They differ on IoT. The engineering
model publishes IoT only as a capacity. Only the product case sells IoT.

| FY2036 | The engineering view of the terminals | The product case (the typical market) |
|---|---|---|
| Small terminal | 14,937,408 seats; $1,792.5M | The same |
| Mounted terminal | 666,115 seats; $399.7M | The same |
| IoT | A capacity: 9,248,069,754 minimal-packet devices at 48 messages a day, or 802,504,535 data IoT devices at 4 bursts a day, each class alone | 197,366,971 minimal-packet devices at 384 messages a day and 66,122,192 data IoT devices at 13 bursts a day; $7,910.7M |
| Revenue a year | $2,192.2M | $10,102.8M |
| Margin | 29.1 percent | 84.6 percent |

The engineering case is a maximum for each people class. The product case is
the market's view. They are never added.

### The Prices: Held Flat

The prices are the investor's: the small terminal $10 a month and the mounted
terminal $50 (2026-10-07: "Yes, let's use the $10 and $50. Let's do that"),
minimal-packet IoT $2 and data IoT $4 (2026-12-13: "move IoT pricing down to
more realistic scale prices"). They are held flat in every year while the service
improves: "The prices will not go down, but they will not go up" (the
investor, 2026-10-06 19:38). Over time inflation makes a flat price cheaper in
real terms. Inflation is not modeled.

Each price sits below today's Iridium price for its kind of customer: $47 for
voice and data, $259 for broadband, and $7.78 for IoT (COMM-618). Why can
prices fall? Because today's prices ration scarce supply. Iridium's Certus
broadband peaks at 704 kbps down (COMM-620), and its broadband customers pay
$259 a month on average (COMM-618). The mounted terminal gets 5 Mbps while
active, for $50.

### The Margin Floor

The investor: "I think about a 50% floor for margin ... You wouldn't want to
go below that for sure" (2026-10-07). The floor is 50 percent on the whole
business. The product case carries it: its usable test requires it in every
year, and its headline reads 84.6 percent in FY2036. Each class alone stays at
or above break-even in every reported year. In the engineering case each
terminal's own margin stays positive (5.6 to 48.6 percent). In the product case
each IoT class's revenue alone covers the fleet's whole cost (in FY2036,
$4,736.8M and $3,173.9M against $1,554.4M). The engineering model's own
margins are published, never tested against 50 percent.

### Government

Government is left out of revenue. For scale, Iridium's U.S. Space Force EMSS
contract is $738.5M over seven years (signed September 2019): about $105.5M a
year on average, stepping to $110.5M in its final year (COMM-619). It is named so a
reader can extrapolate. IoT and government are never added.

### The Structural Read

The spectrum position came with the about $8.0B acquisition (COMM-602). The
fleet that modernizes it costs $1,554.4M a year in FY2036, against the product
case's $10,102.8M. The modernized fleet's book replaces today's
$871.7M-a-year Iridium book (COMM-615) as the old fleet retires: the two are
never summed, and neither are people and devices.

## The Panel: Why 15.4 Square Meters

The model's satellite carries the Flatellite panel because that is the body
Rocket Lab drew for Neutron: at most 15.4 square meters, about 4.1 by 4.0
meters, in the fairing's 4.79 meter usable band (COMM-711). The area is enough
because frequency does the work of area at 1.6 GHz: a panel this size has the
gain and cell size of a much larger array at cellular frequencies, which is
why the design point is many small satellites rather than a few large ones.

The saturation curve is computed at a 25 m^2 reference panel. The model scales
it by the panel's area: 15.4 / 25 = 0.616 on people, useful beams, and
capacity (ADR 005). Below the reference panel every class carries at least
what this rule gives. Computed at 15.4 m^2 directly (measured on the earlier
53 degree shell), the small terminal carries up to about 1.8
percent more people and the mounted terminal exactly what the rule gives.
Each beam's rate is held at its reference-panel value:
the link effect of another panel is not modeled.

## The Upside Not Priced

- **IoT over oceans and empty land.** IoT's room counts only the beams over
  places people live.
- **The full 10.5 MHz span.** Refused by the FCC on 2026-04-23 (DA 26-398); no
  review of that part found as of 2026-11-16. If it were ever authorized: about
  31 percent more people and class revenue, the fleet and its cost unmoved.
- **Rocket Lab's next-generation plan.** More than 1,000 beams a satellite at a
  3:1 reuse, the equivalent of more than 333 beams each using the whole band,
  against the modeled satellite's 92.4: Rocket Lab's stated plan to the FCC,
  not modeled (COMM-729).
- **Phones and voice.** A later, separate model, once a phone chip speaks the
  band.
- **Government.** Left out of revenue; the EMSS contract is named above.
- **Positioning, navigation and timing (PNT), a backup to GPS.** Iridium's PNT service is
  operational on today's fleet: FrontierSI recognized it as the only fully
  operational U.S.-based commercial LEO PNT service as of the end of 2025, and
  Rocket Lab tells the FCC it will bring the service to more users and into
  critical infrastructure and government applications, systems that depend on
  resilient timing among them (COMM-732). A candidate for a separate future
  model.
- **Relay for other satellites.** Other low-orbit satellites could relay their
  data through Iridium's L-band network instead of waiting to pass over a
  ground station. The FCC has already authorized such communications through
  Iridium's system, the United States has proposed recognizing them
  internationally at the 2027 World Radiocommunication Conference, and Rocket
  Lab says it is interested in exploring them (COMM-733). A candidate for a
  separate future model.

## The Runway

Inside the horizon the launch cadence, not the spectrum, binds every class.
The fleet reaches 4,288 satellites in FY2036. At 90 launches a year held, it
would settle at 7,200 beyond the horizon, still far below the small terminal's
saturation number (26,171). Sold to one terminal class alone at full price,
an added satellite stops paying from about 3,025 satellites (the mounted
terminal) and about 6,006 (the small terminal), so each terminal's runway at
full price ends there, for the mounted terminal inside the horizon: the fleet
passes 3,025 in FY2035. The 7,200 steady state is past both, so its last
satellites would not pay for a terminal class alone. IoT's room keeps growing with the fleet, and in the
typical market the product case uses less than two fifths of it in FY2036 (38.9
percent of the uplink off-peak).

## What Would Change The Verdict

- **The reuse calibration.** The 150 beams a reference panel carries is the
  widest physical error bar and needs real antenna, interference, and traffic
  engineering.
- **The saturation curve's simplifications.** Fluid beams with idealized
  footprints on one shell; everyone at the busy hour at once; no terrain
  blockage and no interference from other systems; every seat taken up. The
  terminals' -20 dB pattern floor is an estimate, optimistic for the small
  terminal.
- **The usage.** People scale inversely with each class's busy-hour load: its
  rate while active times its share of users active.
- **The downlink share.** People scale with it (0.67). IoT's room scales with
  the uplink's share.
- **The panel.** The linear rule, with the link effect of the smaller panel
  not modeled.
- **The orbit metric.** A population-weighted coverage target and an
  operational availability requirement could move the floor from 375.
- **IoT's access.** The random-access window rate (one a second, assumed; no
  source gives one) and a message's tone time (4 to 7 seconds, COMM-719) set
  how many devices the room holds.
- **The market.** The product case's three response ranges are modeling
  choices that no market research grounds (COMM-723). For scale, IoT Analytics
  counts 7.5 million satellite IoT connections worldwide in 2024 and projects
  more than $4.7B of connectivity and equipment revenue by 2030, as Rocket Lab's
  letter to the FCC cites it (COMM-731); in the typical market the product case
  sells 29,229,100 minimal-packet and 14,614,550 data IoT devices in FY2031, for
  $1,403.0M a year.
- **Operations cost.** The explicit zero. A real operating line lowers every
  margin; Iridium's own operating cost, about $376M a year, is the scale hint.
- **The manifest share.** All-in is a modeling scenario.

## Alternatives, One Line Each

- **A cut a reader applies.** A lower price divides the revenue and leaves the
  people; a smaller market divides both. Every margin is re-derived against
  the same fleet cost, never divided. The phone class keeps its $15.
- **Without the block upgrade.** About 12 satellites a launch at the polar
  shell's lift (NTR-004): the fleet is 12 / 16 of the default, 3,216
  satellites in FY2036.
- **Another panel.** People scale with the panel's area: 14.0 m^2, the panel
  with clearance (COMM-711), gives about 0.909 times. Below the reference panel
  every class carries at least what this gives.
- **The full 10.5 MHz span.** Refused by the FCC on 2026-04-23 (DA 26-398); no
  review of that part found as of 2026-11-16. If it were ever authorized, about
  31 percent more people and class revenue (10.5 / 8 = 1.3125); the fleet and
  its cost unmoved.
- **IoT at $3 and $6, the investor's prices before 2026-12-13.** The pick does
  not hold: at that price it takes minimal-packet IoT to eight times its usage
  path, where the case's pick takes four, and the typical market's revenue is
  $10,999.1M at 85.9 percent in FY2036, with 156,473,470 minimal-packet and
  44,081,461 data IoT devices in FY2036; 1,784 of 2,000 markets are usable.

## Structural Context

This model exists because Rocket Lab agreed to acquire Iridium. If the deal
closes, Rocket Lab stops being a greenfield entrant and becomes an incumbent
MSS operator: owned, globally coordinated spectrum, an operating fleet,
ground infrastructure, and about 2.7 million customers, IoT devices among
them, at Iridium's third-quarter 2026 count (COMM-617; see
[`research/rocket_lab/iridium_acquisition.md`](../research/rocket_lab/iridium_acquisition.md)).
The decision this model sizes is what a modern rebuild of that network could
deliver. The broader argument for why Rocket Lab, almost alone, owns the
parts, the rocket, and the production lines is the data center's
[structural case](../data_center/structural_case.md), written for the data
center. This document is the Iridium numbers.

This is a feasibility model, not a precision forecast, a DCF, Rocket Lab
guidance, a demand forecast, a completed spacecraft design, or investment
advice. It is built from visible, source-linked assumptions: every number
here comes from the promoted artifacts, a cited research claim, a setting the
investor made, or simple arithmetic on them. The numbers are conditional
model outputs, not measured performance from a finished spacecraft, and the
reuse calibration is the one real engineering would move first. The strongest
conclusion is physical: narrow, reliable L-band can support a useful IoT and
MSS product at the modeled rates if the reuse, the curve's simplifications,
the panel, the downlink share, and IoT's access assumptions close in
engineering. The deployment schedule and the economics are scenario layers
built on top of that physical case, and their settings are stated where they
bite.
