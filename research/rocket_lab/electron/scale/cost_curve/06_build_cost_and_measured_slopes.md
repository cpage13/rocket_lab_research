# The cost curve, bottom up: what an Electron costs to build, and measured slopes in HTML

Wave 2, topic 06 (what an Electron costs to build, and measured slopes in
HTML). Written 2026-12-08. Status: reviewed (linted once; the sources behind the tables re-checked before the move (2026-12-08)).

Corrected 2026-12-08, lint 2 fix d7 and fix d5's knock-on: the 200 a year target read as a dated 'current annual target' below 2025's about 240 engines; reading 2's band marked as resting on the unverified $12M.


It answers what an Electron costs to build from the bottom up, which of
document 02's two hardware readings holds, what learning slopes HTML sources
reach, Rutherford's production record, and what share of a launch provider's
cost is fixed. It builds on `research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`
(document 02: § 1.2, § 1.3, § 2.1, § 3.1 to § 3.4, § 4.4, § 5 and its open
questions 1, 4 to 9 and 11), `research/rocket_lab/electron/scale/synthesis/wave_1_synthesis.md` § 8 (a) and
(c) (S1), and measurements M1, M2 and M4; it does not redo them.

**Conventions.** Tags: [FACT] two or more independent sources; [FACT-SS] one
source; [DERIVED] arithmetic shown; [ESTIMATE] a judgment on sourced inputs;
[UNKNOWN] not found, never invented. "Analogue" marks a number from another
product. A "search excerpt" is a source's own words as a search engine quoted
them, for a page that refused the fetch or is a PDF (not fetched, by the
no-download rule). Money is US dollars, nominal unless marked **real**, which
means 2026 dollars by the consumer price index (CPI-U annual averages, the
Federal Reserve Bank of Minneapolis; 2026 is its estimate). "Today's whole
variable" is S1 § 8 (a)'s $3.23M to $4.32M a launch: $4.9M less the fixed
pool's share at 24 a year, on a $40M to a $14M pool.

Two measurements carry the arithmetic, each run with
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`, standard library only, each
writing the same bytes on a second run:

- `research/rocket_lab/electron/scale/measurements/learning_slopes_html_12_08.py`, writing
  `research/rocket_lab/electron/scale/measurements/learning_slopes_html_12_08.txt` (the slopes; it reads M1's
  CSV, read only); 6 checks, 0 failed.
- `research/rocket_lab/electron/scale/measurements/electron_bottom_up_12_08.py`, writing
  `research/rocket_lab/electron/scale/measurements/electron_bottom_up_12_08.txt` (materials, the battery and
  the readings); 4 checks, 0 failed.

## Summary

**No red flag on the question. One flag for the synthesis: the dollar basis of
Electron's learning rate.** M4 fits Rocket Lab's cost per launch in nominal
dollars, while M2 and M6 project with no inflation, in 2026 dollars. Run on
M4's own model in 2026 dollars, Electron's record reads 20.8% a doubling at
S1's central $30M pool (M4 nominal: 9.9%), and the grid's best moves to $40M
with 14.3% (M4 nominal: its $40M edge, with none) (§ 2.6). On those two pairs
the whole variable at 4,100 built (400 a year for 10 years) is $1.04M and
$1.41M, against S1's central $2.08M, before any floor [DERIVED]. The deflator
is a convention, and the New Zealand dollar's moves are not taken out; the
investor sets the rate.

1. **What an Electron costs to build (confidence: high on materials, low on
   everything else).** Materials are 0.6% to 5.4% of today's whole variable:
   propellant $2,240 to $27,140, battery cells $1,914 to $18,028 (33 to 56 kWh
   drawn), carbon fibre $5,337 to $39,546, printing powder $17,500 to $91,000;
   in all $27,000 to $176,000 a rocket [DERIVED, § 1.5]. The other 95% to 99%
   (conversion labor, machine time, bought parts, avionics, test and per-launch
   operations) is priced by no source found. Rutherford's unit cost is not
   published or estimated anywhere HTML reaches [UNKNOWN]. Neither is the share
   of test and quality assurance [UNKNOWN].
2. **Which hardware reading holds (confidence: medium).** Both, each at its own
   volume, as lint 1 says; the bottom-up confirms it and cannot narrow it.
   - Today's whole variable is $2,153 to $4,320 a kilogram of dry rocket. At
     1,300 kg it is $2,485 to $3,323: inside or above reading 2's band ($1,800
     to $3,100). Reading 2 is where Electron is now.
   - On S1's four pairs, the variable at 600 built is $2.43M to $2.83M: all
     four in reading 2's low half.
   - At 4,100 built it is $1.31M to $2.45M. Three pairs land in lint 1's $1.0M
     to $2.3M (two inside reading 1); the 5% pair lands at $2.45M, under the
     $3.0M edge [DERIVED, § 1.7].
   - Lint 1's "$1.0M to $2.3M, $3.0M the pessimistic edge" stands. Materials
     put a hard floor at $0.18M at most, far below it.
3. **Measured slopes from HTML (confidence: medium-low).** Per cumulative
   doubling [DERIVED, § 2]:
   - Falcon 9's upper stage: 3% to 12% nominal, 11% to 20% real. It runs from
     87.5 to 593 or 724 stages (2020 to 2026), a CEO's figure against
     analysts', with the rate rising in step.
   - The V-2: 12% to 15%. It runs from 150 to 300 up to 5,789 to 5,989
     rockets, in nominal Reichsmarks, with the rate effect and simplification
     inside it.
   - JASSM's gross budget per missile: flat in nominal dollars and 15% to 18%
     real over FY2015 to FY2023 (about 2,100 to 5,600 missiles). It is a budget
     trend with scope inside it, not a learning rate.
   - Reported by its source, not fitted: Hellfire II, 2% learning beside 15% a
     doubling of the annual rate.
   - Nothing measured outside Electron's own early record supports 25%. The
     analogues bracket about 5% to 15%
     nominal and about 10% to 20% real, the rate effect sitting in the upper
     part. The forward rate stays the investor's to set.
4. **The rate effect (document 02, open question 8; confidence: medium-low).**
   - The one measured missile split found is Hellfire II (a PDF's search
     excerpt): the annual rate, not cumulative units, drove its cost.
   - In program cost data the rate term is mostly fixed cost spread over more
     units, which the study's fixed pool already models (M4's F / n). Adding a
     rate effect on top of the pool would count it twice.
   - What lies beyond the pool (order quantities, stable production) is about
     2% to 10%: multiyear buys against annual ones, CAPE 2% to 8%, many
     estimates 5% to 10% (CRS R41909, 2025).
   - So the earlier analysis's "15 to 20% per rate doubling" has one measured
     analogue at its low end, and in this study's frame it is mostly the pool.
5. **JASSM's budget scope (document 02, open question 9; confidence: high).**
   The higher FY2026 figure, $2.1M to $2.6M a missile, is a system-level gross
   weapon system unit cost: the budget line over its quantity, with support,
   production engineering and a multiyear's capacity in it. Document 02's
   flyaway-type $1.04M to $1.665M stands for the floor analogue.
6. **Falcon 9's upper-stage counts (document 02, open question 6; confidence:
   high on counts, low on the cost basis).** 87 to 88 upper stages had flown by
   May 2020, 593 by the end of 2025 and 724 by 2026-12-07. No 2026 cost on
   Musk's 2020 basis exists, so the slope stays mixed-basis (answer 3).
7. **Rutherford's record (confidence: high).**
   - Built: 40 flight-ready by January 2018, 100 by July 2019, the 1,000th on
     2026-05-16. The 2026 trade press gives a 'current annual target' of about 200 [FACT-SS], below the about 240 engines in 2025's 24 vehicles (`research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`, § 4.1, which reads it as dated); about one a month before.
   - Flown: 399 at flight 40 (2023-08-23, Rocket Lab's own count), 469 at
     flight 47 (April 2024), 789 at the end of 2025, 1,009 at flight 101
     (2026-11-27) [DERIVED: ten an Electron, one reflown].
   - Wikipedia's "369 flown" is a typo for 469 by its own arithmetic.
   - No statement quantifies Rutherford's cost falling with volume [UNKNOWN].
8. **Fixed against variable (document 02, open question 11; confidence:
   medium-low).** At low rates an expendable provider's cost runs about a
   quarter to near a half fixed:
   - small launchers in 2004: 25% to 35% of a $20M flyaway that 10 to 20
     missions a year would cut;
   - EELV in FY2013: about $1B a year of launch capability against about six
     launches at $380M, 30% to 44% [DERIVED];
   - a launch-cost model's convention: 15% for facilities and sites.

   Electron's $14M to $40M pool is 12% to 34% of today's $4.9M, inside that
   span.
9. **Burn times (confidence: high).** First stage 145 to 157 s. Second stage
   300 to 388 s: about six and a half minutes on the 2019 and 2026 timelines,
   "approximately five minutes" in the 2020 guide. The battery swap comes near
   T+6:24 to 6:35.
10. **The payload to a working 500 km LEO.** No HTML source gives the curve:
    the guide's performance charts are images. Their caption ties maximum
    performance to a 180 km perigee at 39 degrees, consistent with document
    03's reading of 300 kg as a low-orbit maximum. Document 03's 270 to 282 kg
    stands, not re-derived.

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| Liftoff mass | 13,000 kg | [FACT] | [User's guide v6.5 (ReadKong)](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) |
| Second-stage propellant | about 2,000 kg | [FACT-SS] | [User's guide v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873) |
| Kick stage dry; fairing | 40 kg; 44 kg | [FACT-SS]; [FACT] | [User's guide v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873); [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) |
| Propellant a launch | 11,200 to 11,800 kg | [DERIVED] on the [ESTIMATE] dry mass | § 1.1 |
| First-stage burn | 145 to 157 s | [FACT] | [Space Launch Schedule, 2026-01-22](https://www.spacelaunchschedule.com/launch/electron-the-cosmos-will-see-you-now-open-cosmos-constellation-launch-1/); [Spaceflight Now, 2019-06-26](https://spaceflightnow.com/2019/06/26/launch-timeline-for-rocket-labs-make-it-rain-mission/) |
| Second-stage burn | 300 to 388 s | [FACT] | the same two; [user's guide v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873) |
| Pump motors; first-stage battery | two of 37 kW (50 hp) an engine at 40,000 rpm; over 1 MW | [FACT]; [FACT-SS] | [Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)); [Hackaday, 2018-01-29](https://hackaday.com/2018/01/29/smaller-and-smarter-the-electron-rocket-takes-flight) |
| Battery energy drawn | 33 to 56 kWh (first stage 26.8 to 43.6; second 6.2 to 12.0) | [DERIVED] | § 1.2 |
| Battery prices | packs $117/kWh (2026, up 5% real), LFP cells $58, BEV cells $78; high-drain 21700 cells about $324/kWh in bulk | [FACT-SS]; [DERIVED] on [FACT-SS] | [BNEF, 2026-12-01](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/); [UAV Model, 2026-07-27](https://blog.uavmodel.com/6179-2/) |
| Battery cells a rocket | $1,914 to $18,028; $1M would need $18,000 to $30,000 a kWh | [DERIVED] | § 1.2 |
| Carbon fibre | $32.7 to $41.9/kg (September 2026) | [FACT-SS] | [IMARC](https://www.imarcgroup.com/carbon-fibre-pricing-report) |
| Inconel 718 printing powder | $50 to $90/kg (OEM contracts), $140 to $240 (aerospace certified), $80 to $260 (retail), August 2025 | [FACT-SS] | [MWAlloys](https://www.mwalloys.com/what-is-the-current-price-for-inconel-718-lpbf-powder/) |
| Liquid oxygen; RP-1 | $0.20 to $0.27/kg; $0.70 to $2.3/kg | [FACT], two bases | [NextBigFuture](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html); [Space Insider, 2023-06-13](https://spaceinsider.tech/?p=18484) |
| Raw-commodity floor | $27,000 to $176,000 a rocket; 0.6% to 5.4% of today's whole variable | [DERIVED] | § 1.5 |
| Rutherford unit cost | not published | [UNKNOWN] | § 1.4 |
| Today's whole variable a kilogram | $2,153 to $4,320 (1,300 kg: $2,485 to $3,323) | [DERIVED] on [ESTIMATE] | § 1.6 |
| Rutherfords built | 1,000th on 2026-05-16 [FACT]; a 'current annual target' of about 200 (trade press; likely dated, 08 § 4.1) [FACT-SS] | [FACT]; [FACT-SS] | [3D Printing Industry, 2026-05-20](https://3dprintingindustry.com/news/rocket-labs-3d-printed-engine-hits-1000-units-251599/); document 02 § 2.1 (the 2019 plan, a different claim) |
| Rutherfords flown | 399 (2023-08-23), 469 (April 2024), 789 (end 2025), 1,009 (2026-11-27) | [FACT] (399); [DERIVED] | [Wikipedia: List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches); § 3 |
| Falcon upper stages flown | 87 to 88 (May 2020); 593 (end 2025); 724 (2026-12-07) | [FACT], [DERIVED] | [Wikipedia: Falcon launches](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches) |
| Falcon 9 upper-stage slope | 3% to 12% nominal, 11% to 20% real | [DERIVED] on [FACT-SS] and [ESTIMATE] | § 2.2 |
| V-2 slope | 12% to 15% (nominal Reichsmarks) | [DERIVED] on [FACT-SS] | § 2.3 |
| JASSM gross budget per missile | flat nominal, 15% to 18% real, FY2015 to FY2023 | [DERIVED] on [FACT-SS] | § 2.4 |
| JASSM FY2026, system level | $2.1M to $2.6M a missile, against flyaway $1.04M to $1.665M | [FACT] | § 2.5 |
| Hellfire II | learning 98% (2%), rate 85% (15% a rate doubling) | [FACT-SS, search excerpt] | § 2.1 |
| Multiyear against annual buys | CAPE 2% to 8%; estimates under 5% to over 15%, many 5% to 10% | [FACT-SS] | [CRS R41909, 2025-08-07](https://www.everycrsreport.com/files/2025-08-07_R41909_7ee769dc08ba8773235e564f244fce4c0428d8c1.html) |
| Electron's record, 2026 dollars | 20.8% at $30M, 14.3% at $40M (the grid's best); M4 nominal 9.9%, -1.7% | [DERIVED] on M1 | § 2.6 |
| Fixed share, launch literature | 25% to 35% (small launchers, 2004); 30% to 44% (EELV, FY2013); 15% (a model's convention) | [DERIVED] on [FACT-SS] | § 4 |
| CPI-U, annual average | 2015 237.0; 2020 258.8; 2022 292.7; 2025 321.9; 2026 333.2 (estimate) | [FACT-SS] | [Minneapolis Fed](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-) |
| First-stage burn and stage events, all timelines | MECO T+2:25 (2026), T+2:34 (2019), T+2:37 (LOXSAT); SECO T+8:55 to 9:07 | [FACT] | § 5 |

## 1. What an Electron costs to build, bottom up

### 1.1 The masses

The user's guide v6.5 (August 2020), in ReadKong's HTML copy, adds a number
document 02 did not have: "The 1.2 m diameter second stage has approximately
2,000 kg of propellant on board" [FACT-SS]. It also confirms the kick stage's
"Dry mass 40 kg" (document 02 had it as a search excerpt) and the fairing's
"Mass 44 kg", and gives "VEHICLE MASS (LIFTOFF) 13,000KG"
([user's guide v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873);
the fairing and liftoff agree with [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket))).

| Part | Mass | Tag |
|---|---|---|
| Liftoff | 13,000 kg | [FACT] |
| Second-stage propellant | about 2,000 kg | [FACT-SS] |
| Kick stage, dry | 40 kg | [FACT-SS] |
| Fairing | 44 kg | [FACT] |
| Payload | 200 kg to a 500 km SSO; up to 300 kg | [FACT] |
| Ten Rutherfords | 350 kg (35 kg each) | [DERIVED] on [FACT-SS] |
| Dry mass, whole rocket | about 1,000 to 1,500 kg (document 02 § 3.1) | [ESTIMATE] |
| First stage, second stage, battery, each dry | not published | [UNKNOWN] |

Peter Beck called the dry weight "less than a Mini Cooper"
([Hackaday, 2018-01-29](https://hackaday.com/2018/01/29/smaller-and-smarter-the-electron-rocket-takes-flight))
[FACT-SS, a comparison]: a small car's mass, consistent with document 02's
bracket, not a number.

[DERIVED] (bottom-up measurement, § 1):

- First-stage propellant = 13,000 - dry - 2,000 - payload: **9,200 to 9,800
  kg**; propellant a launch **11,200 to 11,800 kg**, 86% to 91% of liftoff.
  Document 02's 11,200 to 12,000 kg holds; its top end assumes no payload.
- A check: 9,200 to 9,800 kg over a 145 to 157 s burn (§ 5) is 58.6 to 67.6
  kg/s. At 311 s that implies 179 to 206 kN of sea-level thrust, between the
  two figures Wikipedia gives for the nine engines (162 kN in its text, 224.3
  kN in its infobox).
- On the second stage, 2,000 kg over 300 to 388 s is 17.3 to 22.4 kN at 343 s,
  against 25.8 kN rated; at full thrust the burn would take 2,301 to 2,976 kg.
  The guide's "approximately 2,000 kg" is a 2020 figure on a stage that now
  burns longer.
- The ten engines are 23% to 35% of the dry mass.

### 1.2 The battery

What the sources say:

- The guide: "High Voltage Batteries (HVBs) batteries provide power to the LOx
  and kerosene pumps"; "high-performance lithium polymer batteries"; on the
  second stage, "two HVBs power the electric pumps until depletion", then
  "the first two HVBs are jettisoned from Electron to reduce mass"
  ([user's guide v6.5](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873))
  [FACT-SS]. Wikipedia: "The second stage uses three batteries which are 'hot
  swapped'" [FACT with the guide].
- The motors: "Each engine has two small motors that generate 37 kW (50 hp)
  while spinning at 40 000 rpm"
  ([Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)));
  "two 50 horsepower brushless motors powered by a bank of lithium polymer
  batteries" ([Hackaday](https://hackaday.com/2018/01/29/smaller-and-smarter-the-electron-rocket-takes-flight))
  [FACT].
- The first-stage battery "can provide over 1 MW (1,300 hp) of electric power"
  (Wikipedia) [FACT-SS].
- The cell maker, cell type, the energy stored and the battery mass are not
  published [UNKNOWN].

**The energy drawn** [DERIVED]:

| Stage | Power | Burn | Energy |
|---|---|---|---|
| First | 0.666 MW (nine engines, two 37 kW motors each) to 1.0 MW (the battery's stated capability) | 145 to 157 s | 26.8 to 43.6 kWh |
| Second | 74 kW (one engine's two motors) to 111 kW (1 MW over nine) | 300 to 388 s | 6.2 to 12.0 kWh |
| Total | | | **33 to 56 kWh** |

The first stage discharges at about 15C to 37C, a high-power cell's duty. The
packs store more than they deliver (margins, and the second stage's swap).

**The price of the cells.** BloombergNEF's 2026 survey (2026-12-01) puts the
volume-weighted pack average at $117/kWh, "up 5% in real terms"; LFP cells
average $58/kWh, BEV cells $78/kWh, North American packs $145/kWh
([BNEF release](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/))
[FACT-SS; energy-storage.news carries the same headline in the search]. The
second source, for high-discharge cells: "At roughly 6 USD per cell in bulk, a
6S2P pack costs about 72 USD", on 5,000 mAh 21700 cells whose 6S1P pack stores
111 Wh ([UAV Model, 2026-07-27](https://blog.uavmodel.com/6179-2/)) [FACT-SS, a
hobby market]: 18.5 Wh a cell, **about $324/kWh** [DERIVED], 2.8 times the pack
average.

| At | $/kWh | 33 to 56 kWh costs |
|---|---|---|
| LFP cells (BNEF) | 58 | $1,914 to $3,224 |
| BEV cells (BNEF) | 78 | $2,573 to $4,336 |
| Pack average (BNEF) | 117 | $3,860 to $6,504 |
| North American packs (BNEF) | 145 | $4,784 to $8,060 |
| High-drain 21700, bulk | 324 | $10,700 to $18,028 |

For the cells to cost $1M they would need **$18,000 to $30,000 a kWh**
[DERIVED threshold], 55 to 94 times the high-drain bulk price. An aerospace
pack's multiple over bulk cells (screening, packaging, management, test) is
not published [UNKNOWN], and no plausible multiple closes that gap. At 138 to
270 Wh/kg (a quality LiPo to the best high-power cylindrical packs, UAV Model),
the energy drawn weighs 122 to 403 kg [DERIVED]; the earlier analysis's 135 to
200 kg of batteries sits in the low half of that, still unsourced.

A note against document 02 § 3.2: it used BNEF's December 2025 headline of
$108/kWh. The 2026 release's 5% real rise to $117 implies a 2025 base near
$111 in 2026 dollars, which the search's TechCrunch excerpt also states. It is
a restatement in real terms, not an error, and it does not move the battery's
size.

### 1.3 Composite, alloy and propellant

- **Carbon composite.** "Electron utilizes advanced carbon composite
  technologies throughout the launch vehicle structures" (the guide) [FACT-SS].
  Carbon fibre in September 2026: Germany $40.2/kg, the UK $41.6, South Korea
  $41.9, Thailand $33.7, Argentina $32.7
  ([IMARC's price tracker](https://www.imarcgroup.com/carbon-fibre-pricing-report))
  [FACT-SS]. That is fibre, not prepreg or a finished part; the multiple is not
  published [UNKNOWN]. The dry mass left after the engines, fairing, kick stage
  and battery is 163 to 944 kg [DERIVED], structure, tanks, avionics, valves
  and pressurization together. All of it as fibre costs **$5,337 to $39,546**.
  For it to cost $1M it would need $1,060/kg, 25 times the fibre price
  [DERIVED threshold].
- **The engines' alloy.** Rutherford is "fabricated largely by 3D printing,
  using a method called laser powder bed fusion"; "Its combustion chamber,
  injectors, pumps, and main propellant valves are all 3D-printed"
  ([Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)))
  [FACT-SS]. Printers from EOS, Nikon SLM Solutions and Renishaw; "Carpenter
  Technology supplying the metal powders"; "The full set can be printed within
  a single day"
  ([3D Printing Industry, 2026-05-20](https://3dprintingindustry.com/news/rocket-labs-3d-printed-engine-hits-1000-units-251599/))
  [FACT-SS; the print time is FACT with document 02's 24 hours]. The alloy is
  not named in any source fetched [UNKNOWN]; Inconel 718, a nickel superalloy
  printed for rocket engines, stands in for its price [ESTIMATE]. Its
  laser-printing powder costs $50 to $90/kg on direct long-term contracts of
  1,000 kg or more, $140 to $240/kg in aerospace-grade certified lots, and $80
  to $260/kg retail (August 2025,
  [MWAlloys](https://www.mwalloys.com/what-is-the-current-price-for-inconel-718-lpbf-powder/))
  [FACT-SS, a vendor]. The ten engines' 350 kg as powder costs **$17,500 to
  $91,000** [DERIVED; an upper bound on the metal, since motors, wiring and
  seals are not printed]. The printing machine-hour price is not published
  [UNKNOWN].
- **Propellant.** A second source beside document 02's: "LOX comes in at
  $0.27/kg" and "RP-1 presents a cheaper option at $2.3/kg" from US defense
  prices ([Space Insider, 2023-06-13](https://spaceinsider.tech/?p=18484)),
  against NextBigFuture's $0.20 for LOX and $0.70 for RP-1 after SpaceX's
  renegotiation ($2 before) [FACT: two sources, different bases; defense
  standard prices are not a launch company's contract prices]. 11,200 to
  11,800 kg costs **$2,240 to $27,140** [DERIVED: all at the lowest LOX price,
  all at the highest RP-1 price; no mixture ratio is published in the sources
  fetched]. For scale, an analyst's Falcon 9 model carries "liquid oxygen and
  RP-1 propellant ($250,000)"
  ([Satnews, 2026-08-27](https://satnews.com/2026/08/27/financial-modeling-validates-spacex-falcon-9-booster-economics-and-margins/))
  [ESTIMATE].

### 1.4 Rutherford's unit cost, the avionics, and test

- **Rutherford's unit cost: not found [UNKNOWN].** Four searches (Rocket Lab's
  statements, interviews, the 2021 investor materials, analysts' teardowns)
  returned no figure. What exists is qualitative:
  - Beck, 2015: "If you look at a launch vehicle and where the bulk of the cost
    derives from, you quickly arrive at the rocket engine" (SpaceNews, via
    search excerpt) [FACT-SS, excerpt]. It is a claim about rockets in general.
  - Beck: "We designed the engine from day one to be high performance and mass
    producible", and "If you take engine 1 versus engine 100, they really don't
    look any different" (SpaceNews, an older interview, via search excerpt)
    [FACT-SS, excerpt].
  - Thresholds, not values [DERIVED]: ten engines at $50,000 each are $0.5M,
    12% to 15% of today's whole variable; at $100,000, $1.0M (23% to 31%); at
    $200,000, $2.0M (46% to 62%). Reading 1's low edge ($1.0M for the whole
    rocket at volume) needs the engines well under $100,000 each at volume.
- **Avionics, valves, pressurization, separation systems, the kick stage's
  Curie and its avionics:** no price in any source found [UNKNOWN]. No search
  was spent on avionics alone after the bottom-up search found none (§ Open
  questions).
- **Test and quality assurance:** the share is not found [UNKNOWN]. A NASA and
  AIAA course deck has a slide titled "Testing Cost / Total Cost for
  Propulsion", seen only as a title in a search; the deck is a PDF, not
  fetched. Every Rutherford gets an acceptance firing of 200 s with restarts
  (document 02 § 4.4). For scale, a small launcher's typical launch team in
  2004 was "about 50 people", "as much as $7.5 million a year in labor costs
  alone" ([The Space Review, 2004-09-27](https://thespacereview.com/article/233/1))
  [FACT-SS]: operations, not test.

### 1.5 The raw-commodity floor

| Line | A rocket | Tag |
|---|---|---|
| Propellant | $2,240 to $27,140 | [DERIVED] |
| Battery cells, 33 to 56 kWh | $1,914 to $18,028 | [DERIVED] |
| Carbon fibre, 163 to 944 kg | $5,337 to $39,546 | [DERIVED] |
| Printing powder, up to 350 kg | $17,500 to $91,000 | [DERIVED] |
| **Materials** | **$26,990 to $175,714** | [DERIVED] |

Materials are **0.6% to 5.4%** of today's whole variable [DERIVED]. Document
02's "tens of thousands of dollars" holds, now with every line priced; the
earlier analysis's unverified $0.25M to $0.45M sits above this bracket's top.
The binding cost of an Electron is the other **95% to 99%**: conversion labor
and machine time, bought parts and avionics, test, and per-launch operations,
none of it priced in public. Materials can never be the floor.

### 1.6 Where Electron sits today, per kilogram

| Dry mass | at $3.23M | at $4.32M |
|---|---|---|
| 1,000 kg | $3,230/kg | $4,320/kg |
| 1,300 kg | $2,485/kg | $3,323/kg |
| 1,500 kg | $2,153/kg | $2,880/kg |

[DERIVED.] Reading 1 is $750 to $1,400/kg; reading 2 is $1,800 to $3,100/kg
(on the unverified $12M, § 2.2; document 02 § 3.3). The whole variable holds per-launch operations as well as
the rocket. Two analogues bracket that share [ESTIMATE]:

- the non-contractor share of a small launcher's flyaway, 35% (launch agency
  15%, range 10%, site and other 10%; [The Space Review](https://thespacereview.com/article/233/1));
- range, recovery and ground operations in an analyst's Falcon 9 marginal,
  22% ($3.0M of $13.74M: booster $1.488M a flight, upper stage $8.0M,
  propellant $0.25M, fairing $1.0M, operations $3.0M;
  [Satnews](https://satnews.com/2026/08/27/financial-modeling-validates-spacex-falcon-9-booster-economics-and-margins/)).

At a 15% to 35% operations share, Electron's hardware alone is **$2.10M to
$3.67M**, $1,615 to $2,825/kg at 1,300 kg [DERIVED]: still mostly in reading
2's band. Electron today costs what Falcon 9's upper stage costs per kilogram.

### 1.7 Which reading holds, with the arithmetic

S1's four pairs (M4's nominal frontier) carry today's whole variable down
Wright's law from 100 built [DERIVED, bottom-up measurement § 7; M2's
factors]:

| Pair (pool, learning) | Today | 600 built | 1,100 | 2,100 | 4,100 |
|---|---|---|---|---|---|
| $14M, 20% | $4.32M | $2.43M (R2 low) | $2.00M (R1) | $1.62M (R1) | $1.31M (R1) |
| $24M, 15% | $3.90M | $2.56M (R2 low) | $2.22M (gap) | $1.91M (R1) | $1.63M (R1) |
| $30M, 10% | $3.65M | $2.78M (R2 low) | $2.54M (R2 low) | $2.30M (gap) | $2.08M (gap) |
| $40M, 5% | $3.23M | $2.83M (R2 low) | $2.70M (R2 low) | $2.58M (R2 low) | $2.45M (R2 low) |

R1 is reading 1 ($1.0M to $2.0M); "gap" is $2.0M to $2.3M, between the
readings; "R2 low" is reading 2's low half, $2.3M to lint 1's $3.0M edge.
600 built is 100 a year for 5 years; 4,100 is 400 a year for 10.

**What this shows.**

- The two readings are not two floors. Reading 2 is where every pair passes at
  hundreds built: at 600 built all four land in its low half. Today, at about
  100 built, Electron sits in its upper half.
- Reading 1 is where the 15% and 20% pairs land at thousands built: two of
  four at 4,100 built, with the 10% pair at $2.08M just above it.
- Lint 1's range holds as stated: three of four pairs land in $1.0M to $2.3M
  at 4,100 built, and the 5% pair at $2.45M, under the $3.0M edge.
- Read in 2026 dollars (§ 2.6), the record's own frontier gives $1.04M ($30M
  and 20.8%), $1.41M ($40M and 14.3%, the grid's best) and $2.34M ($50M and
  3.4%) at 4,100 built: the same range, leaning to its lower half.

**Against document 02 § 3.3's caveats.**

- "Cost grows more slowly than mass" (for reading 2) holds for Electron today:
  it costs more per kilogram than the larger upper stage.
- "Prices with margin" (for reading 1) and Rocket Lab's automation pull the
  other way at volume.

The bottom-up settles none of this. With materials at 1% to 5%, the floor is
how fast conversion and bought parts learn: the learning rate, the investor's
to set (§ 2).

## 2. Measured slopes, from HTML

### 2.1 What HTML reaches, and what stays in PDFs

The studies wave 1 found all sit in PDFs. DTIC's HTML renderings
(`apps.dtic.mil/sti/html/...`) refused the fetch (HTTP 403), as did Rocket
Lab's mission pages. What HTML holds:

- **Two-point series with dated costs and counts:** Falcon 9's upper stage
  (§ 2.2) and the V-2 (§ 2.3).
- **Budget data with quantities:** JASSM's procurement line, FY2014 to FY2031
  (§ 2.4, § 2.5).
- **Slopes reported by their sources:** listed in the table below; none fitted
  here.

| Product | Measure | Span | Slope a doubling | Source | Tag |
|---|---|---|---|---|---|
| Hellfire II missile | cost data, learning and rate fitted together | not seen | learning 98% (2%); rate 85% (15% a doubling of the annual rate) | US Army Missile Command analysis, DTIC ADA275873 (a PDF; its words in a search excerpt: "Hellfire II missile cost data shows the learning factor has a 98% slope and production rate factor has an 85% slope") | [FACT-SS, excerpt], analogue |
| F-35 | average unit cost | output doublings, not stated | 15.5% (an 84.5% curve) | [US Army, 2017-06-15](https://www.army.mil/article/189480/riding_the_experience_curve) | [FACT-SS], analogue |
| Launch-vehicle cost models (TRANSCOST type) | production, operations | a convention | "typically ranging from 0.85 to 0.95"; 0.87 production, 0.9 operations | [MDPI Aerospace, 2025-04-22](https://mdpi.com/2226-4310/12/5/364) | [FACT-SS], a convention |
| Multiyear against annual buys | contract price | program by program | CAPE "2% to 8%"; estimates "from less than 5% to more than 15%", "many ... 5% to 10%" | [CRS R41909, 2025-08-07](https://www.everycrsreport.com/files/2025-08-07_R41909_7ee769dc08ba8773235e564f244fce4c0428d8c1.html) | [FACT-SS]; a stability and order-quantity effect, not learning |

The Army's 15.5% for the F-35 is an average-unit-cost curve. Document 02's 9%
for the F-35A (Bongers 2017) is unit flyaway cost over FY2007 to FY2015. The
two are different measures, a spread in the analogue, not a contradiction.

### 2.2 Falcon 9's upper stage (document 02, open question 6)

**The counts** [FACT; DERIVED sums]. From
[Wikipedia's launch list](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches):

- Falcon 9 flew 77 times from 2010 to 2019, 117 from 2020 to 2022, 91 in 2023,
  132 in 2024 and 165 in 2025.
- Falcon Heavy flew 3 times to 2019, once from 2020 to 2022, 5 times in 2023,
  twice in 2024 and not in 2025.
- "As of December 7, 2026, rockets from the Falcon 9 family have been
  launched 724 times": 710 Falcon 9 and 14 Falcon Heavy.
- Flight 85 was Crew Dragon Demo-2 on 2020-05-30
  ([2020 to 2022 list](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches_(2020%E2%80%932022))).

Each launch spends one upper stage, so upper stages flown were **87 to 88 by
May 2020** (84 or 85 Falcon 9 plus 3 Falcon Heavy), **593 by the end of 2025**
(582 plus 11) and **724 by 2026-12-07**. Stages lost before launch or kept for
test are not counted, a few at most. The annual rate rose from 26 (2020) to
165 (2025), 2.67 doublings.

**The costs.**

- Musk to Aviation Week, May 2020: "the $10 million it costs to manufacture a
  new upper stage"
  ([elonX, 2020-09-19](https://www.elonx.net/how-much-does-it-cost-to-launch-a-reused-falcon-9-elon-musk-explains-why-reusability-is-worth-it/))
  [FACT-SS].
- 2026, analysts only: NextBigFuture's "about $7M now", $7M to $9M (document
  02 § 1.3) [ESTIMATE]; Brian Basson's model, "an expendable second stage
  ($8.0 million midpoint)"
  ([Satnews, 2026-08-27](https://satnews.com/2026/08/27/financial-modeling-validates-spacex-falcon-9-booster-economics-and-margins/))
  [ESTIMATE].
- The "$12 million" once attributed to SpaceX's COO: the search found no
  primary or dated source, only an unattributed guide page. Document 02 § 1.3
  tags it [FACT-SS]; it should read unverified.
- **No 2026 figure on Musk's 2020 basis exists**, so the slope is mixed-basis.

**The slope** [DERIVED, slopes measurement § A], from 87.5 stages at $10M
(2020; $12.87M in 2026 dollars):

| 2026 point | 593 stages (2.76 doublings) | 724 stages (3.05 doublings) |
|---|---|---|
| $7M | 12.1% nominal, 19.8% real | 11.0% nominal, 18.1% real |
| $8M | 7.8%, 15.8% | 7.1%, 14.5% |
| $9M | 3.7%, 12.2% | 3.4%, 11.1% |

**About 3% to 12% a doubling nominal, 11% to 20% real**, over about three
doublings of an expendable stage built at up to 165 a year. The annual rate
rose 2.67 doublings against 2.76 to 3.05 cumulative ones, so the figure holds
learning and the rate effect together. Document 02's "10 to 42% fall" becomes
a rate per doubling. It is the nearest thing HTML holds to a measured slope
for an expendable rocket stage at Electron's target cadence.

### 2.3 The V-2

Wikipedia's [V-2 rocket](https://en.wikipedia.org/wiki/V-2_rocket) [FACT-SS]
gives:

- the unit cost: "January 1944: 100,000 RM" and "March 1945: 50,000 RM";
- the count: "5,789 verifiable Mittelwerk models, plus 150-200 previous test
  models built at Peenemunde";
- the pace: 1,900 built to 15 September 1944, then 900, 600, 1,100 and 700 to
  15 February 1945, "a production rate of 600 to 700 per month";
- the total: 450 million RM for about 6,000, around 80,000 RM each, which
  "excluded the cost of the warhead, guidance system, and needed
  infrastructure".

The count built by January 1944 is not given [UNKNOWN]: at least the 150 to 200
test models. On a grid of 150, 200 and 300 to 5,789 or 5,989, the cost halved
over 4.3 to 5.3 doublings: **12.2% to 15.0% a doubling** [DERIVED, slopes
measurement § B].

It is a liquid-fuelled rocket at thousands of units, the only one found.
Wartime production carries every confounder:

- a rate that rose from about 100 to 600 to 750 a month;
- design simplification;
- forced labor;
- a price to the Reich rather than a cost.

So it bounds learning, rate and simplification together from above, as Falcon
9's real figure does.

### 2.4 JASSM's budget line, with quantities

[HigherGov's page for line JASSM0](https://www.highergov.com/budget/joint-air-surface-standoff-missile-779d6ed)
("3020F - Missile Procurement, Air Force") [FACT-SS] carries:

- dollars by fiscal year, actual to FY2025, enacted FY2026, requested FY2027;
- quantities: 240 (FY2015), 340, 0 (FY2017, a gap: $431.6M with no quantity),
  360, 360, 390, 400, 525, 600, 1,140 (FY2024), 594, 770 and 821 (FY2027);
- the lots: FY2015 funds Lot 13, and "FY 2025 funded Lot 23, and FY 2026 funds
  Lot 24".

The 2,000th JASSM, a baseline missile, was delivered on 2016-09-06, "completed
under the 12th production lot" (Lockheed Martin's release, in a search
excerpt; [Air & Space Forces](https://www.airandspaceforces.com/lockheed-delivers-2000th-jassm)
and [UPI](https://www.upi.com/Business_News/Security-Industry/2016/09/06/Lockheed-delivers-2000th-JASSM-to-US-Air-Force/3931473171119/)
carry the delivery) [FACT, search excerpts]. So about 2,000 to 2,300 were
built before Lot 13 [ESTIMATE].

Each fiscal year is deflated by its calendar year's CPI-U, an approximation.

| FY | Quantity | $M a missile, nominal | Real (2026) |
|---|---|---|---|
| 2015 | 240 | 1.371 | 1.928 |
| 2016 | 340 | 1.252 | 1.738 |
| 2018 | 360 | 1.203 | 1.596 |
| 2019 | 360 | 1.675 | 2.182 |
| 2020 | 390 | 1.237 | 1.593 |
| 2021 | 400 | 1.234 | 1.517 |
| 2022 | 525 | 1.353 | 1.541 |
| 2023 | 600 | 1.392 | 1.522 |
| 2024 | 1,140 | 3.069 | 3.260 |
| 2025 | 594 | 3.014 | 3.119 |
| 2026 | 770 | 2.125 | 2.125 |
| 2027 | 821 | 2.433 | 2.433 (a request) |

**The fits** [DERIVED, slopes measurement § C], over FY2015, FY2016 and FY2018
to FY2023 (FY2024 on, the line holds a multiyear's long-lead and capacity
buys, and new variants):

| Count before Lot 13 | FY2017 quantity | Nominal | Real (R²) | Real, cumulative and rate together (R²) |
|---|---|---|---|---|
| 2,000 | 0 | -2.0% | 17.0% (0.35) | 3.0% cumulative, 16.0% rate (0.39) |
| 2,000 | 360 | -1.9% | 15.2% (0.33) | 0.0%, 18.4% (0.38) |
| 2,300 | 0 | -2.2% | 18.5% (0.36) | 3.5%, 15.8% (0.39) |
| 2,300 | 360 | -2.1% | 16.6% (0.33) | 0.2%, 18.3% (0.38) |

**Flat in nominal dollars, 15% to 18% a doubling real**, over about 2,100 to
5,600 missiles. It is a budget trend, not a learning rate:

- the line holds support and production engineering beside the missiles;
- the mix moved from the baseline missile to the dearer extended-range one;
- these are budget figures, not actuals;
- the fits are weak (R² about 0.35);
- quantities rose 2.5 times while the cumulative count rose.

The two-variable fit, on eight points, puts the fall on the rate, as Hellfire
II's does. Flyaway-type figures by variant rose 86% in real terms from FY2017
to FY2024 (AGM-158A $0.698M, AGM-158B $1.04M, AGM-158B-2 $1.665M; slopes
measurement § D): capability bought, not learning lost.

### 2.5 JASSM's FY2026 scope (document 02, open question 9)

The higher FY2026 figure is a system-level unit cost [FACT]:

- [Army Recognition, 2026-04-25](https://armyrecognition.com/news/aerospace-news/2026/us-air-force-orders-4-300-jassm-missiles-after-2026-iran-war-drains-critical-stockpiles):
  "For FY2026, total procurement funding for JASSM was about $818.1 million",
  for "381 missiles", and "The gross weapon system unit cost is estimated at
  about $2.34 million per missile"; "Current procurement averages, including
  system-level costs, are about $2.3 million per missile".
- Air & Space Forces, in the search: 389 JASSMs for $1B, about $2.6M apiece.
- HigherGov: $1,636.2M for 770, $2.12M.

The quantities differ by funding scope (discretionary, mandatory, enacted
reconciliation). The unit figure is $2.1M to $2.6M across all three, against
flyaway-type $1.04M (FY2020) to $1.665M (FY2024). **Document 02's use of the
flyaway-type figures for the floor analogue stands**; the system-level figure
is not hardware cost.

### 2.6 Electron's own record in 2026 dollars (inflation stated)

M4 fits Rocket Lab's cost per launch measure in nominal dollars. M2 applies
learning, and M6 projects, with no inflation: in 2026 dollars. No wave 1
document states the dollar basis (a search of the wave's measurements, S1 and
document 02 found no mention of inflation or of a nominal or constant-dollar
basis). This
measurement runs M4's model and grid on M1's series deflated by CPI-U to 2026
dollars [DERIVED, slopes measurement § E]:

| Period | Nominal $M a launch | Real $M (2026) |
|---|---|---|
| FY2022 | 7.50 | 8.54 |
| FY2023 | 7.00 | 7.65 |
| FY2024 | 5.70 | 6.05 |
| FY2025 | 4.80 | 4.97 |
| 9M 2026 | 4.90 | 4.90 |

| Pool, 2026 $M a year | Real learning, FY2022 to FY2025 (R²) | Real, with 9M 2026 (R²) | M4 nominal, with 9M 2026 |
|---|---|---|---|
| 14 | 31.3% (0.99) | 27.2% (0.96) | 20.1% |
| 24 | 27.8% (0.99) | 23.6% (0.95) | 14.6% |
| 30 | 25.1% (0.99) | 20.8% (0.93) | 9.9% |
| 40 | 18.5% (0.95) | 14.3% (0.85) | -1.7% |
| 50 | 7.2% (0.36) | 3.4% (0.14) | not run |

The grid's least squared error sits at $30M on the full years and at **$40M
with 9M 2026**; M4's nominal grid put the latter at its $40M edge with no
learning. Deflated, each pool reads 7 to 16 points faster learning, or each
learning rate a larger pool. At 4,100 built the whole variable is:

| Frontier | Pair | 4,100 built |
|---|---|---|
| Real | $30M and 20.8% | $1.04M |
| Real | $40M and 14.3% (the grid's best) | $1.41M |
| Real | $50M and 3.4% | $2.34M |
| Nominal (S1) | $30M and 10% (S1's central) | $2.08M |

**Caveats.**

- CPI-U is a convention for a firm that builds in New Zealand and the US.
- A weaker New Zealand dollar would lower Rocket Lab's US-dollar costs, and
  so flatter nominal learning. The exchange rate is not taken out here
  [UNKNOWN: no series fetched].
- M4's own caveats stand: early doublings, mix and absorption make the
  record an upper bracket on forward learning (S1 § 8 (c)).

The deflated record raises that upper bracket. It does not set the forward
rate. The point is a method one: the rate the investor sets should be read in
the same dollars as the projection.

### 2.7 The rate effect (document 02, open question 8)

Three findings:

1. **Measured, once, in a missile:** Hellfire II's cost moved with the annual
   rate (an 85% slope, 15% a rate doubling) and barely with cumulative units
   (98%, 2%) (§ 2.1). JASSM's weak two-variable fit leans the same way (§ 2.4).
2. **What a rate term is in this study.** In program cost data the rate term
   largely captures fixed cost spread over more units per year. This study
   models that directly as the fixed pool (M4's F / n; S1's at-scale pool), so
   applying a rate effect on top of the pool counts the same saving twice.
3. **What lies beyond the pool:** order quantities, supplier pricing and
   stable production. Multiyear buys, the defense literature's nearest
   measure, save CAPE's assessed "2% to 8%", with "many estimates falling in
   the range of 5% to 10%" (CRS R41909) [FACT-SS].

So the earlier analysis's "15 to 20% per rate doubling" has one measured
analogue at its low end (Hellfire II), and in this study's frame most of it is
the pool, already counted. A further 2% to 10% from order quantities and
stability is the defensible addition at a sustained higher rate [ESTIMATE].

### 2.8 What the slopes say for Electron's forward rate

The measured and reported slopes per cumulative doubling:

| Evidence | Nominal | Real |
|---|---|---|
| Hellfire II (learning alone) | 2% | |
| Multiyear buys (beyond the pool) | 2% to 10% | |
| Cost-model convention | 5% to 15% (13% used) | |
| Document 02's fighters | 9% to 15% | dollar basis not stated |
| Falcon 9 upper stage (learning and rate) | 3% to 12% | 11% to 20% |
| V-2 (learning, rate, simplification) | 12% to 15% | |
| JASSM budget (scope inside) | about 0% | 15% to 18% |
| Electron's record (absorption netted, upper bracket) | 10% to 25% (M4) | 14% to 31% (§ 2.6) |

It brackets the forward rate at **about 5% to 15% nominal, about 10% to 20%
in 2026 dollars**, with the upper part holding rate effects. This narrows
document 02's 5% to 15% only by stating its dollars. Nothing measured supports
25% beyond Electron's own early record. The investor sets the rate.

## 3. Rutherford's production record

| Date | Built | Flown (distinct engines) | Source | Tag |
|---|---|---|---|---|
| 2018-01-31 | 40 flight-ready; 500 test fires | | Rocket Lab (search excerpt), document 02 § 2.1 | [FACT-SS, excerpt] |
| 2019-07-10 | 100 | | document 02 § 2.1 | [FACT] |
| 2023-08-23 | | 399 at flight 40, "We Love The Nightlife", which reused "a Rutherford engine from another mission launched in May 2022" | [Wikipedia: List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches); Rocket Lab's post that day, "399 Rutherford engines launched to space" (Wikipedia's reference title) | [FACT] |
| 2024-04-23 | | 469 at flight 47 | the list; [DERIVED] | [DERIVED] |
| 2025-12-21 | | 789 at flight 79, the last of 2025 | the list; [DERIVED] | [DERIVED] |
| 2026-05-16 | the 1,000th, at Long Beach | 869 (87 flights by then: flight 87 on 2026-04-23, 88 on 2026-05-22) | [3D Printing Industry, 2026-05-20](https://3dprintingindustry.com/news/rocket-labs-3d-printed-engine-hits-1000-units-251599/); document 02 § 2.1 | [FACT]; [DERIVED] |
| 2026-11-27 | over 1,000 | 1,009 at flight 101 | the list; [DERIVED] | [DERIVED] |

[DERIVED]: ten engines an Electron, less the one engine flown twice; no other
reuse is noted in the list's rows read.

**The 369, explained.** Wikipedia's Rutherford article says "As of April 2024,
the engine has powered 47 Electron flights in total, making the count of flown
engines 369, including one engine flown twice"
([Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine))).
Its own arithmetic gives 47 × 10 - 1 = **469**. The "369" is a one-digit
error, and the strike in document 02 § 2.1 stands with its cause found. Its
reference is the 2023-08-23 post counting 399 at flight 40, which the list's
flight count reproduces exactly (40 × 10 - 1).

**The pace.**

- 3D Printing Industry (2026-05-20): "the team was producing roughly one
  engine per month", and "The current annual target sits at around 200 units"
  [FACT-SS]. 08 § 4.1 reads it as dated: 2025's builds imply about 240.
- Flights set the need: 21 Electrons in 2025 used 210 engines, and 22 in 2026
  to 2026-11-27 used 220 [DERIVED].
- About 130 engines were built but not flown at 2026-05-16 (1,000 less 869):
  spares, test and the flow [DERIVED].
- At 400 Electrons a year the line would make 4,000 engines a year, 20 times
  today's target. A 10-year run from 1,000 to about 41,000 engines is 5.4
  doublings of engines, the same as the rockets' (M2).

**Cost with volume.** No Rocket Lab statement quantifies Rutherford's cost
falling with volume [UNKNOWN]. The statements found are qualitative (§ 1.4),
and 3D Printing Industry's "additive manufacturing made structurally and
economically feasible" carries no figure.

## 4. Fixed against variable, in the launch-cost literature

The search that never ran in wave 1 (document 02, open question 11), on HTML
sources:

| Provider and period | What is fixed | Share | Source | Tag |
|---|---|---|---|---|
| US small launchers, 2004 | of a flyaway "about $20 million a launch": contractor about 65% ("Many of those costs are fixed"), launch agency 15%, range 10%, site and other 10%; a $20M launch "could cut its costs by $5-7 million if launch rates increased to 10-20 missions a year" | 25% to 35% rate-sensitive [DERIVED: 5/20 to 7/20] | [The Space Review, 2004-09-27](https://thespacereview.com/article/233/1) (a SmallSat conference presentation) | [FACT-SS] |
| EELV (ULA), FY2013 | the launch capability contract: infrastructure, engineering, mission integration, "overhead on launch pads"; paid "for 8 launches, even if fewer launches actually take place"; "the majority of launch capability costs are not allocated to individual launches" | about $1B a year against about six launches at $380M: 30% (if the $380M excludes it) to 44% (if it includes it) [DERIVED] | [GAO-14-377R, 2014-03-04](https://www.gao.gov/assets/670/661333.txt); ["nearly $1 billion"](https://www.cbsnews.com/network/news/space/home/spacenews/files/030514_eelv_hearing.html) (CBS News, 2014-03-05); [Senate hearing, 2014-03-05](https://www.govinfo.gov/content/pkg/CHRG-113shrg49104594/html/CHRG-113shrg49104594.htm) (Musk: "more than $1 billion a year", "$380 million" a launch; Senator Durbin: "an average of six satellite launches per year") | [FACT] structure; [FACT-SS] dollars, a competitor's citing |
| A launch-cost model, expendable vehicles | "Fixed costs associated with production facilities and launch sites account for about 15% of the total cost"; manufacturing about 67% | 15% | [MDPI Aerospace, 2025-04-22](https://mdpi.com/2226-4310/12/5/364) | [FACT-SS], a model |
| Space Shuttle | per-launch expenses "approximately USD 450 million" against an average "around USD 1.5 billion" a launch | about 70% of the average not per-launch, development included [DERIVED] | the same | [FACT-SS] |
| Falcon 9 | up to about half fixed at well over 100 a year | | document 02 § 5 | [DERIVED] on estimates |
| Electron, 2026 | a $14M to $40M pool inside cost of revenue at 24 a year | 12% to 34% of $4.9M [DERIVED: 14/24/4.9; 40/24/4.9] | M4; S1 § 8 (b), (c) | [DERIVED] on [ESTIMATE] |

**Reading** [ESTIMATE]. At low rates, 6 to 20 launches a year, an expendable
provider's cost is about a quarter to near a half fixed. A cost model's
convention, at a steadier cadence, puts the facilities and sites at about 15%.
Electron's 12% to 34% at 24 a year sits inside the literature's span, toward
its low end, consistent with an automated line and its own range. None of
these sources measures the pool at 200 to 400 a year. The EELV dollars come
from a competitor's testimony citing congressional records; GAO's report
confirms the structure but found the costs not allocated by launch.

## 5. Electron's stage burn times

| Event | 2019 ("Make It Rain") | 2026-01-22 (Open Cosmos) | LOXSAT (2026) | Source |
|---|---|---|---|---|
| MECO | T+2:34, "after a two-and-a-half minute burn" | T+2:25 | T+2:37 | [Spaceflight Now](https://spaceflightnow.com/2019/06/26/launch-timeline-for-rocket-labs-make-it-rain-mission/); [Space Launch Schedule](https://www.spacelaunchschedule.com/launch/electron-the-cosmos-will-see-you-now-open-cosmos-constellation-launch-1/); Rocket Lab's mission page (search excerpt; it refused the fetch) |
| Stage separation | T+2:40 | T+2:28 | T+2:40 | the same |
| Second-stage ignition | T+2:44 | T+2:31 | | the same |
| Fairing separation | T+3:05 | T+3:11 | | the same |
| Battery hot swap | not listed | T+6:24 | T+6:35 | the same |
| SECO | T+8:55 | T+8:59 | T+9:07 | the same |
| Kick stage | Curie "44-second burn" | | | Spaceflight Now |

[FACT]: first-stage burn **145 to 157 s**; second-stage burn **371 s** (2019)
and **388 s** (2026), against the 2020 guide's "approximately five minutes"
(300 s). The guide adds that "payload deployment occurs approximately 3,000
seconds after liftoff for a standard dedicated mission to low Earth orbit". The
burn times size the battery's energy (§ 1.2).

## 6. Lint 1's floor reading, tested; the payload to a working LEO

**Lint 1's reading, tested against item 1.** Lint 1 says today's whole
variable rules out reading 2's upper half, leaving $1.0M to $2.3M with $3.0M
the pessimistic edge (S1 § 8 (a)). What this topic found:

1. **Confirmed.** Today's whole variable, $3.23M to $4.32M, is $2,485 to
   $3,323/kg at 1,300 kg (§ 1.6). Reading 2's upper half, above $3.0M, is
   where Electron is now, not a floor at hundreds a year.
2. **Confirmed, with the volumes.** At 600 built every pair sits in reading
   2's low half. At 4,100 built three of four sit in $1.0M to $2.3M, and the
   5% pair at $2.45M sits under the $3.0M edge (§ 1.7).
3. **A hard lower bound added.** Materials are $0.03M to $0.18M (§ 1.5), so
   nothing physical blocks reading 1. What decides whether Electron reaches
   it at 4,100 built is the learning rate: the 15% and 20% pairs land inside
   it, the 10% pair just above it. Its $1.0M low edge is reached by no pair at
   4,100 built; the nearest is the real frontier's $30M and 20.8%, at $1.04M
   (§ 1.7, § 2.6).
4. **A lean inside the range, not a change of it.** Read in 2026 dollars,
   Electron's record puts the 4,100-built variable at $1.04M to $2.34M across
   the real frontier, $1.41M at the grid's best (§ 2.6). That is inside lint
   1's $1.0M to $2.3M except the $50M pair's $2.34M, at its edge.

**The payload to a working 500 km LEO.** No HTML source gives the curve:

- The guide's "Figure 12 Performance to Circular Orbits" and Figure 13 are
  images in ReadKong's copy.
- Rocket Lab's site gives 300 kg to LEO, and the FY2024 10-K "up to 300 kg to
  low Earth orbit across a wide range of orbital inclinations from 38 to 120
  degrees" (search results).
- The guide's caption "ELLIPTICAL ORBIT: PAYLOAD VS APOGEE (PERIGEE: 180 KM,
  INCLINATION: 39°)", with "Figure 13 below represents the maximum performance
  for an elliptical orbit" [FACT-SS], fits document 03's reading of the 300 kg
  as a maximum to a low perigee.

Document 03 § 4.2's 270 to 282 kg to a working 500 km LEO stands, not
re-derived here.

## Sources

Primary documents and statements:

- [Rocket Lab, Electron Payload User's Guide v6.5, August 2020 (ReadKong's HTML copy)](https://www.readkong.com/page/launch-payload-user-s-guide-august-2020-version-6-5-7292873)
- [elonX, 2020-09-19: Musk to Aviation Week (May 2020) on Falcon 9's costs](https://www.elonx.net/how-much-does-it-cost-to-launch-a-reused-falcon-9-elon-musk-explains-why-reusability-is-worth-it/)
- [GAO-14-377R, 2014-03-04: the Air Force's EELV competitive procurement (accessible text)](https://www.gao.gov/assets/670/661333.txt)
- [US Senate hearing, 2014-03-05 (CHRG-113shrg49104594)](https://www.govinfo.gov/content/pkg/CHRG-113shrg49104594/html/CHRG-113shrg49104594.htm)
- [CRS R41909, 2025-08-07: Multiyear Procurement and Block Buy Contracting (HTML copy)](https://www.everycrsreport.com/files/2025-08-07_R41909_7ee769dc08ba8773235e564f244fce4c0428d8c1.html)
- [HigherGov: JASSM, line JASSM0, Missile Procurement, Air Force](https://www.highergov.com/budget/joint-air-surface-standoff-missile-779d6ed)
- [BloombergNEF, 2026-12-01: battery pack prices rise 5% to $117 a kWh](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/)
- [Federal Reserve Bank of Minneapolis: Consumer Price Index, 1913-](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-)
- [US Army, 2017-06-15: Riding the Experience Curve](https://www.army.mil/article/189480/riding_the_experience_curve)
- [Rocket Lab: LOXSAT mission page](https://rocketlabcorp.com/missions/missions-launched/loxsat/) (HTTP 403; search excerpt only)
- [US Army Missile Command, Hellfire II cost analysis, DTIC ADA275873](https://apps.dtic.mil/sti/pdfs/ADA275873.pdf) (a PDF, not fetched; search excerpt only); [its HTML rendering](https://apps.dtic.mil/sti/html/tr/ADA275873/index.html) refused (HTTP 403)
- [Rocket Lab Form 10-K, FY2024](https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/rklb-20241231.htm) (search excerpt: up to 300 kg to LEO, 38 to 120 degrees)
- [Lockheed Martin, 2016-09-06: the 2,000th JASSM](https://news.lockheedmartin.com/2016-09-06-Lockheed-Martin-Delivers-2-000th-JASSM-to-the-U-S-Air-Force,1) (search excerpt)

Peer-reviewed and analysts:

- [MDPI Aerospace, 2025-04-22: Cost Effectiveness of Reusable Launch Vehicles Depending on the Payload Capacity](https://mdpi.com/2226-4310/12/5/364)
- [Satnews, 2026-08-27: Brian Basson's Falcon 9 model](https://satnews.com/2026/08/27/financial-modeling-validates-spacex-falcon-9-booster-economics-and-margins/)
- [NextBigFuture, February 2026: Falcon 9's true cost](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html) (through document 02)
- [IMARC: carbon fibre pricing report](https://www.imarcgroup.com/carbon-fibre-pricing-report)
- [MWAlloys, 2025-08-17: Inconel 718 LPBF powder prices](https://www.mwalloys.com/what-is-the-current-price-for-inconel-718-lpbf-powder/)

Press and reference works:

- [The Space Review, 2004-09-27: Reducing launch costs, a lower limit? (Jeff Foust)](https://thespacereview.com/article/233/1)
- [CBS News (SpaceNews), 2014-03-05: Musk argues for competition in military launch contracts](https://www.cbsnews.com/network/news/space/home/spacenews/files/030514_eelv_hearing.html)
- [Air & Space Forces: Air Force munitions get a big boost from reconciliation](https://www.airandspaceforces.com/air-force-munitions-budget-reconciliation/) (search excerpt: 389 JASSMs for $1B)
- [Energy-Storage.news: battery pack prices rise in 2026](https://www.energy-storage.news/battery-pack-prices-rise-for-only-second-time-on-record-as-bnef-reports-5-increase-in-2026/) (search excerpt; the BNEF headline)
- [TechCrunch on BNEF's 2026 survey](https://techcrunch.com/?p=3194178) (search excerpt: $111 in 2025)
- [SpaceNews (Beck on the engine's cost, 2015)](https://spacenews.com/?p=45018) and [SpaceNews (Beck: mass producible)](https://spacenews.com/?p=91216) (search excerpts; SpaceNews refuses fetches)
- [unanswered.io: Falcon 9 cost per pound](https://unanswered.io/guide/cost-per-pound-to-launch-to-space-spacex) (search excerpt: the unattributed "$12 million")
- [Army Recognition, 2026-04-25: the Air Force orders 4,300 JASSMs](https://armyrecognition.com/news/aerospace-news/2026/us-air-force-orders-4-300-jassm-missiles-after-2026-iran-war-drains-critical-stockpiles)
- [Air & Space Forces: Lockheed delivers 2,000th JASSM](https://www.airandspaceforces.com/lockheed-delivers-2000th-jassm)
- [3D Printing Industry, 2026-05-20: Rocket Lab's 3D-printed engine hits 1,000 units](https://3dprintingindustry.com/news/rocket-labs-3d-printed-engine-hits-1000-units-251599/)
- [Hackaday, 2018-01-29: Smaller and smarter, the Electron rocket takes flight](https://hackaday.com/2018/01/29/smaller-and-smarter-the-electron-rocket-takes-flight)
- [Spaceflight Now, 2019-06-26: launch timeline for "Make It Rain"](https://spaceflightnow.com/2019/06/26/launch-timeline-for-rocket-labs-make-it-rain-mission/)
- [Space Launch Schedule: Electron, Open Cosmos, 2026-01-22](https://www.spacelaunchschedule.com/launch/electron-the-cosmos-will-see-you-now-open-cosmos-constellation-launch-1/)
- [Space Insider, 2023-06-13: how much does rocket fuel really cost?](https://spaceinsider.tech/?p=18484)
- [UAV Model, 2026-07-27: Li-ion against LiPo for FPV drones](https://blog.uavmodel.com/6179-2/)
- [Wikipedia: Electron (rocket)](https://en.wikipedia.org/wiki/Electron_(rocket))
- [Wikipedia: Rutherford (rocket engine)](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine))
- [Wikipedia: List of Electron launches](https://en.wikipedia.org/wiki/List_of_Electron_launches)
- [Wikipedia: List of Falcon 9 and Falcon Heavy launches](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches)
- [Wikipedia: List of Falcon 9 and Falcon Heavy launches (2020 to 2022)](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches_(2020%E2%80%932022))
- [Wikipedia: V-2 rocket](https://en.wikipedia.org/wiki/V-2_rocket)

The study's own (paths from the repo root):

- `research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md`; `research/rocket_lab/electron/scale/synthesis/wave_1_synthesis.md` § 8 (a) to (c)
- `research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv` (M1), `research/rocket_lab/electron/scale/measurements/electron_learning_fit_12_08.py` (M4), `research/rocket_lab/electron/scale/measurements/wright_law_sensitivity_12_08.txt` (M2)
- `research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md` § 4.2 (cited, not read)

## Open questions and uncertainties

1. **Rutherford's unit cost, the avionics and the test share** stay
   [UNKNOWN]: no HTML source prices them, and together they are most of the 95%
   to 99% the bottom-up cannot reach. A Rocket Lab statement, the 2021 merger
   registration statement's MD&A on sec.gov (not searched), or the NASA and
   AIAA deck "Testing Cost / Total Cost for Propulsion" (a PDF) could settle
   parts of it.
2. **The stage dry masses and the battery's mass** stay [UNKNOWN]; the
   second stage's 2,000 kg of propellant is new. The user's guide 7.0 and 8.0
   are PDFs.
3. **The dollar basis of the learning rate** (§ 2.6) is a question for the
   synthesis. The deflator is a choice: CPI-U against an aerospace or
   launch-cost index. The New Zealand dollar's moves from 2022 to 2026 are not
   taken out. Whether document 02's fighter rates (Bongers 2017) are in
   constant dollars is not stated there.
4. **Falcon 9's upper stage on one cost basis.** SpaceX has published no 2026
   figure. The "$12 million" attributed to its COO has no primary source.
5. **The JASSM series.** The count before Lot 13 is an estimate anchored on the
   2,000th delivery; FY2017's quantity is missing from the page; the fits are
   budget trends. The Selected Acquisition Reports, which hold lot-by-lot unit
   costs (`esd.whs.mil`, PDFs; a December 2015 report seen in a search excerpt
   says "unit prices for JASSM-ER decreased by 17% for Lot 13 and 22% for Lot
   14"), would turn them into a measured slope with the investor's go on PDFs.
6. **Hellfire II's slopes** come from a search excerpt of a PDF (DTIC
   ADA275873), not a fetched page: its quantities, years and cost basis are
   unseen.
7. **The V-2's count built by January 1944** is [UNKNOWN]; the grid of 150 to
   300 spans it.
8. **Battery prices for aerospace packs** (the multiple over bulk cells) are
   not published; the bottom-up shows no plausible multiple matters.
9. **The fixed-share literature** is old (2004), or a competitor's citing
   (EELV 2014), or a model's convention (2025). The National Academies' 2012
   review (refused twice in wave 1) and the Aerospace Corporation's and NASA's
   cost papers (PDFs) remain the measured sources.
10. **The payload to a working 500 km LEO** has no HTML curve; document 03's
    derivation stands.
11. **Status-dependent items, dated:** Electron's 101 flights (2026-11-27),
    Falcon's 724 launches (2026-12-07), BNEF's 2026 survey (2026-12-01),
    carbon fibre (September 2026), powder (August 2025), CPI 2026 (an
    estimate), Rutherford's 200 a year (May 2026).
12. **Not searched (quota of about 25; 22 used):**
    - the NZD to USD exchange rate, 2022 to 2026;
    - a second carbon-fibre price source;
    - the Rutherford's alloy by name;
    - avionics prices;
    - Ariane 6's fixed support;
    - an aerospace battery pack's price;
    - Rocket Lab's 2021 registration statement.

## Terms

- **HVB (High Voltage Battery)**: Electron's lithium polymer pump battery packs; the second stage flies three and drops two when spent.
- **Battery hot swap**: the second stage's switch to its last pack, near T+6:24 to 6:35, jettisoning the depleted ones.
- **MECO, SES, SECO**: main engine cut-off (the first stage), second engine start, second engine cut-off.
- **C-rate**: a battery's discharge power over its energy (1C empties it in an hour); Electron's first stage runs about 15C to 37C.
- **LPBF, DMLS**: laser powder bed fusion, the printing method of Rutherford's parts; Direct Metal Laser Solidification, a trade name for it.
- **Raw-commodity floor**: an Electron's materials alone (propellant, cells, fibre, powder): $27,000 to $176,000.
- **Nominal, real (2026 dollars)**: dollars of their own year, or deflated to 2026 by CPI-U.
- **CPI-U**: the US consumer price index for all urban consumers.
- **Rate slope, rate doubling**: the cost change when the annual production rate doubles, apart from cumulative learning.
- **Gross weapon system unit cost**: a budget line's total over its quantity, support and production engineering included; above flyaway cost.
- **Production lot**: one year's contracted batch of a missile (JASSM's Lot 13 is FY2015's).
- **MYP, EOQ, CAPE**: multiyear procurement (one contract for several years' buys); economic order quantity (buying parts in batches); the Pentagon's Cost Assessment and Program Evaluation office.
- **EELV, ELC, ELS**: the Evolved Expendable Launch Vehicle program; its Launch Capability contract (the fixed costs) and its Launch Services contract (the hardware).
- **TRANSCOST-type model**: a launch-vehicle cost model from mass, learning factors and man-years; its learning factor is a convention, not a measurement.
- **Hellfire II**: a US Army air-to-ground missile built by the thousand.
- **V-2, Mittelwerk**: Germany's liquid-fuelled ballistic missile of 1944 to 1945; the underground factory that built most of them.
