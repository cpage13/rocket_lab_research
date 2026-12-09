# Wave 1 synthesis: Electron taken to its limits

Corrected 2026-12-08, lint 1 fix 5: the licensed allowance (at most about 132 a year today, 141 once LC-4 flies); the H1 2026 build count beside the stated pace; A5 2.2 to 4.3; the 300 kg a likely maximum [ESTIMATE]; "at least about 6 times"; 1.7 to 22 times; the four pairs' wording; the nut's HASTE-cost sensitivity; items 6 and 17 of § 10.

Corrected 2026-12-08, lint 2 fix d1: wave 2's supersessions recorded under the title; the licences (128, 137, 164), the factory's build pace, engines, the CFO's nut, dedicated buyers' multiple, the rideshare benchmark's reports and tags, the $12M note and the Settled-by-wave-2 notes of § 10.

Superseded in part by wave 2, 2026-12-08 (lint 2): the licensed ceiling (128 today, 137, 164: `research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`, § 1.6); the build pace (22.7 a year on the filings: `research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md`, § 7); engines (about 230 to 240 a year: 08 § 4.1); the CFO's nut (a gross-margin remark; operating costs by allocation rule: 05 § 1.2 to 1.3); what dedicated buyers pay (about 12 times at 100 kg: `research/rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md`, § 2.4); rideshare to LEO (Bandwagon $6,000/kg in 2025: `research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md`, § 2.2); the freeze's reports (five). S2 (`research/rocket_lab/electron/scale/synthesis/wave_2_synthesis.md`) holds the current values.


Status: reviewed (linted twice and validated before the move into the repository, 2026-12-08); complete, sections 1 to 10. Written 2026-12-08, the wave 1
synthesis. Its measurement: `research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.py`,
writing `research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.txt` (run
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`; 29 checks, 0 failed; a second
run writes the same bytes); proposed catalog number M6.

**Conventions.** Tags as in the wiki: [FACT], [FACT-SS], [DERIVED],
[ESTIMATE], [UNKNOWN]; "the investor's to set" marks a value the study leaves
to him (launches a year and when each rate is reached, the learning rate, the floor, the margin or
price held). Money is US dollars, $M a launch unless stated. "The measures" are
Rocket Lab's own revenue per launch and cost per launch (its MD&A); "the
measures' margin" is their spread over revenue (43.7% in 9M 2026), which leaves
out R&D and SG&A and so is not the charter's full-cost margin; Rocket Lab's
reported "gross profit" is quoted under that name. Documents are cited by path
from the repo root, the study's and the repository's other research alike.
M1 to M5 are the wave's measurements as `research/LIBRARY.md` numbers them (its Electron At Scale section), under
`research/rocket_lab/electron/scale/measurements/`; "the tier arithmetic" is this synthesis's measurement,
its sections numbered as in its `.txt`.

## 1. Bottom line

**Red flag, on the price Electron is set against (toward the market leg).** The benchmark the
hypothesis is stated against is closing, not cheapening: rideshare to SSO is
$7,000/kg in 2026 with $7,500 reported for 2027, five reports say SpaceX
stopped taking Transporter and Bandwagon bookings for dates past late 2028, and
Starship has no rideshare price (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`,
Summary, § 1, § 5). At the modeled cadences (the 2030s) no published rideshare
price exists, so the comparison is with today's price, not with
a price Electron will meet.

**The answer has changed in part: the cost leg holds within the investor's
order of magnitude, the price-per-kilogram leg does not, and the market leg
strengthens.** On Rocket Lab's measures Electron costs $4.9M a launch and earns
$8.7M at about 24 a year today (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`,
Key figures). Across the four readings Electron's own record allows of how much
of that cost is fixed and how fast the rest learns (M4), a full rocket after 5
to 10 years at each rate, at the reference floor, costs $2.4M to $3.4M at 100 a
year (central $3.1M to $3.3M, against the earlier analysis's $2.5M to $2.7M)
and $1.8M to $3.2M at 200 to 400 a year (central $2.3M to $3.0M, 1.6 to 3 times
the earlier analysis's $1.0M to $1.5M, which only every input at its best
reaches: $1.46M at 400 a year after 10 years). To the same orbit (200 kg to a
500 km SSO), with today's 43.7% margin held, the central price comes to about
$21,000 to $27,000/kg at 200 to 400 a year, 2.9 to 3.8 times Transporter's 2026
$7,000/kg (2.2 to 4.1 across the four readings, 1.85 at the best corner);
parity needs a $1.4M price, which at today's margin no reading reaches at any
horizon (the $1.0M floor alone prices at 1.27 times rideshare, 1.46 with the
pool at 400 a year) and which even at zero margin only the best corner reaches,
after about 11.5 years at 400 a year; with the price held at $8.7M, scale turns into margin
instead (the measures' margin from 43.7% to about 61 to 80%) (tier arithmetic,
§ 9 here). So "basically where Falcon is right now on rideshare" does not hold
per kilogram to the same orbit; what holds is a cost within the investor's
order of magnitude, two real forces that Electron's record cannot yet separate
(and a 2026 cost that held flat), no hard wall, and a dedicated market that
rideshare's closing and the big rockets' captive capacity strengthen. The
best-case path the evidence leans toward is pricing power at a halving cost,
not per-kilogram parity.

## 2. Confirmed enablers

What the research shows is workable, each with its key number and source.

1. **Amortization is Rocket Lab's own lever, and it has worked.** Cost per
   launch on the measure fell from $7.5M (2022) to $7.0M, $5.7M and $4.8M
   (2025) as launches rose from 9 to 21; the filings call absorbing labor and
   overhead by production rate the "most critical cost reduction initiative",
   and the CFO credits "fixed cost absorption"
   (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 1, § 2;
   `research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 2.3).
2. **Electron makes money on the measures today**: $8.7M revenue and $4.9M
   cost a launch, 43.7%, in 9M 2026; Rocket Lab's reported segment gross profit
   is 41.0% of revenue (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`,
   Key figures, § 3).
3. **Pads are cheap capital.** LC-2 cost about $20M as a whole site;
   Rocket Lab's launch site assets total $26.9M before depreciation; a
   $20M pad over 10 years at 50 a year is about $40,000 a launch
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 2.4;
   `research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 2). The investor's
   "if you do another pad, it's insignificant" holds for the capital.
4. **At most 128 launches a year are licensed at Electron's sites today (LC-1 120 under its consents, LC-2 8 by the FY2025 10-K), 137 once LC-4 flies (Kodiak's 9) and 164 if Kodiak's 36 is approved [DERIVED], each an upper bound: Wallops' and Kodiak's allowances are site-wide and shared, and if Wallops' 6 liquid-fuelled launches a year bind LC-2, 126 and 135 (08 § 1.2, § 1.6). No cap was found that new pads cannot lift.** 100 a year fits inside LC-1's licence
   alone (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`,
   § 1.2, § 2.5).
5. **The Alaska pad is real**: Launch Complex 4 at Kodiak, two pads, the first
   due in January 2027, first flight (HASTE) in 2027
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 2.1).
6. **SSO payload holds at about 200 kg from any pad.** Mahia already flies SSO
   directly; the orbit gives up about 60 m/s of the Earth's spin from every
   latitude, and a high-latitude pad adds about 1 kg
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 4.4,
   § 4.5; M3).
7. **The factory has room**: designed for 52 a year (§ 8 (d) here;
   `research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 2.5), it built 24 in 2025 and 17 in the nine months to 2026-09-30, a 22.7-a-year pace, 44% to 46% of its design; the stated 'every 11 to 13 days' and '1 every 8 work days' (28 to 33 a year) are line rates the filings have not yet shown, and the FY2026 10-K settles it (05 § 7; 08 § 3.1).
8. **Raw materials are not the floor**: $26,990 to $175,714 a launch, 0.6% to 5.4% of today's variable (propellant $2,240 to $27,140, cells $1,914 to $18,028; `research/rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md`, § 1.5).
9. **The reliability is proven**: 101 flights, 97 successes (96.0%), HASTE
   included; 92 and 88 orbital only
   (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 1).
10. **Rutherford production has scaled tenfold**: 100 engines by July 2019,
    the 1,000th in May 2026, primary parts printed in about 24 hours
    (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 2.1).
11. **The big rockets fly their owners' constellations.** Starlink took 74.5%
    of Falcon 9's launches in 2025 and 76.8% in 2026 to August 22; Kuiper
    bought 111 to 123 launches before December 2026, then 120 more from Blue
    Origin; Falcon 9 is winding down for commercial customers
    (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 2, § 6).
12. **Customers already pay for their own orbit**: Synspective and iQPS flew 11
    of 2026's 19 orbital Electrons, one satellite each, at about $8.4M to
    $8.7M, where 200 kg on a 2026 Transporter costs $1.4M
    (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 7).
13. **A tug cannot reach what Electron sells**: 500 m/s buys 3.8 degrees of
    inclination, and one hour of SSO local time takes 140 to 289 days of drift;
    tugs ride rideshare, which is closing
    (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 3; M5).
14. **Demand evidence is rising** (demand itself is assumed): a record backlog
    of 117 launches at 2026-09-30, 101 of them Electron and HASTE; 54 launches
    signed in Q3 2026; the CFO expects price rises across Electron and HASTE
    (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 4;
    `research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 7).

## 3. Candidate walls and blockers

**No hard wall was found.** Every barrier below is soft (economics,
engineering, regulation or a decision); the one hard fact, the SSO payload
penalty from the Earth's spin, is already inside today's 200 kg.

**The thesis's load-bearing assumptions:**

1. **A1, learning: RISK, soft.** The analogues give 5 to 15% a doubling,
   central 10% (fighters at 135 to 554 units: 9 to 15%); no measured rocket,
   engine or missile slope was fetchable
   (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 1.2, § 1.5). Electron's
   own record reads 15 to 25% at a $14M to $24M pool, 10 to 14% at $30M and
   none at $40M (M4): it cannot separate learning from amortization. The cost
   held at $4.9M in 9M 2026 against $4.8M in 2025, and FY2025 leans on an
   implied Q4 of about $3.4M
   (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, Summary): the
   "flattening near today's volume" A1 names as a falsifier is neither
   established nor excluded. At risk, not falsified; the central sits on A1's
   10% line. The FY2026 10-K (about February 2027) and a measured slope
   settle it.
2. **A2, the floor: UNRESOLVED, leaning RISK, soft.** Two readings at 1,300 kg:
   $1.0M to $2.0M (missiles, Falcon 9's booster) and $2.3M to $4.0M (Falcon 9's
   upper stage) (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 3.3).
   Today's whole variable cost ($3.2M to $4.3M) rules out reading 2's top as a
   floor for any pool of about $22M or more, and at their own volumes both
   readings sit near 10 to 20% curves through Electron's own cost (§ 8 (a)
   here). A2's falsifier (a floor "well above about $2.5M") holds only on
   reading 2's middle and top ($3.0M to $4.0M), which put the cost at 400 a
   year after 10 years at $3.25M to $4.25M (tier arithmetic § 4; $4.38M with
   the high at-scale pool, § 7): the "no"
   world. Soft: an estimate on analogues, which Electron's own build cost
   would settle.
3. **A3, amortization: NOT A WALL, with a soft RISK on "negligible".** The
   pool inside cost of revenue is $14M to $40M a year today (§ 8 (b) here); it
   grows with sites, standing crews and factory lines to about $60M to $150M
   at 200 to 400 a year
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 3.5,
   § 3.6). Its share falls from $0.58M to $1.67M a launch today to $0.30M to
   $0.75M at 200 a year and $0.15M to $0.38M at 400 (tier arithmetic § 2):
   amortization works (it takes $0.33M to $1.42M off today's cost at 400 a
   year, tier arithmetic § 7), but the pool is 10 to 75% of a $1.0M to $1.5M
   target, not negligible. A3's falsifier ("most of today's fixed cost scales
   with launches") is not met; the semi-variable part (a crew per site, a
   factory step past 52 a year) is real and bounded.
4. **A4, payload from the best pad: NOT A WALL.** About 200 kg to a 500 km SSO
   from Mahia already; the best pad adds about 1 kg; the orbit's share is a
   hard fact of physics, already inside the 200 kg
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 4.4,
   § 4.5). The comparison's basis changes (§ 8 (e) here): the 300 kg is likely
   a maximum to a 180 km perigee orbit; a working 500 km LEO takes about 270 to
   282 kg.
5. **A5, the comparison: WALL, soft, for parity; RISK, soft, for "about
   twice".** The bound that holds at any horizon: at today's margin parity
   needs a $0.79M cost, below every floor's low end, so no reading and no
   number of years reaches it; the $1.0M floor alone prices at 1.27 times 2026
   rideshare, and with the $60M pool at 400 a year the limit is 1.46 times
   (tier arithmetic § 6). Rideshare to SSO is $7,000/kg in 2026, not $6,500
   (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 1). To the same
   orbit with today's margin held, Electron is 2.9 to 4.2 times it in the
   central case at 100 to 400 a year, 2.2 to 4.3 across the four readings, and
   1.85 at the best corner (tier arithmetic § 5, § 7). At zero margin, within
   10 years at 400 a year, the best corner's $1.46M misses 2026's $1.4M and
   meets 2027's reported $1.5M (after 9.0 years); it meets 2026's after about
   11.5 years, so the zero-margin parity is a matter of horizon, while the
   today's-margin bound is not (tier arithmetic § 6). A5's falsifier ("more than about
   twice at every cadence") holds everywhere within the 10-year window but at
   400 a year after 10 years on the fastest learning and a low floor (past the
   window, the $24M, 15% pair on the $1.0M floor would cross twice after about
   24 years at 400 a year [DERIVED: 3.9 x 0.85^d = 1.33, d = 6.6 doublings,
   about 9,800 built]). Soft: a cost estimate and a margin
   choice, not physics.
6. **A6, a lasting market: RISK, soft, leaning NOT A WALL.** For it: rideshare
   bookings reported closed past late 2028, Falcon 9 winding down for
   commercial customers, Starlink at 75 to 77% of Falcon 9, Kuiper buying
   every Western rocket, and customers paying about 12 times a 2026 rideshare at their stated 100 kg (about 8 to 15 across masses and rides; 6 the floor at 200 kg) (09 § 2.4) for their
   own orbit (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 1, § 2,
   § 6, § 7). Against it: rideshare plus a tug costs 1.7 to 22 times less where
   a tug reaches (one historical price list); Ceres-1 sells 300 kg to SSO for
   $4.5M; a January 2026 market analysis called dedicated small launch "a niche
   luxury service"; and Starship rideshare, unpriced, could undercut both from
   2028 (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 3, § 4, § 5).
   The falsifier holds on price where a tug reaches and fails on capacity to
   spare; Starship rideshare is the open threat.
7. **A7, the cadence can be built: RISK, soft.** Licences, not pads, bind:
   at most 137 a year across Electron's sites once LC-4 flies (128 today), so 200 to 400 a year needs LC-1's
   allowance raised or more licensed sites, about 4 to 8 pads at 50 to 60 a pad
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 2.5).
   The factory was built for 52 a year, and going past it "needs more real
   estate and a bigger factory" (the CEO, same section). Engines would go from about 240 a year (2025's 24 rockets; about 230 at 2026's pace, 08 § 4.1) to 1,000 at 100 a year and 2,000 to
   4,000 at 200 to 400 [DERIVED: ten a rocket]; the supply chain was not
   researched [UNKNOWN]. No hard cap was found; each step is a licensing or
   capital decision.

**Other candidate barriers:**

8. **The closing benchmark (the red flag): UNRESOLVED.** No rideshare price is
   published past late 2028 (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`,
   § 1, § 5). It changes what the comparison means, not whether Electron works.
9. **The 2026 flat cost: UNRESOLVED** (A1 above).
10. **The full-cost margin: UNRESOLVED; the operating-cost allocation is the
    investor's to set.** The measures' 43.7% leaves out R&D and SG&A, which
    Rocket Lab does not allocate (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`,
    § 2). On the one reading found (the CFO's nut), today's full-cost margin is
    about -8% to +10%, rising to about 27 to 39% at 100 to 400 a year with the
    measures' margin held (tier arithmetic § 8; one sentence, low confidence).
11. **Demand at 200 to 400 a year: UNRESOLVED, assumed by the investor.** For
    scale, 400 a year is $3.5B a year at today's $8.7M and $1.7B to $1.8B at
    the central margin-held price ($4.1M to $4.5M), against a 2025 market the
    studies size at $0.37B to $1.8B
    (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 7). Not a wall:
    an assumption the evidence sizes.
12. **Competing small launchers: RISK, soft.** Firefly Alpha at $24,000 to
    $28,000/kg and Ceres-1 at $15,000/kg to SSO, both flying; the European
    entrants mostly not yet in orbit (Isar once)
    (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 4).
13. **Reuse: NOT A WALL.** Paused since May 2025; the study's Electron is
    expendable, and its cost plan is rate and absorption
    (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 6).
14. **Per-launch costs at shared ranges (range fees, insurance): UNRESOLVED**
    [UNKNOWN] (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`,
    § 3.5). At high cadence they sit on top of the hardware floor.

## 4. Biggest unresolved numbers

The most load-bearing and least certain figures, most load-bearing first.

1. **How much of today's $4.9M is fixed** (the pool inside cost of revenue,
   $14M to $40M a year). *Why it matters:* it trades with the learning rate
   along M4's frontier, and the frontier spans $1.56M to $2.71M a launch at 400
   a year after 10 years (tier arithmetic § 4, floor $1.0M); it also sets which
   force does the work (amortization is 10% of the fall on the $14M reading and
   65% on the $40M one, tier arithmetic § 7). *What resolves it:* more points
   for M4 (Rocket Lab's measures for 2020 and 2021 in the FY2022 and FY2023
   10-Ks; the quarterly measures of 2023 and 2024), vehicles built by year, the
   cause of Q4 2025's implied $3.4M, any split of cost of revenue by element,
   and, after this wave, the FY2026 10-K (about February 2027) on whether 2026
   flattened.
2. **The forward learning rate** (5 to 20% a doubling; the investor's to set).
   *Why:* on the central reading it is the larger force, 61% of the fall at 400
   a year (tier arithmetic § 7), and across the four pairs (which move the
   pool too) the cost at 400 a year runs from $1.75M (the floor binding;
   Wright's law alone gives $1.56M) to $2.71M. *What resolves it:* a measured
   slope for engines, launch vehicles or missiles at hundreds to thousands of
   units; every candidate found is a PDF (NASA, RAND, DTIC, the defense
   cost-estimating literature), outside the no-download rule
   (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, open question 2), so it
   needs the investor's go on PDFs, or HTML copies.
3. **The hardware floor** (reading 1 against reading 2). *Why:* reading 2's
   middle ($3.0M) puts the cost at 400 a year at $3.25M or more whatever the
   learning (tier arithmetic § 4). *What resolves it:* Electron's or
   Rutherford's build cost, the stage dry masses (the user's guide, a PDF; the
   first stage's 950 kg is a fan's estimate), and the test and
   quality-assurance share (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`,
   open questions 1, 4, 5, 7).
4. **What replaces rideshare after 2028.** *Why:* it is the comparison's
   benchmark at every modeled cadence, and it is [UNKNOWN]. *What resolves
   it:* SpaceX's own statements, Starship's rideshare plans, dispensers and
   prices, aggregators' prices on chartered Falcon 9s (Exolaunch, SEOPS), and
   Bandwagon's price (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`,
   open questions 1 to 3).
5. **The pool at scale** ($60M to $150M a year). *Why:* $0.15M to $0.75M a
   launch against a $1.0M to $1.5M target. *What resolves it:* the cost of a
   factory line and of a site (LC-4, GHOST), what sets LC-1's 120 a year,
   Wallops' 52-a-year assessment, Kodiak's request for 36
   (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, open
   questions 2 to 5, 7).
6. **Electron's share of R&D and SG&A** (the investor's to set). *Why:* the
   measures' 43.7% may sit on a full-cost margin near zero today (tier
   arithmetic § 8). *What resolves it:* the CFO's "covers the nut" remark in
   full context (Q1 2026 call), and any segment operating-cost estimate.
7. **The payload to a working LEO orbit** (270 to 300 kg). *Why:* it moves
   the LEO price per kilogram by 6 to 10% (tier arithmetic § 7). *What
   resolves it:* the user's guide's performance curves (a PDF).

## 5. Strawman conclusion

**The most credible answer on the current evidence: yes on the cost's order of
magnitude, no on per-kilogram parity with rideshare, and a market leg that
leans yes.** The ranges below are the tier arithmetic's (§ 9 here); every value
marked "set" is the investor's to set, and the central reading is the
documents' central (document 02's 10%), not a choice made for him.

- **Cost.** From $4.9M today, a full Electron costs about $2.4M to $3.4M a
  launch at 100 a year and $1.8M to $3.2M at 200 to 400 a year, after 5 to 10
  years at that rate (set: the timing; assumed reached in 2027), across the
  four readings of the record (set: the learning rate, 5 to 20%), at the
  reference floor $1.5M (set: the floor, $1.0M to $4.0M) and the at-scale pool
  $100M a year [ESTIMATE]. Central: $3.1M to $3.3M and $2.3M to $3.0M. The
  earlier analysis is right in order of magnitude and sits at the optimistic
  end.
- **Price, margin held** (set: the pricing setting). Central $4.1M to $5.9M a
  launch: $21,000 to $29,000/kg to a 500 km SSO, 2.9 to 4.2 times 2026
  rideshare; $14,600 to $21,700/kg to a 500 km LEO, against which no rideshare
  price is published.
- **Price held.** $8.7M and $43,500/kg to SSO at every cadence (6.2 times
  rideshare); the measures' margin rises from 43.7% to about 62 to 73% in the
  central case (61 to 80% across the readings).
- **The best-case route.** 400 a year reached early and held for a decade;
  learning toward 20% (the small-pool reading of Electron's own record);
  hardware toward reading 1's low end ($1.0M); a pool near $60M a year from
  few, high-capacity pads (LC-1's two under its 120-a-year licence, Kodiak's
  two, more licensed sites). That gives a cost of about $1.46M, the earlier
  analysis's top end, and a margin-held price of $2.59M: $12,926/kg to SSO,
  1.85 times 2026 rideshare (tier arithmetic § 7). It hinges on four things:
  the learning rate past today's 100 rockets, which the record cannot yet
  show; which floor reading holds; licensing 4 to 8 pads; and buyers once
  rideshare is gone (demand assumed). Even there, parity per kilogram is out
  of reach at today's margin at any horizon (1.46 times at the limit), and at
  zero margin it takes about 11.5 years at 400 a year (tier arithmetic § 6).
- **The path the evidence leans toward.** Electron as the dedicated launcher
  that sells orbit and schedule as rideshare closes, with Rocket Lab keeping
  or raising its price while the cost falls by about half, so its margin rises
  (the investor's second dial, "does it increase its margin?"). Customers
  already pay about 12 times a 2026 rideshare at their stated 100 kg (about 8 to 15 across masses and rides; 6 the floor at 200 kg) (09 § 2.4) for their own orbit; the CFO expects
  prices to rise. A price per kilogram near rideshare's is the wrong comparison
  for that product, and the evidence does not support it as a destination.

Against the study's tests: the "yes" tests hold on the cost's order of
magnitude and on a lasting market, and fail on the price per kilogram within
reach of rideshare (except the best corner, within about 2 times). Of the "no"
tests, the floor or learning holds the cost about 1.6 to 3 times above the
earlier analysis's $1.0M to $1.5M in the central case (above it, not "far
above" by the investor's order-of-magnitude test); rideshare plus a tug serves
the orbits a tug reaches for much less, but rides a product that is closing;
and no hard limit caps the cadence.

## 6. Recommended next wave

Prioritized; each a question with the reason it is next.

1. **What does Electron's own record say about its fixed share and its
   learning, with every point the filings hold?** Rocket Lab's measures for
   2020 and 2021 and the quarterly measures of 2023 and 2024, vehicles built
   by year, the cause of Q4 2025's implied $3.4M, any split of cost of revenue
   by element; then M4 rerun on them. *Why next:* it is the most load-bearing
   number (§ 4, item 1), it is A1's falsifier, and the filings are fetchable
   (boardroomalpha and sec.gov R pages, below). Name what the FY2026 10-K will
   need to show.
2. **What learning slope do expendable rocket hardware, engines and missiles
   show at hundreds to thousands of units, and what does an Electron cost to
   build?** Measured slopes (NASA cost-estimating tables, RAND, DTIC, the
   defense cost-estimating papers), Rutherford's unit cost, stage dry masses,
   the test share. *Why next:* A1 and A2 are the cost's widest uncertainty.
   It needs the investor's go on fetching PDFs (the no-download rule), or the
   research finds HTML copies only.
3. **What will a small satellite pay to reach SSO and a mid-inclination LEO in
   2029 to 2035?** Starship's rideshare plans, dispensers and prices;
   SpaceX's own statements on Transporter and Bandwagon; aggregators' prices
   on chartered Falcon 9s; Bandwagon's price; Chinese and European small
   launchers' prices. *Why next:* the red flag: the benchmark at the modeled
   cadences is [UNKNOWN].
4. **What would licensing and building 200 to 400 a year take?** What sets
   LC-1's 120 and whether it can rise; Wallops' 52-a-year assessment; Kodiak's
   36; LC-4's, GHOST's and a factory line's cost; Rocket Lab on Electron
   beyond 52 a year. *Why next:* A7 and the pool at scale (A3).
5. **Can the supply chain feed 1,000 to 4,000 Rutherfords a year?** Printing
   capacity, battery cells, composites, Rocket Lab's statements. *Why next:*
   A7's half that wave 1 did not research.
6. **What share of operating costs does Electron carry?** The CFO's nut in
   full context; any segment operating-cost estimate. *Why next:* the
   full-cost margin, which the investor sets on its range.
7. **Evidence of a lasting dedicated market after 2028** (evidence only;
   demand is assumed): the backlog's make-up over time, new Electron prices,
   operators that buy one plane at a time, defense responsive-launch budgets.
   *Why next:* A6's open half (Starship rideshare).

**Sites that refused automated fetches in wave 1, and what served instead**,
for the next charges to carry:

| Refused or not fetchable | What served |
|---|---|
| `investors.rocketlabcorp.com` (HTTP 403; documents 01, 03, 04) | the release on sec.gov as 8-K exhibit 99.1; TechNews (`finance.technews.tw`); Finviz |
| sec.gov 10-Q and 10-K main documents (read only to Note 5 or 6) | `boardroomalpha.com`, which renders a filing's full text; sec.gov R pages (R24, R58, R59, R76); `data.sec.gov` submissions |
| `rocketlabcorp.com` news and launch pages | search excerpts; `space-travel.com` and Finviz mirror Rocket Lab releases; `exterrajsc.com` (GHOST) |
| the Electron user's guide 7.0 and 8.0 (PDFs, not fetched by rule) | ReadKong's HTML copy of v6.5 (`readkong.com`), whose charts are images |
| `spacex.com/rideshare` (JavaScript only) | Tech Times, New Space Economy and MEXC quote the price list |
| `advanced-television.com` (HTTP 403) | search excerpts only |
| `space.com` (HTTP 403) | search excerpts; Jalopnik, Spaceflight Now, Le360 for counts |
| `spacenews.com` (HTTP 429) | quoted through the repository's research |
| `geekwire.com`, `asdnews.com`, `compositesworld.com` (HTTP 403) | Virginia Business; Exterra |
| `metal-am.com` (refused) | search excerpts; 3D Printing Industry; the repository's manufacturing study |
| `nationalacademies.org` (refused twice); NBER (timed out) | none; Bongers 2017 on `pmc.ncbi.nlm.nih.gov` for the NBER work |
| `news.bloomberglaw.com`, `scmp.com` (not fetched) | Orbit Alpha and Fortune cite Bloomberg; a search excerpt for SCMP |
| PDFs on NASA's server, DTIC, conference archives; Kulu's IAC 2025 paper | none (the no-download rule) |

Earnings-call transcripts served from Motley Fool (`fool.com`) and Mitrade
(`mitrade.com`); Wikipedia served throughout.

## 7. Proposed thesis revision (Revision 1)

Proposed only; the thesis is not edited here.

- **Keep the two forces, restated.** Amortization is Rocket Lab's own lever
  ("fixed cost absorption"), and learning at 5 to 20% a doubling is plausible;
  but Electron's record cannot yet separate them (M4), and its cost held flat
  in 9M 2026.
- **Restate the comparison.** "Where Falcon is right now on rideshare" is
  $7,000/kg to SSO in 2026 (not $6,500), $7,500 reported for 2027, and closed
  past late 2028 (reported); at the modeled cadences the benchmark is
  [UNKNOWN].
- **Restate the comparison's basis: per kilogram to the same orbit.** SSO is
  the like-for-like: 200 kg to a 500 km SSO against Transporter. The 300 kg is
  likely a maximum to a low orbit [ESTIMATE]; a working 500 km LEO takes about 270 to 282 kg, and
  no LEO rideshare price is published.
- **Revise the cost belief** from "about $2.5M at 100 a year and $1M to $1.5M
  at 200 to 400" to "about $2.4M to $3.4M and $1.8M to $3.2M (central $3.1M to
  $3.3M and $2.3M to $3.0M) after 5 to 10 years at each rate": the earlier
  analysis's figures are the optimistic end, within the investor's order of
  magnitude.
- **Revise the price belief.** With today's margin held, about 3 to 4 times
  rideshare per kilogram to SSO in the central case, within about 2 times only
  at the best corner; parity never at today's margin (1.46 times at the
  limit), and at zero margin only at the best corner after about 11.5 years at
  400 a year: "basically where Falcon is" does not hold.
- **Lead with the margin dial.** Scale turns into margin (price held: the
  measures' margin from 43.7% to about 61 to 80%) far more readily than into
  per-kilogram parity.
- **A3:** amortization works, but the pool is semi-variable: it grows with
  sites, crews and factory lines to about $60M to $150M at 200 to 400 a year,
  $0.15M to $0.75M a launch: small, not negligible, against a $1M to $1.5M
  target.
- **A4:** holds at about 200 kg to a 500 km SSO from any pad; new pads buy
  cadence, schedule and orbits, not payload.
- **A7:** licences, not pads, bind (at most 128 a year today, 137 once LC-4 flies); 200 to 400 a
  year needs 4 to 8 pads at more licensed sites and a factory past 52 a year;
  Alaska's LC-4 is being built.
- **A6:** strengthened by rideshare's closing and captive capacity; the open
  threat is Starship rideshare after 2028.
- **New: the full-cost margin.** The measures' 43.7% leaves out R&D and SG&A;
  on the one reading found, today's full-cost margin may be near zero and
  rises steeply with cadence; Electron's share of operating costs is the
  investor's to set.
- **New: demand's scale.** 400 a year is $1.7B to $3.5B a year of Electron
  revenue against a 2025 market sized at $0.37B to $1.8B (demand assumed, not
  forecast).

**Each topic's current answer, a line each, for the catalog's topic lines:**

- **Economics (`research/rocket_lab/electron/scale/economics/`):** Electron earns $8.7M and costs $4.9M a launch
  on Rocket Lab's measures (43.7%; reported segment gross profit 41.0%); cost
  fell from $7.5M (2022) with launches and held flat in 9M 2026; R&D and SG&A
  sit outside.
- **The cost curve (`research/rocket_lab/electron/scale/cost_curve/`):** learning 5 to 20% a doubling, central
  10%, which the record trades against the fixed pool (M4); the floor's two
  readings are points at their own volumes, not asymptotes; cost at 200 to 400
  a year about $1.8M to $3.2M, central $2.3M to $3.0M.
- **Pads and orbits (`research/rocket_lab/electron/scale/pads_and_orbits/`):** licences, not pads, bind (at most 128 a year today, 137 once LC-4 flies); the pool grows to about $60M to $150M a year at scale, $0.15M to
  $0.75M a launch; the best pad adds about 1 kg: 200 kg to a 500 km SSO, about
  270 to 282 kg to a 500 km LEO.
- **The market (`research/rocket_lab/electron/scale/market/`):** rideshare to SSO is $7,000/kg (2026), rising and
  closing past late 2028; to the same orbit at today's margin Electron at scale
  is about 2 to 4 times it (central about 3); customers already pay about 6
  times rideshare for their own orbit.

## 8. Reconciled conflicts

### (a) The floor's two readings

Both sides (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 3.3, Key
figures): reading 1, missiles and Falcon 9's booster, about $750 to $1,400 a
kilogram of hardware, $1.0M to $2.0M at Electron's estimated 1,300 kg dry;
reading 2, Falcon 9's upper stage, $1,800 to $3,100/kg, $2.3M to $4.0M (its top rests on a $12M with no primary source; on the sourced points, $1,800 to $2,560/kg and $2.3M to $3.3M: 06 § 2.2).
Document 02 does not rank them, and its caveats lean to reading 2.

What this synthesis adds [DERIVED on ESTIMATE; tier arithmetic § 4, § 9]:

1. **Today's cost bounds reading 2 from above.** Electron's whole variable
   cost today is $4.9M less the pool's share: $3.23M on a $40M pool to $4.32M
   on $14M. A floor above that is contradicted (the rocket already costs less),
   so reading 2's top ($4.0M) is ruled out for any pool of about $22M a year
   or more (4.9 - 22/24 = 3.98) and survives only on the smallest pool. Its
   middle ($3.0M) sits only $0.2M to $1.3M under today's variable: as a floor
   it would mean Electron's learning is nearly spent now.
2. **The two readings are points at different volumes, not two floors.** The
   upper stage's $7M to $9M (2026) is its cost at about 710 built (710 Falcon 9
   flights by 2026-12-07, `research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`,
   § 1.3): $1,795 to $2,308/kg. Every pair's curve through Electron's own cost
   passes through that band at 710 built (5 to 15% inside it, 20% just below,
   $1,767/kg). JASSM-ER's $867 to $1,388/kg is at 3,360 built; at 3,360 built
   only the 15 and 20% curves reach that band, and 10% sits at $1,646/kg. So
   reading 2 shows where Electron's curve passes at 700 rockets, not where it
   flattens, and reading 1 shows where a faster curve would sit at missile
   volumes. At 4,100 built (400 a year for 10 years) the floor question
   reduces to the learning rate: a variable of about $2.1M at 10%, $1.6M at
   15%, $1.3M at 20% (tier arithmetic § 3).
3. **The caveats stand**: missile figures are prices with margin (they
   overstate cost); cost grows more slowly than mass (a light rocket costs
   more a kilogram); the variable holds per-launch operations as well as
   hardware; the dry mass is an estimate (1,000 to 1,500 kg).

**What stands:** reading 2's upper half is ruled out by today's cost; reading 1
and reading 2's low edge stay as the investor's range, $1.0M to $2.3M, with
$3.0M the pessimistic edge. The tier arithmetic's reference floor is reading
1's middle, $1.5M, and its § 4 crosses every floor with every pair.

### (b) The fixed pool

Four figures (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`,
§ 3.2, § 3.3, § 3.6): document 03's fit, $14M to $24M a year, the intercept of
a line through segment cost of revenue (FY2020 to FY2025), which it calls a
floor on the pool, since absorption loads factory overhead into each
vehicle's cost (the slope); its reading of the CFO, about $110M ($110M to
$122M) a year, the Electron business's whole fixed costs with operating costs
included, perhaps with a target margin; the earlier analysis's $40M,
unsourced; and the pool's growth with sites, standing crews and factory lines,
to about $60M to $150M a year at 200 to 400 a year.

Reconciled:

- **The $110M is a different reading of the remark.** Wave 2 reads the remark in full context as a gross-margin statement, 24 HASTE launches a year for target gross margins, not a size for operating costs (05 § 1.2); operating costs come from an allocation rule the investor sets, $51M to $136M a year today (05 § 1.3).
- **The $40M fits Electron's record, with no learning.** Spread over each
  year's launches it leaves a flat variable cost: 7.5 - 40/9 = $3.06M
  (FY2022), 7.0 - 40/10 = $3.00M (FY2023), 5.7 - 40/16 = $3.20M (FY2024),
  4.8 - 40/21 = $2.90M (FY2025), 4.9 - 40/24 = $3.23M (9M 2026). With 9M 2026,
  M4's least-squares best lies at the grid's $40M edge; on the full years, at
  $30M (`research/rocket_lab/electron/scale/measurements/electron_learning_fit_12_08.txt`, blocks A and B).
- **So the pool inside the measure today is $14M (document 03's lowest line)
  to $40M (the pure-amortization reading)**, and which one stands trades with
  the learning rate (§ 8 (c)).
- **At scale** the tier arithmetic takes document 03's $60M, $100M and $150M,
  held flat from 200 to 400 a year as document 03's own table does, and at 100
  a year interpolates from today's pool at 52 a year (the factory's and pads'
  stated capacity, document 03, § 2.5). A side effect of that rule: at 100 a
  year the pool's share ($0.42M to $0.59M) can sit below its share at 200 a
  year ($0.50M).

**What stands:** $14M to $40M a year today inside the measure; $60M to $150M at scale; operating costs by allocation rule (05 § 1.3).

### (c) The learning rate

Both sides: document 02's 5 to 15% a doubling, central 10%, on analogues
(`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 1.5); M4's fit of
Electron's own record, 19 to 25% on FY2022 to FY2025 and 15 to 20% with 9M 2026
at a $14M to $24M pool, 10 to 14% at $30M, none at $40M.

Reconciled:

1. M4 measures the record's whole fall net of a fixed pool: absorption the
   intercept misses, mix (HASTE, kick stages) and the early doublings (from
   about 28 to 88 built), where learning runs fastest (document 02, § 1.4).
   Its 15 to 25% is an upper bracket on forward learning.
2. M4's frontier passes through document 02's central: at $30M with 9M 2026
   it reads 9.9%, and on the full years the grid's least-squares best (M4's
   words: "the grid's best, not a measured pool") sits at $30M. Document
   02's 10% is consistent with the record, not contradicted by it.
3. Past learning rates predict future ones poorly (document 02, § 1.4).

**What stands:** the documents' central is 10% on a $30M pool; the close
alternative is 15% on $24M, where document 03's highest line, M4 and document
02's ceiling meet; the range is 5 to 20%, and the choice is the investor's. It
moves the cost at 400 a year after 10 years from $1.75M (20%, the floor
binding; Wright's law alone gives $1.56M) through $1.88M
(15%) and $2.33M (10%) to $2.71M (5%) at the reference floor (tier arithmetic
§ 3).

### (d) The production pace

Both sides: document 01, "1 every 8 work days" (the Q3 2026 call, November
2026), 52 x 5 / 8 = 32.5 a year before holidays
(`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 4); document 02,
"every 11 to 13 days" (the Q4 2025 call, 2026-02-26), 365/13 to 365/11 = 28 to
33 a year (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 2.2).

Reconciled: one rate, about 28 to 33 a year, said in working days and in
calendar days nine months apart; no conflict. The earlier analysis's reading
of 8 calendar days (365/8 = 46 a year) overstates it by about 40%. The filings show 24 built in 2025 and 22.7 a year in 2026's nine months, 44% to 46% of 52 (05 § 7; 08 § 3.1): the stated rate is a line rate at a moment; the FY2026 10-K settles it.

### (e) The payload basis for a price per kilogram

Both sides (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`,
§ 4.1, § 4.2, § 4.4): 200 kg to a circular 500 km SSO [FACT]; the 300 kg "to
lower orbits", most likely the maximum, to an orbit with a 180 km perigee at 39
degrees due east from Mahia [ESTIMATE], which the earlier analysis divided by
as if it were a working orbit.

Reconciled with M3's figures [DERIVED on ESTIMATE]: a circular 500 km orbit at
39 degrees due east from Mahia takes 270 to 282 kg (200 + 0.163 x 428.8 = 270;
200 + 0.192 x 428.8 = 282; 428.8 m/s is the speed a direct SSO needs beyond
that orbit at Mahia, and 0.163 and 0.192 kg per m/s are M3's two exchange
ratios). A 45 degree plane costs about 31 m/s more, about 5 to 6 kg
(360.6 x (1 - cos 45 / cos 39.26) = 31 m/s).

**What stands:** 200 kg for SSO, the like-for-like comparison with
Transporter; 270 to 282 kg for a working LEO, compared with no rideshare price
(none is published); the 300 kg only if the user's guide shows its orbit is a
working one.

### (f) The rideshare benchmark

The three figures (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 1):
$7,000/kg in 2026 [FACT: two publishers of SpaceX's list]; $7,500/kg for 2027
[FACT: two publishers of SpaceX's list; medium confidence] (07); bookings closed for dates past late
2028 [FACT: five reports, three fetched; no SpaceX statement] (07). They do not conflict: they
are three dates on one product that is getting dearer and closing.

**What stands:** $7,000/kg is the thesis's "right now" and the price the comparison
uses, with $7,500 beside it (tier arithmetic § 5); the benchmark at the
modeled cadences (2031 to 2036) is [UNKNOWN]; the 2019 to 2026 rise (4.9% a year nominal; about 1% a year in 2026 dollars) is not projected onto a product that may not exist.

## 9. The tier arithmetic

Measurement: `research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.py`, writing
`research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.txt` beside it (run
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`; standard library only; 29
checks, 0 failed, among them today's $4.9M from every pair, M2's doublings and
its $3.2M figures, M3's LEO payloads and M5's per-kilogram figures for the
earlier analysis's prices; a second run writes the same bytes).

**The model.** Per launch, in a year at cadence R after Y years at that rate:
cost = pool(R) / R + max(V0 x ((100 + R x Y) / 100) ^ log2(1 - L), floor),
with 100 the count built at the end of 2026, L the learning rate a doubling, P0
today's pool inside cost of revenue and V0 = 4.9 - P0 / 24, so every reading
returns today's $4.9M at 24 a year. The pool is P0 up to 52 a year; document
03's at-scale pool ($60M, $100M or $150M, central $100M) at 200 and 400 a year;
at 100 a year, linear between them (this synthesis's rule). Margin held: price
= cost / (1 - 0.437); price held: $8.7M. Per kilogram: the price over the
payload of a full rocket. "After Y years" counts from the start of 2027 at the
full rate: the timing is the investor's to set, and a ramp builds fewer
rockets by a given year and learns less.

**Inputs, each with its source and tag:**

| Input | Value | Source and tag |
|---|---|---|
| today's cost, revenue per launch | $4.9M, $8.7M (9M 2026) | Rocket Lab's measures [FACT] (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, Key figures) |
| today's margin on the measures | 43.7% | (8.7 - 4.9) / 8.7 [DERIVED] (same, § 3); Rocket Lab's reported segment gross profit, 41.0% |
| today's cadence | 24 a year | 18 x 12 / 9 [DERIVED] (same) |
| rockets built, end of 2026 | 100 | M2's base [DERIVED] (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 6) |
| pool today P0 and learning L | four pairs on M4's frontier | [DERIVED] (M4); L is the investor's to set |
| the knee | 52 a year | the CEO [FACT-SS] (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 2.5) |
| pool at 200 to 400 a year | $60M / $100M / $150M | [ESTIMATE] (same, § 3.6) |
| the floor under the variable | $1.0M to $4.0M; reference $1.5M | [ESTIMATE] (`research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`, § 3.3); the investor's to set |
| payload, 500 km SSO | 200 kg | [FACT] (`research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, § 4.1) |
| payload, 500 km LEO | 270 to 282 kg | [DERIVED on ESTIMATE] (§ 8 (e) here) |
| rideshare to SSO | $7,000/kg (2026); $7,500/kg (2027) | [FACT]; [FACT-SS] (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 1) |
| rideshare to LEO | Bandwagon $300,000 for 50 kg ($6,000/kg) in 2025; 2026 disputed; above 50 kg [UNKNOWN] | [FACT] (`research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md`, § 2.2) |
| the pricing setting | margin held or price held | the investor's to set |

The four pairs, each reproducing today's $4.9M; the first three also reproduce
M4's reading at their pools (FY2022 to 9M 2026), and the fourth pairs M4's
pure-amortization pool with document 02's analogue low:

| Pair (P0, L) | P0/24 | V0 | M4 at this pool |
|---|---|---|---|
| $14M, 20% | $0.58M | $4.32M | 20.1% |
| $24M, 15% | $1.00M | $3.90M | 14.6% |
| $30M, 10% (the central) | $1.25M | $3.65M | 9.9% |
| $40M, 5% | $1.67M | $3.23M | -1.7% (5% is document 02's analogue low) |

**A worked cell: the central pair at 400 a year after 10 years.** Built: 100 +
400 x 10 = 4,100, log2(41) = 5.358 doublings. V0 = 4.9 - 30/24 = 3.65. Wright:
3.65 x 0.9^5.358 = 3.65 x 0.5686 = $2.075M, above the $1.5M floor, so it sets
the variable. Pool share: 100/400 = $0.25M. Cost: 0.25 + 2.075 = $2.33M.
Margin held: 2.33 / (1 - 0.4368) = $4.13M a launch; to SSO, 4.13M / 200 kg =
$20,646/kg, 2.95 times $7,000. Price held: the measures' margin is
(8.7 - 2.33) / 8.7 = 73.3%.

**The central pair by cadence** (reference floor $1.5M, pool $100M at scale):

| Cadence, after | Cost | Price, margin held | $/kg SSO (x 2026 rideshare) | Margin, price held |
|---|---|---|---|---|
| 24 a year, today | $4.90M | $8.70M | $43,500 (6.21) | 43.7% |
| 24 a year, 10 y | $4.28M | $7.60M | $38,000 (5.43) | 50.8% |
| 100 a year, 5 y | $3.31M | $5.87M | $29,356 (4.19) | 62.0% |
| 100 a year, 10 y | $3.06M | $5.44M | $27,184 (3.88) | 64.8% |
| 200 a year, 5 y | $3.04M | $5.39M | $26,944 (3.85) | 65.1% |
| 200 a year, 10 y | $2.80M | $4.97M | $24,838 (3.55) | 67.8% |
| 400 a year, 5 y | $2.55M | $4.52M | $22,618 (3.23) | 70.7% |
| 400 a year, 10 y | $2.33M | $4.13M | $20,646 (2.95) | 73.3% |

At 24 a year, 5 years out: $4.49M. To a 500 km LEO (270 to 282 kg) the
margin-held central falls from $30,801 to $32,219/kg today to $14,618 to
$15,291/kg at 400 a year after 10 years; rideshare to LEO was $6,000/kg on Bandwagon in 2025 (07 § 2.2), and a whole Falcon 9 lists $4,229/kg to LEO and $5,692/kg to SSO
(`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, § 2). With the price
held, the price per kilogram stays at $43,500 to SSO (6.21 times) at every
cadence.

**The four pairs after 10 years** (reference floor, pool $100M at scale):

| Pair | 100 a year | 400 a year | 400 a year, $/kg SSO (x) |
|---|---|---|---|
| $14M, 20% | $2.41M | $1.75M (floor binds) | $15,536 (2.22) |
| $24M, 15% | $2.71M | $1.88M | $16,714 (2.39) |
| $30M, 10% | $3.06M | $2.33M | $20,646 (2.95) |
| $40M, 5% | $3.30M | $2.71M | $24,026 (3.43) |

**The floor crossed with the pairs**, 400 a year after 10 years, cost a launch
($M; "w": Wright's law sets the variable; "f": the floor binds; "ruled out":
the floor sits above the pair's whole variable cost today; the .txt holds the
same table at 100, 200 and 400 a year after 5 and 10 years):

| Floor | $14M, 20% | $24M, 15% | $30M, 10% | $40M, 5% |
|---|---|---|---|---|
| $1.0M | 1.56 w | 1.88 w | 2.33 w | 2.71 w |
| $1.5M | 1.75 f | 1.88 w | 2.33 w | 2.71 w |
| $2.0M | 2.25 f | 2.25 f | 2.33 w | 2.71 w |
| $2.3M | 2.55 f | 2.55 f | 2.55 f | 2.71 w |
| $3.0M | 3.25 f | 3.25 f | 3.25 f | 3.25 f |
| $4.0M | 4.25 f | ruled out | ruled out | ruled out |

**The corners and the parity lines** (tier arithmetic § 6, § 7):

| Case at 400 a year, 10 y | Cost | Price, margin held | $/kg SSO (x) |
|---|---|---|---|
| best: $14M, 20%, floor $1.0M, pool $60M | $1.46M | $2.59M | $12,926 (1.85) |
| worst on reading 2's middle: $40M, 5%, floor $3.0M, pool $150M | $3.38M | $5.99M | $29,962 (4.28) |
| worst on reading 2's top: $14M, 20%, floor $4.0M, pool $150M | $4.38M | $7.77M | $38,839 (5.55) |

At 100 a year after 10 years the best corner is $2.28M ($20,276/kg, 2.90).
Parity per kilogram with 2026 rideshare to SSO needs a $1.40M price: a $0.79M
cost at today's margin, or $1.40M at zero margin; within twice needs a $2.80M
price, a $1.58M cost at today's margin. Against 2027's reported price: $0.84M
or $1.50M. The horizon (tier arithmetic § 6): at today's margin no number of
years reaches parity, since the $1.0M floor alone prices at $8,878/kg (1.27
times) and the limit with the $60M pool at 400 a year is $1.15M, $10,209/kg
(1.46 times); at zero margin the best corner meets 2027's price at 3,699
built (9.0 years at 400 a year) and 2026's at 4,698 built (11.5 years).

**Amortization against learning**: the fall from $4.9M to 400 a year after 10
years, floor $1.0M (tier arithmetic § 7):

| Pair | Pool part | Learning part | Cost after | Amortization's share |
|---|---|---|---|---|
| $14M, 20% | $0.33M | $3.01M | $1.56M | 10% |
| $24M, 15% | $0.75M | $2.27M | $1.88M | 25% |
| $30M, 10% | $1.00M | $1.57M | $2.33M | 39% |
| $40M, 5% | $1.42M | $0.78M | $2.71M | 65% |

The investor's first force does more the larger today's fixed share, his
second the faster the curve; the record allows any point between, so it
cannot say which force carries the fall.

**What a full-cost margin needs** (tier arithmetic § 8; the investor's to set).
Rocket Lab's measures leave out R&D and SG&A, which no filing allocates to
Electron (`research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`, § 2); a
full-cost margin needs Electron's share of them. Electron's share of R&D and SG&A has no filing basis and is the investor's rule (05 § 1.3): $51M to $136M a year today ($2.14M to $5.66M a launch); today's full-cost margin -21.4% to +19.1% (R3, the middle rule, +7.7%); 19% to 59% at 100 a year and 36% to 72% at 400. Wave 1 sized it from the CFO's nut, a reading 05 § 1.2 retires.

**Sensitivities** (tier arithmetic § 7): the at-scale pool at $60M or $150M
moves the central cost at 400 a year after 10 years to $2.23M or $2.45M;
Rocket Lab's segment 41.0% in place of 43.7% lowers every margin-held price by
4.6%; Rocket Lab's 300 kg headline lowers the LEO price per kilogram by 6 to
10%; the year's average runs 1 to 3% above its last rocket; anchoring today's
cost at 100 built (it was measured at about 88) leaves every variable 2 to 4%
high.

**The earlier analysis beside it** (unverified; never a source):

| Its tier | Its cost | The central pair | The four readings |
|---|---|---|---|
| about 100 a year | $2.5M to $2.7M | $3.06M to $3.31M | $2.41M to $3.43M |
| 200 to 400 a year | $1.0M to $1.5M | $2.33M to $3.04M | $1.75M to $3.21M |

Its 100-a-year tier is within 13 to 32% of the central; its 200-to-400 tier is
the optimistic end (the central is 1.6 to 3.0 times it, and only the best
corner, $1.46M, reaches its top). Its price per kilogram compared a LEO figure
with an SSO price: on one orbit its $2.49M is $12,450/kg to SSO, 1.78 times
2026 rideshare, not 1.28 (M5).

**Rocket Lab's measures, and what a full-cost margin needs beyond them.**
Every row above is on the filings' basis: the measures' cost per launch (the
vehicles flown plus the period's costs, `research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`,
§ 2) and the measures' margin. A full-cost view adds the operating-cost line
above, which the investor sets.

## 10. For lint 1

Every contradiction between the documents, and with the repository's research,
that the documents name or this synthesis found, with both places.

**Between the wave's documents**

1. **The production pace**: `research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md`
   § 4 ("1 every 8 work days") against
   `research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md` § 2.2 ("every 11 to 13
   days"); reconciled in § 8 (d) as one rate (about 28 to 33 a year); the lint
   aligns the wording.
2. **The 101st flight's date**: document 01 § 1 (flight 101 on 2026-11-27,
   the launch log) against document 02 § 2.2 and Key figures (the 22nd of
   2026 on 26 November, Satnews); document 01 notes that Rocket Lab dates
   launches by a local date. The lint picks one convention.
3. **The Q3 2026 call's date**: document 01 (2026-11-09) against
   `research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md`, Key
   figures and § 2.1 (2026-11-10, the transcript page's date). One date, the
   call's.
4. **Electron's price basis**: `research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`
   § 3 and § 4 use $8.4M ("commonly cited",
   `research/rocket_lab/electron/electron_specs.md` § 7) for its $42,000/kg
   and the tug ratios, against document 01's measure, $8.7M (9M 2026), and
   segment $8.96M; the ratios scale by 8.7/8.4 = 1.036.
5. **The nut and the slope**: document 03 § 3.3 values a HASTE launch's
   contribution with § 3.2's slope ($4.4M to $4.9M a launch, "the cost of one
   more launch"), while § 3.2's own caveat and M4's variable ($3.2M to $4.3M)
   say the slope holds absorbed overhead; the nut's $110M to $122M moves with
   it. The lint states that sensitivity.
6. **The nut's scope** (found here): document 03's Summary item 4 and its
   Key figures row set "about $110M ... operating costs included" beside the pool
   inside cost of revenue; $110M/24 = $4.58M cannot sit inside the $4.9M
   measure, so the two scopes are kept apart (§ 8 (b)).
7. **Reading 2's top** (found here): document 02 § 3.3's floor of up to $4.0M
   sits above Electron's whole variable cost today ($3.2M to $4.3M, document
   01's $4.9M less the pool) for any pool of about $22M or more (§ 8 (a)).
8. **M4's best fit** (found here): the catalog's M4 row reports the $14M to
   $24M readings but not that, with 9M 2026, the least-squares best lies at the
   grid's $40M edge with no learning
   (`research/rocket_lab/electron/scale/measurements/electron_learning_fit_12_08.txt`, block B): the
   record's pure-amortization reading.
9. **The LEO payload**: the catalog's glossary ("Electron ... about 300 kg to
   LEO") against document 03 § 4.2 (likely a 180 km perigee maximum) and § 8
   (e) here (270 to 282 kg to a working 500 km LEO).
10. **Rocket Lab's launch revenue**: document 04 § 7 derives about $155M for
    2025 from GMI's 42.2% share, against document 01's FY2025 Launch Services
    revenue of $199.0M: a study's scope against the filing's, a 22% gap to
    note. Settled by wave 2: 09 § 5.
11. **The launch log's count**: document 01 § 1 (101 flights, 92 orbital, 88
    successes) against the log's own introduction as read (93 and 89;
    document 01, open question 6). Settled by wave 2: 05 § 6.
12. **Rutherfords flown**: document 02 § 2.1 marks "369 flown by April 2024"
    doubtful; at least 42 Electrons had flown by then (document 01 § 1), ten
    engines each. The lint drops or corrects it. Settled by wave 2: 06 § 3.
13. **Falcon 9 upper stages**: document 02 § 1.3 and § 3.3 ("about 170 in
    2025", an analyst) against document 04 § 6 (165 Falcon 9 launches in
    2025): built against flown, not a contradiction; noted.
14. **LC-2's flights**: document 03 § 1.1 (about 13 from LC-2, by 101 - 88)
    against the nine HASTE flights, which fly from Virginia (document 03
    § 1.1): about four orbital flights from LC-2, for the lint to check
    against the log. Settled by wave 2: 05 § 6.

**Against the thesis and the earlier analysis**

15. **The rideshare price**: the thesis's A5 ("about $6,500 a kilogram today")
    against document 04 § 1 ($7,000 in 2026); for Revision 1.
16. **The earlier analysis's 1.28 times rideshare** (a LEO figure against an
    SSO price) against 1.78 on one orbit (document 04, the section on the
    earlier analysis, item 2; M5).
17. **The earlier analysis's other figures**: its Tier 3's $0.9M low end follows from
    neither of its own rates (its $1.3M top only at 20% and 400 a year)
    (document 02 § 6; M2); its
    $8.0M price is unsourced and its "~44%" is the measures' spread (document
    01 § 3); the affordable-mass missiles weigh about 200 kg, not 1,300
    (document 02 § 4.2); it paraphrases the Bessemer memo (document 02 § 4.1).

**Against the repository's research** (named by the documents; not edited)

18. `research/SOURCE_INDEX.md` `NTR-011` (a Q4 2026 first flight) and
    `NTR-008` ($50M to $55M) against document 01 § 5 (no earlier than 2027;
    $70M base price on several contracts).
19. `research/valuation/rklb_baseline_financials.md` § 6 (2023 about 9
    orbital and 2 HASTE; 2025 about 20 and 4) against document 01's open
    questions (9 and 1; 18 and 3, from the 10-Ks and the launch log).
20. `research/rocket_lab/electron/electron_specs.md` § 8 (working toward a
    first reflight) against document 01 § 6 (reuse paused since May 2025);
    its § 5 site list lacks LC-4 (document 03 § 6).
21. `research/rocket_lab/neutron/neutron_payload_vs_orbit.md` § 2.2 and
    `research/rocket_lab/neutron/sso_from_virginia_feasibility.md` § 3.1 (the
    spin loss for SSO from Wallops, 0.5 to 0.8 km/s) against M3's 0.43 to 0.44
    km/s for the spin alone (document 03 § 6).
22. `research/rocket_lab/neutron/neutron_specs.md` § 7 (Falcon 9 about $67M
    list; rideshare from $300,000 for 50 kg; Neutron about $50M to $55M)
    against document 04 (2026: $74M; $350,000 for the 50 kg block; a $70M
    base price).
23. `research/rocket_lab/neutron/launch_cost_economics.md` § 6 (rideshare
    about $6,000/kg) against document 04 ($7,000 in 2026); its § 2.2 applies a
    per-cumulative-doubling rate over doublings of the annual rate (document
    02 § 1.5: a method contradiction).
24. `research/SOURCE_INDEX.md` `RLDC-WRIGHTS-LAW-BAND` (10 to 25% a doubling)
    against document 02's 5 to 15%: consistent and a little lower, as
    document 02 says; M4's frontier spans both.
