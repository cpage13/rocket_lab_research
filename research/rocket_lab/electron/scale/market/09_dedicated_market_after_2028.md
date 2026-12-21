# Evidence of a lasting dedicated market after 2028 (topic 09, wave 2)

Corrected 2026-12-08, lint 2 fix d6: the Space Systems Command contract's end (through 2028); the Key figures tags; the Bandwagon rows marked [ESTIMATE]; 8 to 14 read as about 8 to 15; 8.3% a year marked nominal; the Q3 call's date; the V3 satellites carried against deployed.

Corrected 2026-12-08 (an outside review): The Defense Post ties the $266M to all 18 launches, "a $266-million contract to conduct up to 18 suborbital launches" (12 firm, up to 6 options), so the July order is $14.8M a launch; the $22.2M reading over the 12 firm launches, and "or more", are withdrawn (Summary 5, Key figures, section 2, the answer to open question 8, section 3.3). The measurement still prints both readings.

Corrected 2026-12-20 (G2 wave 1): the Rocket Lab-Iridium acquisition closed on 2026-12-17, after the FCC's consent of 2026-12-15 (section 4.3; `COMM-606`).


Status: reviewed (linted once; the sources behind the tables re-checked before the move (2026-12-08)); wave 2, written 2026-12-08. Measurement:
`research/rocket_lab/electron/scale/measurements/dedicated_market_evidence_12_08.py`, writing
`research/rocket_lab/electron/scale/measurements/dedicated_market_evidence_12_08.txt` (run
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`; 17 checks, 0 failed); "the
measurement" below, cited by its section.

**Conventions.** Tags as in the wiki: [FACT] (two or more independent
sources), [FACT-SS] (one source; one release on two mirrors is one source),
[DERIVED] (arithmetic shown, in the measurement), [ESTIMATE], [UNKNOWN] (never
invented). Money is US dollars. Demand is assumed (the investor: "What we are
doing is assuming the demand is there"), so this is evidence on whether the
dedicated market lasts, never a forecast of it. A price "as flown" is Rocket
Lab's revenue per launch, the average of the period's flights at prices signed
earlier; a price "as signed" is a contract's value over its launches. Electron's
price basis is $8.7M (document 01's measure, lint 1, 1.4).

## Summary

**No red flag.** Two sharpenings for the study: Electron's commercial dedicated
demand is concentrated (two Japanese radar operators flew 58% of 2026's orbital
launches and held about 43 of the 101 Electron and HASTE launches in the
backlog at 2026-09-30 [DERIVED: Synspective 47 less 13 flown, iQPS 18 less 9]), and
HASTE, suborbital and sold whole, becomes about a quarter of Electron's launches
in 2027 (the CFO), a share no rideshare price touches and no price per kilogram
measures.

1. **Who buys a dedicated ride, and why.** Two Japanese radar constellations
   (Synspective, 47 Electron launches in all, 33 to fly; iQPS, 18, 7 to fly),
   BlackSky (17 since 2019), agencies (NASA, JAXA, ESA, KAIST) and defense (HASTE;
   one Victus mission). Their stated reasons are a plane and a launch period
   (Synspective: its "requests on the satellite's orbit and launch period";
   iQPS: twelve orbits, "proprietary inclined orbits"), precise insertion and
   replenishment (BlackSky): reasons that survive a cheap rideshare, which flies
   one plane at one time. One does not: JAXA's grounded Epsilon-S. iQPS moved
   from Falcon 9 (four flights, 2021 to 2024, one named Transporter-11, the
   others most likely rideshares) to Electron alone (ten, 2025 to 2026) before
   the freeze was reported (section 2). *Confidence:
   medium-high on who and what; medium on why (the operators' own words for
   three of eight).*
2. **Whether it holds past 2028.** Contracts already run there: Synspective's
   20 Electrons for 2028 to 2031, the MACH-TB HASTE block to about 2030, Space
   Systems Command's 12 to 18 suborbital launches run from late 2026 through 2028 (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 2.1). A6's two
   falsifiers fail for these buyers: Starship rideshare does not exist (every
   2026 Starship flight carried only Starlink; no program, price or dispenser,
   document 07), and a tug's 3.8 degrees and months of drift (document 04, § 3)
   cannot place planes 3 to 10 degrees and twelve nodes from a rideshare's on
   the buyer's schedule, though where it reaches it is 1.7 to 22 times cheaper
   (section 2.2). Against: two operators carry the commercial demand, Kinéis finished and
   left, Kepler moved to Neutron rather than Electron, and Kulu doubts the many
   companies chasing it. The reasons hold past 2028; how many buyers share them
   is the open part (sections 2, 4). *Confidence: medium.*
3. **The big rockets' captive share.** Falcon 9 flew Starlink on 67.4% of its
   launches in 2024 (89 of 132; the 89 still one source), 74.5% in 2025, 76.8%
   in 2026 to August 22 and at least 63.3% to 2026-12-07 as the build moved to
   Starship (no Falcon 9 Starlink launch in November, confirmed); Starship flew
   only Starlink in 2026 (four flights, 74 V3 satellites carried (52 deployed in orbit on flights 14 and 15)); Amazon bought 111 to
   123 launches before December, its 10 Falcon 9 and 12 New Glenn disclosed in
   January 2026, and 120 from Blue Origin since; Neutron's first 16 are booked,
   the next slots in the 2030s, and "50% of Neutron is for everybody else and
   50% is for us" (Beck, an aim) (section 4). *Confidence: high on Falcon 9 and
   Starship; medium on New Glenn's share and Neutron's split.*
4. **The backlog's trend.** The launch backlog went $248.3M (2023), $386.3M
   (2024), $475.6M (2025), then $921.4M, $940.2M and $1,848.3M in 2026's
   quarters, from 23.7% to 51.7% of the whole; 117 missions at 2026-09-30, 101
   Electron and HASTE; Q3 2026 alone signed 54 launches (18 HASTE, 20
   Synspective, 8 Neutron). No split by kind of customer is published; the
   named orders say HASTE, Japanese radar and Neutron (section 1). *Confidence:
   high (the filings).*
5. **Electron's new prices.** None published. The CFO: "I think you're going
   to see price increases across Electron and HASTE." As signed, HASTE's price a
   launch rose from $9.5M (March 2026) to $14.8M (July 2026); orbital
   Electron's is not yet visible (about $7.8M on Q3's arithmetic). As flown,
   $6.7M (2022) to $8.5M (2025), 8.3% a year nominal (about 4.9% a year in 2026 dollars), and $8.7M in 9M 2026 (section
   1.3). *Confidence: high that a rise is stated; medium on HASTE's; low on
   Electron's size.*
6. **What dedicated buyers pay (lint 1, 3.5).** StriX and QPS-SAR weigh about
   100 kg: a dedicated Electron is about 12 times a 2026 rideshare per satellite
   (about 8 to 15 across masses and rides), not "at least about 6" (section 2.4).
   *Confidence: medium.*
7. **Defense responsive launch.** TacRS is small and lumpy: $30M to $40M a year
   before FY2026, about $165M in FY2026 with $135M of reconciliation money, $86M
   requested for FY2027 and $300M for FY2027 to FY2031; Electron flew one of its
   five live missions. The NRO's five Electron missions all fell between 2020
   and March 2024. HASTE is the growing line: nine flights to date, about 15 in
   2027, orders of $190M and $266M in 2026 (section 3). *Confidence: medium
   (the budget figures single-sourced).*
8. **The market studies.** BIS: $471.5M (2025) to $7,053.1M (2035), 29.38% a
   year, counting orbital rockets of up to 2,200 kg. The fivefold gap is the
   unit counted: rockets by size against small satellites' dedicated launches
   on any rocket. GMI's 42.2% Rocket Lab share is exactly Rocket Lab's FY2025
   launch revenue on BIS's base, not GMI's. Kulu's 2025 paper is PDF only
   (section 5). *Confidence: medium.*

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| Launch backlog, 2023-12-31 | $248.3M of $1,046.1M (23.7%) | [[FACT-SS] | FY2023 10-K |
| Launch backlog, 2024-12-31 | $386.3M of $1,067.0M (36.2%) | [[FACT-SS] | FY2024 10-K |
| Launch backlog, 2025-12-31 | $475.6M of $1,847.3M (25.7%) | [[FACT-SS] | FY2025 10-K |
| Launch backlog, 2026-03-31 and 06-30 | $921.4M (41.5%); $940.2M (39.9%) | [[FACT-SS] | Q1 and Q2 2026 10-Qs |
| Launch backlog, 2026-09-30 | $1,848.3M of $3,573.0M (51.7%); 117 missions, 101 Electron and HASTE | [FACT] | Q3 2026 10-Q; the call |
| Launches signed, Q3 2026 | 54: 8 Neutron (about $515M), 18 HASTE, 20 Synspective, 8 more | [FACT-SS] | the Q3 2026 call |
| Revenue per launch, as flown | $6.7M (2022), $7.1M (2023), $7.8M (2024), $8.5M (2025), $8.7M (9M 2026) | [FACT] 2022 to 2024; [FACT-SS] 2025 (01, Key figures) | the 10-Ks and 10-Qs |
| HASTE, as signed | $9.5M a launch (March 2026); $14.8M (July 2026, over the up to 18 launches the award covers) | [DERIVED] | the measurement, § 2 |
| Electron's new price | a rise stated, no figure | [FACT-SS] | the call; Orbit Alpha |
| Synspective | 47 Electron launches, 14 flown, 33 to fly, 20 in 2028 to 2031 | [FACT]; to fly [DERIVED] | Rocket Lab; Wikipedia |
| iQPS | 18 booked, 11 flown, 7 to fly; 36 satellites, three in each of 12 orbits | [FACT-SS]; [DERIVED] | Rocket Lab; iQPS |
| BlackSky | 17 Electron launches since 2019 | [FACT-SS] | Rocket Lab |
| StriX, QPS-SAR mass | about 100 kg each | [FACT] | iQPS; Wikipedia's launch table; Synspective and WMO OSCAR by excerpt |
| Dedicated Electron against rideshare, per 100 kg satellite | 12.4 times 2026's Transporter (about 8 to 15 across masses and rides) | [DERIVED] | the measurement, § 3 |
| Starlink share of Falcon 9 | 67.4% (2024), 74.5% (2025), 76.8% (to 2026-08-22), at least 63.3% (to 2026-12-07) | 2024's 89 [FACT-SS]; [FACT]; [DERIVED] | Space.com; Jalopnik; Le360; Spaceflight Now; Wikipedia |
| Falcon 9 Starlink, November 2026 | none; the last of 2026 on 10-31 | [FACT] | Wikipedia; Space.com |
| Starship, 2026 | 4 flights, only Starlink, 74 V3 satellites carried (52 deployed in orbit on flights 14 and 15) | [FACT-SS]; [DERIVED] | Wikipedia |
| Kuiper's 10 Falcon 9 and 12 New Glenn | disclosed January 2026 | [FACT-SS] | Wikipedia |
| Neutron | 16 booked, next slots in the 2030s; 50% for Rocket Lab (an aim) | [FACT-SS] | the call |
| TacRS | $30M to $40M a year before FY2026; $164.8M to $168M (FY2026); $86M (FY2027 request); $300M (FY2027 to FY2031) | [FACT-SS] each | Breaking Defense; New Space Economy |
| NRO on Electron | 5 missions, 2020 to 2024-03-21; none since found | [FACT-SS] | Wikipedia; one search found none later |
| HASTE flights | 9 to date; about 15 in 2027 | [FACT]; [FACT-SS] | Wikipedia; the call |
| BIS | $471.5M (2025) to $7,053.1M (2035), 29.38% a year | [FACT-SS] | GII's listing |
| GMI's 42.2% share | $199.0M on BIS's $471.5M (Rocket Lab's FY2025 launch revenue); $154.9M on GMI's $367M | [DERIVED] | the measurement, § 7 |

## 1. Electron's backlog and prices over time

### 1.1 The launch backlog, 2022 to 2026

Rocket Lab publishes its backlog in dollars, split only into launch services
and space systems, in each 10-K and 10-Q; it publishes no split by kind of
customer (commercial constellations, governments, HASTE) in any quarter
[UNKNOWN: not published]. What it does publish by kind is the named orders
(section 1.2). The split, from the filings (the measurement, § 1):

| As of | Whole backlog | Launch services | Space systems | Launch's share | Source |
|---|---|---|---|---|---|
| 2022-12-31 | about $500M to $504M | not found | not found | [UNKNOWN] | the Q4 2022 call ("more than $500 million") and [Payload](https://payloadspace.com/rocket-lab-projects-busy-next-12-months/) ($504M), both by search excerpt; the Q4 2022 release on sec.gov gives no backlog |
| 2023-12-31 | $1,046.1M | $248.3M | $797.8M | 23.7% | [FY2023 10-K](https://www.boardroomalpha.com/sec/rklb-10-k-2024-02-28-0000950170-24-022160) |
| 2024-12-31 | $1,067.0M | $386.3M | $680.7M | 36.2% | [FY2024 10-K](https://www.boardroomalpha.com/sec/rklb-10-k-2025-02-27-0001628280-25-008724) |
| 2025-12-31 | $1,847.3M | $475.6M | $1,371.7M | 25.7% | [FY2025 10-K](https://www.boardroomalpha.com/sec/rklb-10-k-2026-02-26-0001819994-26-000013) |
| 2026-03-31 | $2,219.8M | $921.4M | $1,298.3M | 41.5% | [Q1 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-05-07-0001819994-26-000028) |
| 2026-06-30 | $2,355.9M | $940.2M | $1,415.8M | 39.9% | [Q2 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-08-10-0001819994-26-000062) |
| 2026-09-30 | $3,573.0M | $1,848.3M | $1,724.7M | 51.7% | [Q3 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074) |

[FACT, the filings' MD&A; the shares DERIVED] The launch backlog grew 7.4
times from 2023 to 2026-09-30, and 3.9 times in the nine months of 2026
(+$1,372.7M) [DERIVED]. The CFO gave the same split for Q3 2026: "launch
backlog accounting for approximately 52% and Space Systems representing 48%"
([Q3 2026 call, Mitrade](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110)).
Backlog excludes unexercised options, and launch contracts "typically include
termination rights" (each filing). About 33% of the whole backlog was expected
to turn into revenue within 12 months at 2026-09-30
([Orbit Alpha, 2026-11-27](https://www.orbitalpha.cloud/articles/is-rocket-lab-raising-electron-prices))
[FACT-SS], about 41% at 2023-12-31 (the FY2023 10-K, by search excerpt)
[FACT-SS]. The quarters of 2022 to 2025 other than the year-ends were not
collected (open questions, item 1).

**In missions.** 117 at 2026-09-30, 16 of them Neutron, so 101 Electron and
HASTE (lint 1, catalog item 7; Beck: "117 launches and more than 55
spacecraft", the call) [FACT]. With 54 signed in Q3 and 6 flown, about 69 stood
at 2026-06-30 [DERIVED, if no launch left the backlog otherwise], near the
"70+ missions" of May 2026 in `research/rocket_lab/neutron/neutron_specs.md`
("Manifest").

### 1.2 What moved it: the named orders

| Signed or announced | Customer | Order | Vehicle | Source |
|---|---|---|---|---|
| 2026-02-26 | BlackSky | 4 dedicated launches (17 since 2019) | Electron | [Rocket Lab via Finviz](https://finviz.com/news/324253/rocket-lab-secures-latest-multi-launch-contract-with-blacksky-for-4x-dedicated-electron-missions) [FACT-SS] |
| March 2026 | the Department of War (MACH-TB) | $190M for 20 HASTE flights over four years | HASTE | `research/rocket_lab/electron/electron_specs.md` § 7 (BGR); Space.com and Rocket Lab's release title by search excerpt [FACT] |
| announced May 2026 | a confidential customer | 5 Neutron and 3 Electron (2026 to 2029) | both | `research/rocket_lab/neutron/neutron_specs.md`, "Manifest" [FACT-SS, the repository]; the quarter it entered the backlog is not stated (the launch backlog rose $445.8M in Q1 2026 and $18.8M in Q2) [DERIVED] |
| 2026-07-29 | Space Systems Command (Rocket Systems Launch Program) | $266M: 12 suborbital launches plus options for up to 6 | HASTE, per Beck | [The Defense Post](https://thedefensepost.com/2026/07/29/rocket-lab-us-launch-contract/) [FACT-SS]; the call |
| 2026-07-30 | iQPS | 3 dedicated launches from late 2027 (18 in all) | Electron | [Rocket Lab via Finviz](https://finviz.com/news/375110/rocket-lab-wins-three-additional-satellite-launches-from-iqps) [FACT-SS] |
| 2026-09-30 | Synspective | 20 dedicated launches, 2028 to 2031 (47 in all) | Electron | [Wikipedia, Synspective](https://en.wikipedia.org/wiki/Synspective); Rocket Lab's release by search excerpt [FACT] |
| Q3 2026 | not named | 8 Neutron launches, "roughly $515 million" | Neutron | the call (Beck) [FACT-SS] |

In Q3 2026 alone Rocket Lab "signed 54 launches in the quarter, 8 of which were
for Neutron" (Spice), including "18 HASTE launches for the Space Force Systems
Command" and "20 launches on Electron for our long-time commercial customer,
Synspective" (Beck), "the 2 biggest commercial and defense bulk orders in our
history" (the call) [FACT-SS]. So the backlog's growth in 2026 is three things:
defense suborbital blocks (HASTE), two Japanese radar constellations, and
Neutron. The CFO: "HASTE now is representing a bigger piece of our backlog,
which naturally comes at higher ASPs", and for 2027, "roughly around 25% of the
total small dedicated launches could be HASTE next year"; Beck: "nominally,
there's something like 15 HASTE missions" (the call) [FACT-SS].

### 1.3 Prices: as flown, and as signed

**As flown (a lagging series).** Revenue per launch, Rocket Lab's measure, is
"the average transaction price attributable to launch contract performance
obligations during the period in which the launch occurs" (the FY2025 10-K):
it reports today's flights at prices signed years before (document 01, § 1).

| Period | Revenue per launch | Period | Revenue per launch |
|---|---|---|---|
| FY2021 | $8.1M | Q1 2025 | $7.1M |
| FY2022 | $6.7M | Q2 2025 | $7.9M |
| FY2023 | $7.1M | Q3 2025 | $10.1M |
| FY2024 | $7.8M | Q1 2026 | $9.3M |
| FY2025 | $8.5M | Q2 2026 | $9.1M (H1 2026 $9.2M) |
| | | Q3 2026 | $7.8M (9M 2026 $8.7M) |

[FACT: the FY2023 and FY2025 10-Ks and the three 2026 10-Qs, linked above]
From FY2022 to FY2025 it rose 8.3% a year nominal (about 4.9% a year in 2026 dollars) [DERIVED]; each quarter's swing the
filings put down to "changes in customer mix and mission complexity". This
agrees with document 01 ($8.7M for 9M 2026) and settles document 07's item 10:
SpaceNexus's $9.2M is H1 2026 (the Q2 10-Q), beside 9M 2026's $8.7M; both stand.

**As signed (the evidence on new prices)** (the measurement, § 2) [DERIVED]:

- HASTE, the MACH-TB block (March 2026): $190M / 20 = **$9.5M a launch**.
- HASTE, Space Systems Command (July 2026): $266M / 18 = **$14.8M a launch**,
  the value covering all 18 launches, 12 firm and up to 6 options (The Defense
  Post: "a $266-million contract to conduct up to 18 suborbital launches"):
  1.56 times the March block's price four months later (Air & Space Forces and
  Stripes have it through 2028, 03 § 2.1).
- Q3 2026's bookings: launch contracts "more than $1 billion" (Beck) or "nearly
  $1B" (24/7 Wall St, document 04 § 7); Neutron's 8 for about $515M ($64.4M
  each, "including multiple missions on a new escalated base price of $70
  million"); so the 46 Electron and HASTE launches average about **$10.5M**.
  If the 18 HASTE are the $266M award, the 28 others (Synspective's 20 and 8
  more) share about $219M, **about $7.8M a launch**, near today's flown
  average: no rise is visible yet in orbital Electron's bookings, on three
  readings that each could move it (low confidence).

**What Rocket Lab says.** Asked whether it can "increase ASPs here given how
launch constrained the industry still is", the CFO answered: "And with that,
you should expect pricing will go up as well. So, I think you're going to see
price increases across Electron and HASTE." and "the combination of kind of
lifting the prices across all of our launch services ... are going to start to
be more evident in the model going forward" (the Q3 2026 call) [FACT-SS]. Beck:
"with the likes of other providers of rideshare going away, then the next
logical alternative is, of course, an Electron." Orbit Alpha: "customers were
already paying higher prices on new orders", but "Rocket Lab has not announced a
new Electron price or said how large the rise will be" (2026-11-27) [FACT-SS].
The CFO's "six to nine months" (interview, 2026-11-22) is in document 04, § 7.

**Answer to document 01's open question 8.** No new Electron or HASTE price is
published. The contracts show HASTE's price a launch rising from $9.5M to $14.8M
within 2026; orbital Electron's booked price is not yet visible (about
$7.8M on Q3's arithmetic, low confidence); the flown average is $8.7M (9M 2026),
after 8.3% a year nominal (about 4.9% a year in 2026 dollars) from 2022 to 2025.

## 2. Operators that buy one plane at a time

### 2.1 Who bought, and why, in their own words where found

| Operator | What it bought on Electron | Satellite and orbit | Its stated reason | Survives a cheap rideshare? |
|---|---|---|---|---|
| Synspective (Japan, radar) | 47 launches in all, its sole launcher since 2020: 27 satellites with 21 more missions "before the decade's end" (2025-10-14), then 20 more for 2028 to 2031 (2026-09-30); 14 flown to 2026-11-27, 33 to fly [DERIVED] | StriX, 100 kg in Wikipedia's launch table (fetched); "100kg class" (Synspective's page) and 100 kg dry (WMO OSCAR), both by excerpt; a 150 kg typical launch mass (KeepTrack, by excerpt); SSO near 97.3 degrees at 570 km and drifting planes at 35 and 42 degrees (WMO OSCAR, KeepTrack, by excerpt) | Arai, its chief executive (2020): grateful "for their flexibility in accepting Synspective's requests on the satellite's orbit and launch period" ([Satnews, 2020-04-14](https://satnews.com/2020/04/14/rocket-lab-to-launch-synspectives-strix-a-sar-satellite/)); the dedicated ride gave "the ability to select the exact orbit, launch site, and launch timing" (the same) | yes: plane and launch period |
| iQPS (Japan, radar) | 18 launches booked (2026-07-30), the last three from late 2027; 11 flown (one in 2023, six in 2025, four in 2026), so 7 to fly if the 18 include every flight flown [DERIVED] (the release counts seven deployed by July 2026; whether its total includes the 2023 flight is not stated) | QPS-SAR, "in the 100 kg range" (also 100 kg in Wikipedia's launch table); about 575 km on Electron ([iQPS](https://i-qps.net/en/project)); 42 degrees at 580 km for several, one SSO near 97.5 degrees (WMO OSCAR, by excerpt) | a plan of "36-small-SAR-satellite constellation, deploying three satellites across each of 12 orbits", now expanding "centered around our proprietary inclined orbits" (iQPS) | yes: twelve planes, one rideshare serves one |
| BlackSky (US, optical) | 17 Electron launches since 2019, 4 signed 2026-02-26; Gen-3 | Gen-3; 138 kg in Wikipedia's launch table [FACT-SS] | its release: Rocket Lab's "precise orbital insertions have aided BlackSky's ability to deliver value with each launch"; its chief executive: the contract "will help increase Gen-3 on orbit capacity" (Rocket Lab via Finviz) | yes: insertion and replenishment |
| Kinéis (France, IoT) | 5 launches, 2024-06-20 to 2025-03-18, completing its constellation; none since ([Wikipedia](https://en.wikipedia.org/wiki/List_of_Electron_launches)) | not collected | not found [UNKNOWN] | not known |
| NASA | CAPSTONE (2022), TROPICS on "two dedicated Electron launches" (2023; [the Q4 2022 release](https://www.sec.gov/Archives/edgar/data/1819994/000095017023005103/rklb-ex99_1.htm)), Starling (2023), ACS3 (2024, with KAIST's NeonSat-1), PREFIRE on two (2024), Aspera (due December 2026) (Wikipedia) | various | not found [UNKNOWN]; NASA's VADR buys dedicated and rideshare launches (document 07, § 2.4) | not known |
| JAXA | RAISE-4 (2025-12-14, "Rocket Lab's first dedicated launch for Japan's space agency", 540 km SSO, [AIAA](https://aiaa.org/2025/12/15/rocket-lab-launches-jaxa-tech-demo-satellite-atop-an-electron-rocket/)) and a launch of small JAXA-program satellites (2026-04-23) | RAISE-4, mass not found | moved to Electron after continuing problems with Epsilon-S's second-stage motor (search excerpts) [FACT-SS] | no: it lasts while Japan's own small launcher is down |
| ESA | Celeste Pathfinder A, two satellites (2026-03-28) (Wikipedia) | not collected | not found [UNKNOWN] | not known |
| KAIST (Korea) | NeonSat-1 (2024), NeonSat-1A (2026-01-30) (Wikipedia) | not collected | not found [UNKNOWN] | not known |

Others in 2025 and 2026 (document 04, § 7): OroraTech, HawkEye 360, EchoStar,
E-Space, Open Cosmos; due by Wikipedia's list: LOXSAT (Eta Space, SSO), Acadia
10 (Capella), Venus Life Finder (Rocket Lab's own). Rocket Lab's account of
the product, for Synspective in 2020: "Rocket Lab understands just how important
it is to have control over the orbit and the launch schedule when building out
a constellation" (Satnews); in 2025: "Precise, direct access to orbit is
essential to the iteration and growth of constellations already in space"
([space-travel.com, 2025-10-14](https://space-travel.com/rocket-lab-begins-21-mission-campaign-for-synspective-with-successful-electron-launch-999/)).
A later Beck statement that a dedicated ride lets Synspective build to "a
specific LTAN" a rideshare could not reach reached this pass only as a search
excerpt [FACT-SS, excerpt]. A market study gives the same reasons: dedicated
launch "can be attractive when a customer needs to deploy a satellite into a
specific orbital plane, replace an individual spacecraft, or avoid waiting for
a suitable rideshare opportunity" (BIS, section 5).

### 2.2 Which reasons survive a cheap rideshare

Sorted by whether they would hold if a cheap rideshare existed after 2028:

- **Survive:** a plane (iQPS's twelve orbits; Synspective's drifting 35 and 42
  degree planes), a local time of day (the LTAN), a launch period on the
  operator's schedule, the replacement of one satellite, a precise insertion.
  A rideshare flies to one plane at one time, and suborbital testing (HASTE,
  section 3) has no rideshare substitute at all.
- **Do not survive:** "no slot" (SpaceX's reported freeze past 2028; Beck's
  "next logical alternative"), the price, and a grounded national launcher
  (JAXA's Epsilon-S).

The revealed case is iQPS: it flew on PSLV (2019), Falcon 9 (2021, June 2023,
and twice in 2024, once on Transporter-11), Epsilon (2022, failed) and Electron
(December 2023), and since 2025 on Electron alone, ten flights, while it builds "proprietary
inclined orbits" (iQPS's launch record on its page) [FACT]. It moved from shared
rides to dedicated ones before the freeze was reported (July 2026, document 07):
its page names one Falcon 9 flight as Transporter-11, and a 100 kg satellite on
the other three Falcon 9s most likely rode as a rideshare too [ESTIMATE].

**Against A6's other falsifier, rideshare plus a tug.** A tug's reach is small:
500 m/s buys about 3.8 degrees of plane change, and an hour of SSO local time
takes 140 to 289 days of drift (document 04, § 3). Against the planes above
[DERIVED, from those figures]: iQPS's 42 degrees is 3 degrees from Bandwagon's
45, within a tug's reach for one plane, but its twelve planes, spread by node,
each take months of drift; Synspective's 35 degree planes are 10 degrees from
Bandwagon's and far from Transporter's SSO, beyond a tug; a chosen SSO local
time takes 140 to 289 days an hour. Where a tug does reach, it is far cheaper:
rideshare plus a tug is 1.7 to 22 times cheaper than an $8.7M Electron for 50 to
200 kg (document 04, § 3), though no tug publishes a current price and tugs ride
on rideshare, so after 2028 they ride the aggregators' rockets (document 07,
§ 4). So the tug falsifier holds for a satellite near a rideshare's plane with
months to spare, and fails for a constellation built plane by plane on its own
schedule, which is what these buyers say they buy.

**The evidence against**, carried: two operators flew 58% of 2026's orbital
Electron launches (document 04, § 7), so the commercial demand is concentrated
in two Japanese radar constellations; Kinéis finished its constellation and has
bought no more; Kepler, a rideshare user, moved to a dedicated Neutron, not to
Electron (document 07, § 2.4); and the studies' skeptic says the dedicated
market is well short of the forecasts (section 5).

### 2.3 Contracts with Electron launches dated past 2028

The hardest evidence that the market lasts is launches already contracted for
dates past 2028:

| Customer | Launches | Dates | Source |
|---|---|---|---|
| Synspective | 20 | 2028 to 2031 | Rocket Lab 2026-09-30; Wikipedia [FACT] |
| the Department of War (MACH-TB) | 20 HASTE | over four years from March 2026, so to about 2030 [DERIVED] | section 1.2 [FACT] |
| Space Systems Command | 12, plus up to 6 options, HASTE | first no earlier than the end of 2026; through 2028 | The Defense Post; Air & Space Forces and Stripes (03 § 2.1) [FACT] |
| a confidential customer | 3 Electron (with 5 Neutron) | 2026 to 2029 | the repository's Neutron page [FACT-SS] |
| iQPS | 3 | from late 2027; end not stated | Rocket Lab 2026-07-30 [FACT-SS] |

### 2.4 What dedicated customers pay against rideshare, at their stated masses (lint 1, 3.5)

Lint 1 asked for a customer's stated mass. StriX and QPS-SAR are both about
100 kg (above) [FACT: for QPS-SAR, iQPS's page and Wikipedia's launch table,
both fetched; for StriX, Wikipedia's table, fetched, with Synspective's page and
WMO OSCAR by excerpt], with 150 kg as one aggregator's StriX launch mass
[FACT-SS, excerpt]. At Electron's $8.7M (bracket $7.8M to
$9.3M, the 2026 quarters) (the measurement, § 3) [DERIVED]:

| One satellite | Its ride | Electron against it |
|---|---|---|
| 100 kg, Transporter 2026 ($7,000/kg) | $700,000 | 12.4 (11.1 to 13.3) |
| 100 kg, Transporter 2027 ($7,500/kg) | $750,000 | 11.6 (10.4 to 12.4) |
| 100 kg, Bandwagon 2025 ($6,000/kg; [ESTIMATE]: $6,000/kg above the 50 kg block is assumed; 07 § 2.2 has it [UNKNOWN]) | $600,000 | 14.5 (13.0 to 15.5) |
| 150 kg, Transporter 2026 | $1,050,000 | 8.3 (7.4 to 8.9) |
| 150 kg, Bandwagon 2025 ([ESTIMATE]: $6,000/kg above the 50 kg block is assumed; 07 § 2.2 has it [UNKNOWN]) | $900,000 | 9.7 (8.7 to 10.3) |
| 200 kg, Transporter 2026 (the lint's floor) | $1,400,000 | 6.2 (5.6 to 6.6) |

So at the satellites' stated masses dedicated buyers pay about 12 times a 2026
rideshare per satellite (about 8 to 15 across the masses and rides), about $87,000 a
kilogram for a lone 100 kg satellite; the lint's "at least about 6 times" is
the floor at 200 kg [DERIVED]. Two cautions: these customers' contract prices
are unpublished, so $8.7M is the flown average (a bulk buyer may pay less: Q3's
arithmetic gives about $7.8M, still about 11 times at 100 kg); and the
satellites' masses come from the operators' pages and aggregators, not from
launch contracts.

## 3. Defense responsive launch

### 3.1 The Space Force's Tactically Responsive Space (TacRS): the Victus missions

| Mission | What | Launcher | Source |
|---|---|---|---|
| Victus Nox | first demonstration; a Millennium Space Systems satellite; launched 2023-09-14, "27 hours after final orders" | Firefly Alpha | [New Space Economy, 2026-03-29](https://newspaceeconomy.ca/2026/03/29/responsive-launch-and-the-space-forces-on-demand-requirement-victus-diem-and-what-comes-next/?amp=1) [FACT-SS] |
| Victus Haze | two launch providers and two payloads; Electron launched Rocket Lab's spacecraft from LC-1 on 2026-06-19 to meet True Anomaly's Jackal already in orbit; by Rocket Lab's account, 16 hours 42 minutes after the notice to launch | Electron (one of its two vehicles) | [Breaking Defense, 2026-07-13](https://breakingdefense.com/2026/07/space-tag-jackal-puma-spacecraft-to-chase-each-other-victus-haze-demo/); Wikipedia ("Victus Haze Puma (TacRS 4)"); the 16 h 42 min by search excerpt [FACT] |
| Victus Sol | the first operational payload of the series; "awarded to Firefly for $21.81 million in February 2025" | Firefly by the award; Falcon 9 by New Space Economy's appendix: disputed | New Space Economy; Breaking Defense [FACT-SS] |
| Victus Surgo, Victus Salo | "maneuverable, prepositioned" space domain awareness demonstrations; testing from late 2026, no launch dates; Surgo puts "an Impulse Space highly maneuverable orbital vehicle on a SpaceX Falcon 9"; Salo flies Impulse's Mira ($28M for two, document 04 § 3) | Falcon 9 (Surgo) | Breaking Defense; New Space Economy [FACT-SS] |
| Victus Diem | "a two-part simulation", no launch | none | New Space Economy [FACT-SS] |

Of the five live Victus missions, Electron has flown one [DERIVED]; Firefly's
Alpha and SpaceX's Falcon 9 carry the others. The Space Force's goal is "a
standing 24-hour launch capability" (New Space Economy), and the same source
judges that a commercial market for rapid-response deployment "doesn't yet
exist at meaningful commercial scale" [FACT-SS, a view].

**Its budget** (the measurement, § 6):

| Fiscal year | TacRS funding | Source |
|---|---|---|
| before FY2026 | "$30-40M in prior years" | New Space Economy [FACT-SS] |
| FY2026 | $164.8M ($29.8M base and $135M reconciliation, the "spend plan" in the FY2027 budget documents), or $168M ($33M and $135M) | Breaking Defense; New Space Economy [FACT: two sources, base differing by $3.2M] |
| FY2027 request | $86M | Breaking Defense [FACT-SS] |
| FY2027 to FY2031 | $300M requested in all, so about $53.5M a year in FY2028 to FY2031 | Breaking Defense [FACT-SS]; the average [DERIVED] |

The trend: a one-year peak in FY2026 on reconciliation money, then about half
of it requested for FY2027 and about a third of it a year after. The whole
FY2027 Space Force request is $71.1B (search excerpts of ExecutiveBiz and
others). The budget justification books, which carry the line (program element
1206862SF by a search excerpt), are PDFs, not fetched (open questions, item 7).
TacRS buys demonstrations of launch and spacecraft together: tens of millions a
year, one Electron in its first five live missions.

### 3.2 The NRO's Electron missions

Five, all before April 2024 (Wikipedia's list): NROL-151 (2020-01-31), flight
12 with NRO payloads (2020-06-13), NROL-162 (2022-07-13), NROL-199
(2022-08-04) and NROL-123 (2024-03-21) [FACT-SS, Wikipedia]. Wikipedia lists
NROL-162 and NROL-199 as RASR-3 and RASR-4, launches under the NRO's Rapid
Acquisition of a Small Rocket (RASR) model, whose first two flew in 2020 (a
TechCrunch article by search excerpt) [FACT-SS]; NROL-123's contract is not
stated. None in 2025 or 2026 was found (Wikipedia's list and
one search) [FACT-SS]. The NRO's own proliferated satellites fly on Falcon 9
(Starshield, section 4.1): its small-rocket buying is episodic, and its budget
line is classified [UNKNOWN].

### 3.3 HASTE: the customers, the orders and the trend

Nine HASTE flights to date (Wikipedia, read 2026-12-08) [FACT]:

| Date | Payload | Customer |
|---|---|---|
| 2023-06-18 | DYNAMO-A | Dynetics |
| 2024-11-24 | MACH-TB ("First of four sub-Orbital launches for Leidos") | Leidos |
| 2024-12-14 | classified | confidential |
| 2025-09-23 | unknown | unknown |
| 2025-10-01 | unknown | unknown |
| 2025-11-18 | a government primary payload from Johns Hopkins APL ("missile defense applications") | DIU |
| 2026-02-28 | DART AE, Hypersonix's scramjet vehicle | DIU and Hypersonix |
| 2026-04-22 | unknown | unknown |
| 2026-06-11 | unknown | unknown |

Planned (no earlier than 2026): Leidos's second to fourth MACH-TB flights and
"JAKE 4" for an unknown customer. The orders: the MACH-TB block, $190M for 20
over four years (March 2026); Space Systems Command's $266M for 12 suborbital
launches with up to 6 options, which "will primarily support missile defense
efforts requiring frequent flight testing" (July 2026); earlier, a Kratos
contract under MACH-TB 2.0 (April 2025, a Satnews headline by search excerpt)
and Anduril's $30M (`research/rocket_lab/electron/electron_specs.md`). The
trend: 1, 2, 3 and 3 flights a year from 2023 to 2026, "something like 15" in
2027 (Beck), about a quarter of 2027's small dedicated launches (Spice), at a
price a launch rising from $9.5M to $14.8M (section 1.3). MACH-TB's own
budget line was not found [UNKNOWN].

**For A6.** HASTE is suborbital: no rideshare, Falcon 9's or Starship's, can
fly it, so this part of Electron's market does not depend on rideshare at all;
it depends on the defense test budgets, which this pass shows growing in orders
but could not read as budget lines. And a HASTE launch is sold whole, never by
the kilogram.

## 4. Captive capacity

### 4.1 Starlink on Falcon 9 and Starship (document 04, open question 6)

| Period | Starlink missions | Falcon 9 launches | Share | Basis |
|---|---|---|---|---|
| 2024 | 89 | 132 (134 Falcon) | 67.4% | 89: Space.com by search excerpt, and a second outlet with the same count reached only through a search summary; a second fetched source was not found: NASASpaceflight's roundup refused (HTTP 403), and [space-travel.com](https://space-travel.com/spacex-holds-final-launch-on-new-years-eve-after-delay-999/) and [DevX](https://www.devx.com/daily-news/spacex-concludes-2024-with-starlink-launch/) give the 134 but not the 89 [FACT-SS]; 132 and 134: [Wikipedia](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches) ("134 Falcon family vehicle launches (132 Falcon 9 and 2 Falcon Heavy) in 2024") and Spaceflight Now [FACT] |
| 2025 | 123 | 165 | 74.5% | document 04; Wikipedia ("165 Falcon 9 launches in 2025") [FACT] |
| 2026 to 08-22 | 76 | 99 | 76.8% | Le360 (document 04) [FACT-SS] |
| 2026 to 12-07 | at least 81 (the 80th on 2026-09-05, the 81st on 2026-09-19) | 128 | at least 63.3% | [Spaceflight Now, the Starlink tag](https://spaceflightnow.com/tag/starlink/); Wikipedia ("As of December 7 ... 128 Falcon 9") [FACT-SS each]; the share [DERIVED] |

**November 2026, checked:** Wikipedia's Starlink list has the last Falcon 9
Starlink launch of 2026 on 2026-10-31 (Group 15-18, Vandenberg) and, in
November, only Starship's Group 31-2
([Wikipedia](https://en.wikipedia.org/wiki/List_of_Starlink_and_Starshield_launches)),
which with Space.com's report (document 04) makes "no Falcon 9 Starlink launch
in November 2026" [FACT]. The Starlink build moved to Starship: Spaceflight Now
(2026-09-05) reports Falcon 9's Starlink missions shifted to the West Coast
ahead of Starship's Florida debut.

**The 2026 year-end count** is not published (as of 2026-12-08) [UNKNOWN]: at
least 81 Starlink missions in 2026, at least 63.3% of Falcon 9's 128, the
Starlink missions between 09-19 and 10-31 uncounted here; whether Spaceflight
Now's 81 includes Starship's two Starlink flights before September (12 and 13)
is not stated, so Falcon 9's own may be 79 [UNKNOWN].

**How each tally counts Starshield.** Wikipedia keeps Starshield launches in a
table of their own (latest: USSF-380, 2026-11-30, Vandenberg) and notes
Starshield satellites that rode a Starlink mission ("Rideshare satellites: Two
Starshield satellites"; NROL-126's 20 Starlinks "launched together with two
Starshields") without a stated rule; Space.com, Jalopnik, Le360 and Spaceflight
Now state none [UNKNOWN]. The tallies most likely leave the NROL and USSF
Starshield missions out of Starlink [ESTIMATE], which would put SpaceX's own and
its government's share of Falcon 9 above the shares in the table.

**Starship, 2026: all Starlink.** Four flights
([Wikipedia, Starship flight tests](https://en.wikipedia.org/wiki/SpaceX_Starship_flight_tests))
[FACT-SS]: flight 12 (2026-05-22, "20 Starlink simulator satellites & 2
modified Starlink V3"), 13 (2026-07-24, "20 Starlink V3", the first V3
deployment), 14 (2026-09-28, Group 31-1, "deployed all 26 Starlink V3
satellites", "Starship's first orbital mission and first deployment of an
operational payload") and 15 (2026-11-13, Group 31-2, 26 Starlinks; Wikipedia's
Starlink list dates it 14 November). Flight 16, no earlier than 2026-12-16, is
Starlink 31-3. 74 Starlink V3 satellites carried in 2026 (52 deployed in orbit on flights 14 and 15), no customer payload
[DERIVED]. Customers named for later flights: SKY Perfect JSAT's Superbird-9, a
FLEX rover with "1,000 kilograms (2,200 lb) of customer payloads", and
Exolaunch's Starfall; no small-satellite rideshare (document 07, § 1.4).

### 4.2 Kuiper (Amazon Leo) and New Glenn (document 04, open question 7)

| Purchase | Launches | When | Source |
|---|---|---|---|
| Atlas V | 9 | April 2021 ("announced that it had contracted with ULA for nine launches") | [Wikipedia, Project Kuiper](https://en.wikipedia.org/wiki/Project_Kuiper) [FACT] |
| Vulcan 38, Ariane 6 18, New Glenn 12 plus 15 options | 83 | April 2022 | Wikipedia; document 04 [FACT] |
| Falcon 9 | 3 | December 2023 | Wikipedia [FACT] |
| Falcon 9 10 more, New Glenn 12 more | 22 | **disclosed January 2026**, in Amazon's request to the FCC to extend its deadline ("It disclosed that it had purchased 10 additional Falcon 9 and 12 additional New Glenn launches") | Wikipedia [FACT-SS] |
| Ariane 6 | 6 more | 2026-09-10 | document 04 [FACT] |
| Blue Origin | 120 | 2026-12-03 (Amazon's headline; vehicle not named there; not yet in Wikipedia's article) | document 04 [FACT-SS] |

The FCC waived the deadline for half the constellation in June 2026; Amazon Leo
had launched "two prototype satellites and 396 production satellites" (as of
July 2026) (Wikipedia) [FACT-SS]. Document 04's 111 to 123 launches bought
before December, 231 to 243 with it, stand.

**New Glenn** ([Wikipedia](https://en.wikipedia.org/wiki/New_Glenn)) [FACT-SS]:
three flights (2025-01-16, Blue Ring Pathfinder; 2025-11-13, NASA's ESCAPADE;
2026-04-19, AST SpaceMobile's BlueBird 7, a second-stage failure), and a
vehicle "exploded during a static fire test" on 2026-05-28. Its listed manifest,
22 entries to 2033, names two Amazon Leo flights (LN-01, Q1 2027; LN-02, 2027),
NASA's lunar landers, NRO and Space Force national-security missions, Google's
Project Suncatcher (Q1 2029), EnduroSat (2029 and one undated), Eutelsat and
Telesat, but carries 2 of the 27 to 39 New Glenns Amazon bought before December
and none of the 120 Blue Origin launches since, so it is not the whole manifest
and Kuiper's share of it stays [UNKNOWN]; by purchases Amazon is its anchor
[DERIVED]. No small-satellite rideshare service is listed; EnduroSat, a small
satellite maker, is the one small-satellite customer named.

### 4.3 Rocket Lab's own payloads on Neutron (document 04, open question 8)

From the Q3 2026 call (Beck) [FACT-SS, the chief executive on one call]:

- "Neutron's first 16 launches are booked and the next available slots are in
  the 2030s".
- "So -- and also 50% of Neutron is for everybody else and 50% is for us." and
  "So we always have to make sure that we retain enough capacity for our own
  aspirations."; "the long-term view in the long term kind of expectation that
  at least for me, is the 50-50."
- "Iridium's constellation will need replaced at some point. So certainly,
  Neutron is a key enabler for that."

So the investor's "Rocket Lab, at some point, is at least going to be using 50%
of it" (document 04, § 6) is now Rocket Lab's stated long-term aim: an aim, not
a booking. Iridium had no committed next-generation build, need-by about 2035
(`COMM-644`), and the acquisition closed on 2026-12-17
(`COMM-606`); no Neutron launch for Iridium's next fleet is booked or announced
[UNKNOWN].

**For A6, the captive share.** Falcon 9 flew Starlink on two-thirds to
three-quarters of its launches in 2024 to 2026 (Starshield apart), Starship flew
only Starlink in 2026, Amazon buys every Western medium and heavy rocket it can
and anchors New Glenn, and Rocket Lab means to keep half of Neutron for itself.
The big rockets' capacity goes mostly to their owners' constellations, as A6
assumes [FACT for Falcon 9 and Starship; DERIVED for New Glenn; a stated aim for
Neutron].

## 5. The market studies

| Study | Date | What it counts | 2025 | Forecast | Source |
|---|---|---|---|---|---|
| GMI | October 2026 | small launch vehicles' revenue | $367M | $1.16B by 2035, 12.2% a year | document 04, § 7 [FACT-SS] |
| BIS Research | 2026-11-18 | "orbital launch vehicles with a payload capability of up to 2,200 kg", dedicated launches and "missions carrying multiple small payloads" on them; suborbital vehicles and sounding rockets excluded | $471.5M | "$7,053.1 million by 2035", "a CAGR of 29.38% during the forecast period 2026-2035" | [GII's listing of the BIS report](https://www.giiresearch.com/report/bis2187136-small-launch-vehicle-slv-market-global-regional.html) [FACT-SS] |
| Market Intelo | updated 2026-06-11 | dedicated launches of small satellites on every size of rocket (small launchers 42.8%) | $1.8B | $6.4B by 2034, 14.2% a year | document 04, § 7 [FACT-SS] |
| BIS, an earlier edition | not dated | small launch vehicles | not found | $4,624.0M by 2032, 13.34% a year | search excerpts [FACT-SS] |

BIS was seen only as a search excerpt in wave 1; its figures are now read on
GII's listing, which matches the excerpt [FACT-SS, one listing]. BIS's rise is
31.1% a year from 2025's base; its stated 29.38% from 2026 implies a 2026 market
near $694M, 47% above 2025 (the measurement, § 7) [DERIVED].

**Why the scopes differ about fivefold.** The unit counted differs: GMI and BIS
count rockets by their size (BIS up to 2,200 kg, which admits rockets such as
Firefly's Alpha and Isar's Spectrum, near 1,000 kg to a low orbit; document
07, § 3), and Market Intelo counts small satellites' dedicated launches on any
rocket, of which small launchers are 42.8%, about $770M [DERIVED: 0.428 x
$1.8B]. So Market Intelo's 2025 is 4.9 times GMI's and 3.8 times BIS's; BIS's
is 1.28 times GMI's in 2025 and 6.1 times it in 2035 [DERIVED]. Rocket Lab's
Launch Services revenue, $199.0M in FY2025 (the FY2025 10-K, HASTE included),
is 54.2% of GMI's market, 42.2% of BIS's and 11.1% of Market Intelo's
[DERIVED].

**A share that fits the other study.** Document 04 quotes GMI: "Rocket Lab USA
held 42.2% of global market revenue in 2025", which on GMI's $367M is $154.9M,
22% under the filing. On BIS's $471.5M the same 42.2% is $199.0M, Rocket Lab's
FY2025 Launch Services revenue to the $0.1M [DERIVED]. The share fits BIS's
base, not GMI's; whether GMI computed it on another base, or the sentence
belongs to another study, is [UNKNOWN] (GMI's page was not re-read here).

**What the studies say of rideshare.** BIS: "Small launch vehicles face strong
competition from rideshare services offered by larger launch vehicles", which
"may involve longer waiting periods, fixed orbital destinations, and
constraints on deployment sequencing", and dedicated launch "can be attractive
when a customer needs to deploy a satellite into a specific orbital plane,
replace an individual spacecraft, or avoid waiting for a suitable rideshare
opportunity" (GII's listing). GMI: "Rideshare is a structural constraint, not a
uniform substitute" (document 04).

**Erik Kulu's skeptical analysis.** His 2025 paper (IAC 2025, "Small Launchers
2025") exists only as PDFs (the NewSpace Index's copy and the IAF's abstract),
not fetched by rule; no HTML copy was found. By a search excerpt it finds the
dedicated small-launch market well short of the billion-dollar forecasts while
calling claims that no such market exists imprecise [FACT-SS, excerpt]. His
2023 paper has an HTML synopsis
([New Space Economy, 2023-10-18](https://newspaceeconomy.ca/2023/10/18/paper-small-launchers-2023-industry-survey-and-market-analysis-kula-2023.md)):
"over 200 vehicles tracked by NewSpace Index"; "It remains uncertain if there
is sufficient market demand to sustain so many small launch companies"; with
"rideshare launches 3-4 times annually, presenting significant competition";
and "the next few years will determine if small launch is economically
sustainable long-term" [FACT-SS]. His doubt is about many small launch companies
sharing the demand, not about whether a dedicated buyer exists.

The study adopts none of these forecasts (demand is assumed). For scale only:
400 Electron launches a year is $1.7B to $3.5B a year (thesis, Revision 1), more
than GMI's 2035 market and within BIS's [DERIVED, context].

## 6. From lint 1

- **Electron's price basis (lint 1, 1.4).** Every Electron figure here uses
  $8.7M, document 01's measure (9M 2026), bracketed by the 2026 quarters ($7.8M
  to $9.3M); the $8.4M is only the repository's "commonly cited" figure.
- **The backlog's 117 missions (lint 1, catalog item 7).** 101 Electron and
  HASTE and 16 Neutron at 2026-09-30, confirmed on the call ("117 launches");
  in dollars the launch backlog is $1,848.3M, 51.7% of the whole, Neutron's 16
  included (section 1.1).
- **What customers pay for their own orbit (lint 1, 3.5).** Stated masses
  found: StriX and QPS-SAR about 100 kg each (two sources each), StriX's launch
  mass 150 kg by one aggregator, BlackSky's Gen-3 138 kg by one table. At 100 kg
  a dedicated Electron is about 12 times a 2026 rideshare per satellite (about 8 to 15 across masses and rides); "at least about 6 times" is the floor at 200 kg
  (section 2.4).

## Against the wiki and the repository's research

1. **`research/rocket_lab/overview.md`, § 1** ("The center of gravity has
   shifted": Space Systems "~42% of total backlog in Q1 2026 (up from ~26% in Q4
   2025)"): the filings put **launch services** at 41.5% of the backlog at
   2026-03-31 and 25.7% at 2025-12-31; space systems held 58.5% and 74.3%
   (section 1.1). The labels are swapped. Reported here, not edited.
2. **Document 04, § 6** ("No statement was found that Neutron will launch
   Iridium's next fleet or a Rocket Lab constellation"; the investor's 50%
   "[UNKNOWN]"): Beck's Q3 2026 words settle the direction and the number as an
   aim, 50% of Neutron for Rocket Lab, Neutron "a key enabler" for Iridium's
   replacement; still no booking (section 4.3).
3. **Document 04, § 7 and the catalog's market line** ("customers already pay
   at least about 6 times rideshare"): about 12 times at the stated 100 kg
   (section 2.4); the 6 is a floor, as lint 1 said.
4. **Document 04, § 7** (GMI's 42.2% share): the share fits BIS's base exactly,
   not GMI's (section 5).
5. **Document 04, § 7** ("Earlier quarters were not collected"): the year-ends
   2023 to 2025 and the 2026 quarters, section 1.1.
6. **Document 04, § 6** (Kuiper's 10 Falcon 9 and 12 New Glenn, "date not
   stated"): disclosed in January 2026, in Amazon's request to the FCC
   (section 4.2).
7. **Document 07, "Against the wiki", item 10** (SpaceNexus's $9.2M for H1
   2026 against document 01's $8.7M): the Q2 2026 10-Q's six-month figure is
   $9.2M; the two cover different periods and both stand (section 1.3).
8. **Document 04, § 6** (no Falcon 9 Starlink launch in November 2026, by a
   search excerpt): confirmed by Wikipedia's Starlink list; November's one
   Starlink launch was Starship's (section 4.1).
9. **Agreements, no conflict:** the catalog's glossary on Synspective (20 more
   for 2028 to 2031, 47 in all); document 04's Victus Haze ("TacRS 4") and the
   $28M for two Miras; document 01's flown series.

## Sources

Fetched and quoted (as of the date given, read 2026-12-08):

- Rocket Lab's filings, rendered by boardroomalpha: [FY2023 10-K](https://www.boardroomalpha.com/sec/rklb-10-k-2024-02-28-0000950170-24-022160); [FY2024 10-K](https://www.boardroomalpha.com/sec/rklb-10-k-2025-02-27-0001628280-25-008724); [FY2025 10-K](https://www.boardroomalpha.com/sec/rklb-10-k-2026-02-26-0001819994-26-000013); [Q1 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-05-07-0001819994-26-000028); [Q2 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-08-10-0001819994-26-000062); [Q3 2026 10-Q](https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074)
- [Rocket Lab's Q4 2022 results release, 8-K exhibit 99.1 (sec.gov)](https://www.sec.gov/Archives/edgar/data/1819994/000095017023005103/rklb-ex99_1.htm) (no backlog in it)
- [Rocket Lab's Q3 2026 earnings call, 2026-11-09 (Mitrade's transcript page, dated 2026-11-10)](https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110)
- [Orbit Alpha, 2026-11-27: is Rocket Lab raising Electron's prices?](https://www.orbitalpha.cloud/articles/is-rocket-lab-raising-electron-prices)
- [Rocket Lab, 2026-02-26: four more BlackSky launches (Finviz mirror)](https://finviz.com/news/324253/rocket-lab-secures-latest-multi-launch-contract-with-blacksky-for-4x-dedicated-electron-missions)
- [Rocket Lab, 2026-07-30: three more iQPS launches (Finviz mirror)](https://finviz.com/news/375110/rocket-lab-wins-three-additional-satellite-launches-from-iqps)
- [The Defense Post, 2026-07-29: the $266M Space Force suborbital launch contract](https://thedefensepost.com/2026/07/29/rocket-lab-us-launch-contract/)
- [Breaking Defense, 2026-07-13: Victus Haze and TacRS's budget](https://breakingdefense.com/2026/07/space-tag-jackal-puma-spacecraft-to-chase-each-other-victus-haze-demo/)
- [New Space Economy, 2026-03-29: responsive launch and the Victus missions](https://newspaceeconomy.ca/2026/03/29/responsive-launch-and-the-space-forces-on-demand-requirement-victus-diem-and-what-comes-next/?amp=1)
- [New Space Economy, 2023-10-18: synopsis of Kulu's 2023 small launchers paper](https://newspaceeconomy.ca/2023/10/18/paper-small-launchers-2023-industry-survey-and-market-analysis-kula-2023.md)
- [iQPS: its project page](https://i-qps.net/en/project)
- [Satnews, 2020-04-14: Synspective's first Electron](https://satnews.com/2020/04/14/rocket-lab-to-launch-synspectives-strix-a-sar-satellite/); [Satnews, 2024-06-17: Synspective's ten-launch agreement](https://satnews.com/2024/06/17/synspective-signs-mla-with-rocket-lab/)
- [space-travel.com, 2025-10-14: the 21-mission Synspective campaign](https://space-travel.com/rocket-lab-begins-21-mission-campaign-for-synspective-with-successful-electron-launch-999/)
- [AIAA, 2025-12-15: RAISE-4 on Electron](https://aiaa.org/2025/12/15/rocket-lab-launches-jaxa-tech-demo-satellite-atop-an-electron-rocket/)
- [GII Research: BIS's small launch vehicle market report, 2026-11-18](https://www.giiresearch.com/report/bis2187136-small-launch-vehicle-slv-market-global-regional.html)
- [Spaceflight Now: the Starlink tag](https://spaceflightnow.com/tag/starlink/)
- [space-travel.com, 2024-12-30: SpaceX's final 2024 launch](https://space-travel.com/spacex-holds-final-launch-on-new-years-eve-after-delay-999/); [DevX, 2025-01-13: SpaceX concludes 2024](https://www.devx.com/daily-news/spacex-concludes-2024-with-starlink-launch/)
- Wikipedia: [List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches); [List of Starlink and Starshield launches](https://en.wikipedia.org/wiki/List_of_Starlink_and_Starshield_launches); [List of Falcon 9 and Falcon Heavy launches](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches); [SpaceX Starship flight tests](https://en.wikipedia.org/wiki/SpaceX_Starship_flight_tests); [Project Kuiper](https://en.wikipedia.org/wiki/Project_Kuiper); [New Glenn](https://en.wikipedia.org/wiki/New_Glenn); [Synspective](https://en.wikipedia.org/wiki/Synspective)

Cited from a search engine's excerpt only (not fetched):

- Synspective's 20-launch contract, 2026-09-30 (Rocket Lab via GlobeNewswire, quoted by search; [CompositesWorld](https://www.compositesworld.com/news/rocket-lab-secures-20-launch-commercial-contract-for-all-composite-electron) refused fetches in wave 1)
- The $190M MACH-TB HASTE block: [Space.com](https://www.space.com/space-exploration/launches-spacecraft/rocket-lab-scores-usd190-million-launch-deal-to-test-hypersonic-tech-for-us-military); [Barchart (Rocket Lab's release)](https://www.barchart.com/story/news/828663/rocket-lab-secures-190m-contract-for-20x-haste-launches-cements-hypersonics-leadership-with-department-of-war-partnership)
- Kratos's HASTE contract, April 2025: [Satnews](https://satnews.com/2025/04/23/rocket-lab-awarded-new-haste-launch-contract-for-the-dod-by-kratos/)
- Victus Haze's 16 h 42 min: [Barchart (Rocket Lab's release)](https://www.barchart.com/story/news/2591595/rocket-lab-shatters-responsive-space-record-launches-u-s-space-force-victus-haze-mission-in-16-hours-42-minutes); [DefenseScoop](https://defensescoop.com/2026/06/23/space-force-victus-haze-launch-rocket-lab/)
- TacRS's line 1206862SF and the FY2027 Space Force request: [HigherGov](https://www.highergov.com/budget/tactically-responsive-space-863e6fd) (HTTP 500 on fetch); [ExecutiveBiz](https://www.executivebiz.com/articles/space-force-fy27-next-gen-opir-ews-ssa-budget)
- The NRO's RASR: [TechCrunch](https://techcrunch.com/?p=2350907)
- JAXA's move from Epsilon-S: [Spaceflight Now](https://spaceflightnow.com/?p=71600); [Space.com](https://www.space.com/space-exploration/launches-spacecraft/rocket-lab-launch-japanese-technology-demonstrating-satellite-raise-and-shine)
- Satellite masses and orbits: [WMO OSCAR, StriX-2](https://space.oscar.wmo.int/satellites/view/strix_2); [KeepTrack, the StriX bus](https://keeptrack.space/satellites/buses/strix); [eoPortal, QPS-SAR](https://www.eoportal.org/satellite-missions/qps-sar); [Synspective's StriX page](https://synspective.com/satellite/satellite-strix) (HTTP 403 on fetch)
- 2024's 89 Starlink missions: [Space.com](https://www.space.com/space-exploration/launches-spacecraft/spacexs-big-year-heres-every-new-record-and-feat-elon-musks-space-company-achieved-in-2024); [NASASpaceflight's roundup](https://www.nasaspaceflight.com/2025/01/spacex-roundup-2024/) (HTTP 403 on fetch)
- The FY2023 10-K's 41% within 12 months: [sec.gov](https://www.sec.gov/Archives/edgar/data/1819994/000095017024022160/rklb-20231231.htm)
- The 2022 backlog: [Payload](https://payloadspace.com/rocket-lab-projects-busy-next-12-months/); [Insider Monkey, the Q4 2022 call](https://www.insidermonkey.com/blog/rocket-lab-usa-inc-nasdaqrklb-q4-2022-earnings-call-transcript-1127233)
- BIS's earlier edition: [BCC Research](https://bccresearch.com/partners/bis-market-research/global-small-launch-vehicle-market.html)
- Kulu's 2025 paper (PDFs, never fetched): the NewSpace Index's copy and the [IAF's abstract page](https://iafastro.directory/iac/paper/id/95182/abstract-pdf/IAC-25%2CD2%2C1%2C7%2Cx95182.brief.pdf)

Tried and refused (no number taken from them): GlobeNewswire (HTTP 403);
Barchart's mirror of the $266M release (empty); GovConWire (HTTP 403);
Synspective's site (HTTP 403); HigherGov (HTTP 500); NASASpaceflight (HTTP
403); Wikipedia's "List of Starship flight tests" and "List of Falcon 9 and
Falcon Heavy launches (2020 to 2024)" titles (HTTP 404).

The wiki and the repository (by path): `research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`
(§ 6, § 7, open questions); `research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md` (whole);
`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md` (open questions, item 8, and
its Sources' URLs); lint 1's report, kept locally (1.4, § 3 item 5, § 4 item 7);
`research/rocket_lab/overview.md` (§ 1, hit lines); `research/rocket_lab/neutron/neutron_specs.md`
("Manifest"); `research/rocket_lab/electron/electron_specs.md` (§ 7, hit lines);
`research/rocket_lab/iridium_acquisition.md` and `research/SOURCE_INDEX.md`
(`COMM-606`, `COMM-607`, `COMM-644`, hit lines).

## Open questions and uncertainties

1. **The backlog's make-up by kind of customer** is not published in any
   quarter; only the named orders are (section 1.2). Not collected: the 2022
   segment split and the quarters of 2022 to 2025 other than the year-ends
   (each 10-Q's MD&A on boardroomalpha holds them).
2. **Electron's new price.** No list price. Q3's arithmetic rests on three
   readings: "more than" or "nearly" $1B; whether Beck's 18 HASTE are the $266M
   award (12 firm and 6 options, while the backlog excludes unexercised
   options); and whether the 8 other launches are orbital Electrons. The
   FY2026 10-K (about February 2027) and Q4's revenue per launch will show
   whether flown prices rise.
3. **2024's 89 Starlink missions:** no second fetched source (NASASpaceflight
   refused; two fetched pages carry the 134 but not the 89).
4. **2026's Starlink count:** the year-end count is unpublished; the missions
   from 09-19 to 10-31 are uncounted here; whether Spaceflight Now's 81
   includes Starship's flights is not stated; no tally states its Starshield rule.
5. **Kuiper and New Glenn:** the vehicle in the 120-launch Blue Origin contract;
   New Glenn's whole manifest, so Kuiper's share of it.
6. **Iridium's next fleet on Neutron:** an aim (Beck), no booking or date.
7. **Defense budget lines:** TacRS's FY2027 figure has one source (Breaking
   Defense); the Space Force's justification books are PDFs; MACH-TB's line was not found, and
   the RSLP award's period of performance runs through 2028 by Air & Space Forces and Stripes (03 § 2.1); the NRO's
   small-launch budget is classified.
8. **Victus Sol's launcher:** Firefly by its award, Falcon 9 by New Space
   Economy's appendix.
9. **Operators' own reasons** for Kinéis, ESA, NASA and KAIST were not found;
   BlackSky's come from Rocket Lab's release; Beck's LTAN statement on
   Synspective reached this pass only as an excerpt.
10. **Satellite masses** are the operators' classes and aggregators' figures
    (100 kg, 150 kg at launch for StriX by one), not launch contracts'.
11. **GMI's 42.2% share** fits BIS's base: which study it belongs to needs
    GMI's page re-read.
12. **Kulu's 2025 paper:** PDF only; its figures were not read.
13. **Searches:** 17 search calls by this document's count, 24 in all,
    against a cap of about 20; the searching stopped there. Not searched: Kinéis's, ESA's, NASA's and KAIST's reasons; a second
    fetched source for 2024's 89; HASTE's price in the Q4 2025 call; BlackSky's
    Gen-3 mass from a second source; the NRO's RASR follow-on; MACH-TB's budget
    line; Kratos's MACH-TB 2.0 value; the CFO's 2026-11-22 interview in full.

## Terms

- **Launch backlog**: the launch services part of Rocket Lab's backlog, in
  dollars (Electron, HASTE and Neutron), and in missions as the call counts it.
- **Revenue per launch as flown, price as signed**: Rocket Lab's measure,
  averaging the launches flown in a period at prices signed earlier; a price a
  launch from a contract's value over its launches, at signing.
- **TacRS, Victus Nox, Haze, Sol, Surgo, Salo, Diem**: the Space Force's
  Tactically Responsive Space program and its demonstrations.
- **Reconciliation funding**: money added by a budget reconciliation law, here
  most of TacRS's FY2026 total.
- **RSLP**: Space Systems Command's Rocket Systems Launch Program, which awarded
  the $266M suborbital contract.
- **MACH-TB**: the Multi-Service Advanced Capability Hypersonic Test Bed, the
  defense program behind most HASTE flights (Leidos, Kratos).
- **RASR**: the NRO's Rapid Acquisition of a Small Rocket, its model for buying
  Electron launches.
- **NROL, USSF missions**: the NRO's and the Space Force's numbered launches;
  Starshield satellites fly on them.
- **DIU, Hypersonix, DART AE, Dynetics, Leidos, Kratos**: the Defense
  Innovation Unit; an Australian hypersonics firm and its scramjet vehicle;
  three defense contractors flying or buying HASTE.
- **StriX, QPS-SAR, Gen-3**: Synspective's and iQPS's radar satellites (about
  100 kg); BlackSky's third-generation imaging satellite.
- **Drifting orbit**: a mid-inclination plane (35 to 45 degrees here) whose
  orientation turns over time, unlike an SSO's.
- **Pioneer, Puma, Jackal**: Rocket Lab's spacecraft and True Anomaly's, the
  two Victus Haze vehicles.
- **RAISE-4, Epsilon-S**: JAXA's technology demonstration satellite; JAXA's
  small solid rocket, whose second-stage motor problems moved RAISE-4 to Electron.
- **Celeste, NeonSat, Aspera, LOXSAT**: ESA's navigation pathfinders; KAIST's
  Earth observation satellites; a NASA astrophysics smallsat; Eta Space's
  cryogenic fluid demonstration.
- **BIS Research, GMI, Market Intelo, GII**: market research firms; GII resells
  BIS's report and lists its summary.
- **Project Suncatcher, EnduroSat, Superbird-9, FLEX**: Google's planned
  orbital computing mission on New Glenn; a small-satellite maker with New
  Glenn launches; SKY Perfect JSAT's satellite on Starship; a lunar rover with
  customer payloads.
