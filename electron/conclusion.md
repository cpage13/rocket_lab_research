# Electron at 100 to 400 Launches a Year: Conclusion

What happens if Rocket Lab pushes Electron from 24 launches a year today to 100, 200, or 400 launches a year? Does a small dedicated rocket ever get cheap enough to match Falcon 9 rideshare, or does scale turn Electron into a high-margin cash machine for buyers who refuse to wait on a rideshare bus?

On the investor's settings (2026-12-08, with demand assumed and every projected dollar in 2026 dollars, ELE-023, ELE-066, ELE-067), ten years at **400 launches a year** drive Electron's launch cost down from **$4.90M today** (ELE-001) to about **$1.75M** (ELE-104), stopped by a **$1.5M hardware floor** far above raw materials (ELE-028, ELE-069). On a full rocket to a 500 km low Earth orbit (LEO) at 45 degrees (the inclination of SpaceX's Bandwagon rideshare, whose 2026 price rests on one source), that launch **cost** lands near SpaceX's 2026 **$7,000/kg** rideshare price (and **1.25 times** it to a 500 km sun-synchronous orbit, SSO, ELE-107). The **price** does not: keeping today's 43.7% margin puts Electron at **1.6 to 1.7 times** rideshare to LEO and **2.2 times** to SSO (ELE-109). Because Rocket Lab's own margin drives most of that gap (ELE-111), the sharper payoff is holding today's **$8.7M** price (ELE-072), lifting full-cost margin with R&D and overhead from **5.1%** today to about **78%** (77.6% exact, ELE-114).

This feasibility study stands apart from the repository's two applications (no application flies on Electron: both applications stay on Neutron). It is research and arithmetic (M13, rebuilt and checked by M14), not a model and not a forecast, and every launch rate is read after ten years at that rate, in no calendar year (ELE-067).

![Electron Launch Cost vs. Price at Today's 43.7% Margin](charts/electron_cost_vs_price.svg)

*[Open full-size chart](charts/electron_cost_vs_price.svg)*

## The Verdict Up Front

Both orbits (SSO against Transporter, 45-degree LEO against Bandwagon) and both pricing settings (margin held at 43.7% vs. price held at $8.7M) sit side by side below and never add:

- **Launch cost falls to about $1.75M at 400 launches a year (after ten years, 2026 dollars):** Down from $4.90M today (ELE-001, ELE-104), the same order of magnitude as the investor's earlier estimate of $1.0M to $1.5M (ELE-073) and a little above it because a $1.5M hardware floor plus $0.25M of fixed costs stop the decline far above materials (ELE-028, ELE-069).
- **Cost reaches rideshare to LEO, but price stays above on both orbits (at today's 43.7% margin):** Full-rocket launch cost hits **$6,337 to $6,612/kg** to LEO (about SpaceX's 2026 $7,000 rideshare price, Bandwagon price on one source) and **$8,750/kg** to SSO (1.25 times rideshare, ELE-107). At today's margin, price is **1.6 to 1.7 times** rideshare to LEO and **2.2 times** to SSO, down from 4.5 to 4.7 and 6.2 times today (ELE-109), and to SSO no grounded setting brings price below **1.46 times** at these rates (ELE-123).
- **Scale shines brighter as margin when today's $8.7M price holds (demand assumed):** Holding $8.7M lifts full-cost margin with R&D and overhead from **5.1%** today to about **78%** (77.6%, ELE-114) and launch-cost margin from **43.7%** to about **80%** (79.9%, ELE-112), generating **$3.48B a year** at 400 launches (against $1.24B if savings are passed on, ELE-119).
- **Dedicated demand holds past 2028:** Buyers paying for their own orbital plane and launch schedule already hold Electron and HASTE contracts past 2028, the furthest running to **2031** (ELE-054).

### Quick Links

- **This page:** [The question and how this study works](#the-question-and-how-this-study-works) | [Why the cost falls and investor settings](#why-the-cost-falls) | [The tables: cost, price, multiples, and margin](#the-tables) | [The dedicated market](#the-market) | [The limits (pads, licences, factory)](#the-limits) | [The upside](#the-upside) | [Other readings (sensitivities)](#other-readings-one-line-each) | [The one hedge](#the-one-hedge) | [Source Snapshot](#source-snapshot) | [Sources](#sources)
- **Tables and evidence:** [electron/tables.md](tables.md) | [Research front page](../research/rocket_lab/electron/scale/README.md) | [Electron thesis](../research/vision/electron_thesis.md) | [Source ledger (`ELE-*`)](../research/SOURCE_INDEX.md)

## The Question And How This Study Works

The investor framed two linked tests on 2026-12-08 (ELE-066, the thesis, How the investor imagines it working):

1. With demand assumed, does pushing Electron to about 100 and then 200 to 400 launches a year bring its price per kilogram down through amortization (fixed costs spread over more launches) and Wright's law (cost falling with each doubling of rockets built) to a floor near materials, "basically to where Falcon is right now on rideshare"?
2. Does a market for dedicated Electron launches last decades?

This document answers both from a feasibility study: research documents built on Rocket Lab's filings and public sources, a synthesis of them (S2), and tables of arithmetic on the investor's settings (M13, rebuilt and checked by M14). It is not a model and not a forecast. Each row is a launch rate held for ten years (ELE-067), every projected dollar is a 2026 dollar (ELE-023), and the launch rates are the investor's scenario, not Rocket Lab's guidance (ELE-066). Every number cites its claim ID in the source ledger, such as (ELE-001), and where it helps, the document or script that makes it, such as (document 05) or (M13 § 9). The [Sources](#sources) section at the end maps each handle to its file.

## Why the Cost Falls

From $4.90M a launch today to $1.75M at 400 launches a year, a little under half the savings come from spreading fixed costs ($1.62M down to $0.25M) and the rest from Wright's law learning down to the $1.50M hardware floor (ELE-106).

Today an Electron costs **$4.90M** a launch and brings in **$8.70M** on average on Rocket Lab's own measures for the first nine months of 2026: 18 launches, a pace of 24 a year (ELE-001, ELE-003, document 01). Launch cost equals the hardware of one rocket (parts, labor, test, and launch work) plus its share of fixed costs. R&D and overhead sit outside Rocket Lab's launch cost and spread over launches the same way:

| Launches a year | Hardware a launch | Fixed costs a launch | R&D and overhead a launch |
|---|---|---|---|
| 24 (today) | $3.28M | $1.62M | $3.36M |
| 100 | $1.87M | $0.59M | $0.81M |
| 200 | $1.60M | $0.50M | $0.40M |
| 400 | $1.50M (the floor) | $0.25M | $0.20M |

Hardware and fixed costs are M13 § 4's (together, the cost a launch in the tables below, to rounding, ELE-102, ELE-103). R&D and overhead are M13 § 9's on the middle rule (ELE-113). The tables page's table 8 prints them. Each row after today's is ten years at that rate: about 100 rockets built today, then 1,100, 2,100, and 4,100 (ELE-007, ELE-101, M13 § 4).

![Inside Electron's Launch Cost: Hardware vs. Fixed Costs](charts/electron_cost_parts.svg)

*[Open full-size chart](charts/electron_cost_parts.svg)*

Three forces drive that curve:

- **Spreading the fixed costs:** Factory overhead, pads, and launch crews do not grow one for one with rockets. Rocket Lab's chief financial officer describes Electron's cost plan in just these terms: absorbing fixed costs over more launches (document 01). Read from Electron's record beside its learning rate, about **$39M a year** of fixed costs sits inside today's cost, **$1.62M** per launch at 24 a year (ELE-027, S2 § 2, M13 § 3). On the investor's setting, the fixed pool grows to **$100M a year** at 200 and 400 launches a year for new pads, sites, and factory lines (ELE-070), or **$0.25M** a launch at 400 a year (ELE-103, M13 § 3). R&D and overhead spread even more dramatically for margin: **$3.36M** a launch today down to **$0.20M** at 400 a year (ELE-113, M13 § 9).
- **Learning (Wright's law):** Each doubling of rockets built trims hardware cost by a set share. In 2026 dollars, Electron's own record gives about **15% a doubling**, where two separate fits of its yearly costs meet (ELE-024, ELE-025, S2 § 2). Other rocket and missile programs in 2026 dollars bracket 10% to 20%, and nothing measured outside Electron's early years supports 25% (ELE-026, document 06). At 15%, hardware falls from $3.28M today to $1.87M at 1,100 rockets built and $1.60M at 2,100, and would reach **$1.37M** at 4,100 (ELE-102, M13 § 4). No row counts reuse: Rocket Lab paused Electron reuse in May 2025 to put engineers on Neutron, so every rocket here flies once (ELE-008).
- **The $1.5M hardware floor:** Learning stops far above raw materials. Propellant, battery cells, carbon fibre, and printing powder total only **$27,000 to $176,000** a rocket, **0.6% to 5.4%** of today's variable cost ($3.23M to $4.32M a launch in document 06, ELE-028). The other 95% to 99% (labor, machine time, bought parts, avionics, and test) has no public price source, and a Rutherford engine's cost is unpublished (ELE-028, document 06). So the floor is a setting, not a measurement. At 400 a year, learning's $1.37M drops under the investor's **$1.5M floor** (ELE-069), so the floor sets hardware, and launch cost stops at $1.5M plus $0.25M of fixed costs: **$1.75M** (ELE-104, M13 § 4). On his settings, more years at 400 a year do not lower it further.

### The Investor's Settings

The tables run on values the investor set on 2026-12-08. Each sits inside the research's grounded range and is stated here once:

| Setting (2026-12-08) | Investor's value | Research range |
|---|---|---|
| **Learning rate** (ELE-068) | **15%** a doubling | 10% to 20% in 2026$ (ELE-026, doc 06, S2 § 4) |
| **Hardware floor** (ELE-069) | **$1.5M** a rocket | $1.0M to $2.3M; $3.0M edge (ELE-029, S2 § 4) |
| **Fixed costs at scale** (ELE-070) | **$100M/yr** at 200-400/yr | $60M to $150M estimate (ELE-030, S2 § 4)* |
| **R&D and overhead** (ELE-071) | **Middle rule** ($80.5M/yr) | Five rules: -21.4% to +19.1% today (ELE-036)** |
| **Horizon** (ELE-067) | **Ten years at each rate** | Year 10 in no calendar year (S2)*** |

- **Fixed-cost ramp (\*):** Below 200/yr, the study holds today's $39M up to 52/yr (one factory line) and rises linearly to $100M at 200, giving **$58.8M** at 100/yr (ELE-031, ELE-037, M13 § 3).
- **R&D and overhead rule (\*\*):** Rocket Lab does not split R&D or SG&A by business (ELE-032). Document 05 grounds five rules; the middle rule charges Electron's revenue share of overhead plus pre-Neutron R&D in 2026 dollars (ELE-035): $80.5M held in 2026 dollars as launches grow, giving a 5.1% margin today (ELE-114, document 05, M13 § 9).
- **Horizon note (\*\*\*):** First row is today. Only dated limits below (leases, licences, New Zealand's debris total) place those ten years in 2027 to 2036.

Two pricing cases run side by side: Rocket Lab passes savings on and holds today's **43.7%** launch-cost margin (ELE-002) so price falls with cost, or holds today's **$8.7M** price so margin rises (ELE-072). [Other Readings](#other-readings-one-line-each) shows how every setting moves the answer.

## The Tables

At 400 launches a year, Electron's cost per kilogram to 45-degree LEO matches SpaceX's 2026 rideshare price, while its price at today's 43.7% margin stays 1.6 to 1.7 times rideshare to LEO and 2.2 times to SSO (and holding $8.7M lifts full-cost margin to 77.6%).

Four launch rates stand side by side: today's 24 a year, then 100, 200, and 400 a year, each after ten years at that rate (ELE-066, ELE-067). Two orbits stand side by side:

- **500 km LEO at 45 degrees** (Bandwagon's inclination): Electron carries **265 to 276 kg** (ELE-012). Launched due east from Mahia in New Zealand at about 39 degrees, the same height takes 270 to 282 kg (ELE-011).
- **500 km SSO:** Electron carries **200 kg** (ELE-009). The **300 kg** often quoted for Electron is a maximum to an orbit whose low point is 180 km, not a working orbit (ELE-010, document 06).

Both compare against SpaceX's 2026 rideshare price of **$7,000 a kilogram** on Transporter to SSO and on Bandwagon to 45-degree LEO (ELE-014, ELE-015, Bandwagon's 2026 price rests on one source, and its 2025 price was $6,000, document 07).

### 1. Cost And Price A Launch (Margin Held At 43.7%)

Price keeps today's 43.7% margin on launch cost, so it falls with cost (ELE-104, ELE-105, M13 § 4, § 6.1):

| Launches a year | Cost a launch | Price a launch |
|---|---|---|
| 24 (today) | $4.90M | $8.70M |
| 100 | $2.45M | $4.36M |
| 200 | $2.10M | $3.74M |
| 400 | $1.75M | $3.11M |

### 2. Price A Kilogram, At Today's Margin

Both orbits side by side (ELE-108, M13 § 6.1):

| Launches a year | To LEO (265 to 276 kg) | To SSO (200 kg) |
|---|---|---|
| 24 (today) | $31,503 to $32,870 | $43,500 |
| 100 | $15,780 to $16,464 | $21,789 |
| 200 | $13,527 to $14,114 | $18,678 |
| 400 | $11,251 to $11,739 | $15,536 |

![Electron Price per kg to SSO vs. SpaceX 2026 Rideshare ($7,000/kg)](charts/electron_sso_vs_rideshare.svg)

*[Open full-size chart](charts/electron_sso_vs_rideshare.svg)*

### 3. Times SpaceX's Rideshare Price

(ELE-109) [DERIVED: the price a kilogram over $7,000]:

| Launches a year | LEO, against Bandwagon | SSO, against Transporter |
|---|---|---|
| 24 (today) | 4.50 to 4.70 | 6.21 |
| 100 | 2.25 to 2.35 | 3.11 |
| 200 | 1.93 to 2.02 | 2.67 |
| 400 | 1.61 to 1.68 | 2.22 |

SSO costs **1.32 to 1.38 times** LEO per kilogram at every launch rate because Electron carries **24% to 28% less** to SSO (ELE-110). New pads buy launches, schedules, and orbits, not payload (ELE-013, S2 § 3). To SSO, matching SpaceX's rideshare price is out of reach at today's margin: on the investor's settings the 400 row is as low as cost goes, and even at the lowest grounded floor ($1.0M, however many rockets that takes) and lowest grounded fixed costs ($60M a year), SSO price stays **1.46 times** rideshare (ELE-123, M13 § 7).

**Why cost gets closer than price:** At 400 a year, Electron's launch cost per kilogram drops to **$6,337 to $6,612** to LEO and **$8,750** to SSO (ELE-107, M14): **0.91 to 0.94 times** the $7,000 rideshare price to LEO (1.06 to 1.10 times Bandwagon's 2025 price of $6,000) and **1.25 times** to SSO [DERIVED: the cost a kilogram over $7,000 and over $6,000]. To LEO, cost lands right where Falcon's rideshare sits. To both orbits, Rocket Lab's margin drives most of the price gap: to SSO, **$6,786** of the **$8,536** a kilogram between Electron's price and rideshare is margin (ELE-111) [DERIVED: $15,536 less $8,750, and $15,536 less $7,000].

### 4. Margin If Rocket Lab Holds Today's $8.7M Price

(ELE-112, ELE-114):

| Launches a year | With R&D and overhead | On the launch cost alone |
|---|---|---|
| 24 (today) | 5.1% | 43.7% |
| 100 | 62.5% | 71.8% |
| 200 | 71.2% | 75.8% |
| 400 | 77.6% | 79.9% |

![Electron Margin When Holding Today's $8.7M Launch Price](charts/electron_held_price_margins.svg)

*[Open full-size chart](charts/electron_held_price_margins.svg)*

"With R&D and overhead" is the full-cost margin on the middle rule (ELE-114, S2 § 1, M13 § 9). "On the launch cost alone" is Rocket Lab's revenue minus launch cost over revenue, leaving R&D and overhead out (ELE-002, ELE-112, M13 § 6.1). Holding $8.7M keeps price per kilogram at **$43,500** to SSO and **$31,503 to $32,870** to LEO at every rate (6.21 and 4.50 to 4.70 times rideshare, ELE-112, M13 § 6.1).

Even if Rocket Lab passes savings on (keeping 43.7% on launch cost by design), its full-cost margin with R&D and overhead still climbs from **5.1%** today to **25.2%** at 100 a year, **32.9%** at 200, and **37.2%** at 400 as R&D and overhead spread over more launches (ELE-115, M13 § 9). Still, the evidence leans toward holding price: Electron is a dedicated launcher selling an orbit and a schedule, holding or raising price while cost falls (S2 § 5).

### 5. Beside The Investor's Earlier Analysis

His earlier analysis (kept with the study's working records, not published here) puts its high-rate tier at 200 to 400 a year, set against 400 a year below (ELE-073, ELE-074, study figures ELE-104 and ELE-108):

| Measure | His earlier analysis | This study |
|---|---|---|
| Cost a launch, 100/yr | $2.5M to $2.7M | $2.45M |
| Cost a launch, 400/yr | $1.0M to $1.5M | $1.75M |
| Price/kg to SSO, 400/yr | $12,500 (39% margin) | $15,536 (43.7%) |
| Price/kg to LEO, 400/yr | $8,300 (on 300 kg) | $11,251 to $11,739 (265-276 kg, 45 deg) |

At 100 a year his analysis holds ($2.45M sits at the low edge of $2.5M to $2.7M). At 400 a year, three concrete differences lift this study above his figures:

- **Cost floor plus fixed pool:** His $1.0M to $1.5M is whole launch cost, whereas this study puts hardware alone at his $1.5M floor and adds $0.25M of fixed costs (ELE-104, M13 § 4).
- **Margin and reference price:** His prices use a 39% margin on an unsourced $8.0M reference price (ELE-074), while Rocket Lab's reported measures give 43.7% on $8.7M (ELE-001, ELE-002).
- **Working orbit payload and 2026 rideshare:** His LEO figure divides by 300 kg (low-orbit maximum) instead of 265 to 276 kg at 500 km / 45 degrees (Bandwagon's inclination, ELE-010, ELE-012), and compares against late 2025's $6,500 rideshare rather than 2026's $7,000 (ELE-018, ELE-014). On his figures LEO price was **1.28 times** rideshare, "the neighborhood" he described [DERIVED: $8,300 over $6,500] (ELE-074), against **1.61 to 1.68 times** here (ELE-109).

## The Market

Even when rideshare is cheap, buyers paying 8 to 15 times rideshare still book whole Electrons because a rideshare cannot buy them an orbital plane or a launch date.

The investor assumed demand. The research tested the narrower question underneath: once rideshare is cheap, who still buys a whole Electron, and does that hold?

- **Who buys, and why:** Two Japanese radar constellations, **Synspective** (47 Electron launches booked in all) and **iQPS** (18), plus **BlackSky** (17 launches since 2019), space agencies (**NASA, JAXA, ESA, KAIST**), and defense (ELE-054, ELE-055, ELE-056, document 09). They buy an orbital plane of their own, a launch period of their choosing, precise insertion, and quick replacement. A rideshare flies one plane at one time. Adding an orbital tug tilts inclination by only about **3.8 degrees**, and shifting local time by an hour takes **140 to 289 days** of drift (ELE-061), serving satellites near the rideshare's plane with months to spare rather than constellations built plane by plane (S2 § 3). iQPS moved from Falcon 9 (mostly rideshares) to Electron alone, flying ten launches in 2025 and 2026, before reports of a rideshare freeze appeared (ELE-055, ELE-019).
- **Contracts past 2028:** Synspective booked 20 Electron launches for 2028 to 2031, and HASTE carries a block of launches for MACH-TB to about 2030 (ELE-054, ELE-059). Rocket Lab's launch backlog (Neutron included) grew from **$248.3M** at the end of 2023 to **$1,848.3M** at 2026-09-30, **51.7%** of total backlog (ELE-052): **117 launches** (101 Electron and HASTE, 16 Neutron, dollars unsplit by vehicle, ELE-053).
- **HASTE (defense suborbital):** Sold whole, never measured per kilogram, with no rideshare substitute: nine flights by 2026-12-08, about **15 expected in 2027** (about a quarter of Electron launches that year per the CFO), and 2026 orders of **$190M** and **$266M** (ELE-058, ELE-059).
- **Starship and Neutron sell no rideshare:** Starship flew only Starlink in 2026 with no rideshare program, price, or dispenser (ELE-063). Neutron sells whole at a **$70M** base price with no rideshare announced and a manifest pushed "toward full capacity through the end of the decade" (ELE-064).
- **What dedicated buyers pay today:** A 100 kg radar satellite on its own $8.7M Electron pays **12.43 times** a 2026 rideshare (ELE-117, M13 § 6.3), and across masses and rides about **8 to 15 times** (ELE-060, document 09). Contract prices are unpublished, yet customers keep booking whole rockets for orbit and schedule.

**Demand's scale (demand assumed, never forecast):** Electron's annual revenue after ten years at each rate (ELE-119, M13 § 6.6, tables page table 9, two pricing settings side by side and never added):

| Launches a year | Revenue a year, price held at $8.7M | Revenue a year, savings passed on |
|---|---|---|
| 100 | $0.87B | $0.44B |
| 200 | $1.74B | $0.75B |
| 400 | $3.48B | $1.24B |

![Electron Annual Revenue After Ten Years: Two Pricing Choices](charts/electron_annual_revenue.svg)

*[Open full-size chart](charts/electron_annual_revenue.svg)*

For scale, Rocket Lab's launch business earned **$199.0M** on 21 launches in 2025 (ELE-006). Three market studies (counting different scopes without stating dollar years) forecast **$1.16B** in 2035 for small launch vehicles (GMI), **$7.05B** in 2035 for rockets up to 2,200 kg (BIS), and **$6.4B** in 2034 for dedicated small-satellite launches (Market Intelo) (ELE-065, document 09). At 400 a year, Electron alone would equal about **a fifth to a half** of either larger forecast and **one to three times** the smallest (ELE-121) [DERIVED: $1.24B and $3.48B over $7.05B, $6.4B and $1.16B].

## The Limits

No physical or engineering wall stops Electron below 200 launches a year: every bottleneck at 200 to 400 launches is a licence, a lease, a debris cap, or a factory line, each with a path past it.

The investor's setting carries the build-out: "We will put the pads where they need to be" (ELE-066). Every limit found is scoped to this ten-year window (document 08, S2 § 3). What each rate takes (ELE-122, on ELE-037, ELE-039, ELE-040, ELE-044 and ELE-047, M13 § 10):

| What it takes | 100 a year | 200 a year | 400 a year |
|---|---|---|---|
| Pads, at 50 to 60 launches a pad a year | 2 | 4 | 7 to 8 |
| Licensed launches a year beyond 137 | none | 63 | 263 |
| New licensed sites for them | none | 1 to 2 | 3 to 8 |
| Factory lines, at 52 rockets a line a year | 2 | 4 | 8 |
| Rutherford engines a year | 1,000 | 2,000 | 4,000 |

- **Licences:** Licensed today for **128 launches a year** across three pads: **120** at Mahia in New Zealand (two pads under its consents) and **8** at Wallops in Virginia (ELE-041, ELE-042, ELE-044). Adding Kodiak in Alaska raises that to **137** (first launches suborbital, orbital Electron from Kodiak unannounced) and **164** if Kodiak's 36-a-year request clears (ELE-043, ELE-044). 100 a year fits inside Mahia's 120 on its two pads (ELE-122, S2 § 2). No statutory rule fixes a yearly cap: each site's consent or environmental review sets it and rises on amendment (ELE-045). Timing varies wildly: Mahia's consent took **7 days** in 2015, while Kodiak's request has waited **more than 7 years**. A new site or raised allowance takes an estimated **2 to 8 years** (ELE-046).
- **New Zealand's debris total:** Allows **1,000 launches in all** (counted since 2016) dropping stages in New Zealand waters without a marine consent, raised from 100 in February 2026 (ELE-048). At 120 launches a year from New Zealand that total arrives during **2034**, and at 100 a year by the end of **2035** (ELE-049). Beyond 1,000, each launch needs a marine consent costing **NZD 180,000 to 630,000** and up to **9 months** (ELE-050, S2 § 3).
- **Mahia's lease:** Ends on **30 November 2036** at the latest if every renewal is taken, one month before the ten-year window closes (ELE-051).
- **Wallops' range agreement:** Covers range, safety, and NASA support through **28 September 2028** (ELE-075), inside the window, so the 200 and 400 rows (counting Wallops' 8 launches a year) assume renewal.
- **The factory:** Built for **52 rockets a year**, running at a **22.7-a-year** pace in the first nine months of 2026 (ELE-037, ELE-038). Rocket Lab's CEO says higher volume takes no technical feat, just copying factory lines at an estimated **$10M to $50M** per line for equipment and fit-out, with no named supply-chain wall at 1,000 to 4,000 engines a year (ELE-039, S2 § 2).
- **New site costs:** Each new site costs an estimated **$10M to $20M** to build and **$3M to $10M a year** to run before unpublished range fees and insurance (ELE-047). These sit inside the investor's $100M fixed pool at 200 and 400 a year, not on top of it (ELE-070). 100 a year needs no new site, carrying $58.8M under the study's straight-line rule from $39M at 52 launches to $100M at 200 (ELE-031).

## The Upside

The tables freeze both SpaceX's and Rocket Lab's prices at 2026 levels, leaving five major forces leaning the investor's way:

- **Rideshare prices are climbing:** SpaceX's SSO rideshare rose from **$6,000/kg** in 2024 to **$6,500** in late 2025, **$7,000** in 2026, and **$7,500** for 2027: $500 a year in nominal dollars (in 2026 dollars, 2019's $5,000 equals **$6,515**, about a **7%** real rise to 2026, ELE-017, ELE-018, ELE-014, ELE-016, document 07). Against 2027's $7,500 price, Electron's 400-a-year SSO multiple drops from 2.22 to **2.07 times** (ELE-109, M13 § 6.1). No SpaceX price is published past 2027, five reports say SpaceX stopped booking rideshares past late 2028 (unconfirmed by SpaceX, ELE-019), and aggregators chartering whole rockets for 2027 to 2030 (like **SEOPS**) say rides will likely cost more than SpaceX's past rideshares (ELE-020, document 07).
- **Rocket Lab expects Electron's price to rise:** The CFO expects price increases across Electron and HASTE (no figure stated), and 2026's two HASTE orders priced at **$9.5M** a launch (March) and **$14.8M** (July: $266M for up to 18 launches, 12 firm and 6 options, ELE-059, document 09). Because the tables hold $8.7M, any price increase adds directly to margin.
- **Room to meet rideshare to LEO:** Because cost to LEO lands near rideshare, the gap is mostly margin. At 400 a year, selling a full LEO launch at 2026's $7,000/kg (Bandwagon's price, on one source) brings in **$1.85M to $1.93M** against $1.75M of launch cost, just **$0.02M to $0.10M** short of breaking even once $0.20M of R&D and overhead is charged (ELE-124) [DERIVED: $7,000 times 264.68 to 276.16 kg (M13 § 1), against $1.75M plus $0.20M]. It covers launch cost from **250 kg** sold (**91% to 94%** of the rocket) and covers R&D and overhead too only from about **279 kg**, more than it carries (ELE-124) [DERIVED: $1.75M and $1.95M over $7,000]. So Rocket Lab could match LEO rideshare on a nearly full rocket while covering launch cost, just shy of covering R&D and overhead.
- **Far cheaper for dedicated buyers:** At 400 a year with savings passed on, a lone 100 kg satellite pays **4.44 times** a 2026 rideshare instead of 12.43 times today (ELE-117, M13 § 6.3). Electron's $15,536/kg to SSO sits at **0.56 to 1.11 times** today's flying dedicated small launchers ($14,000 to $27,937, ELE-118, ELE-021, M13 § 6.2), right beside the cheapest of them (SSLV, Spectrum, and Ceres-1 at $14,000 to $15,000, ELE-021, document 07).
- **Scale in dollars:** With demand assumed and price held at $8.7M, ten years at 400 launches a year produce **$3.48B a year** (ELE-119, M13 § 6.6) at a 77.6% margin (R&D and overhead held at $80.5M a year), about **$2.7B of profit a year** (ELE-120) [DERIVED: $3.48B times 77.6%]. At 100 a year, that is **$0.87B** of revenue and about **$0.54B** of profit (ELE-120) [DERIVED: $0.87B times 62.5%].

## Other Readings, One Line Each

Move any of the investor's settings across its grounded range (each after ten years at the rate named unless noted) and the study shifts like this:

- **Hardware floor across research range:** At 400/yr: **$1.62M** a launch at $1.0M floor, **$2.25M** at $2.0M, **$2.55M** at $2.3M, and **$3.25M** at the $3.0M edge (ELE-125, M13 § 5).
- **Learning at 10% or 20% a doubling:** Paired with today's fitted fixed costs ($45M and $32M a year): **$2.73M** and **$2.19M** a launch at 100/yr, **$2.40M** and **$2.00M** at 200/yr (ELE-126, M13 § 4).
- **Fixed costs at scale ($60M or $150M/yr):** **$1.65M** or **$1.88M** a launch at 400/yr (ELE-127, M13 § 8).
- **Whole $100M fixed pool at 100/yr:** Instead of study rule's $58.8M: **$2.87M** a launch, **3.64 times** SSO rideshare at today's margin, **57.8%** full-cost margin at held price (ELE-116, M13 § 3).
- **All five R&D and overhead rules (doc 05):** **76.0% to 78.4%** margin at 400/yr at held price (ELE-128, M13 § 9).
- **Overhead growing with revenue:** Instead of held in dollars: **43.0%** at 100/yr and **53.2%** at 400/yr, with R&D and overhead, at held price (ELE-129, M13 § 9).
- **Conservative (inflation left in: 10% learning, $30M fixed today):** **$3.06M**, **$2.80M**, and **$2.33M** a launch at 100, 200, and 400/yr; **3.88**, **3.55**, and **2.95 times** SSO rideshare at today's margin; **55.5%**, **63.2%**, and **71.0%** full-cost margin at held price (ELE-130, M13 § 4, § 6.1, § 9).
- **Five years at each rate instead of ten:** **$2.74M** a launch at 100/yr and **$1.85M** at 400/yr; **3.47** and **2.35 times** SSO rideshare (ELE-131, M13 § 4, § 6.1).
- **Every setting at favorable end (20% learning, $1.0M floor, $60M fixed):** **$1.23M** a launch at 400/yr (inside his earlier $1.0M to $1.5M), **1.56 times** SSO rideshare at today's margin, or **85.9%** launch-cost margin at held price (ELE-132, M13 § 8).
- **Today's price across 2026 ($7.8M Q3 to $9.3M Q1):** At 400/yr with savings passed on: **1.99 to 2.37 times** SSO rideshare (ELE-004, ELE-133, M13 § 6.5).

## The One Hedge

This is arithmetic on stated settings in 2026 dollars, not a forecast: read the tables for order of magnitude, the way the investor framed the question.

- **Unmeasured hardware floor:** The $1.5M floor that sets cost at 400 a year is the investor's estimate, because no public source prices a rocket beyond raw materials (ELE-028, ELE-069).
- **Fixed-cost risk at scale:** 200 to 400 launches a year need licences, sites, pads, and factory lines that do not exist yet. If every new factory line carried a full copy of today's fixed costs, fixed costs could reach up to **$402M a year**, lifting 400-a-year launch cost to **$2.50M** (ELE-134, M13 § 11).
- **Assumed demand and customer concentration:** The furthest named contract runs to 2031, short of the decades in the hypothesis (ELE-054). Two Japanese radar operators flew **58%** of 2026's orbital Electron launches and held about **43** of the backlog's 101 Electron and HASTE launches at 2026-09-30 (ELE-057).
- **Opaque post-2027 benchmark:** No SpaceX rideshare price is published past 2027, so from 2028 on the comparison runs against unpublished prices (ELE-019).

## Source Snapshot

Reviewed on 2026-12-08 against these files, as the scripts printed them that day:

| Item | File | What it is |
|---|---|---|
| M13 output | [`tier_arithmetic_w2_12_08.txt`](measurements/tier_arithmetic_w2_12_08.txt) | Cost, price, price/kg, margin (97 checks, 0 failed) |
| M14 output | [`tables_12_08.txt`](measurements/tables_12_08.txt) | Rebuilt tables checked against M13 (49 checks, 0 failed) |
| The tables | [`electron/tables.md`](tables.md) | Tables picked from, exact M14 rows |
| Research | [`research/rocket_lab/electron/scale/README.md`](../research/rocket_lab/electron/scale/README.md) | Docs 01 to 09, syntheses S1/S2, measurements M1 to M12 |
| The thesis | [`research/vision/electron_thesis.md`](../research/vision/electron_thesis.md) | Investor hypothesis and revisions through Revision 2a |
| Evidence | [`research/SOURCE_INDEX.md`](../research/SOURCE_INDEX.md) | `ELE-*` source ledger with claims, status, and notes |

There is no model and no promoted JSON. The study is research and tables of arithmetic, and whether a model follows is the investor's decision (the thesis, Revision 2). Before the study moved into the repository, a separate check re-read its sources and recomputed its numbers, and each claim's notes in the ledger carry that check's verdict. This document is stale until reviewed when a script's output, the tables page, a claim ID or status it cites, or one of the investor's settings changes: `git diff -- electron/measurements/ electron/tables.md electron/conclusion.md` shows the files, and the `ELE-*` rows of `research/SOURCE_INDEX.md` the claims. M14 re-checks the tables (run its script with `python3 -I -B`, stopping with an error if a check fails), and a test checks that every launch-rate row of this document's tables is one M14 prints.

## Sources

Each handle in the text maps to its file below. Every claim ID is a row of the source ledger, [`research/SOURCE_INDEX.md`](../research/SOURCE_INDEX.md), in its section `"ELE - Electron At Scale Claims"`: ELE-001 to ELE-075 hold the sourced inputs and the investor's settings, and ELE-101 to ELE-134 the derived results, each with its source status, sources, and notes.

- **The tables:** [`electron/tables.md`](tables.md)
- **M14**, the script that rebuilds and checks the tables, and its output: [`electron/measurements/tables_12_08.py`](measurements/tables_12_08.py), [`electron/measurements/tables_12_08.txt`](measurements/tables_12_08.txt)
- **M13**, the arithmetic, and its output: [`electron/measurements/tier_arithmetic_w2_12_08.py`](measurements/tier_arithmetic_w2_12_08.py), [`electron/measurements/tier_arithmetic_w2_12_08.txt`](measurements/tier_arithmetic_w2_12_08.txt)
- **S2**, the wave 2 synthesis: [`research/rocket_lab/electron/scale/synthesis/wave_2_synthesis.md`](../research/rocket_lab/electron/scale/synthesis/wave_2_synthesis.md)
- **The thesis:** [`research/vision/electron_thesis.md`](../research/vision/electron_thesis.md)
- **Document 01**, Electron's economics, 2020 to 2026: [`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`](../research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md)
- **Document 05**, Electron's full cost and its record: [`research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md`](../research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md)
- **Document 06**, the build cost and measured learning: [`research/rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md`](../research/rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md)
- **Document 07**, launch prices, 2029 to 2035: [`research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md`](../research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md)
- **Document 08**, licences, sites and supply at scale: [`research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`](../research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md)
- **Document 09**, the dedicated market after 2028: [`research/rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md`](../research/rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md)
- **The research's front page**, every document and measurement of the study: [`research/rocket_lab/electron/scale/README.md`](../research/rocket_lab/electron/scale/README.md)
- **His earlier analysis:** the investor's earlier analysis (2026-12-08), made with another agent and unverified, kept with the study's working records and not published here. Its figures are rows `ELE-073` and `ELE-074`, and the thesis quotes its main ones (How the investor imagines it working).
