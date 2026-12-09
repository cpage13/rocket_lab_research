# The cost curve: Electron's learning rate and its floor

Wave 1, topic 02 (the cost curve: the learning rate and the floor). Written
2026-12-08. Status: reviewed (linted twice; the sources behind the tables re-checked before the move (2026-12-08)).

Corrected 2026-12-08, lint 1 fix 9: the 101st flight dated 27 November 2026 (UTC); the Apr 2024 Rutherford row struck as contradicted; "calendar days" added; the floor's readings and open questions 3 and A2 updated to S1 § 8.

Corrected 2026-12-08, lint 2 fix d5: the $12M marked unverified and the reading 2 band cut to the sourced points; the upper-stage fall and its rate (06 § 2.2); the 710 count, the 469 cause, the filings' build pace, the battery dollar basis and the raw materials; open questions answered by wave 2.


It answers how fast Electron's cost can fall with rockets built (the learning
rate) and where it stops (the floor), and it checks the earlier analysis's
sections 3 and 4
(`.agent/other/electron_scale_12_08/sources/electron_scaling_economics_download_12_08.md` (local);
unverified, never cited as a source). It builds on the repository's
research and does not redo it:
`research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md`
§ 2 ("The Manufacturing Learning Curve"), `research/rocket_lab/neutron/launch_cost_economics.md`
§ 2 and § 5's floor, `research/rocket_lab/manufacturing_capability_2026.md`
§ 1.1 and § 1.2, `research/rocket_lab/electron/electron_specs.md` § 2 to § 4,
and the `RLDC-WRIGHTS-LAW-BAND` row of `research/SOURCE_INDEX.md`.

Tags: [FACT] two or more independent sources; [FACT-SS] one source; [DERIVED]
arithmetic shown; [ESTIMATE] a judgment on sourced inputs; [UNKNOWN] not found,
never invented. "Analogue" marks every number taken from another product. A
"search excerpt" is a source's own words as a search engine quoted them, for a
page that refused the fetch or is a PDF (not fetched, by the no-download rule).

## Summary

**No red flag established; the floor (the thesis's A2) is open.** Two
readings of Electron's hardware cost at hundreds a year, both on analogues,
disagree (§ 3.3):

- **Reading 1, missiles and Falcon 9's booster:** about $1.0M to $2.0M a
  rocket [ESTIMATE]. That leaves $0.5M to $1.5M under the thesis's $2.5M line
  for per-launch operations and the fixed pool [DERIVED: 2.5 - 2.0 and
  2.5 - 1.0].
- **Reading 2, Falcon 9's upper stage:** $2.3M to $3.3M (to $4.0M only on the unverified $12M) [ESTIMATE]. It is
  the only expendable rocket stage built near the hypothesis's cadence, and
  it leaves nothing under the line.

The evidence does not rank them, and § 3.3's own caveats lean toward the
second. An independent check sits between them: Wright's law from today's
cost (the earlier analysis's unverified $3.2M variable) at the central 10% a
doubling gives $1.8M to $2.0M after ten years at 200 to 400 a year (§ 6).
Either way, the earlier analysis's $1.0M to $1.5M a launch at 200 to 400 a
year is the optimistic end. It needs 15 to 20% a doubling sustained over
thousands of rockets, or hardware near the cheapest missile target, which is
not yet in series production. Both readings stay within the investor's order
of magnitude of the earlier analysis's $1.5M (hardware up to $2.0M or $4.0M,
1.3 or 2.7 times [DERIVED]). What is open is the thesis's $2.5M line.

1. **The learning rate (confidence: medium-low).** The defensible rate for
   Electron's variable cost from here is **5 to 15% a doubling of rockets
   built, central about 10%** [ESTIMATE]. 15 to 20% is the optimistic edge,
   and nothing measured supports 25%. The basis is aerospace total unit cost
   at hundreds of units: 9 to 15% a doubling for three fighter programs
   (unit flyaway cost, 135 to 554 aircraft). The aerospace convention is
   about 15%, while Wright's 20% was labor hours. Learning slows as volume
   rises, and Electron is already about 100 rockets and 1,000 engines into an
   automated line. No measured progress ratio was found for any launch
   vehicle, rocket engine, solid motor, missile or satellite line in a
   fetchable source [UNKNOWN]. The thesis's A1 line ("far below 10%") is
   neither met nor cleared: the central sits on it.
2. **Rocket Lab's own evidence (confidence: high for counts and statements;
   none for a measured Electron rate).**
   - Rutherfords built: 40 by January 2018 (an unverified search excerpt of
     Rocket Lab's release), 100 by July 2019 and the 1,000th in May 2026. From
     100 to 1,000 is 3.3 doublings in about seven years.
   - Each engine's primary parts print in about 24 hours. Its unit cost is
     never stated [UNKNOWN].
   - Electron production ran "every 11 to 13 days" (calendar days) in February 2026, 28 to 33
     a year [DERIVED].
   - The 100th Electron flew on 14 November 2026 and the 101st on 27 November 2026 (UTC, the launch log; Satnews dates it 26 November in US reporting); Wikipedia's undated count is 101.
   - Rocket Lab's dated statements tie cost to volume only through fixed-cost
     absorption (the CFO, February 2026). None quantifies variable cost
     falling with units built [UNKNOWN].
3. **The floor (confidence: low).** Three floors, named apart:
   - **The raw-commodity floor** is small. Propellant costs about $2k to $24k
     a launch and battery cells about $5k at average lithium-ion pack prices
     [DERIVED]. Composite and alloy feedstock have no verified price. The
     earlier analysis's $0.25M to $0.45M is unverified but cannot be the
     binding floor.
   - **The hardware floor** covers materials, bought components, conversion
     labor and acceptance test, at hundreds a year. It has two readings
     [ESTIMATE], on an estimated 1,000 to 1,500 kg dry Electron:
     - **about $1.0M to $2.0M a rocket**, from hardware at about $750 to
       $1,400 a kilogram (analogues: the JASSM-ER missile, Falcon 9's
       booster, the low-cost cruise missile target);
     - **$2.3M to $3.3M (to $4.0M only on the unverified $12M)**, from Falcon 9's upper stage at $1,800 to $2,560 (to $3,100 only on the unverified $12M) a
       kilogram, on 1,300 kg.
   - **The all-in floor** adds per-launch operations and the amortized fixed
     pool, which topics 01 and 03 measure [UNKNOWN here]. Against the
     thesis's $2.5M line, the first reading leaves $0.5M to $1.5M for them;
     the second leaves none. The earlier analysis's $1.0M to $1.5M "orbital
     reliability floor" is reachable only in the low half of the first
     reading.
4. **The anchors (confidence: high for the quotes, medium for cost per
   kilogram).**
   - The Bessemer memo (18 October 2014) says "Electrons will cost $1M to
     build and will sell for $4.9M". That was a planned build cost for a
     100 kg payload design before first flight, not a projection "at scale".
   - JASSM-ER: about 1,200 kg at $1.04M to $1.67M (FY2020 to FY2024), $870
     to $1,390 a kilogram.
   - The affordable-mass cruise missiles weigh about 200 kg, not the
     earlier analysis's ~1,300 kg. At $100k to $450k a round they are $500
     to $2,250 a kilogram, no cheaper per kilogram than JASSM-ER.
   - No small launcher's build cost is published.
   - Every Rutherford gets an acceptance firing of 200 seconds with restarts.
     The share of test and quality assurance in unit cost is [UNKNOWN].
5. **Fixed against variable (confidence: low).** No source gives a split
   [UNKNOWN], and the earlier analysis's $1.7M fixed and $3.2M variable has
   none. Rocket Lab's CFO credits margin gains to "Electron fixed cost
   absorption due to the increased launch cadence". That is evidence of a
   material fixed share, not its size.
6. **The measurement (illustrative).** From 100 rockets built by the end of
   2026:
   - The doublings run from 2.6 (100 a year, five years) to 5.4 (400 a year,
     ten years).
   - At 10% a doubling the variable cost falls to 0.57 to 0.76 of today's;
     at 15%, to 0.42 to 0.66; at 20%, to 0.30 to 0.56.
   - On the unverified $3.2M base, $1.3M takes about 4,700 rockets at 15%
     (11 years at 400 a year) and about 37,000 at 10%.
   - Read by its own rates (15 to 20% per doubling of the annual rate from
     24), the earlier analysis's Tier 2 follows. Its Tier 3 low end of $0.9M
     does not; only the 20%, 400-a-year corner reaches its $1.3M top.
7. **Contradictions found.** Each is detailed in its section.
   - The repository's Neutron cost study applies a per-cumulative-doubling
     rate over doublings of the annual rate (§ 1.5).
   - Not a contradiction: `research/rocket_lab/electron/electron_specs.md`'s "~1,000th Rutherford engine
     flown" and the manufacturing study's 1,000th built reconcile (§ 2.1).
   - The earlier analysis paraphrases the Bessemer memo (§ 4.1), puts the
     affordable-mass missiles in a ~1,300 kg class (§ 4.2) and gives a Tier 3
     that its own rates do not produce (§ 6).

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| Aerospace learning, the convention | about 15% a doubling (85% progress ratio) | [FACT-SS], analogue | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2, from [Wikipedia](https://en.wikipedia.org/wiki/Experience_curve_effect) (NASA data) |
| Fighter aircraft, unit flyaway cost | 14% (F/A-18E/F, 554 units), 14.6% (F-22A, 182), 9% (F-35A, 135) | [FACT-SS], analogue | [Bongers 2017, PLoS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/) |
| Wright 1936, aircraft | 20% a doubling, labor hours (cumulative average) | [FACT], analogue | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2; [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/) |
| Defensible rate, Electron's variable cost | 5 to 15% a doubling, central about 10% | [ESTIMATE] | § 1.5 |
| Rutherfords built | 40 (Jan 2018, an unverified search excerpt), 100 (Jul 2019), 1,000 (May 2026) | [FACT-SS, excerpt], [FACT], [FACT] | § 2.1 |
| Rutherford print time | about 24 h for the primary parts | [FACT] | `research/rocket_lab/manufacturing_capability_2026.md` § 1.1 |
| Rutherford dry mass | 35 kg | [FACT-SS] | [Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)) |
| Rutherford unit cost | not published | [UNKNOWN] | § 2.1 |
| Electron flights | 100th on 14 Nov 2026; at least 101 by 27 November (Wikipedia's undated count: 101); 22 in 2026 to 27 November (3 of them HASTE) | [FACT-SS], [DERIVED] | [Satnews, 29 Nov 2026](https://satnews.com/2026/11/29/rocket-lab-sets-annual-electron-launch-record-with-nov-26-synspective-flight/); [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) |
| Electron production rate | one every 11 to 13 days (Feb 2026), 28 to 33 a year | [FACT-SS], [DERIVED] | [Q4 2025 call, 26 Feb 2026](https://www.fool.com/earnings/call-transcripts/2026/02/26/rocket-lab-rklb-q4-2025-earnings-call-transcript) |
| Electron liftoff mass | 13,000 kg | [FACT] | [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)); `research/rocket_lab/electron/electron_specs.md` § 2 |
| Electron dry mass | about 1,000 to 1,500 kg (first stage about 950 kg, kick stage 40 kg, fairing 44 kg, second stage unpublished) | [ESTIMATE] | § 3.1 |
| First-stage battery | lithium polymer, over 1 MW | [FACT-SS] | [Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)) (a 2016 Rocket Lab presentation) |
| Propellant a launch | about $2k to $24k | [DERIVED] on [ESTIMATE] prices | § 3.2 |
| JASSM-ER | $1.04M (FY2020), $1.665M (FY2024), $1.5M (2026); about 1,200 kg; $870 to $1,390 a kg | [FACT], [DERIVED], analogue | [Wikipedia: JASSM](https://en.wikipedia.org/wiki/AGM-158_JASSM); [Air & Space Forces, 29 Apr 2026](https://www.airandspaceforces.com/air-force-5-year-plan-12b-28000-cheap-cruise-missiles/) |
| Low-cost cruise missile (Barracuda-500, FAMM) | $100k to $450k a round; about 200 kg; $500 to $2,250 a kg ($750 at the $150k target) | [FACT-SS], [DERIVED], analogue | [Quwa, 16 Sep 2026](https://quwa.org/north-america/profile-anduril-barracuda-autonomous-air-vehicle-family/) |
| FAMM budget, FY2027 to FY2031 | $12.67B for 27,910 rounds, about $454k a round | [DERIVED], analogue | [Air & Space Forces, 29 Apr 2026](https://www.airandspaceforces.com/air-force-5-year-plan-12b-28000-cheap-cruise-missiles/) |
| Falcon 9 upper stage | $10M (Musk, 2020), $12M (attributed to the COO; no primary or dated source found: unverified, 06 § 2.2), $7M to $9M (analyst, 2026); 3,900 kg empty; $1,800 to $2,560 (to $3,100 only on the unverified $12M) a kg | [FACT-SS] each (the $12M unverified), [DERIVED], analogue | [elonX](https://www.elonx.net/how-much-does-it-cost-to-launch-a-reused-falcon-9-elon-musk-explains-why-reusability-is-worth-it/); [Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9); [NextBigFuture, Feb 2026](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html) |
| Falcon 9 booster | about $30M to build; 25,600 kg empty; about $1,170 a kg | [ESTIMATE], [DERIVED], analogue | [NextBigFuture](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html); [elonX](https://www.elonx.net/how-much-does-it-cost-to-launch-a-reused-falcon-9-elon-musk-explains-why-reusability-is-worth-it/); [Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9) |
| Bessemer memo, 2014 | "Electrons will cost $1M to build and will sell for $4.9M" | [FACT-SS] (the memo itself) | [BVP memo](https://www.bvp.com/memos/rocket-lab) |
| Rutherford acceptance test | 200 s of firing and multiple restarts, every engine | [FACT-SS] | [Satnews, 2 Sep 2022](https://satnews.com/2022/09/02/rocket-lab-successfully-completes-the-first-test-fire-of-a-reused-rutherford-engine/) |
| Hardware floor at hundreds a year | two readings: about $1.0M to $2.0M (missiles, Falcon 9's booster); $2.3M to $3.3M (to $4.0M only on the unverified $12M) (Falcon 9's upper stage) | [ESTIMATE] | § 3.3 |
| All-in floor at 200 to 400 a year | the hardware floor plus operations and the fixed pool (not measured here); under the thesis's $2.5M line by $0.5M to $1.5M on the first reading, over it on the second | [ESTIMATE], [DERIVED]; operations [UNKNOWN] | § 3.4 |
| Test and quality-assurance share | not found | [UNKNOWN] | § 4.4 |
| Fixed against variable split | not found | [UNKNOWN] | § 5 |
| Doublings from 100 built | 2.58 (100 a year, 5 y) to 5.36 (400 a year, 10 y) | [DERIVED] | § 6 |

## 1. Measured learning rates for rockets and their hardware

### 1.1 What a learning rate measures

Wright's law and its terms (progress ratio, learning rate) are in the
repository already (`research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md`
§ 2.2, "Formal model"). Three things decide whether a measured rate transfers
to Electron:

- **The curve form.** Wright's 1936 curve is a *cumulative-average* curve: the
  average over all units built falls 20% a doubling. The *unit* curve, for the
  cost of the Nth unit, is the one a cost per launch follows. Wright's 80% was
  the cumulative-average form ([Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/),
  reviewing Wright) [FACT].
- **What is measured.** Labor hours learn fastest. Total unit cost (labor,
  material, bought parts, overhead) learns more slowly, because material and
  bought parts learn less than labor [ESTIMATE: the slopes by cost element
  that would show it, in NASA's tables, were not fetched]. A labor-hour rate
  overstates the cost rate.
- **The volume range.** Early units learn fastest. A rate measured over the
  first tens of units overstates the rate at hundreds or thousands (§ 1.4).

So the evidence that bears on Electron is total unit cost, measured at
hundreds to thousands of units, on an automated line.

### 1.2 The measured rates found

| Product | What was measured | Volume | Learning rate a doubling | Source | Tag |
|---|---|---|---|---|---|
| Aircraft (Wright, 1936) | labor hours, cumulative average | early production | 20% | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2; [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/) | [FACT], analogue |
| Aerospace (NASA data) | not stated | not stated | about 15% | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2 ([Wikipedia](https://en.wikipedia.org/wiki/Experience_curve_effect)) | [FACT-SS], analogue |
| Cross-industry (BCG); shipbuilding; repetitive electronics | not stated | not stated | 10 to 25%; 15 to 20%; 5 to 10% | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2 | [FACT-SS], analogue |
| Li-ion battery packs; solar modules | price | decades, millions of units | about 18%; about 20% | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2 | [FACT], analogue |
| F/A-18E/F Super Hornet | unit flyaway cost | 554 units, FY1997 to FY2013 | 14% (an 86% curve) | [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/) | [FACT-SS], analogue |
| F-22A Raptor | unit flyaway cost | 182 units bought, FY2000 to FY2009 | 14.6% (85.4%) | [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/) | [FACT-SS], analogue |
| F-35A Lightning II | unit flyaway cost | 135 units, FY2007 to FY2015 | 9% (91%) | [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/) | [FACT-SS], analogue |
| Liberty ships (Searle) | labor hours per ship | wartime series | 12 to 24% | [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/), review | [FACT-SS], analogue |
| C-141 (Womer and Patterson); EMB-120 airframe (Frischtak); L-1011 (Reinhardt) | as each study defines | program runs | 19 to 24%; 18 to 27%; 22.6% (curves of 76 to 81%, 72.7 to 81.8%, 77.4%) | [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/), review | [FACT-SS], analogue |
| Military and commercial aircraft, the literature's range | mixed | mixed | 15 to 20% (military curves of 80 to 85%); 15 to 30% (commercial, 70 to 85%) | [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/), review | [FACT-SS], analogue |
| SpaceX Raptor 2 against Raptor 1 | cost per engine | a redesign, not a series | about half | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.3 | [FACT-SS], analogue |
| Launch vehicles, liquid engines, solid motors, missiles, satellites | | | **no measured rate found** | searched: NASA, RAND, GAO, defense cost literature | [UNKNOWN] |

The search reached the right literature: NASA's cost-estimating material,
RAND's work on production-rate models, the defense cost-estimating
association's papers on missiles, and the Aerospace Corporation's and IDA's
constellation studies. Every source holding a measured launch-vehicle,
engine, missile or satellite slope was a PDF on NASA's technical server,
DTIC or a conference archive, outside the no-download rule (open questions).
Two findings from those searches are usable without their numbers. The
university cost-estimating courses the search found assume a fixed aerospace
curve for launch vehicles, a convention, not a measurement. The Aerospace
Corporation notes that no constellation has yet built satellites in the
thousands, so the high-volume regime for space hardware is unmeasured. Both
are search summaries, not fetched, and enter here only as leads.

The fighter series are the closest measured evidence. They are complex
aerospace hardware, total unit cost, hundreds of units, modern lines. They
give 9 to 15% a doubling, and the newest line (F-35A) gives the lowest.

### 1.3 Falcon 9 as a case

SpaceX publishes no costs. What exists are prices, two executive statements
and analysts' estimates. Price history is not cost history.

- **Price** rose: $49.9M to $56M (2010), $56.5M (2013), $61.2M (2014), $62M
  (2016), $74M (2026) ([Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9))
  [FACT-SS].
- **Cost statements:**
  - Musk (Aviation Week interview, May 2020): a reused Falcon 9's marginal
    cost about $15M, of which about $10M is a new upper stage; booster
    refurbishment $250,000 ([elonX](https://www.elonx.net/how-much-does-it-cost-to-launch-a-reused-falcon-9-elon-musk-explains-why-reusability-is-worth-it/),
    reporting the interview) [FACT-SS].
  - SpaceX's COO: about $12M per second stage, attributed to the COO; no primary or dated source found: unverified, 06 § 2.2 ([Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9)).
  - Wikipedia gives 2024 estimates of the internal cost a launch at $15M to
    $28M [FACT-SS, estimates].
  - An analyst in February 2026 ([NextBigFuture](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html),
    Brian Wang) puts the upper stage at about $7M "now" ($7M to $9M); he
    says old estimates were $10M and Merlin engines are cheaper now. He also
    gives a booster build of about $30M, a reused marginal launch of about
    $10.5M to $11M, and 170 upper stages built in 2025 [ESTIMATE].
- **Reuse separated.** The booster (about $30M) is spread over many flights
  and refurbished for $0.25M to $1M, so most of the fall in Falcon 9's cost
  per flight is reuse, not learning. The expendable upper stage is the clean
  learning line. It went from $10M to $12M (2020, or undated) to an
  analyst's $7M to $9M (2026) while output rose to about 170 a year, a fall
  of 10% to 30% on the sourced points [DERIVED: 9/10 and 7/10]; 06 § 2.2 turns it into a rate: 3% to 12% a doubling nominal, 11% to 20% real. Falcon 9 had flown 710 times (Falcon 9 only; 724 with Falcon Heavy, 06) by 7
  December 2026 ([Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9)).
  The rate per doubling is answered by 06 § 2.2. The two ends are also on different bases: a CEO's figure and an
  outside estimate.

What the case shows is direction. Learning on an expendable stage made at
about 170 a year continues, but the fall it shows is modest: 10% to 30% on the sourced points over
about six years of rising output. Most of Falcon's cost drop came from reuse,
which Electron does not fly today.

### 1.4 Learning rates are not constant

- A 2024 analysis of 87 technology datasets found little correlation between
  a dataset's past and future learning rates
  (`research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md`
  § 2.5, [Construction Physics](https://www.construction-physics.com/p/how-accurate-are-learning-curves))
  [FACT].
- The jet-fighter study finds learning greatest at the start of production,
  with most of the improvement in the early units
  ([Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/)) [FACT-SS].
- **Forgetting.** Benkard's study of the Lockheed L-1011 models experience
  that depreciates over time; with forgetting modeled, the estimated learning
  rate spans 18 to 53% ([NBER w7127](https://www.nber.org/papers/w7127), as
  reviewed in [Bongers 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/);
  the NBER page timed out) [FACT-SS]. Bongers finds experience on the F-22A
  and F-35A lines depreciating fully within a year. For a line, a slowdown
  loses experience as well as volume.
- **Rate effects are a different law.** Cost can also fall with the *annual*
  rate (tooling, supplier volume pricing, no changeovers). The defense
  literature models a rate term beside the learning term; RAND did the early
  empirical work. The search found the model but no fetchable slope [UNKNOWN].
  The earlier analysis's "15 to 20% per rate doubling" is a rate effect, not
  Wright's law (§ 6).

### 1.5 The defensible range for a mass-produced small rocket

**5 to 15% a doubling of cumulative rockets built, central about 10%, for
Electron's variable cost from about 100 rockets onward** [ESTIMATE].

- **The ceiling, 15%.** Complex aerospace hardware measured on total unit cost
  at hundreds of units learns 9 to 15% a doubling (§ 1.2). That is the
  aerospace convention's 15%. Wright's 20% and the Liberty ships' 12 to 24%
  are labor hours and early units, which overstate a total-cost rate.
- **The floor, 5%.** Electron's line is already automated. The composite
  parts take about 12 hours on Rosie, against over 400 by hand, and the
  engine parts print in about 24 hours
  (`research/rocket_lab/manufacturing_capability_2026.md` § 1.1 and § 1.2).
  Machine-paced work is closer to repetitive electronics, which learns 5 to
  10% (`research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2.2), than to touch-labor assembly
  [ESTIMATE]; and the newest fighter line learns the slowest (9%).
- **The volume.** Electron is about 100 rockets and 1,000 engines in (§ 2).
  The early doublings, where learning is fastest, are spent (§ 1.4).
- **What would push it past 15%.** A redesign that removes parts (Raptor 2
  cost about half of Raptor 1), supplier volume pricing at a higher annual
  rate, or a new production method: rate effects and step changes, not
  Wright's law, and none announced for Electron [UNKNOWN].

Against the repository:

- The `RLDC-WRIGHTS-LAW-BAND` row carries 10 to 25%, "weighted toward the
  shallow end", aerospace near 15%. This range sits at and below that
  shallow end, for a line already about 100 rockets in. Consistent, a
  little lower.
- The Neutron cost study (`research/rocket_lab/neutron/launch_cost_economics.md`
  § 2.2, "Cadence sensitivity") applies a progress ratio of about 85 to 90%
  over the four to five doublings from 5 to 100 launches a year. Those
  are doublings of the annual rate, not of
  cumulative units: a rate effect under Wright's name. Cumulative doublings
  depend on the years elapsed (§ 6). This is a method contradiction, flagged,
  not corrected here.

Against the thesis: A1 is falsified if learning runs "far below 10% a
doubling". The central estimate sits on that line and the range reaches 5%,
so A1 is at risk, not falsified.

## 2. Rocket Lab's own evidence

### 2.1 Rutherford engines built and flown

| Date | Count | Source | Tag |
|---|---|---|---|
| 31 Jan 2018 | 500th test fire; about 19,000 s of cumulative firing since December 2013; 40 flight-ready engines produced | Rocket Lab's release ([page](https://rocketlabcorp.com/news/updates/rocket-lab-reaches-500-rutherford-engine-test-fires), search excerpt; it refused the fetch) | [FACT-SS] |
| 10 Jul 2019 | 100 flight-ready engines; over 28,000 s of engine test time; seven launches; a plan to build 200 more in the next twelve months | [3D Printing Industry, 10 Jul 2019](https://3dprintingindustry.com/news/rocket-lab-celebrates-100th-3d-print-of-its-rutherford-engine-158380/); Rocket Lab and The Fabricator, cited in `research/rocket_lab/manufacturing_capability_2026.md` § 1.1 | [FACT] |
| ~~Apr 2024~~ | ~~369 flown~~ Struck as contradicted: 42 flights by 2023-12-31 (01 § 1) put at least 420 engines in flight. Cause: Wikipedia's own arithmetic, 47 flights × 10 - 1, gives 469 (06 § 3) | ~~[Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)); its own reference's title gives another count, and 369 is below the launch count's implication~~ | ~~[FACT-SS], doubtful~~ |
| late 2025 | over 800 flown, across 70+ launches | VoxelMatters, cited in `research/rocket_lab/manufacturing_capability_2026.md` § 1.1 | [FACT-SS] |
| 16 May 2026 | the 1,000th built | Rocket Lab on X, 3D Printing Industry and VoxelMatters, cited in `research/rocket_lab/manufacturing_capability_2026.md` § 1.1; [Metal-AM, 21 May 2026](https://www.metal-am.com/rocket-lab-produces-its-1000th-rutherford-engine/) (search excerpt) | [FACT] |
| 2026 | a goal of 1,000 printed engines launched by year end | [Metal-AM](https://www.metal-am.com/rocket-lab-produces-its-1000th-rutherford-engine/) (search excerpt) | [FACT-SS] |

[DERIVED]:

- From 100 built (July 2019) to 1,000 (May 2026) is 3.3 doublings
  (log2 10) in about 6.9 years, about 130 engines a year on average.
- Ten engines fly on each Electron, so 101 flights by 27 November 2026 used
  about 1,010 engines. Engines flown passed 1,000 near November 2026, six
  months after the 1,000th was built.
- **The print time** for the primary components is about 24 hours
  (`research/rocket_lab/manufacturing_capability_2026.md` § 1.1) [FACT].
- **Rutherford's unit cost** is not stated by Rocket Lab or any source found.
  Wikipedia's "designed to be simple and cheap to produce" carries no
  citation [UNKNOWN].

**Built and flown, reconciled.** `research/rocket_lab/electron/electron_specs.md`
§ 4 says Rocket Lab "has cited approaching its ~1,000th Rutherford engine
flown". The manufacturing study (§ 1.1) has the 1,000th *built* in May 2026
and over 800 flown by late 2025. Both hold: about 1,000 built by May 2026,
about 1,000 flown by November 2026 [DERIVED], and a stated goal of 1,000
launched by the end of 2026.

### 2.2 Electron's production rate

| Date | Statement | Source | Tag |
|---|---|---|---|
| Oct 2018 | a factory large enough for more than 50 rockets a year | [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) (citing Everyday Astronaut) | [FACT-SS] |
| Nov 2019 | the objective: cut the Electron manufacturing cycle to seven days | [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) (citing SpaceNews and Forbes) | [FACT-SS] |
| Nov 2019 | Rosie the Robot: an Electron's composite parts in about 12 hours, against over 400 by hand | `research/rocket_lab/manufacturing_capability_2026.md` § 1.2 (three sources) | [FACT] |
| undated | a rocket off the line every 18 to 20 days | `research/rocket_lab/manufacturing_capability_2026.md` § 1.2 (Interesting Engineering) | [FACT-SS] |
| 2025 | 21 Electron launches, a record | `research/rocket_lab/manufacturing_capability_2026.md` § 1.2 | [FACT] |
| 26 Feb 2026 | "banging Electrons out every 11 to 13 days now" (Peter Beck); the production team directed to build "significantly more rockets in 2026 than in 2025" (Adam Spice) | [Q4 2025 call](https://www.fool.com/earnings/call-transcripts/2026/02/26/rocket-lab-rklb-q4-2025-earnings-call-transcript) | [FACT-SS] |
| 14 to 27 Nov 2026 | the 100th Electron flight on 14 Nov; the 22nd of 2026 on 27 Nov, three of them HASTE; 101 flown | [Satnews, 29 Nov 2026](https://satnews.com/2026/11/29/rocket-lab-sets-annual-electron-launch-record-with-nov-26-synspective-flight/); [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) | [FACT] |

[DERIVED]: one rocket every 11 to 13 days is 28 to 33 a year (365/13 and
365/11), about 0.6 of the 2018 factory's stated 50. The line has room. It has
not yet been pushed to the 100 a year the hypothesis starts from. The filings: 24 built in 2025 and 17 in the nine months to 2026-09-30 (22.7 a year), 44% to 46% of 52 (05 § 7; 08 § 3.1).

### 2.3 Rocket Lab on cost and volume

- **Fixed-cost absorption** (the CFO, Adam Spice, 26 February 2026,
  [Q4 2025 call](https://www.fool.com/earnings/call-transcripts/2026/02/26/rocket-lab-rklb-q4-2025-earnings-call-transcript)):
  - The quarter's margin gain was "primarily driven by an increase in
    Electron fixed cost absorption due to the increased launch cadence".
  - "The most important thing in the launch business is rate."
  - Electron "has been a great margin expansion story", and Neutron should
    follow a similar curve.
  - HASTE launches are priced higher but carry "a lot more mission
    assurance", at a similar margin percentage.

  [FACT-SS]
- **Variable cost falling with units built.** No dated Rocket Lab statement
  was found [UNKNOWN]. The statements above are about amortization, the
  thesis's first force, not Wright's law, its second.
- **The 2014 plan**: $1M to build (§ 4.1).
- **Development**: Peter Beck put the cost of reaching orbit at $100M
  (a tweet, via [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)))
  [FACT-SS].

The Launch Services cost series is topic 01's. A measured Electron learning
rate would need that series by cumulative rockets, with fixed absorption
taken out (open questions).

## 3. The floor, from the bottom up

The floor comes in three layers, named apart. The **raw-commodity floor** is
the materials alone. The **hardware floor** is everything in the rocket as
built: materials, bought components, conversion labor and acceptance test.
The **all-in floor** adds per-launch operations and the amortized fixed pool,
and is the thesis's floor (A2) and the red-flag line.

### 3.1 Electron's dry mass

| Part | Mass | Source | Tag |
|---|---|---|---|
| Liftoff | 13,000 kg | [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) (Rocket Lab's guide, 2022); `research/rocket_lab/electron/electron_specs.md` § 2 | [FACT] |
| Ten Rutherfords | 350 kg (10 × 35 kg) | [Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)) (infobox, uncited) | [DERIVED] on [FACT-SS] |
| First stage, dry | about 950 kg | a fan account's estimate ([Everything Rocket Lab thread](https://twtext.com/article/1387111794603352064), search excerpt) | [ESTIMATE] |
| Second stage, dry | not published | | [UNKNOWN] |
| Kick stage, dry | 40 kg | Rocket Lab's Electron Payload User's Guide, in a search excerpt whose version is not established (the guide's PDFs, such as [version 8.0](https://rocketlabcorp.com/assets/Rocket-Lab-Electron-Payload-User-Guide-8.0.pdf), were not fetched) | [FACT-SS, excerpt] |
| Fairing | 44 kg | [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) (uncited) | [FACT-SS] |
| Batteries | mass not published; lithium polymer; the first stage's supplies over 1 MW; the second stage flies three packs and drops two when spent | [Wikipedia: Rutherford](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine)); [Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket)) (citing Spaceflight101, 2017) | [FACT-SS]; mass [UNKNOWN] |

**Total dry, about 1,000 to 1,500 kg** [ESTIMATE]. The first stage, kick
stage and fairing give about 1,030 kg before the second stage. The earlier
analysis's "~1,300 kg dry rocket" would leave about 270 kg for the second
stage and its battery packs [DERIVED]. That is consistent with these parts,
not verified by them. Its "roughly 90%" of liftoff mass as propellant follows
from its own 1,300 kg: (13,000 - 1,300) / 13,000 [DERIVED]. Its battery mass
(135 to 200 kg) has no source here [UNKNOWN].

### 3.2 The lines with a sourced price (the raw-commodity floor)

- **Propellant.** About 11,200 to 12,000 kg a launch [DERIVED: 13,000 kg less
  1,000 to 1,500 kg dry and up to 300 kg of payload]. Prices: liquid oxygen
  about $0.20 a kg, and RP-1 about $0.70 a kg after renegotiation, against $2
  in SpaceX's early years
  ([NextBigFuture, Feb 2026](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html),
  unattributed) [ESTIMATE, one source]. Bracket without the mixture ratio:
  all of it at the LOX price is $2,240 (11,200 × $0.20); all of it at $2 is
  $24,000 (12,000 × $2) [DERIVED]. The earlier analysis's $20k to $40k is at
  or above the top of this bracket. Either way it is under 3% of a $1M floor.
- **Battery cells.** At over 1 MW, each minute of first-stage burn draws over
  16.7 kWh (1 MW × 60 s = 60 MJ) [DERIVED]. Electron's burn durations were
  not fetched [UNKNOWN], so for a burn of a few minutes the energy is tens of
  kWh. BloombergNEF's December 2025 survey put the average pack at $108 a kWh (2025 dollars; about $111 in 2026 dollars, 06 § 1.2)
  ([BNEF release](https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour-despite-rising-metal-prices-bloombergnef/),
  its headline; the page was not fetched) [FACT-SS]. At that price 50 kWh is
  $5,400 [DERIVED]. Aerospace high-power cells cost more by a multiple not
  found [UNKNOWN]. For 50 kWh of cells to reach $1M they would need to cost
  $20,000 a kWh [DERIVED threshold], so batteries cannot set the floor.
- **Carbon composite.** No verified price was found. The search returned
  only market-report aggregators [UNKNOWN]. Threshold: for about 600 to 700
  kg of composite (the earlier analysis's figure, unverified) to cost $0.5M in
  material, it would have to cost $710 to $830 a kg [DERIVED].
- **Engine alloy and printing.** No feedstock or machine-hour price was
  found [UNKNOWN]. The print time, about 24 hours for an engine's primary
  parts, is known (§ 2.1).
- **Avionics, valves, sensors, pressurization, separation systems, the kick
  stage's Curie engine and avionics.** No published price [UNKNOWN].

**The raw-commodity floor.** The lines with sourced prices total tens of
thousands of dollars. The earlier analysis's $0.25M to $0.45M "raw commodity
floor" cannot be verified, since its inputs carry no source, but it is
plausible as an order of magnitude. It is not the binding floor either way. Wave 2 measures the raw materials at $26,990 to $175,714 a launch, 0.6% to 5.4% of today's variable (propellant $2,240 to $27,140, cells $1,914 to $18,028; 06 § 1.5).
The binding cost is conversion (labor, machine time, test) and bought
components, whose prices are not published.

### 3.3 The hardware floor, by analogue (cost per kilogram)

With no published bill of materials, the hardware floor comes from hardware
of similar complexity mass-produced at hundreds to thousands a year, costed
per kilogram of hardware. Every row is an analogue.

| Analogue | Cost | Mass | Per kg | Volume | Tag |
|---|---|---|---|---|---|
| JASSM-ER cruise missile | $1.04M (FY2020); $1.665M (AGM-158B-2, FY2024); $1.5M (2026) | about 1,200 kg (Wikipedia's estimate) | $870 to $1,390 | 3,360 built; JASSM and LRASM over 500 a year (2023), planned 1,000 | [FACT], [DERIVED] |
| JASSM baseline (AGM-158A) | $698,000 (FY2017) | 1,021 kg | about $680 | about 7,500 JASSM of all kinds built | [FACT-SS], [DERIVED] |
| Barracuda-500, an affordable-mass cruise missile (FAMM) | $100k to $450k published or derived; $150k the Enterprise Test Vehicle's bulk target and the 2027 production cost Trae Stephens (Anduril's executive chairman) gave; the surface-launched Barracuda-500M reported at about $200k, no contract value published (corrected 2026-12-08, validation: Quwa's page fetched again; its cost table gives the $150k both ways, its FAQ only as the test vehicle's target) | about 200 kg (compiled from references; may be inaccurate) | $500 to $2,250; $750 at the target | Anduril states "high single-digit thousands" a year by end 2026; not yet in series production (Sep 2026) | [FACT-SS], [DERIVED] |
| Falcon 9 upper stage | $7M to $12M (§ 1.3) | 3,900 kg empty | $1,800 to $2,560 (to $3,100 only on the unverified $12M) | about 170 in 2025 | [FACT-SS] and [ESTIMATE], [DERIVED] |
| Falcon 9 booster | about $30M (estimates) | 25,600 kg empty | about $1,170 | reused; few built a year | [ESTIMATE], [DERIVED] |

Sources: [Wikipedia: JASSM](https://en.wikipedia.org/wiki/AGM-158_JASSM)
(citing budget documents and Air & Space Forces Magazine);
[Air & Space Forces, 29 Apr 2026](https://www.airandspaceforces.com/air-force-5-year-plan-12b-28000-cheap-cruise-missiles/);
[Quwa, 16 Sep 2026](https://quwa.org/north-america/profile-anduril-barracuda-autonomous-air-vehicle-family/);
[Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9); the Falcon
sources of § 1.3.

Applied to Electron's 1,000 to 1,500 kg [DERIVED]:

- JASSM-ER: $0.87M to $2.1M.
- Falcon 9's booster: $1.2M to $1.8M.
- The missile target ($750 a kg): $0.75M to $1.1M.
- Falcon 9's upper stage: $1.8M to $4.6M.
- At the central 1,300 kg: $1.1M to $1.8M on JASSM-ER, $1.5M on the
  booster, $1.0M on the target, $2.3M to $3.3M (to $4.0M only on the unverified $12M) on the upper stage.

**The hardware floor at hundreds a year has two readings** [ESTIMATE]:

- **Reading 1, missiles and Falcon 9's booster: about $1.0M to $2.0M a
  rocket.** Its low edge rests on a missile *target* not yet reached in
  production; JASSM-ER, in production, gives $1.1M to $1.8M at 1,300 kg.
- **Reading 2, Falcon 9's upper stage: $2.3M to $3.3M (to $4.0M only on the unverified $12M)** at 1,300 kg. It is
  the only expendable rocket stage in the table, and the only one built near
  the hypothesis's cadence (about 170 in 2025). It crosses the thesis's $2.5M
  line before any operations.

The evidence does not rank them. S1 § 8 (a), 2026-12-08: today's whole variable cost ($3.2M to $4.3M) rules out reading 2's upper half; the readings are points at their own volumes. The caveats below mostly lean toward the
second:

- **For reading 2.** Cost grows more slowly than mass, so lighter hardware
  costs more per kilogram. This is general cost-estimating practice; no
  fetched source gives its exponent. Electron (about 1,300 kg) is a third of
  the upper stage's mass.
- **For reading 2.** Electron is dense in engines: ten in about 1,300 kg, 350
  kg of engines, about 27% of its dry mass [DERIVED].
- **For reading 2.** Today's Electron costs about what the upper stage does
  per kilogram: the earlier analysis's unverified $3.2M variable cost on about
  1,300 kg is about $2,460 a kg [DERIVED], against $1,800 to $2,560 (to $3,100 only on the unverified $12M).
- **For reading 1.** The missile figures are prices to the government, which
  include the contractor's margin, so they overstate cost.
- **For reading 1.** Rocket Lab's automation (printing, Rosie) and its simple
  electric-pump engine pull cost down. The upper stage's figures are a CEO's
  2020 number, a COO's undated one and an analyst's estimate, not audited
  costs.

### 3.4 The all-in floor

The all-in floor is the hardware floor plus per-launch operations (range,
crews, propellant loading, integration) plus the amortized fixed pool.
Topics 01 and 03 measure those two; they are [UNKNOWN] here. Against the
thesis's A2 line (falsified by a floor well above about $2.5M a launch):

- **Reading 1** (hardware $1.0M to $2.0M) leaves $0.5M to $1.5M a launch for
  operations and the pool [DERIVED: 2.5 - 2.0 and 2.5 - 1.0].
- **Reading 2** (hardware $2.3M to $3.3M (to $4.0M only on the unverified $12M)) leaves none: the line is crossed
  before operations.

01 and 03 have since sized operations and the pool (S1 § 8 (b)); A2 stays open on the hardware reading (open questions).

### 3.5 The earlier analysis's floor, checked

| Its claim | Finding | Tag |
|---|---|---|
| Raw commodity floor $0.25M to $0.45M | unverified, inputs unsourced; plausible order of magnitude; not binding | [UNKNOWN] |
| Propellant $20k to $40k | high: about $2k to $24k | [DERIVED] |
| About 1,300 kg dry, 10 engines about 350 kg | consistent with the parts found; 350 kg follows from 35 kg an engine | [ESTIMATE]; [DERIVED] |
| Batteries 135 to 200 kg | no source found | [UNKNOWN] |
| Orbital reliability floor $1.0M to $1.5M all-in | reachable only in the low half of reading 1 (hardware $1.0M to $1.5M, before operations and the pool). It needs hardware near $750 a kg, the low-cost missile *target*; JASSM-ER in production sits at $870 to $1,390 a kg and Falcon 9's upper stage at $1,800 to $2,560 (to $3,100 only on the unverified $12M) | [ESTIMATE] |

## 4. Anchors for the floor

### 4.1 The Bessemer Venture Partners memo (2014)

The memo, from David Cowan and Sunil Nagaraj to the BVP Group, is dated 18
October 2014 ([BVP memo](https://www.bvp.com/memos/rocket-lab)) [FACT-SS, the
primary document]. Its words: "Electrons will cost $1M to build and will sell
for $4.9M." Its context:

- a rocket for 100 kg payloads, flown weekly, at $5M a rocket;
- a price of $49K a kg, set at what rideshare customers then paid;
- a vehicle designed for volume production ("the T Model Ford of space");
- a plan for 13 launches by the end of FY2016 (March 2017).

**What it is.** The $1M is the build cost the 2014 plan expected, before the
first flight (Electron first flew in May 2017, per
[Wikipedia: Electron](https://en.wikipedia.org/wiki/Electron_(rocket))), for
a 100 kg design. It is in 2014 dollars, and the memo carries no "eventually"
or "at scale". The earlier analysis's "projected Electron could eventually
cost $1M to build at scale" is a paraphrase that adds a condition the memo
does not state.

**One more observation.** The memo's planned price, $4.9M, is the same figure
the earlier analysis gives as Electron's 2026 cost per launch (unverified;
topic 01).

### 4.2 Mass-produced cruise missiles

The numbers are in § 3.3. The earlier analysis's claims, checked:

- **JASSM-ER "roughly $1.4M per unit".** Consistent: $1.04M (FY2020) to
  $1.665M (FY2024) in Wikipedia's budget citations, and $1.5M apiece in Air &
  Space Forces (29 April 2026) [FACT].
- **"A comparable ~1,300 kg weight class".** JASSM-ER is about 1,200 kg
  (an estimate) [FACT-SS]: close.
- **"Affordable Mass" programs "aim for ~$200k to $250k per unit".** Inside
  the published $100k to $450k [FACT-SS]. The FY2027 to FY2031 budget lines
  average about $454k a round: $355M for 1,000 in FY2027, rising to $4.13B
  for 7,990 in FY2031 [DERIVED from Air & Space Forces]. Air & Space Forces
  also reports an earlier aim of $100,000 a round.
- **The weight class is wrong for the affordable-mass missiles.** The
  Barracuda-500, which holds a seven-year FAMM framework, weighs about 200 kg (a
  compiled figure), not about 1,300 kg. Per kilogram, $500 to $2,250, it is
  no cheaper than JASSM-ER. A ~1,300 kg missile at $200k to $250k is not
  what the program buys. Contradiction.
- **Volume.** Contractors would need 1,000 to 2,000 missiles a year (Air &
  Space Forces), and Anduril claims single-digit thousands of Barracudas a
  year. That volume is like the 200 to 400 rockets a year in the hypothesis,
  times ten engines.

The earlier analysis also cites a Senate appropriations explanatory statement
at a download link. It was not fetched (the no-download rule) and is not
needed for these figures.

### 4.3 Other small launchers' build costs

None is published in any source found [UNKNOWN]. What exists are prices and
aims:

- Astra said in 2020 it aimed "to launch for as little as $1M per flight"
  ([TechCrunch headline, 3 Feb 2020](https://techcrunch.com/2020/02/03/rocket-startup-astra-emerges-from-stealth-aims-to-launch-for-as-little-as-1m-per-flight))
  [FACT-SS, an aim].
- Gunter's Space Page still carries Electron's early stated "cost of $4.9
  M", a price ([Gunter's Space Page](https://space.skyrocket.de/doc_lau/electron.htm),
  updated 27 November 2026) [FACT-SS].

No small launcher has shown a build cost near $1M.

### 4.4 What testing, inspection and quality assurance add

- **Every engine is fired before flight.** A refurbished Rutherford passed
  "all of the same rigorous acceptance tests" Rocket Lab gives every engine,
  including 200 seconds of firing and multiple restarts
  ([Satnews, 2 Sep 2022](https://satnews.com/2022/09/02/rocket-lab-successfully-completes-the-first-test-fire-of-a-reused-rutherford-engine/))
  [FACT-SS]. That is ten engine firings for every rocket.
- **Test time per engine.** The first 100 engines had over 28,000 s of test
  time, about 280 s an engine with development included [DERIVED from
  3D Printing Industry, 2019]. By January 2018 there had been 500 test fires
  for 40 flight engines (§ 2.1).
- **Mission assurance scales with the customer.** HASTE launches are priced
  higher with "a lot more mission assurance" at a similar margin percentage
  (§ 2.3).
- **The cost share** of test, inspection and quality assurance in an orbital
  rocket's unit cost was not found [UNKNOWN]. The NASA studies that break
  production cost down list factory test and inspection inside production
  cost, but their numbers are in PDFs not fetched.

The earlier analysis's "orbital reliability tax" is real in kind: every
engine fired, cryogenic proofing, traceability. Its size is not measured.

## 5. Today's fixed against variable split

- **No source gives Electron's split** [UNKNOWN]. The earlier analysis's
  illustrative $1.7M fixed (about $40M a year at 24 launches) and $3.2M
  variable has no source. The fixed pool is topic 03's and the cost series
  topic 01's.
- **What Rocket Lab says.** The CFO treats launch margin as a matter of
  rate and fixed-cost absorption (§ 2.3; 26 February 2026) [FACT-SS]. That is
  qualitative support for a material fixed share, the thesis's A3, with no
  size.
- **An analogue (weak).** For Falcon 9, Musk's 2020 marginal cost of a reused
  launch (about $15M) sits at the bottom of the 2024 estimates of the internal
  cost a launch ($15M to $28M) (§ 1.3). If the top estimate is a full cost,
  fixed and amortized costs are up to about half of it, at well over 100
  launches a year [DERIVED on estimates]. Even at Falcon's cadence, then, the
  fixed share does not vanish; the thesis's "negligible" needs topic 03's
  pool.
- **The launch-cost literature.** The 2012 National Academies review of the
  Reusable Booster System splits recurring launch cost into expendable
  hardware and the rest, by vehicle. Its page refused the automated fetch
  twice, so its figures are not carried (open questions).

## 6. A measurement: the Wright's law sensitivity

Script: `research/rocket_lab/electron/scale/measurements/wright_law_sensitivity_12_08.py`. Output beside
it: `research/rocket_lab/electron/scale/measurements/wright_law_sensitivity_12_08.txt`. Run with
`PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`, standard library only.
Illustrative throughout.

**Inputs.**

- The base is 100 Electrons built by the end of 2026. 101 had flown by 27
  November 2026 (UTC) (§ 2.2), rounded down; the vehicles built are a few more and
  not published.
- Cadences of 100, 200 and 400 a year, for 5 and 10 years.
- Learning rates of 5, 10, 15, 20 and 25% a cumulative doubling, on the unit
  curve.
- The dollar base is the earlier analysis's **unverified** $3.2M variable cost
  a launch.

**Doublings** [DERIVED]:

| Cadence | 5 years | 10 years |
|---|---|---|
| 100 a year | 600 built, 2.58 | 1,100 built, 3.46 |
| 200 a year | 1,100, 3.46 | 2,100, 4.39 |
| 400 a year | 2,100, 4.39 | 4,100, 5.36 |

**Variable cost of the last rocket, $M, on the unverified $3.2M** [DERIVED]:

| Case | 10% | 15% | 20% |
|---|---|---|---|
| 100 a year, 5 years | 2.44 | 2.10 | 1.80 |
| 200 a year, 5 years | 2.22 | 1.82 | 1.48 |
| 200 a year, 10 years | 2.01 | 1.57 | 1.20 |
| 400 a year, 10 years | 1.82 | 1.34 | 0.97 |

At 5% the 400-a-year, ten-year case is still $2.43M; at 25% it is $0.69M (the
full table is in the output).

**Where pure Wright meets the floor.** The output marks every case below
$1.0M, the low edge of reading 1's hardware floor (§ 3.3; the output calls
reading 1 the "hardware floor band"). Pure Wright cannot go
there: the floor binds. That happens only at 20% with 400 a year for ten
years ($0.97M), and at 25% from 200 a year for ten years or 400 a year for
five ($0.90M). At 10 to 15%, every case stays inside or above the band.

**Rockets needed** to bring the unverified $3.2M down, at 400 a year from
the end of 2026 [DERIVED]:

| Target | 10% | 15% | 20% |
|---|---|---|---|
| $1.5M | 14,616 rockets, 36 years | 2,532, 6.1 years | 1,052, 2.4 years |
| $1.3M | 37,469, 93 years | 4,661, 11.4 years | 1,641, 3.9 years |
| $1.0M | never (past 100,000) | 14,272, 35 years | 3,708, 9.0 years |

**The earlier analysis's own reading** [DERIVED]. It applies 15 to 20% per
doubling of the *annual rate* from 24 a year, a rate effect. That gives:

- 100 a year (2.06 rate doublings): $2.29M to $2.02M, matching its Tier 2
  ($2.1M to $2.3M).
- 200 a year (3.06): $1.95M to $1.62M.
- 400 a year (4.06): $1.65M to $1.29M.

Its Tier 3 ($0.9M to $1.3M variable) is reached only at the 20%, 400-a-year
corner ($1.29M). The $0.9M low end follows from neither rate: by the same
reading it would need about 5.7 rate doublings at 20%, a rate near 1,230 a
year [DERIVED: ln(0.9/3.2) / ln(0.8) = 5.69; 24 × 2^5.69 = 24 × 51.4].

**Reading.** The earlier analysis's Tier 3 needs either a sustained 15 to 20%
a cumulative doubling over thousands of rockets, or rate effects on top of
learning, which no fetched source measures. At the defensible central 10%,
Electron's variable cost on the unverified base stays near $1.8M to $2.0M
after ten years at 200 to 400 a year. If topic 01 finds today's variable cost
below $3.2M, every dollar figure scales down in proportion. The doublings and
factors do not move.

## Sources

Primary documents and statements:

- [BVP memo on Rocket Lab, 18 Oct 2014](https://www.bvp.com/memos/rocket-lab)
- [Rocket Lab Q4 2025 earnings call transcript, 26 Feb 2026 (Motley Fool)](https://www.fool.com/earnings/call-transcripts/2026/02/26/rocket-lab-rklb-q4-2025-earnings-call-transcript)
- [Rocket Lab: 500 Rutherford test fires, Jan 2018](https://rocketlabcorp.com/news/updates/rocket-lab-reaches-500-rutherford-engine-test-fires) (search excerpt; the page refused the fetch)
- [Rocket Lab Electron Payload User's Guide 8.0](https://rocketlabcorp.com/assets/Rocket-Lab-Electron-Payload-User-Guide-8.0.pdf) (search excerpt; a PDF, not fetched)
- [BloombergNEF battery price release, Dec 2025](https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour-despite-rising-metal-prices-bloombergnef/) (headline; not fetched)

Peer-reviewed and working papers:

- [Bongers 2017, "Learning and forgetting in the jet fighter aircraft industry", PLoS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC5619757/)
- [Benkard, "Learning and Forgetting: The Dynamics of Aircraft Production", NBER w7127](https://www.nber.org/papers/w7127) (the page timed out; cited through Bongers)

Press, analysts and reference works:

- [Satnews, 29 Nov 2026: Electron's annual launch record](https://satnews.com/2026/11/29/rocket-lab-sets-annual-electron-launch-record-with-nov-26-synspective-flight/)
- [Satnews, 2 Sep 2022: reused Rutherford test fire](https://satnews.com/2022/09/02/rocket-lab-successfully-completes-the-first-test-fire-of-a-reused-rutherford-engine/)
- [3D Printing Industry, 10 Jul 2019: the 100th Rutherford](https://3dprintingindustry.com/news/rocket-lab-celebrates-100th-3d-print-of-its-rutherford-engine-158380/)
- [Metal-AM, 21 May 2026: the 1,000th Rutherford](https://www.metal-am.com/rocket-lab-produces-its-1000th-rutherford-engine/) (search excerpt; the page refused the fetch)
- [Air & Space Forces Magazine, 29 Apr 2026: FAMM five-year plan](https://www.airandspaceforces.com/air-force-5-year-plan-12b-28000-cheap-cruise-missiles/)
- [Quwa, 16 Sep 2026: Anduril Barracuda profile](https://quwa.org/north-america/profile-anduril-barracuda-autonomous-air-vehicle-family/)
- [elonX: the cost of a reused Falcon 9 (Musk, Aviation Week, May 2020)](https://www.elonx.net/how-much-does-it-cost-to-launch-a-reused-falcon-9-elon-musk-explains-why-reusability-is-worth-it/)
- [NextBigFuture, Feb 2026: Falcon 9's true cost (Brian Wang, analyst)](https://www.nextbigfuture.com/2026/02/spacex-falcon-9-true-cost-to-launch-is-about-300-per-pound-which-is-25-of-selling-price-to-customers.html)
- [TechCrunch, 3 Feb 2020: Astra emerges from stealth](https://techcrunch.com/2020/02/03/rocket-startup-astra-emerges-from-stealth-aims-to-launch-for-as-little-as-1m-per-flight)
- [Gunter's Space Page: Electron](https://space.skyrocket.de/doc_lau/electron.htm)
- [Everything Rocket Lab thread on Electron (fan account)](https://twtext.com/article/1387111794603352064) (search excerpt)
- [Wikipedia: Electron (rocket)](https://en.wikipedia.org/wiki/Electron_(rocket))
- [Wikipedia: Rutherford (rocket engine)](https://en.wikipedia.org/wiki/Rutherford_(rocket_engine))
- [Wikipedia: Falcon 9](https://en.wikipedia.org/wiki/Falcon_9)
- [Wikipedia: AGM-158 JASSM](https://en.wikipedia.org/wiki/AGM-158_JASSM)
- [Wikipedia: Experience curve effect](https://en.wikipedia.org/wiki/Experience_curve_effect) (through the repository)
- [Construction Physics: how accurate are learning curves](https://www.construction-physics.com/p/how-accurate-are-learning-curves) (through the repository)
- [National Academies, Reusable Booster System review (2012), chapter 6](https://www.nationalacademies.org/read/13534/chapter/6) (refused the fetch; not carried)

The repository (paths from the repo root):

- `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` § 2
- `research/rocket_lab/neutron/launch_cost_economics.md` § 2 and § 5 ("The credible cost floor")
- `research/rocket_lab/manufacturing_capability_2026.md` § 1.1 and § 1.2 (its own sources: Rocket Lab, The Fabricator, VoxelMatters, 3D Printing Industry, 3D ADEPT, SpaceNews, Space.com, TechCrunch, Interesting Engineering)
- `research/rocket_lab/electron/electron_specs.md` § 2 to § 4
- `research/SOURCE_INDEX.md`, row `RLDC-WRIGHTS-LAW-BAND`

## Open questions and uncertainties

1. **Electron's stage dry masses.** The user's guide (a PDF) and Rocket Lab's
   own materials hold them. The 950 kg first stage is a fan's estimate, and
   the second stage's dry mass and the battery mass are [UNKNOWN]. Every
   cost-per-kilogram anchor divides by this.
2. **A measured slope for rockets, engines, motors, missiles and satellites.**
   The candidates are all PDFs outside the no-download rule: NASA's
   cost-estimating tables (including the slopes by cost element, labor
   against raw materials and bought parts), the defense cost association's
   paper on production rates (missile slopes, Hellfire II), RAND's production
   studies, the Aerospace Corporation's high-volume satellite paper and IDA's
   constellation cost study. An HTML copy, or the investor's go on fetching a
   PDF, would settle § 1's widest gap.
3. **A measured Electron rate.** Answered by M4 and S1 § 8 (c). Topic 01's cost series, set against
   cumulative rockets (§ 2.2) with fixed absorption taken out, would give the
   first measured Electron rate. That is a synthesis task.
4. **Rutherford's unit cost, the battery energy and the cell type, the
   composite and alloy prices, and the avionics.** None is published. The
   raw-commodity floor stays a bracket.
5. **The test and quality-assurance share** of an orbital rocket's unit cost,
   and the National Academies 2012 split of recurring launch cost by
   vehicle: both refused or are PDFs.
6. **Falcon 9's upper-stage rate.** Dated cumulative counts for 2020 and 2026
   on one cost basis would turn the 10% to 30% fall into a rate per doubling. Answered by 06 § 2.2.
7. **Which hardware reading holds.** Reading 2 (Falcon 9's upper stage)
   puts Electron's hardware at $2.3M to $3.3M (to $4.0M only on the unverified $12M), above the thesis's $2.5M line;
   reading 1, at $1.0M to $2.0M, below it. Whether a small rocket's cost per
   kilogram runs above or below a large upper stage's is the floor's widest
   uncertainty, and it decides A2: the general rule (cost grows more slowly
   than mass) says above; Rocket Lab's automation says below. A published
   Electron or Rutherford build cost would settle it. Answered in part by 06 § 1.7 and § 6.
8. **Rate effects.** How much higher annual rates cut cost beyond cumulative
   learning (supplier pricing, tooling) is modeled in the defense literature
   but not measured here. It decides whether the earlier analysis's
   rate-doubling reading has any support. Answered by 06 § 2.7.
9. **The JASSM budget scope.** A search summary reported a higher FY2026 JASSM
   unit figure, at system level, than the $1.5M flyaway-type figures. It was
   not fetched; the scope needs checking before the higher figure is used. Answered by 06 § 2.5.
10. **Status-dependent items, dated.** Electron's flight count (101 by 27 Nov
    2026), the production rate (February 2026) and FAMM (not yet in series
    production in September 2026) will move. BloombergNEF's 2026 survey (2
    December 2026) was seen only as a headline teaser and was not read. Answered by 06 § 1.2.
11. **Not searched, at the 20-search bound.**
    - The launch-cost literature on fixed against variable splits: the
      planned search for § 5 never ran. The National Academies page
      surfaced from another search and refused the fetch.
    - A second source for LOX and RP-1 prices.
    - The price of high-power lithium-polymer cells.
    - Dated Falcon 9 counts for 2020.
        - Electron's stage burn times.
    Answered by 06 § 4 (the fixed-against-variable literature).
    - Rocket Lab's 2021 investor materials on Electron's cost.

## Terms

- **Unit curve, cumulative-average curve**: the two forms of a learning curve: the cost of the Nth unit, or the average over all N units; a cost per launch follows the unit curve.
- **Total unit cost, labor hours**: what a learning rate measures: everything in the unit, or the touch labor alone, which learns faster.
- **Rate effect**: cost falling with the annual production rate (tooling, supplier volume, no changeovers), separate from Wright's cumulative learning.
- **Organizational forgetting**: experience that depreciates with time or a production gap, so unit cost can rise again.
- **Unit flyaway cost**: the cost of one aircraft as delivered, without support and development; the measure in the fighter learning study.
- **Raw-commodity floor**: the cost of a rocket's materials alone (propellant, cells, composite, alloy).
- **Hardware floor**: the cost of a rocket as built at volume: materials, bought components, conversion labor and acceptance test.
- **All-in floor**: the hardware floor plus per-launch operations and the amortized fixed pool; the thesis's floor (A2).
- **Fixed-cost absorption**: Rocket Lab's term for spreading the launch program's fixed costs over more launches (amortization).
- **Acceptance test**: the firing every flight Rutherford passes before it flies (200 seconds with restarts).
- **Rosie the Robot**: Rocket Lab's robotic cell that machines an Electron's composite parts in about 12 hours.
- **BVP (Bessemer Venture Partners)**: the venture firm whose 2014 memo set out the case for investing in Rocket Lab.
- **JASSM-ER (AGM-158B)**: Lockheed Martin's extended-range stealthy cruise missile, about 1,200 kg, built at hundreds a year.
- **FAMM (Family of Affordable Mass Munitions, in Air & Space Forces' words; also reported as Missiles)**: the US Air Force program buying low-cost cruise missiles by the thousand, from FY2027.
- **Barracuda-500**: Anduril's low-cost cruise missile, about 200 kg, holder of a seven-year FAMM framework.
- **ETV (Enterprise Test Vehicle)**: the Air Force effort behind the low-cost cruise missile designs, with a bulk target of $150,000 a round.
- **Tier 1, Tier 2, Tier 3**: the earlier analysis's three cadences (about 24, 100 and 200 to 400 launches a year).
- **Analogue**: a number from another product, used as evidence for Electron only with that label.
