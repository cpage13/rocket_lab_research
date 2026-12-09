# Electron's economics, 2020 to 2026, from the filings

Wave 1, topic 01 of the Electron-at-scale feasibility study (`research/vision/electron_thesis.md`,
Revision 0). As of 2026-12-08. Status: reviewed (linted twice; the sources behind the tables re-checked before the move (2026-12-08)).

Corrected 2026-12-08, lint 1 fixes 10 and 11: the 101st flight's date marked UTC (Satnews: 26 November); the H1 2026 build count noted in open question 7; bare research file names given their paths.

Corrected 2026-12-08, lint 2 fix d10: the Key figures tags for the cost-per-launch series; answers from wave 2 noted in open questions 1, 2, 3, 7 and 9.


Tags: [FACT] two or more independent sources agree (a filing plus a press or
analysis site that read it, or two separate filings); [FACT-SS] one source
(for a filing number, the filing alone, even when read in two renderings);
[DERIVED] arithmetic shown; [ESTIMATE]; [UNKNOWN] (never invented). Money is
US dollars; the filings report thousands, shown here in millions. Rocket
Lab's "gross profit" and "gross margin" are its terms, quoted as such; they
leave out R&D and SG&A, so neither is the charter's full-cost margin.

## Summary

**A caution first (not yet a red flag).** On Rocket Lab's own measure, cost
per launch fell from $7.5M (2022) to $7.0M, $5.7M and $4.8M (2025) as the
yearly launches rose from 9 to 21, then held at $4.9M through the first nine
months of 2026, at a 24-a-year pace (18 launches) (Rocket Lab's MD&A; each
year's tag is in the key figures). The same nine months against the nine
months of 2025 still fell, $5.5M to $4.9M, on 14 to 18 launches [FACT]. The
flat reading leans on 2025's fourth quarter, whose implied cost per launch is
about $3.4M (rounding bounds $3.15M to $3.65M), the lowest of any period
[DERIVED]. On the segment totals over launches the decline continues:
$5.67M (2024), $5.61M (2025), $5.29M (nine months of 2026) [DERIVED]; the
2025 drop to $4.8M exists only in the measure, because $17.0M of 2025
segment cost sits outside it. Cost is not rising with volume; but a
flattening near today's volume is what assumption A1 names as a falsifier,
and the full-year 2026 figure (10-K, about February 2027) settles it. The
starting pair for the model, nine months of 2026: $8.7M revenue and $4.9M
cost a launch on Rocket Lab's measure, or $8.96M and $5.29M on the segment
totals, which also carry over-time HASTE and study work.

1. **The series** (confidence: high). Launch Services revenue grew from
   $33.1M on 7 launches (2020) to $199.0M on 21 (2025) and $161.3M on 18 in
   the nine months of 2026; its cost of revenues from $45.9M to $117.8M and
   $95.2M; Rocket Lab's segment gross profit went from -38.6% of revenue to
   40.8% and 41.0%. Per launch, Rocket Lab's own measures: revenue $6.7M
   (2022), $7.1M, $7.8M, $8.5M (2025), $8.7M (9M 2026); cost $7.5M, $7.0M,
   $5.7M, $4.8M, $4.9M. The segment totals over launches [DERIVED] give cost
   per launch $6.55M (2020), $8.97M (2021), $7.52M, $6.38M, $5.67M, $5.61M
   (2025) and $5.29M (9M 2026). The two series agree through 2024 and part
   from 2025, when over-time HASTE and study revenue grew. Cumulative Electron
   flights (HASTE included): 17 at the end of 2020, 79 at the end of 2025, 97
   at 2026-09-30, 101 at 2026-11-27.
2. **What the cost line holds** (confidence: high on what is inside; the
   shares are unknown). Direct material and labor, manufacturing overhead,
   freight, depreciation and amortization, and personnel costs (stock
   compensation included) "directly associated with generating revenues".
   R&D and SG&A sit outside and are not allocated to segments. No filing
   splits fixed from variable; management calls labor and overhead "a
   significant portion" and absorbing them by production rate its "most
   critical cost reduction initiative"; the CFO, 2026-11-09: "It's really
   about absorbing those fixed costs over a greater number of launches,
   right?" Launch site assets are $26.9M gross, under a quarter of one year's
   segment cost of revenues.
3. **The earlier analysis's figures** (confidence: high). $8.7M, $4.9M,
   $7.8M, $5.0M and $5.5M are Rocket Lab's own MD&A measures, confirmed to
   the decimal. The "~44%" is the spread on those measures (43.7%), not a
   reported margin; Rocket Lab's reported segment gross profit is 41.0% of
   revenue for the nine months. The $8.0M "reference price" has no source.
   The "~$7.5M" is a historical price; the current-era figures are the
   repository's ~$8.4M and the CEO's "$8.5 million" (2025-05-10).
4. **The Q3 2026 facts** (confidence: high; medium for counts after
   2026-09-30). 54 launches signed in Q3 (8 of them Neutron), about $1B, and
   a backlog of 117 launches (16 Neutron): confirmed. Production "1 every 8
   work days": working days, not calendar days. 22 launches in 2026 by
   2026-11-27, a record over 2025's 21, and 101 flights with 97 successes:
   confirmed, counting HASTE (orbital only: 92 and 88). The CFO's words are
   quoted from the 2026-11-09 call.
5. **Neutron** (confidence: high). First launch "no earlier than 2027" and a
   base price lifted to $70M "for several of these missions" (Q3 release,
   2026-11-09). The earlier analysis stands on both; the repository's
   `NTR-011` (a Q4 2026 target) and `NTR-008` ($50M to $55M) are stale.
6. **Reuse** (confidence: high on the policy; medium on "never reflown",
   which rests on the launch log). No recovered Electron first stage has
   reflown as of 2026-12-08. The CEO paused Electron reuse in May 2025 to put
   its engineers on Neutron, and on 2026-11-09 said "Electron obviously, is
   not a reusable vehicle." Electron's cost plan runs on production rate and
   absorption, not reuse.

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| Cost per launch, Rocket Lab's measure: 2022, 2023, 2024, 2025 | $7.5M, $7.0M, $5.7M, $4.8M | [FACT-SS] 2025; [FACT] 2022 to 2024 (two 10-Ks each; 2022 by 05 § 3) | [FY2024 10-K][k24]; [FY2025 10-K][k25] |
| Revenue per launch, Rocket Lab's measure: 2022, 2023, 2024, 2025 | $6.7M, $7.1M, $7.8M, $8.5M | same | same |
| Revenue and cost per launch, nine months 2026 | $8.7M and $4.9M | [FACT] | [Q3 2026 10-Q][q3m]; [Orbit Alpha][oa] |
| Revenue and cost per launch, Q3 2026 | $7.8M and $5.0M | [FACT] | same |
| Revenue and cost per launch, nine months 2025 | $8.2M and $5.5M | [FACT] | same |
| Revenue and cost per launch, Q1 and Q2 2026 | $9.3M and $5.4M; $9.1M and $4.4M | [FACT-SS] | [Q1 2026 10-Q][q1m]; [Q2 2026 10-Q][q2m] |
| Cost per launch implied for Q4 2025 | about $3.4M ($3.15M to $3.65M) | [DERIVED] (4.8 x 21 - 5.5 x 14) / 7 | measurement |
| Launch Services revenue and cost of revenues, FY2025 | $199.042M and $117.772M | [FACT] revenue; [DERIVED] cost, 199.042 - 81.270, checked against the 10-K's $117.8M | baseline § 3b; [FY2025 10-K][k25] ($199.0M, $117.8M) |
| Launch Services revenue and cost of revenues, nine months 2026 | $161.323M and $95.241M | [FACT] revenue; [FACT-SS] cost | [R76][r76]; [Q3 2026 10-Q][q3m]; [Orbit Alpha][oa] ($161.3M) |
| Rocket Lab's segment gross profit, share of revenue: FY2025; 9M 2026 | 40.8%; 41.0% | [DERIVED] 81.270 / 199.042; 66.082 / 161.323 | baseline § 3b; [R76][r76] |
| Segment cost of revenues per launch: FY2025; 9M 2026 | $5.61M; $5.29M | [DERIVED] 117.772 / 21; 95.241 / 18 | measurement |
| Launch missions: 2020 to 2025; 9M 2026 | 7, 6, 9, 10, 16, 21; 18 (6 a quarter) | [FACT] | 10-Ks; [Q3 2026 10-Q][q3m]; [launch log][wiki] |
| Electron vehicles built: 2022 to 2025; H1 2026 | about 12, 11, 14, 24; about 11 | [FACT-SS] | [FY2024 10-K][k24]; [FY2025 10-K][k25]; [Q2 2026 10-Q][q2m] |
| Cumulative Electron flights (HASTE included): end 2025; 2026-09-30; 2026-11-27 | 79; 97; 101 | [FACT] | filings' success counts plus 4 failures; [launch log][wiki] |
| Launch site assets, gross, 2026-09-30 | $26.917M | [FACT-SS] | [Q3 2026 10-Q, R58][r58] |
| Depreciation in cost of revenues (whole company), nine months 2026 | $10.994M of $451.108M | [FACT-SS] | [R59][r59]; [Q3 release][q3x] |
| Launches signed in Q3 2026 | 54, 8 of them Neutron; about $1B | [FACT] | [call transcript][call]; [Q3 release][q3x]; [Stocktwits][st] |
| Launch backlog at 2026-09-30 | 117 launches, 16 Neutron | [FACT] | [Q3 release][q3x]; [call transcript][call]; [sec-api.io][sa] |
| Electron production pace, Q3 2026 call | "1 every 8 work days" | [FACT] | [call transcript][call]; [Stocktwits][st] |
| Neutron first launch | no earlier than 2027 (as of 2026-11-09) | [FACT] | [Q3 release][q3x]; [call transcript][call]; [Stocktwits][st] |
| Neutron base price on several Q3 2026 contracts | $70M | [FACT] | [Q3 release][q3x]; [call transcript][call]; [Stocktwits][st] |

## 1. The series, by period, from the filings

### Two series, never mixed

Rocket Lab's filings give two per-launch views, and they do not agree:

- **(a) Rocket Lab's own measures**, in the MD&A of every 10-K and 10-Q read
  here (FY2024 10-K onward, covering 2022 on). Their definitions, the same
  wording in the [Q1][q1m], [Q2][q2m] and [Q3 2026][q3m] 10-Qs and the
  10-Ks:
  - "Revenue per launch represents the average transaction price
    attributable to launch contract performance obligations during the
    period in which the launch occurs, regardless of whether the revenue is
    recognized using the point-in-time or over-time method of revenue
    recognition."
  - "Cost per launch is calculated by taking actual costs of the launch
    vehicles that occur in the period, regardless of whether the costs were
    recognized using the point-in-time or over-time method and all period
    costs in the period of launch."
  - "Revenue per launch can vary considerably, based on factors such as
    unique orbit and insertion requirements, payload handling needs, launch
    location, time sensitivity of mission completion and other factors".
- **(b) The segment totals over launches** [DERIVED]: the Launch Services
  segment's revenue and cost of revenues over the period's launch missions.

They differ because the segment books HASTE revenue and cost "over time",
whether or not the launch flew in the period, and books other launch
revenue, such as Q2 2026's "increased other launch revenue of $5.7 million,
which includes contract termination and study revenue" ([Q2 2026
10-Q][q2m]); the measures count only the launches flown. Two quarters show
it: in Q3 2025, "Two of the four Electron launch missions completed ... were
Hypersonic Accelerator Suborbital Test Electron (HASTE) launch missions, for
which revenue was recognized over time" ([Q3 2026 10-Q][q3m]), so segment
cost that quarter was only $17.163M on $40.921M; in Q2 2026, "Two of the six
Electron launch missions completed ... were HASTE launch missions, for which
revenue was recognized over time and was partially recognized in prior
quarters" ([Q2 2026 10-Q][q2m]), so segment revenue fell to $44.586M on six
launches. Single quarters of (b) swing by up to $10M; annual and nine-month
rows carry the weight.

**Which to fit.** For Electron's own learning, series (a) is the cleaner
one: it puts each flown vehicle's cost in its launch period. Its years
(2022 to 2025) and the nine months of 2026 are the points; its quarters are
noisy ($5.4M, $4.4M, $5.0M in 2026). Neither series isolates Wright's law:
cost per launch carries "all period costs in the period of launch", and the
filings credit its fall to "efficiencies of scale" (FY2024 and FY2025 10-Ks;
Q3 2026 10-Q). From 2022 to 2025 the measure fell 36% (7.5 to 4.8) while
cumulative flights rose from 32 to 79 (1.30 doublings, log2(79 / 32)) and
yearly launches from 9 to 21 (2.3 times) [DERIVED]: learning and absorption
moved together, and a fit must separate them.

### The series (Launch Services segment, $M)

Launches are Rocket Lab's count ("launch missions completed"; for 2020 to
2022, "launched ... vehicles"), HASTE included. Rows overlap (a year, its
quarters, its half and its nine months): never sum across kinds.

| Period | Revenue | Cost of revenues | Gross profit (RL) | GP / revenue | Launches | HASTE |
|---|---|---|---|---|---|---|
| FY2020 | 33.085 | 45.872 [D] | -12.787 | -38.6% | 7 | 0 |
| FY2021 | 38.971 | 53.827 [D] | -14.856 | -38.1% | 6 | 0 |
| FY2022 | 60.686 | 67.640 [D] | -6.954 | -11.5% | 9 | 0 |
| FY2023 | 71.894 | 63.827 [D] | 8.067 | 11.2% | 10 | 1 |
| FY2024 | 125.376 | 90.786 [D] | 34.590 | 27.6% | 16 | 2 |
| FY2025 | 199.042 | 117.772 [D] | 81.270 | 40.8% | 21 | 3 |
| Q1 2025 | 35.592 | 28.375 | 7.217 | 20.3% | 5 | 0 |
| Q2 2025 | 46.646 | 32.426 [D] | 14.220 [D] | 30.5% | 5 | 0 |
| Q3 2025 | 40.921 | 17.163 | 23.758 | 58.1% | 4 | 2 |
| 9M 2025 | 123.159 | 77.964 | 45.195 | 36.7% | 14 | 2 |
| Q4 2025 [D] | 75.883 | 39.808 | 36.075 | 47.5% | 7 | 1 |
| Q1 2026 | 63.663 | 35.440 | 28.223 | 44.3% | 6 | 1 |
| Q2 2026 | 44.586 | 25.476 [D] | 19.110 [D] | 42.9% | 6 | 2 |
| Q3 2026 | 53.074 | 34.325 | 18.749 | 35.3% | 6 | 0 |
| 9M 2026 | 161.323 | 95.241 | 66.082 | 41.0% | 18 | 3 |

[D] = [DERIVED]: FY cost is revenue less gross profit (the baseline tabulates
the 10-Ks' revenue and gross profit; the MD&A text confirms each to $0.1M:
$67.6M, $63.8M, $90.8M, $117.8M); Q2 cost is the nine months less Q1 less Q3
(2026: 95.241 - 35.440 - 34.325 = 25.476, which the [Q2 10-Q][q2m] states as
"$25.5 million"); Q4 2025 is FY2025 less the nine months; GP / revenue is
gross profit over revenue. HASTE: the launch log's HASTE table (flight 38
in 2023; 55 and 57 in 2024; 71, 72 and 75 in 2025; 82, 86 and 89 in 2026)
[FACT-SS], which matches launches less its orbital flights (10 - 9, 16 - 14,
21 - 18) and the 10-Qs' words (Q2 2025 "All five ... were point-in-time
launches"; Q3 2025 two of four; Q2 2026 two of six; Q3 2026 "six
point-in-time Electron launch missions", HASTE being booked over time).
Rocket Lab counts flight 72 (2025-10-01 00:28 UTC) in Q3 2025, so it dates
launches by a local date, not UTC [DERIVED].

Sources: FY2020 to FY2025, `research/valuation/rklb_baseline_financials.md`
§ 2, § 3b and § 6 (the FY2022 and FY2025 10-K segment notes) [FACT-SS for
2020 and 2021; FACT for 2022 to 2025, which the [FY2024][k24] and
[FY2025][k25] 10-K MD&A confirm]; Q1 rows, the [Q1 2026 10-Q][q1m] segment
table ("Revenues $ 63,663 ... $ 35,592", "Cost of revenues 35,440 ...
28,375"); Q2 revenue, the [Q2 2026 10-Q][q2s] revenue-by-recognition table
(2026: $37.703M point-in-time plus $6.883M over time; 2025: $39.256M plus
$7.390M); Q3 and nine-month rows, the [Q3 2026 10-Q segment note][r24] and
[R76][r76]. Launch counts: the 10-Ks ("We launched nine Electron vehicles in
2022, ten Electron vehicles in 2023 and 16 Electron vehicles in 2024"; "21
Electron vehicles in 2025"), the 10-Qs ("We launched six Electron vehicles
during the three months ended March 31, 2026"; "12 Electron launch missions
completed for the six months ended June 30, 2026, versus 10"; "18 Electron
launch missions completed for the nine months ended September 30, 2026
versus 14"), and the baseline § 6 for 2020 and 2021.

**Non-GAAP.** Rocket Lab publishes no non-GAAP figure by segment [UNKNOWN
for Launch Services]. Its company-wide "non-GAAP gross margin", for context:
21.2% (2022), 28.1% (2023), 32.0% (2024), 39.7% (2025) (baseline § 3a);
43.0% (Q1 2026; baseline § 8), 41.5% (Q2 2026), 38.4% (Q3 2026), 40.7% (9M
2026) ([Q2 release][q2x]; [Q3 release][q3x]).

### Per launch: the measures (a) beside the segment totals over launches (b)

$M per launch. Gap = segment total less measure times launches: what the
segment books outside the launches flown [DERIVED].

| Period | Revenue (a) | Cost (a) | Revenue (b) | Cost (b) | Revenue gap | Cost gap |
|---|---|---|---|---|---|---|
| FY2020 | [UNKNOWN] | [UNKNOWN] | 4.73 | 6.55 | | |
| FY2021 | [UNKNOWN] | [UNKNOWN] | 6.50 | 8.97 | | |
| FY2022 | 6.7 | 7.5 | 6.74 | 7.52 | 0.4 | 0.1 |
| FY2023 | 7.1 | 7.0 | 7.19 | 6.38 | 0.9 | -6.2 |
| FY2024 | 7.8 | 5.7 | 7.84 | 5.67 | 0.6 | -0.4 |
| FY2025 | 8.5 | 4.8 | 9.48 | 5.61 | 20.5 | 17.0 |
| Q1 2025 | 7.1 | 5.7 | 7.12 | 5.67 | 0.1 | -0.1 |
| Q2 2025 | 7.9 | 5.0 | 9.33 | 6.49 | 7.1 | 7.4 |
| Q3 2025 | 10.1 | 5.9 | 10.23 | 4.29 | 0.5 | -6.4 |
| 9M 2025 | 8.2 | 5.5 | 8.80 | 5.57 | 8.4 | 1.0 |
| Q4 2025 | 9.1 [D] | 3.4 [D] | 10.84 | 5.69 | | |
| Q1 2026 | 9.3 | 5.4 | 10.61 | 5.91 | 7.9 | 3.0 |
| Q2 2026 | 9.1 | 4.4 | 7.43 | 4.25 | -10.0 | -0.9 |
| Q3 2026 | 7.8 | 5.0 | 8.85 | 5.72 | 6.3 | 4.3 |
| 9M 2026 | 8.7 | 4.9 | 8.96 | 5.29 | 4.7 | 7.0 |

- (a) sources: [FY2024 10-K][k24] ("our revenue value per launch was $7.8
  million, $7.1 million and $6.7 million"; "cost per launch was $5.7 million,
  $7.0 million and $7.5 million for the years ended December 31, 2024, 2023
  and 2022"); [FY2025 10-K][k25] ("our revenue per launch was $8.5 million,
  $7.8 million and $7.1 million"; "cost per launch was $4.8 million, $5.7
  million and $7.0 million for the years ended December 31, 2025, 2024 and
  2023"); the [Q1][q1m], [Q2][q2m] and [Q3 2026][q3m] 10-Qs for the
  quarters, halves and nine months. The 2023 measure "excludes a $2.1
  million benefit from non-recurring employee retention credit ... and a
  $4.1 million benefit from non-recurring reversal of provision made for
  contract losses": the -6.2 cost gap is exactly those credits (63.827 + 6.2
  = 70.0, or $7.0M a launch).
- Q4 2025 (a) is implied: (8.5 x 21 - 8.2 x 14) / 7 = 9.1 and (4.8 x 21 -
  5.5 x 14) / 7 = 3.4, within $8.85M to $9.35M and $3.15M to $3.65M once
  each reported value's rounding is allowed [DERIVED].
- The measures for 2020 and 2021 were not searched (the FY2022 and FY2023
  10-Ks may hold them); (b) stands alone there.
- The checks the measurement runs all pass: each launch-weighted average of
  quarterly measures matches the half-year and nine-month measure within
  rounding (2026 cost: (5.4 + 4.4 + 5.0) x 6 / 18 = 4.93, reported 4.9).

### Cumulative Electron launches at each period's end

All flights, HASTE included, failures included (flights 1, 13, 20 and 41
failed: 2017, 2020, 2021, 2023, all orbital).

| Period end | All flights | HASTE | Orbital | Check |
|---|---|---|---|---|
| 2019-12-31 | 10 | 0 | 10 | |
| 2020-12-31 | 17 | 0 | 17 | |
| 2021-12-31 | 23 | 0 | 23 | |
| 2022-12-31 | 32 | 0 | 32 | |
| 2023-12-31 | 42 | 1 | 41 | |
| 2024-12-31 | 58 | 3 | 55 | FY2024 10-K: "successfully launched Electron 54 times" + 4 |
| 2025-12-31 | 79 | 6 | 73 | FY2025 10-K: 75 successes + 4; flight 80 flew 2026-01-22 |
| 2026-03-31 | 85 | 7 | 78 | Q1 10-Q: "81 successful missions" + 4; flight 85, 2026-03-28 |
| 2026-06-30 | 91 | 9 | 82 | Q2 10-Q: "successfully launched Electron 87 times ... including suborbital launches" + 4; flight 91, 2026-06-26 |
| 2026-09-30 | 97 | 9 | 88 | 79 + 18; flight 97, 2026-09-26 |
| 2026-11-27 | 101 | 9 | 92 | flight 101, "Night Owls Never Sleep" (UTC, the launch log; Satnews: 26 November) |

[DERIVED] backward from 79 at the end of 2025 by the yearly counts, forward
by the 2026 quarters. Every row with a filing count or a flight number ties
exactly (the measurement's checks). HASTE: the launch log's HASTE table
lists nine flights, all successful: 38 (2023-06-18); 55 and 57 (2024-11-24,
2024-12-14); 71, 72 and 75 (2025-09-23, 2025-10-01 UTC, 2025-11-18); 82, 86
and 89 (2026-02-28, 2026-04-22, 2026-06-11); none after [FACT-SS]. Pre-2020
flights (1, 3, 6 in 2017 to 2019) are the
launch log's, and 10 is also 79 less the 2020 to 2025 counts.

**Two conventions.** All flights (101, 97 successful, 96.0%) is Rocket Lab's
convention ("launch missions", HASTE included) and the one that ties to
Launch Services revenue; orbital only (92, 88 successful) is the launch
log's main count. The log's own introduction, as read, gives 93 orbital and
89 successes, one more than its tables (open question).

**Built against flown.** About 12, 11, 14 and 24 vehicles built in 2022 to
2025 and about 11 in H1 2026, against 9, 10, 16, 21 and 12 launched (10-Ks;
[Q2 2026 10-Q][q2m]) [FACT-SS]. The filings read give no build count before
2022.

### The measurement

`research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv` holds every reported
value with its source; `research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.py` reads it, derives
the missing costs, Q2 and Q4, the per-launch values, the gaps and the
cumulative counts, and writes `research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.txt` (run:
`PYTHONDONTWRITEBYTECODE=1 python3 -I electron_launch_series_12_08.py`, from
its folder or any other). Result, 2026-12-08: 46 checks, 0 failed (quarters
close to halves and nine months in revenue, launches and HASTE flights;
MD&A text equals the tables to $0.1M; launch-weighted quarterly measures
equal the half-year and nine-month measures within rounding; cumulative
counts equal the filings' successes plus four failures and the launch log's
flight numbers; HASTE flights sum to the launch log's nine).

## 2. What Launch Services cost of revenue holds

**What goes in.** One sentence, the same in the [FY2025 10-K][k25] and the
[Q1][q1m], [Q2][q2m] and [Q3 2026][q3m] 10-Qs [FACT-SS]: "Cost of revenues
consists primarily of direct material and labor costs, manufacturing
overhead, freight expense, depreciation and amortization and other
personnel-related expenses, which include salaries, bonuses, benefits and
stock-based compensation expense, directly associated with generating
revenues."

- **Stock compensation is partly inside**: the share "directly associated
  with generating revenues" is in cost of revenues; the rest is in R&D and
  SG&A. The non-GAAP
  reconciliation adds it back: $4.773M company-wide in Q3 2026, $13.369M in
  the nine months ([Q3 release][q3x]). The Launch Services share is not
  disclosed [UNKNOWN].
- **Depreciation is inside**, where it is directly associated with
  revenue. Company-wide depreciation in cost of revenues was $4.376M in Q3
  2026 and $10.994M in the nine months (of $9.356M and $25.500M total; the
  rest sits in R&D and SG&A) ([R59][r59]) [FACT-SS]: 2.4% of the nine
  months' $451.108M cost of revenues [DERIVED]. No segment split [UNKNOWN].
  The "Depreciation 9,550" row in the Q3 release belongs to another
  reconciliation, not the gross-profit bridge: GAAP $90.071M plus it and
  stock compensation ($4.773M) would already exceed the non-GAAP $102.752M
  [DERIVED]. It is not used here (R59's total for the quarter is $9.356M).
- **The pads are small on the balance sheet.** "Launch site assets" were
  $26.917M gross at 2026-09-30 and $25.330M at 2025-12-31 ([R58][r58])
  [FACT-SS]: the whole gross cost is 22.9% of one year's segment cost of
  revenues (26.917 / 117.772) [DERIVED], so their yearly depreciation is a
  small share of cost per launch at any life. Which sites the class holds
  (Mahia's LC-1, Wallops' LC-2, any of Neutron's LC-3) is not stated
  [UNKNOWN]; construction in process was $156.567M.
- **The measure is not the segment line.** Cost per launch is "actual
  costs of the launch vehicles that occur in the period ... and all period
  costs in the period of launch": the vehicles flown plus the period's
  costs, so it already carries the period's standing costs; it leaves out
  what the segment books for HASTE work over time and for study contracts
  ($17.0M in 2025, $7.0M in the nine months of 2026 [DERIVED], not
  itemized [UNKNOWN]).

**What sits outside.** Research and development (Neutron, and any Electron
engineering booked there) and selling, general and administrative expense,
below gross profit and not split by segment. The [segment note][r24]
[FACT]: "Management does not regularly review either reporting segment's
total assets or operating expenses. This is because in general, the
Company's long-lived assets, facilities, and equipment are shared by each
reporting segment." (The baseline § 3b quotes the same limit from the
FY2025 10-K.) A full-cost basis for Electron needs an allocated share of
R&D and SG&A, which no filing gives [UNKNOWN]: an investor-set allocation.

**Fixed against variable.** No filing splits cost of revenues into fixed
and variable [UNKNOWN]. What management says, dated:

- "Because direct labor costs and manufacturing overhead comprise a
  significant portion of cost of revenues, increasing our production rate
  resulting in greater absorption of these costs is our most critical cost
  reduction initiative." (FY2024 and FY2025 10-Ks; 2026 10-Qs)
- "We believe continued reduction in costs and an increase in production
  volumes will enable the cost of launch vehicles to decline and improve our
  gross margins." (same)
- "The decrease in cost per launch in the years ended December 31, 2025 and
  2024 was driven by efficiencies of scale." ([FY2025 10-K][k25]); "The
  decrease in cost per launch was primarily driven by efficiencies of
  scale." ([Q3 2026 10-Q][q3m], for the quarter and the nine months)
- Launch Services cost of revenues rose in 2024 and 2025 "primarily due to a
  higher launch cadence" (10-Ks), and fell 21% in Q2 2026 "primarily due to a
  decrease in point-in-time launches and timing of over time costs on HASTE
  launch missions" ([Q2 2026 10-Q][q2m]).
- Adam Spice, CFO, Q3 2026 call, 2026-11-09 ([transcript][call]) [FACT-SS]:
  "It's really about absorbing those fixed costs over a greater number of
  launches, right?" In the transcript's context (paraphrased by the reader,
  not quoted) he set bill-of-materials savings as the smaller lever for
  launch margins. He also credited the quarter's "launch favorability
  driven by reduced production spend and favorable absorption".
- Risk the filings name ([Q2 2026 10-Q][q2m]): "lower-than-expected facility
  utilization rates, manufacturing and production cost overruns, increased
  purchased material costs and unexpected supply-chain quality issues or
  interruptions."

These say labor and overhead, the costs that do not scale one for one with
launches, are "a significant portion", and that rate absorbs them: the
study's amortization. They give no share.

## 3. The earlier analysis's figures, checked

| Claim (earlier analysis, § 1 and § 2) | What the sources say | Verdict |
|---|---|---|
| $8.7M revenue per launch, nine months 2026 | [Q3 2026 10-Q][q3m]: "For the nine months ended September 30, 2026 and 2025, revenue per launch was $8.7 million and $8.2 million" | Confirmed [FACT]; Rocket Lab's measure, not segment revenue over launches ($8.96M) |
| $4.9M cost per launch, nine months 2026 | same 10-Q: "cost per launch for the nine months ended September 30, 2026 and 2025 was $4.9 million and $5.5 million" | Confirmed [FACT]; segment cost over launches is $5.29M |
| Q3 2026: $7.8M and $5.0M | same 10-Q: "revenue per launch was $7.8 million and $10.1 million"; "cost per launch ... was $5.0 million and $5.9 million" | Confirmed [FACT] |
| $5.5M cost per launch, nine months 2025 | same sentence | Confirmed [FACT] |
| H1 2026 including HASTE about $9.2M | [Q2 2026 10-Q][q2m]: "For the six months ended June 30, 2026 and 2025, revenue per launch was $9.2 million and $7.5 million" | Confirmed [FACT-SS] |
| About 44% margin ($3.8M a launch) | (8.7 - 4.9) / 8.7 = 43.7%, $3.8M [DERIVED] on the measures; Rocket Lab's reported segment gross profit is 41.0% of revenue (66.082 / 161.323) | Arithmetic right; it is the measures' spread, not a reported margin; neither is a full-cost margin (R&D and SG&A sit outside) |
| About 39% on an $8.0M reference price ($3.1M) | (8.0 - 4.9) / 8.0 = 38.75% [DERIVED] | Arithmetic right; the $8.0M has no source: Rocket Lab "does not quote a standard price" ([Orbit Alpha][oa]) [UNKNOWN as a price] |
| "Historical list price ~$7.5M" against the repository's ~$8.4M | `research/rocket_lab/electron/electron_specs.md` § 7: "~$6.5M at service entry (2018), later cited around $7.5M"; current "~$8.4 million commonly cited"; Beck, 2025-05-10: "a rocket with a price of $8.5 million" ([Spaceflight Now][sfn]) | Both stand, at different dates: $7.5M is historical; $8.4M to $8.5M is the 2025-26 figure. No filing gives a list price; the filings' measure runs $8.5M (2025), $8.7M (9M 2026) |
| 18 missions in 9M 2026, a 24-a-year pace | 10-Q: 18 | Confirmed [FACT]; 18 x 12 / 9 = 24 [DERIVED] |

The earlier analysis cites [Orbit Alpha][oa] (2026-11-27) for these, which
read them from the 10-Q; the article names its own arithmetic ("our
calculation") apart from Rocket Lab's figures. Its other table cells (Q3
2025: 4 missions, $40.9M; nine months 2025: 14 missions, $123.1M) match the
filing.

## 4. The Q3 2026 facts it cites

| Claim | What the sources say | Verdict |
|---|---|---|
| 54 launches booked in Q3 2026, about $1B | Spice, 2026-11-09 ([transcript][call]): "we signed 54 launches in the quarter, 8 of which were for Neutron"; [release][q3x]: "Approximately $1 billion in new launch contracts signed across Electron, HASTE, and Neutron"; [Stocktwits][st]: "about $1 billion in contracts for 54 launches" | Confirmed [FACT] |
| Launch backlog 117, 16 of them Neutron | [Release][q3x]: "bringing Rocket Lab's total launch backlog to 117 launches: a new record"; "growing the rocket's backlog to 16 missions ahead of its debut"; Spice: "bringing our backlog to 117 launches and over 55 spacecraft"; [sec-api.io][sa]: "The launch backlog covers 117 launches, 16 of them Neutron." | Confirmed [FACT], as of 2026-09-30. Total backlog $3,572.965M, "approximately 33%" within 12 months ([Q3 2026 10-Q][q3s] Note 3) |
| "One Electron every 8 days" | Beck, prepared remarks: "we're rolling a rocket off the production floor now at an average of 1 every 8 work days"; in Q&A, "we're producing 1 every 8 days" ([transcript][call]); [Stocktwits][st]: "one rocket every eight work days" | Corrected: 8 working days. At five working days a week, 52 x 5 / 8 = 32.5 a year before holidays [DERIVED], not 365 / 8 = 46 |
| 22 launches in 2026, a record | Launch log: flights 80 (2026-01-22) to 101 (2026-11-27, UTC, the launch log; Satnews: 26 November), 22; the filings' 18 through 2026-09-30 plus 4 since; 2025's 21 was the prior record (10-K) | Confirmed [FACT] as of 2026-11-27; of the 22, 3 were HASTE (flights 82, 86, 89) and 19 orbital, from the launch log's tables [FACT-SS]; none listed after 2026-11-27 when read on 2026-12-08 |
| 101 launches, 97 successes, as of 2026-11-27 | Launch log: flight 101 on 2026-11-27, four failures; Beck, 2026-11-09: "we have achieved a 96% reliability rate across 99 launches" and the 100th "within the next week or so" | Confirmed [FACT] in Rocket Lab's convention (HASTE included); orbital only, 92 and 88 [DERIVED] |
| The CFO: Electron prices rising on new orders | Spice, 2026-11-09 ([transcript][call]): "And with that, you should expect pricing will go up as well."; "So, I think you're going to see price increases across Electron and HASTE."; "I think the rising prices for Electron are certainly helping."; "we're also starting to see that reflect in the backlog". Spice, YouTube interview 2026-11-22, via [Orbit Alpha][oa]: "a very strong uplift in pricing that goes along with this increase in demand"; "I think that's going to start to manifest itself in the next, I'd say, probably six to nine months." | Confirmed in substance [FACT-SS, the call]: rising prices showing in the backlog. "Already paying higher prices on new orders" is Orbit Alpha's paraphrase, not his words. No new Electron price was announced |

A rough bound on the new prices [DERIVED]: of about $1B signed, "over $515M"
was 8 Neutron launches ([release][q3x]), leaving under about $485M for the
other 46 (Electron and HASTE), under about $10.5M a launch; both inputs are
rounded ("approximately", "over") and the contracts may carry more than the
launch.

## 5. Neutron, as the Q3 2026 results state it

**First flight.** The [Q3 2026 release][q3x] (8-K exhibit 99.1, 2026-11-09),
primary: "With first launch now targeted for no earlier than 2027, critical
milestones continue to be achieved across assembly, integration, testing,
and delivery of first flight hardware to Launch Complex 3." Beck on the call:
"we shifted our first launch time line to 2027 after voids were found in the
propellant tank's forward dome." ([transcript][call]); [Stocktwits][st]:
"Neutron's debut moved to no earlier than 2027 after defects were found in
its first-stage tank's forward dome." [FACT]. Three months earlier, the
[Q2 2026 release][q2x] (2026-08-10): "Production of the Stage 1 tank is
currently aligned with the target delivery of Neutron to the launch pad in
Q4 2026." **The earlier analysis's 2027 stands; `NTR-011` (a Q4 2026 first
flight) is stale, at the latest since the 2026-11-09 release (press
coverage the searches returned dates the announcement to mid-October 2026;
not fetched).**

**Price.** The [Q3 2026 release][q3x]: "Secured over $515M in Neutron launch
contracts from constellation operators in Q3, growing the rocket's backlog to
16 missions ahead of its debut and lifting the base launch price to $70
million for several of these missions as industry launch capacity tightens."
Spice: "the Neutron pricing isn't going to $70 million, it's at $70 million,
right?" ([transcript][call]); [Stocktwits][st]: "Neutron's base pricing rose
to $70 million from $55 million". Beck, 2025-05-10: "Obviously with Neutron
at a sticker price of $55 million" ([Spaceflight Now][sfn]) [FACT]. **The
earlier analysis's "$70M base price" stands for several Q3 2026 contracts
(the release's own limit: "for several of these missions", not the whole
16-mission backlog); `NTR-008` ($50M to $55M, CNBC 2024) was the earlier
target and is stale for new contracts.** The analysis's "~$5,400/kg" (70 /
13,000 kg = $5,385 a kilogram [DERIVED]) rests on a 13,000 kg payload this
topic did not check.

## 6. Electron's reuse, as of December 2026

- **No recovered first stage has reflown.** The [launch log][wiki], read
  2026-12-08 through flight 101, records no flight on a previously flown
  first stage; flight 40 (2023-08-23) flew one previously flown Rutherford
  engine (from flight 26) [FACT-SS]. The stage recovered from "Four of a
  Kind" (January 2024) re-entered the production line in April 2024 for
  qualification (`research/rocket_lab/electron/electron_specs.md` § 8), but no reflight followed in any
  source read.
- **Reuse is set aside.** Spaceflight Now, 2025-05-10 ([link][sfn]): "One
  element that's not progressing for the time being is reusability of
  Electron. Beck said those efforts were put on pause to allow those
  engineers to focus on the Neutron rocket." Beck: "So, it was just a
  priority decision we made a company." and "Obviously with Neutron at a
  sticker price of $55 million, it's a much bigger impact to get that back
  versus a rocket with a price of $8.5 million." On the Q3 2026 call
  (2026-11-09; [transcript][call]): "But Electron obviously, is not a
  reusable vehicle." and "So the big unlock for huge cadence, of course, is
  reusability." [FACT: two dated statements by the CEO, 18 months apart].
- **The cost plan is rate and absorption.** The filings' cost-reduction
  path is production rate and absorption (section 2), with no mention of
  reuse in the passages read. This matches the investor's framing
  ("Reusability is not the point here"): the study's Electron is expendable.
- `research/rocket_lab/electron/electron_specs.md` § 8 ("as Rocket Lab works toward a first-ever Electron
  reflight") predates or misses the May 2025 pause: stale.

## Sources

Filings and releases on sec.gov (Rocket Lab, CIK 0001819994), primary:

- [Q3 2026 earnings release, 8-K exhibit 99.1 (2026-11-09)][q3x]
- [Q2 2026 earnings release, 8-K exhibit 99.1 (2026-08-10)][q2x]
- [Q3 2026 10-Q, main document (rklb-20260930.htm), read to Note 5][q3s]
- [Q3 2026 10-Q, R24: segments note][r24]
- [Q3 2026 10-Q, R76: information by reportable segment][r76]
- [Q3 2026 10-Q, R58: property, plant and equipment][r58]
- [Q3 2026 10-Q, R59: depreciation expense by line][r59]
- [Q3 2026 10-Q, filing summary (R page index)][fs]
- [Q2 2026 10-Q, main document (rklb-20260630.htm), read to Note 6][q2s]
- [Q1 2026 10-Q, main document (rklb-20260331.htm): the canonical copy of the mirror below, not read here][q1s]
- [FY2025 10-K, main document (rklb-20251231.htm): canonical copy, not read here][k25s]
- [FY2024 10-K, filing index: canonical copy, not read here][k24s]
- [SEC submissions index, for the accession numbers][subs]

Filings read through a mirror (boardroomalpha renders a filing's full text;
the fetch tool read the sec.gov main documents only to Note 5 or 6, whatever
the offset):

- [Q3 2026 10-Q, MD&A][q3m]
- [Q2 2026 10-Q, MD&A][q2m]
- [Q1 2026 10-Q, segment table and MD&A][q1m]
- [FY2025 10-K, MD&A][k25]
- [FY2024 10-K, MD&A][k24]

Management's words, third-party transcript:

- [Q3 2026 earnings call transcript, 2026-11-09 (Mitrade)][call]

Repository research: `research/valuation/rklb_baseline_financials.md`
  (whole), `research/rocket_lab/electron/electron_specs.md` § 6 to § 8,
  `research/SOURCE_INDEX.md` rows `NTR-008` and `NTR-011`.

Secondary:

- [Orbit Alpha, "Is Rocket Lab raising Electron prices?" (2026-11-27)][oa]
- [Stocktwits, Q3 2026 earnings and Neutron at $70M (2026-11-09)][st]
- [sec-api.io, Q3 2026 filing analysis (2026-11-10)][sa]
- [Spaceflight Now, Electron reuse paused (2025-05-10)][sfn]
- [Wikipedia, List of Electron launches (read 2026-12-08)][wiki]

Refused: the investor site's copy of the Q3 2026 release (HTTP 403). The
claims document (`.agent/other/electron_scale_12_08/sources/` (local)) is the object
checked, never a source.

[q3x]: https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000073/rklb-11092026ex991.htm
[q2x]: https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000061/rklb-08102026ex991.htm
[q3s]: https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000074/rklb-20260930.htm
[r24]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R24.htm
[r76]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R76.htm
[r58]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R58.htm
[r59]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/R59.htm
[fs]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/FilingSummary.xml
[q3m]: https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074
[q2s]: https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000062/rklb-20260630.htm
[q2m]: https://www.boardroomalpha.com/sec/rklb-10-q-2026-08-10-0001819994-26-000062
[q1m]: https://www.boardroomalpha.com/sec/rklb-10-q-2026-05-07-0001819994-26-000028
[k25]: https://www.boardroomalpha.com/sec/rklb-10-k-2026-02-26-0001819994-26-000013
[k24]: https://www.boardroomalpha.com/sec/rklb-10-k-2025-02-27-0001628280-25-008724
[subs]: https://data.sec.gov/submissions/CIK0001819994.json
[q1s]: https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000028/rklb-20260331.htm
[k25s]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/rklb-20251231.htm
[k24s]: https://www.sec.gov/Archives/edgar/data/1819994/000162828025008724/0001628280-25-008724-index.htm
[call]: https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110
[oa]: https://www.orbitalpha.cloud/articles/is-rocket-lab-raising-electron-prices
[st]: https://stocktwits.com/news-articles/markets/equity/rklb-stock-q3-earnings-miss-neutron-70m-new-buyers-face-2030s-wait/cNGuRxJR97X
[sa]: https://sec-api.io/insights/rocket-lab-rklb-q3-2026-earnings-3-57bn-backlog-neutron-moved-to-2027-and-the-pending-iridium-deal-sec-filing-analysis
[sfn]: https://spaceflightnow.com/2025/05/10/rocket-lab-to-debut-point-to-point-cargo-transportation-capability-on-2026-air-force-mission/
[wiki]: https://en.wikipedia.org/wiki/List_of_Electron_launches

## Open questions and uncertainties

**Contradictions with the repository's research** (reported here, not
edited):

- `research/valuation/rklb_baseline_financials.md` § 6 gives 2023 as "~9
  orbital + 2 HASTE" against 10 missions and 2025 as "~20 orbital + ~4
  HASTE" against 21; the 10-Ks' counts and the launch log give 9 + 1 and
  18 + 3 (its 2024, 14 + 2, agrees).
- `research/SOURCE_INDEX.md` `NTR-011` (a Q4 2026 first flight) and
  `NTR-008` ($50M to $55M) are stale (section 5).
- `research/rocket_lab/electron/electron_specs.md` § 8 (working toward a
  first reflight) misses the May 2025 pause (section 6).

1. **Has cost per launch flattened?** $4.8M (2025) against $4.9M (nine
   months of 2026) on Rocket Lab's measure; FY2025 rests on an implied Q4
   2025 of about $3.4M, whose cause the filings read do not give. The FY2026
   10-K (about February 2027) settles the year. In part, 05 § 4.
2. **The segment's cost outside the measure** ($17.0M in 2025, of it about
   $16.0M in Q4; $7.0M in the nine months of 2026) is not itemized: over-time
   HASTE costs, study contracts, provisions? In part, 05 § 4.
3. **A full-cost basis** needs Electron's share of R&D and SG&A, which
   Rocket Lab does not allocate by segment: an investor-set allocation, with
   its range named, never invented here. Answered in part by 05 § 1.3: five allocation rules, the investor's to choose.
4. **Fixed against variable** inside cost of revenues: not disclosed;
   management says only "a significant portion" for labor and overhead.
5. **Launch Services' depreciation and stock compensation**: company-wide
   only; which sites "Launch site assets" ($26.9M gross) holds is not stated.
6. **The launch log's introduction**, as the fetch tool read it, gives 93
   orbital flights and 89 successes, one more than its tables (101 flights
   less 9 HASTE: 92 and 88). The tables, read in full, stand; no flight
   after 2026-11-27 is listed.
7. **Rocket Lab's measures for 2020 and 2021**: not searched (FY2022 and
   FY2023 10-Ks); series (b) stands alone there. Builds before 2022: not in
   the filings read, so cumulative production for a Wright's law fit is not
   sourced (cumulative flights are a proxy; builds ran ahead of launches by 3
   in 2025); the H1 2026 count, about 11 built, sits below the 28 to 33 a year
   the CEO's statements imply (lint 1, 1.26). 05 § 3 gives 2020 and 2021 (about 8 built in each); before 2020 stays open. The 2026 count: 05 § 7 (17 in nine months, 22.7 a year).
8. **The new Electron and HASTE prices**: rising, per the CFO, but no figure
   is published; the Q3 bookings bound them only roughly (under about $10.5M
   a launch, all-in contract value).
9. **Not searched** (10 of the 20 searches used): the October 2026 Neutron
   delay announcement itself (the Q3 release and the call cover it), and
   Launch Services backlog in dollars at 2026-09-30. Launch Services backlog at 2026-09-30: $1,848.3M (09 § 1.1).

## Terms

- **Revenue per launch (Rocket Lab's measure)**: the average contract price
  of the launches flown in a period, however the revenue is recognized.
- **Cost per launch (Rocket Lab's measure)**: the actual cost of the launch
  vehicles flown in a period plus all of the period's costs, however
  recognized.
- **Launch missions completed**: Rocket Lab's launch count, HASTE included;
  the count that ties to Launch Services revenue.
- **Point-in-time, over-time recognition**: booking a contract's revenue at
  the launch (orbital Electron) or as the work is done (HASTE).
- **Other launch revenue**: Launch Services revenue that is not a launch,
  such as studies and contract terminations.
- **Segment note**: the 10-K or 10-Q note giving each segment's revenue,
  cost of revenues and gross profit.
- **Chief operating decision maker (CODM)**: the executive whose review
  defines the segments; Rocket Lab's does not review segment assets or
  operating expenses.
- **MD&A**: Management's Discussion and Analysis, the filing section that
  carries the per-launch measures.
- **R page**: the SEC's XBRL rendering of one table or note of a filing.
- **Non-GAAP gross profit (Rocket Lab's)**: gross profit with stock
  compensation, acquired-intangible amortization and one-off items added back.
- **Launch site assets**: Rocket Lab's balance-sheet class for its launch
  sites, $26.9M gross at 2026-09-30.
- **Absorption**: spreading labor and overhead over more units; the
  filings' word for the study's amortization.
- **Backlog (Rocket Lab's)**: contracted value of work not yet performed,
  unexercised options excluded.
- **LC-3**: Neutron's launch complex at Wallops, Virginia.
- **Synspective**: a Japanese radar-satellite operator and repeat Electron
  customer; 20 more launches signed 2026-09-30 for 2028 to 2031 brought its
  total to 47 (Orbit Alpha).
