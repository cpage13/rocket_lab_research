# Electron's full cost and its own record, from the filings

Wave 2, topic 05 of the Electron-at-scale feasibility study (`research/vision/electron_thesis.md`,
Revision 1a). As of 2026-12-08. Status: reviewed (linted once; the sources behind the tables re-checked before the move (2026-12-08)).

Corrected 2026-12-08, lint 2 fixes d3 and a18 (c): "fitted in dollars" read as nominal (in 2026 dollars learning runs 7 to 16 points faster); R3's $19.1M stated in 2020 dollars with its 2026-dollar reading; the two or three conventions named; LC-2's licence resolved to 8 (08 § 1.2); "FACT-SS" for the 17 builds; the full-cost margin at scale on S2's deflated central (M13 § 9) and the margin today on the measures against the segment totals.

Noted 2026-12-20 (G1): section 1.2's Reading takes the 24 a year as Electron's; that reading is open.


Tags: [FACT] two or more independent sources agree (two separate filings,
or a filing and a page that read it); [FACT-SS] one source (a filing number
read once, a single transcript); [DERIVED] arithmetic shown; [ESTIMATE];
[UNKNOWN] (never invented). Money is US dollars; the filings report
thousands, shown here in millions. "The measures" are Rocket Lab's own
revenue per launch and cost per launch, series (a) of document 01; "the
segment totals over launches" are series (b) (document 01, § 1, "Two series,
never mixed"). Rocket Lab's "gross profit" and "gross margin" are quoted
under those names; the margin this document computes is the charter's
full-cost margin: revenue less cost of revenue less an allocated share of
R&D and SG&A. The measurement is
`research/rocket_lab/electron/scale/measurements/electron_learning_fit_w2_12_08.py` (reads
`research/rocket_lab/electron/scale/measurements/electron_record_w2_12_08.csv`, writes `research/rocket_lab/electron/scale/measurements/electron_learning_fit_w2_12_08.txt`;
run `PYTHONDONTWRITEBYTECODE=1 python3 -I <script>`; 83 checks, 0 failed; a
second run writes the same bytes); its blocks are cited as "the fit, block
X".

## Summary

No red flag: nothing here changes the study's question or its bottom line.
One correction runs through it: the CFO's nut is a gross-margin remark, not
a size of Electron's operating costs (answer 2).

1. **Electron's share of operating costs, and the full-cost margin today**
   (confidence: high on the inputs, medium on the range; the rule is the
   investor's). No filing allocates R&D or SG&A to segments, and no
   management or analyst figure for Launch Services' operating costs or
   operating income was found. Rocket Lab's R&D and SG&A were $154.2M in
   FY2022 and $436.0M in FY2025, and $443.8M in the nine months of 2026
   [FACT]. Under five rules this document can ground (by revenue or by cost
   of revenue; R&D in, out, or at the pre-Neutron level), Electron's share
   in 9M 2026 is $38.5M to $102.0M ($51M to $136M a year), $2.14M to $5.66M
   a launch, and its full-cost margin on the measures runs from -21% (all
   R&D in, Neutron's included, by revenue) to +19% (SG&A only, by cost of
   revenue), +8% in the middle rule (SG&A by revenue plus the pre-Neutron
   R&D) [ESTIMATE]. No headcount rule exists: Rocket Lab gives only its
   total, over 2,600 employees.
2. **The CFO's nut, in full context, is about gross margin** (confidence:
   high on the words, medium on the reading). Adam Spice, Q1 2026 call: he
   would want HASTE to be the base business "for the Electron platform that
   gets us to our target margins", "which we have talked about as about 24
   launches a year"; 24 HASTE launches a year "covers the nut for that
   business and gets us absorbing a lot of the overhead" [FACT-SS]. Rocket
   Lab's VP of finance (March 2025) put that target at 45 to 50 points of
   gross margin at about 24 launches a year [FACT-SS]. So the remark names a
   volume for target gross margins; it does not size operating costs.
   Document 03 § 3.3, S1 § 8 (b) and M6 § 8 used it to size the Electron
   business's fixed costs ($110M to $122M) and its operating costs outside
   cost of revenue ($70M to $108M): a reading the context does not support.
   At most, 24 HASTE launches' gross profit, $93M to $114M a year, is what
   would be left to cover operating costs. HASTE's own margin: "The gross
   margin percentage is relatively consistent across HASTE and Electron"
   (the CFO, Q4 2025 call) [FACT-SS], so HASTE costs about $5.35M to $5.61M
   a launch at its $9.5M price and today's 41% to 44% gross margin
   [ESTIMATE].
3. **The full-cost margin at 100 and 400 a year** (confidence: medium; every
   input past today is the study's estimate or the investor's dial). With
   today's operating-cost pools held in dollars and the price held at $8.7M,
   46% to 59% at 100 a year and 67% to 72% at 400 a year (M6's central
   cost); if SG&A instead stays at its 26% of revenue (no operating
   leverage), 27% to 39% and 42% to 47%; if today's 43.7% margin is held
   instead of the price, 19% to 35% and 36% to 41% [ESTIMATE]. On S2's deflated central (M13 § 9): 52.9% to 65.9% and 74.8% to 78.4%; 33.3% to 45.8% and 50.4% to 53.9%; 12.5% to 33.1% and 32.7% to 39.8%.
4. **The quarterly points give a floor on the pool, not the pool**
   (confidence: medium). Nineteen quarters, Q1 2022 to Q3 2026, are
   assembled from the 10-Qs (§ 2). The segment series (b), 2022 to 2024,
   puts the part of the pool that the books charge to the quarter at about
   $13M a year (95% profile interval $3.5M to $24M; from launches' swings
   inside each year alone, $11M plus or minus $5M) [DERIVED]; but that rests
   on one quarter, Q4 2023 (one launch, after the September 2023 failure):
   without it the best pool is $0M (95%: $0M to $5.5M). Rocket Lab's quarterly
   measures (2024 to 2026) give $0M to $57M. Factory overhead absorbed into
   each vehicle moves with builds, not with a quarter's launches, so it is
   not in that number; M4's frontier ($14M with 20% learning to $40M with
   none) still describes the whole pool. The fits are in nominal dollars (in 2026 dollars learning runs 7 to 16 points faster: `research/rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md`, § 2.6).
5. **The new fit's learning rate does not separate from the pool**
   (confidence: medium). On the yearly measures fitted in nominal dollars (in 2026 dollars learning runs 7 to 16 points faster: `research/rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md`, § 2.6), the
   frontier reproduces M4's: 20.5% a doubling at a $14M pool, 10.1% at $30M,
   the least-squares best $39.5M with no learning (95%: $10.5M to $59.5M).
   With vehicles built a year as the base of absorption, the frontier
   flattens to 16% to 26% for pools up to $40M (best $16.5M at 23%), because
   9M 2026's build rate (22.7 a year) fell below 2025's 24: flat builds
   explain part of 2026's flat cost [DERIVED]. The FY2026 10-K's build count
   tests it.
6. **The earlier points** (confidence: high). Rocket Lab's measures for 2020
   and 2021: revenue $5.5M and $8.1M, cost $6.5M and $9.2M a launch, 2021's
   rise "driven by stock based compensation charges as well as lower
   manufacturing absorption driven by COVID-19 impacts" [FACT]. Built: about
   8 (2020), 8 (2021), 12, 11, 14, 24 (2025), and 5, about 6 and about 6 in
   2026's quarters (17 in nine months) [FACT]; builds before 2020 are not in
   the filings read. The 2021 merger's projections were not reachable in
   HTML text [UNKNOWN].
7. **What cost of revenue holds** (confidence: medium). The only quantified
   split: labor and overhead are "more than 60% of cost of revenues" (FY2021
   10-K, company-wide) [FACT-SS]; depreciation is 3.2% and stock pay 4.5% of
   Rocket Lab's FY2025 cost of revenues [DERIVED]; nothing is split by
   segment. Q4 2025's implied $3.4M: the CFO credits "Electron fixed cost
   absorption" from seven launches, but no plausible pool over launches
   reaches it, and the segment's cost that quarter ($5.69M a launch) shows
   no drop; the cause is partly [UNKNOWN]. Launch Services' backlog was
   $1,848.3M at 2026-09-30 [FACT-SS].
8. **The record's loose ends** (confidence: high). The launch log's tables
   list 92 orbital and 9 HASTE flights to 2026-11-27, 101 in all, which
   Rocket Lab's own release calls its "101st Electron Mission"; the log's
   introduction ("93 times with 89 successes", HASTE "nine times") is one
   flight ahead of its tables and of every other source [DERIVED]. Four
   orbital Electron flights have flown from LC-2 at Wallops (flights 33, 34,
   46 and 78), and all nine HASTE flights: 13 in all [FACT-SS].
9. **The build count** (lint 1, 1.26; confidence: high). The filings settle
   it: 17 built in the nine months of 2026, a 22.7-a-year pace, against 24
   in 2025; the CEO's "every 11 to 13 days" (February 2026) matches Q4
   2025's 7 built, and "1 every 8 work days" (November 2026, about 32 a
   year) is a line rate no filing has yet counted [DERIVED].

## Key figures

| Item | Value | Basis | Source |
|---|---|---|---|
| R&D, FY2022 to FY2025; 9M 2026 | $65.2M, $119.1M, $174.4M, $270.7M; $261.3M | [FACT] | [XBRL R&D][xrd]; 10-Q MD&A changes ([Q3 2023][b23q3], [Q3 2024][b24q3], [Q3 2025][b25q3]) |
| SG&A, FY2022 to FY2025; 9M 2026 | $89.0M, $110.3M, $131.6M, $165.3M; $182.5M | [FACT] | [XBRL SG&A][xsga]; the same 10-Qs |
| Launch Services' share of Rocket Lab's revenue, FY2022 to FY2025; 9M 2026 | 28.8%, 29.4%, 28.7%, 33.1%; 23.0% | [DERIVED] | [XBRL revenue][xrev]; document 01; the fit |
| Electron's operating costs, 9M 2026, five rules | $38.5M to $102.0M ($51M to $136M a year); $2.14M to $5.66M a launch | [ESTIMATE] | the fit, allocation |
| Full-cost margin today, on the measures, five rules | -21.4% to +19.1% (middle rule +7.7%) | [ESTIMATE] | the fit, allocation |
| Full-cost margin at 100 a year: pools held / SG&A at 26% / margin held | 46% to 59% / 27% to 39% / 19% to 35%; on S2's deflated central (M13 § 9) 52.9% to 65.9% / 33.3% to 45.8% / 12.5% to 33.1% | [ESTIMATE] | the fit; M6 § 3; M13 § 9 |
| Full-cost margin at 400 a year: the same three | 67% to 72% / 42% to 47% / 35% to 41%; on S2's deflated central (M13 § 9) 74.8% to 78.4% / 50.4% to 53.9% / 32.7% to 39.8% | [ESTIMATE] | the fit; M6 § 3; M13 § 9 |
| Target gross margin at about 24 launches a year | 45% to 50% | [FACT-SS] | [Bank of America conference, 2025-03-18][bofa] |
| HASTE's gross margin against Electron's | "relatively consistent" | [FACT-SS] | [Q4 2025 call][q4c] |
| The nut read as all fixed costs (24 x (price - variable)) | $110M to $150M a year | [ESTIMATE] | the fit, nut |
| 24 HASTE launches' gross profit at 41% to 50% | $93M to $114M a year | [ESTIMATE] | the fit, nut |
| Cost per launch (measures), 2020 and 2021 | $6.5M and $9.2M (revenue $5.5M and $8.1M) | [FACT] | [FY2021 10-K][b21k]; [FY2022 10-K][b22k]; [FY2023 10-K][b23k] (2021) |
| Cost per launch (measures), Q1 to Q4 2024 | $6.1M, $5.4M, $5.0M, about $6.14M (implied) | [FACT-SS]; Q4 [DERIVED] | [Q1][b25q1], [Q2][b25q2], [Q3 2025 10-Q][b25q3] |
| Electron vehicles built, 2020 to 2025 | about 8, 8, 12, 11, 14, 24 | [FACT] | FY2021, FY2022, FY2023 10-Ks; Q2, Q3 2025 and Q3 2026 10-Qs |
| Built, Q1 to Q3 2026 | about 5, 6 and 6 (17 in nine months) | [FACT-SS]; Q2, Q3 [DERIVED] | [Q1 2026 10-Q][b26q1]; [Q3 2026 10-Q][b26q3]; document 01 (H1 about 11) |
| The pool booked by the quarter (series (b), 2022 to 2024) | about $13M a year (95%: $3.5M to $24M); $0M (95%: $0M to $5.5M) without Q4 2023 | [DERIVED] | the fit, blocks E, E2, G |
| Learning on the yearly measures, by the pool | 20.5% at $14M, 10.1% at $30M; 23% at $16.5M on builds | [DERIVED] | the fit, blocks A, B2 |
| Labor and overhead, share of cost of revenues (company, FY2021) | "more than 60%" | [FACT-SS] | [FY2021 10-K][b21k] |
| Depreciation and stock pay in company cost of revenues, FY2025 | $12.7M (3.2%); $17.6M (4.5%) | [FACT-SS]; shares [DERIVED] | [R74][k25r74]; [R83][k25r83]; [R104][k25r104] |
| Bill-of-materials savings, the CFO's "normal" rate | "6% to 10%" a year | [FACT-SS] | [Q3 2026 call][q3c] |
| Launch Services backlog, 2026-03-31 and 2026-09-30 | $921.4M; $1,848.3M | [FACT-SS] | [Q1 2026 10-Q][b26q1]; [Q3 2026 10-Q][b26q3] |
| Launch site assets, gross: 2024, 2025, 2026-09-30 | $20.7M, $25.3M, $26.9M | [FACT-SS] | [R17][k25r17]; document 01 |
| Employees, 2025-12-31 | "over 2,600", no split by segment or function | [FACT-SS] | [FY2025 10-K][b25k] |
| Electron flights to 2026-11-27 (log tables) | 92 orbital + 9 HASTE = 101 | [FACT-SS] (a search result's title, "101st Electron Mission", agrees) | [launch log][wiki]; [Rocket Lab's 101st release][r101] |
| Flights from LC-2 | 4 orbital + 9 HASTE = 13 | [FACT-SS] | [launch log][wiki] |

## 1. Electron's share of operating costs

### 1.1 What Rocket Lab reports

**R&D and SG&A, whole company** ($M; XBRL from the 10-Ks and 10-Qs,
checked against the 10-Qs' stated changes: Q3 2023 R&D "increased by $9.1
million, or 52%", 26.626 - 17.508 = 9.118; Q3 2024 "increased by $21.1
million, or 79%", 47.723 - 26.626 = 21.097; Q3 2025 "increased by $23.0
million, or 48%", 70.694 - 47.723 = 22.971; SG&A Q3 2025 "increased by $13.4
million, or 42%", 45.589 - 32.172 = 13.417 [FACT]):

| Period | R&D | SG&A | Revenue | R&D / revenue | SG&A / revenue |
|---|---|---|---|---|---|
| FY2020 | 19.142 | 23.993 | 35.160 | 54.4% | 68.2% |
| FY2021 | 41.765 | 58.395 | 62.237 | 67.1% | 93.8% |
| FY2022 | 65.168 | 89.026 | 210.996 | 30.9% | 42.2% |
| FY2023 | 119.054 | 110.273 | 244.592 | 48.7% | 45.1% |
| FY2024 | 174.394 | 131.556 | 436.214 | 40.0% | 30.2% |
| FY2025 | 270.716 | 165.303 | 601.799 | 45.0% | 27.5% |
| 9M 2026 | 261.330 | 182.482 | 702.248 | 37.2% | 26.0% |
| Q1, Q2, Q3 2026 | 80.513, 82.429, 98.388 | 51.949, 59.661, 70.872 | 200.348, 234.066, 267.834 | | |

Ratios [DERIVED]. FY2020 and FY2021 rest on the XBRL alone [FACT-SS]. Gross
profit less R&D and SG&A gives the operating loss
the baseline tabulates (FY2025: 207.181 - 270.716 - 165.303 = -228.838;
`research/valuation/rklb_baseline_financials.md` § 4), so Rocket Lab's
operating costs are these two lines alone [DERIVED].

**No allocation to segments.** The FY2025 10-K's segment note ([R27][k25r27])
[FACT-SS]: "The CODM uses gross profit as the measure of segment profit or
loss to assess performance and allocate resources." and "Management does not
regularly review either reporting segment's total assets or operating
expenses." The note discloses no segment depreciation, stock pay or
operating expense; its tables split each segment only into product and
service revenue (Launch Services is all service) ([R104][k25r104]). The
searches for a management or analyst figure for Launch Services' operating
costs or operating income found none [UNKNOWN].

**R&D by program.** No filing or call read gives Neutron's, Electron's or
Space Systems' R&D in dollars [UNKNOWN]. The filings name the driver each
year: 2021, "a step-up related to our Business Combination and vesting of
restricted stock units", stock pay of $8.8M, "Neutron development and
increased labor and prototype spend" ([FY2022 10-K][b22k]); 2022 to 2025,
"primarily due to Neutron development progress", with hiring and prototype
spend on spacecraft and components ([FY2023 10-K][b23k]; [Q3 2025
10-Q][b25q3]); 9M 2026, "Neutron development progress, incremental research
and development spend at recently acquired businesses" and spacecraft
prototypes ([Q3 2026 10-Q][b26q3]). On the Q4 2025 call (2026-02-26) the CFO
said "we currently expect Q1 to mark peak Neutron R&D spending" ([Q4 2025
call][q4c]); total R&D still rose in Q2 and Q3 2026 ($82.4M, $98.4M), which
the Q3 2026 10-Q puts partly on acquired businesses. The one anchor for
Electron's own R&D: Rocket Lab's whole R&D in FY2020, before Neutron was
announced (March 2021), was $19.1M [FACT-SS]; it covered Electron, Photon
and components, so it is an anchor, not a bound, on Electron's R&D now.

**Launch Services' depreciation and stock pay.** Not disclosed by segment
[FACT-SS, R27]. Company-wide, cost of revenues carried depreciation of
$8.481M, $11.088M and $12.749M in 2023 to 2025 ([R74][k25r74]) and stock pay
of $12.521M, $16.657M and $17.633M ([R83][k25r83]) [FACT-SS]: 3.2% and 4.5%
of FY2025's $394.618M cost of revenues ([R104][k25r104]) [DERIVED]. At
Launch Services' 29.8% share of that cost of revenues (117.772 / 394.618),
its depreciation would be about $3.8M and its stock pay about $5.3M in 2025,
about $0.18M and $0.25M a launch [ESTIMATE, allocated by cost of revenue].

**Launch site assets.** $20.726M gross at 2024-12-31, $25.330M at 2025-12-31
([R17][k25r17]), $26.917M at 2026-09-30 (document 01, § 2) [FACT-SS].
Which sites the class holds is not stated, and the 10-K's table of useful
lives does not list the class ([R52][k25r52]) [UNKNOWN]. The 10-K's own words
on the sites ([FY2025 10-K][b25k]) [FACT-SS]: "We lease the property where
Launch Complex 1 is located." (the term "expires on November 30, 2027", with
a right to renew); at Wallops, two access agreements, one to "September 28,
2028" and one to "February 15, 2034", where "We are currently building out
all of the physical infrastructure" (Neutron's LC-3). Construction in
process was $111.167M at 2025-12-31 and $156.567M at 2026-09-30, so LC-3's
build-out most likely sits there, not in launch site assets [ESTIMATE].

**Headcount.** "As of December 31, 2025, we had over 2,600 full-time
permanent employees worldwide." No split by segment, function or site
([FY2025 10-K][b25k]) [FACT-SS]. No headcount rule can be grounded
[UNKNOWN].

### 1.2 The CFO's nut, in full context

Q1 2026 call, 2026-05-07 ([Motley Fool transcript][q1c]) [FACT-SS], in
answer to BTIG's question on broadening hypersonic offerings beyond HASTE,
after the CEO's "As various programs rise, we take a look and make decisions
based on those factors.", Adam Spice, verbatim:

> "If I could wave a magic wand and come up with the ideal mix, I would want
> HASTE to represent the base business for the Electron platform that gets
> us to our target margins" ... "which we have talked about as about 24
> launches a year. If we could have 24 launches a year be HASTE, that covers
> the nut for that business and gets us absorbing a lot of the overhead. Then
> everything else becomes gravy and additive to margin. Could it get there?
> There is a possibility."

(The transcript joins the two quoted parts with a dash; "the nut" appears
once in the call.)

**What "target margins" and "24 launches a year" mean, in Rocket Lab's own
words.** Stephen Ananias, VP of finance, Bank of America Global Industrials
Conference, 2025-03-18 ([Investing.com transcript][bofa]) [FACT-SS]: "once
we get to two launches a month, so let's call it 24 launches a year"; "that's
where we get to our targeted margins."; "the targeted margin for Neutron is
... the same as Electron, which is somewhere between" 45 and 50 percent
"gross margin" (the transcript prints "4550%"); "And again, between forty
five and fifty points of gross margin."; "there's a significant amount of
fixed overhead that is required to operate the business."

**Reading.** The remark sets a volume, about 24 launches a year, at which
Electron's overhead is absorbed well enough to reach Rocket Lab's target
gross margin, 45 to 50 points; "absorbing ... the overhead" is the language
of cost of revenue (the filings' "absorption"), and "target margins" are
gross margins. It does not say how large Electron's operating costs are.
Today's record agrees: at a 24-a-year pace (9M 2026) the measures' spread is
43.7% and the segment's gross profit 41.0% (document 01), just under the
target. [Noted 2026-12-20 (G1): the 24 a year is read here as Electron's;
whether Rocket Lab's 24 is Electron's or Neutron's is open.]

**HASTE's own cost and margin.** The CFO, Q4 2025 call, 2026-02-26 ([Motley
Fool transcript][q4c]) [FACT-SS]: "I think margins are relatively consistent,
because even though HASTE launches are priced higher, there is a lot more
mission assurance and other things that go along with them." and "The gross
margin percentage is relatively consistent across HASTE and Electron." At
HASTE's $9.5M (document 03 § 3.3: $190M for 20) and a gross margin of 41.0%
to 43.7%, HASTE's cost of revenue is about $5.35M to $5.61M a launch; at the
45% to 50% target, $4.75M to $5.23M [ESTIMATE] (the fit, nut).

**The nut read three ways** ($M a year; the fit, nut) [ESTIMATE]:

| Reading | What it takes | $M a year |
|---|---|---|
| (i) all fixed costs at an operating breakeven: 24 x (price - variable) | document 03's slope, $4.4M to $4.9M | 110 to 122 |
| (i) the same | M4's variable, $3.23M to $4.32M | 124 to 150 |
| (ii) gross profit of 24 HASTE launches, left for operating costs | gross margin 41.0% to 43.7% (today) | 93 to 100 |
| (ii) the same | gross margin 45% to 50% (target) | 103 to 114 |
| (iii) the pool inside cost of revenue absorbed at the target margin | M4's variable is 4.9 - F / 24 | no size of its own (circular: it returns the pool assumed plus $8M at 45%, less $4M at 50%) |

Reading (i) is reading (ii) plus the pool inside cost of revenue: at a 45%
target and M4's $4.32M, 102.6 + 24 x (9.5 x 0.55 - 4.32) = 102.6 + 21.7 =
124 [DERIVED]. The context supports
reading the remark as a gross-margin statement; whether 24 HASTE launches'
gross profit also covers Electron's operating costs (reading (ii)) it does
not say. So the nut gives, at most, an upper figure on the operating costs
Electron carries, $93M to $114M a year, which sits inside the rules' range
below ($51M to $136M); it is not a measure of them.

**Contradiction with wave 1.** Document 03 § 3.3 read the nut as "the
Electron business's whole fixed pool, operating costs included", $110M to
$122M; S1 § 8 (b) and M6 § 8 then split it into the pool inside cost of
revenue and $70M to $108M of operating costs, and M6 § 8 drew today's
full-cost margin (-8.0% to +10.2%) and the margins at scale from it. In full
context the remark sizes neither; the operating costs should come from the
allocation rules (§ 1.3), whose range contains wave 1's $70M to $108M. The
documents are not edited here.

### 1.3 The rules and the range [ESTIMATE]

Each rule gives Electron a share of Rocket Lab's operating costs; the
investor picks the rule. Rules by revenue use Launch Services' share of
Rocket Lab's revenue; rules by cost use its share of cost of revenues
(FY2022's company cost of revenues was not read, so R4 and R5 start in
2023). Neutron's R&D is in (R1, R4), out (R2, R5), or replaced by the
pre-Neutron anchor (R3).

| Rule | What it charges Electron | 9M 2026 $M (a year) | A launch | Margin, measures | Margin, segment |
|---|---|---|---|---|---|
| R1 | revenue share x (R&D + SG&A) | 102.0 (135.9) | 5.66 | -21.4% | -22.2% |
| R2 | revenue share x SG&A | 41.9 (55.9) | 2.33 | 16.9% | 15.0% |
| R3 | revenue share x SG&A + $19.1M a year (2020 dollars) | 56.3 (75.0) | 3.13 | 7.7% | 6.1% |
| R4 | cost share x (R&D + SG&A) | 93.7 (124.9) | 5.21 | -16.2% | -17.1% |
| R5 | cost share x SG&A | 38.5 (51.4) | 2.14 | 19.1% | 17.1% |

The margin on the measures is (8.7 - 4.9 - a launch) / 8.7; on the segment
totals, (66.082 - the share) / 161.323. Through the years the same rules give
(the fit, allocation): R1 -85.5% (FY2022), -93.5%, -43.5%, -37.3% (FY2025);
R2 -54.4%, -44.2%, -3.4%, +12.9%; R3 -86.1%, -71.2%, -18.7%, +2.2%; the
full-cost margin has risen with cadence under every rule, and on SG&A alone
it turned positive in 2025.

**How the share falls per launch as cadence rises.** Held in dollars (9M
2026's pools a year; amortization alone), a launch at 24, 100, 200 and 400 a
year: R1 $5.66M, $1.36M, $0.68M, $0.34M; R2 $2.33M, $0.56M, $0.28M, $0.14M;
R3 $3.13M, $0.75M, $0.38M, $0.19M; R4 $5.21M, $1.25M, $0.62M, $0.31M; R5
$2.14M, $0.51M, $0.26M, $0.13M. Rocket Lab's own SG&A has shown leverage
(42.2% of revenue in FY2022, 26.0% in 9M 2026), but not none: the
no-leverage variant charges SG&A at 26.0% of the price at every cadence
($2.26M a launch at $8.7M) and holds only R&D in dollars.

**The full-cost margin at scale**, cost a launch from M6's central pair
($30M pool, 10% learning; reference floor; $100M at-scale pool): $3.31M to
$3.06M at 100 a year and $2.55M to $2.33M at 400 a year, after 5 to 10 years
(M6 § 3) [ESTIMATE]:

| Rule | 100/yr, pools held, price $8.7M | 400/yr, same | 100/yr, SG&A at 26% | 400/yr, SG&A at 26% | 100/yr, margin held | 400/yr, margin held |
|---|---|---|---|---|---|---|
| R1 | 46.3% to 49.2% | 66.8% to 69.3% | 26.8% to 29.6% | 42.4% to 44.9% | 18.7% to 20.5% | 35.5% to 36.2% |
| R2 | 55.5% to 58.4% | 69.1% to 71.6% | 36.0% to 38.8% | 44.7% to 47.2% | 33.4% to 34.2% | 40.3% to 40.6% |
| R3 | 53.3% to 56.2% | 68.5% to 71.1% | 33.8% to 36.6% | 44.2% to 46.7% | 29.9% to 30.9% | 39.1% to 39.5% |
| R4 | 47.6% to 50.5% | 67.1% to 69.6% | 27.5% to 30.4% | 42.6% to 45.1% | 20.7% to 22.4% | 36.1% to 36.8% |
| R5 | 56.0% to 58.9% | 69.2% to 71.7% | 36.0% to 38.8% | 44.7% to 47.2% | 34.2% to 34.9% | 40.6% to 40.8% |

"Margin held" holds today's 43.7% on the measures, so the price falls with
the cost (price = cost / 0.563), and the full-cost margin is 43.7% less the
share over that price. Across M6's four pairs (price held, pools held) the
range widens to 44.9% to 66.4% at 100 a year and 63.6% to 78.4% at 400 a year
(the fit, allocation). Two notes for the investor: R1 and R4 charge
Neutron's development to Electron, which at 100 to 400 a year (the 2030s)
would belong to a flying Neutron, so they are the conservative end; and R3's
$19.1M is a 2020 anchor, not a measured Electron R&D. $19.1M is in 2020 dollars, $24.6M in 2026 dollars by CPI-U, which puts R3's 9M 2026 charge near $60.4M ($3.36M a launch) and its margin near 5.1% [DERIVED; a convention]. One caution on the
stack: M6's cost at scale carries document 03 § 3.6's at-scale pool, and
document 03 § 3.5 lists sustaining engineering and general and
administrative cost among the fixed costs; if that pool holds any operating
cost, adding an allocated share on top counts it twice, and these margins
are low by that much.

**The grounded range, in one line.** Today, -21% to +19% on the measures (-22% to +17% on the segment totals; middle +6% to
+8%); at 100 a year, 19% to 59% across the three conventions (pools held with the price held; SG&A at 26% of revenue with the price held; the margin held; Terms) (27% to 59% with
the price held); at 400 a year, 36% to 72% (42% to 72% with the price held)
[ESTIMATE]. On S2's deflated central (M13 § 9) the same three give 12.5% to 65.9% at 100 a year and 32.7% to 78.4% at 400. The investor sets the rule and the convention.

## 2. Quarterly points, Q1 2022 to Q3 2026

$M. Launches are Rocket Lab's count, HASTE included (in brackets). "(b) a
launch" is segment cost of revenues over launches, with the one-off credits
added back in brackets where the measure excludes them. Series (a) is
Rocket Lab's measures where a filing states them; none was found for a
quarter before 2024.

| Quarter | Launches | Segment revenue | Segment cost | (b) a launch | (a) revenue | (a) cost |
|---|---|---|---|---|---|---|
| Q1 2022 | 1 (0) | 6.576 | 7.344 | 7.34 | | |
| Q2 2022 | 3 (0) | 19.109 | 21.421 | 7.14 | | |
| Q3 2022 | 3 (0) | 22.983 | 23.818 | 7.94 | | |
| Q4 2022 [D] | 2 (0) | 12.018 | 15.057 | 7.53 | | |
| Q1 2023 | 3 (0) | 19.621 | 20.379 | 6.79 | | |
| Q2 2023 | 3 (1) | 22.495 | 17.454 | 5.82 (7.18) | | |
| Q3 2023 | 3 (0) | 21.316 | 15.531 | 5.18 (5.88) | | |
| Q4 2023 [D] | 1 (0) | 8.462 | 10.463 | 10.46 | | |
| Q1 2024 | 4 (0) | 32.719 | 24.312 | 6.08 | 8.2 | 6.1 |
| Q2 2024 | 4 (0) | 29.357 | 21.586 | 5.40 | 7.1 | 5.4 |
| Q3 2024 | 3 (0) | 21.0 | 15.0 | 5.00 | 7.0 | 5.0 |
| Q4 2024 [D] | 5 (2) | 42.376 | 29.886 | 5.98 | 8.46 | 6.14 |
| Q1 2025 | 5 (0) | 35.592 | 28.375 | 5.67 | 7.1 | 5.7 |
| Q2 2025 | 5 (0) | 46.646 | 32.426 | 6.49 | 7.9 | 5.0 |
| Q3 2025 | 4 (2) | 40.921 | 17.163 | 4.29 | 10.1 | 5.9 |
| Q4 2025 [D] | 7 (1) | 75.883 | 39.808 | 5.69 | 9.1 | 3.4 |
| Q1 2026 | 6 (1) | 63.663 | 35.440 | 5.91 | 9.3 | 5.4 |
| Q2 2026 | 6 (2) | 44.586 | 25.476 | 4.25 | 9.1 | 4.4 |
| Q3 2026 | 6 (0) | 53.074 | 34.325 | 5.72 | 7.8 | 5.0 |

Series tags: the segment columns are series (b) [DERIVED from the filings'
totals]; the (a) columns are series (a). [D] marks a Q4 row: the year less
its nine months; Q4 2024's and Q4 2025's measures are implied, (5.7 x 16 -
5.5 x 11) / 5 = 6.14 (rounding bounds 5.87 to 6.41) and (4.8 x 21 - 5.5 x 14)
/ 7 = 3.40 (3.15 to 3.65) [DERIVED].

Sources and tags:

- **2022 and 2023 quarters**: the segment detail of the 2023 10-Qs, three
  months and year to date for both years ([Q1 2023 R74][r23q1], [Q2 2023
  R77][r23q2], [Q3 2023 R78][r23q3]); the 2023 quarters again in the 2024
  10-Qs ([Q1 2024 R76][r24q1], [Q2 2024 R73][r24q2]), equal [FACT]; the 2022
  quarters once [FACT-SS], with the Q2 2023 10-Q's stated changes agreeing
  (H1 2022 revenue 42.1 - 16.4 = 25.7, cost 37.8 - 9.1 = 28.7; Q2 2022 cost
  17.5 + 4.0 = 21.5) ([Q2 2023 10-Q][b23q2]). Launches: the 10-Qs ("three
  launch missions completed in each of the three months ended September 30,
  2023 and 2022"; "six launch missions completed in the six months ended June
  30, 2023, versus four"; "nine ... versus seven"), and the launch log's dates
  for Q1 and Q2 (flights 24 to 27, 33 to 38).
- **The one-offs**: "Launch Services cost of revenues was $17.5 million in
  the three months ended June 30, 2023, a decrease of $4.0 million or 19%,
  primarily due to the release of $4.1 million provision for contract
  losses." ([Q2 2023 10-Q][b23q2]); the nine months add "a $2.1 million
  benefit from non-recurring employee retention credit" ([Q3 2023
  10-Q][b23q3]), which the six months do not name, so it fell in Q3 2023
  [DERIVED]. With both added back FY2023 is 70.027 / 10 = $7.00M a launch,
  the measure exactly. Q3 2023 holds flight 41, which failed.
- **2024 quarters**: Q1 and Q2 from the R pages; Q3 from the [Q3 2024
  10-Q][b24q3] ("Launch Services revenue was $21.0 million"; "cost of
  revenues was $15.0 million"; nine months $83.0M and $60.9M on "11 launch
  missions"); each agrees with the 2025 10-Qs' stated changes (Q1 2025: 35.6
  less "an increase of $2.9 million", 28.4 less "$4.1 million"; Q2: 46.6 less
  17.3, 32.4 less 10.8; Q3: 40.9 less 20.0, 17.2 less 2.2) [FACT]. The 2024
  measures come from the 2025 10-Qs' comparatives [FACT-SS]: "cost per launch
  for the three months ended March 31, 2025 and 2024 was $5.7 million and
  $6.1 million" ([Q1 2025 10-Q][b25q1]); "$5.0 million and $5.4 million" and,
  for the six months, "$5.3 million and $5.7 million" ([Q2 2025
  10-Q][b25q2]); "$5.9 million and $5.0 million" and, for the nine months,
  "$5.5 million and $5.5 million" ([Q3 2025 10-Q][b25q3]).
- **2025 and 2026 quarters**: document 01's series (M1), unchanged.
- The checks (the fit, Checks, 83 of them): every quarter sums to its half
  and nine months in revenue, cost, launches and HASTE flights; every
  quarter's cumulative count runs into the next, to 79 at 2025-12-31 and 97
  at 2026-09-30; launch-weighted quarterly measures equal the half-year and
  nine-month measures within rounding (2024 nine months: (6.1 x 4 + 5.4 x 4 +
  5.0 x 3) / 11 = 5.55, stated 5.5); M4's block B reproduces exactly.

**What the quarters show.** The segment series and the measures agree in
every 2024 quarter (6.08 against 6.1, 5.40 against 5.4, 5.00 against 5.0,
5.98 against 6.14); from 2025, over-time HASTE booking moves cost between
quarters (Q3 2025: $4.29M on the segment, $5.9M on the measure; Q4 2025:
$5.69M against $3.4M), so the measures carry the quarters from 2025 and the
segment series carries 2022 to 2024. Launches a quarter swing from one to
seven while the cumulative count moves a few flights; the two one-launch
quarters are opposite: Q1 2022 cost $7.34M in all, Q4 2023 $10.46M.

## 3. The earlier points: 2020 and 2021, builds, the merger projections

**Rocket Lab's measures for 2020 and 2021** [FACT]: the [FY2021
10-K][b21k], "our revenue value per launch was $8.1 million and $5.5 million,
respectively", "cost per launch was $9.2 million and $6.5 million for the
years ended December 31, 2021 and 2020"; the [FY2022 10-K][b22k], "$6.7
million, $8.1 million and $5.5 million" and "$7.5 million, $9.2 million and
$6.5 million" (2022, 2021, 2020); the [FY2023 10-K][b23k], "$7.1 million,
$6.7 million and $8.1 million" and "$7.0 million, $7.5 million and $9.2
million" (2023, 2022, 2021). Why 2021 rose (FY2022 10-K): "The increase in
cost per launch in the year ended December 31, 2021 was driven by stock based
compensation charges as well as lower manufacturing absorption driven by
COVID-19 impacts"; 2022's fall "was driven by efficiencies of scale"; 2023's
"was driven by launch cadence" (FY2023 10-K). Beside series (b) (document 01):
2020 $6.5M against $6.55M, 2021 $9.2M against $8.97M.

The 2020 point ($6.5M at 7 launches) sits below 2022's ($7.5M at 9): the
2021 merger stepped up stock pay ("a step-up related to our Business
Combination", FY2022 10-K, on R&D and SG&A; "stock based compensation
charges" in cost per launch), so the years before 2021 are not on the same
cost basis. Added to the fit they add noise, not separation (§ 5).

**Vehicles built** [FACT unless marked]:

| Year | Built | Launched | Source |
|---|---|---|---|
| 2020 | about 8 | 7 | FY2021 and FY2022 10-Ks |
| 2021 | about 8 | 6 | FY2021, FY2022 and FY2023 10-Ks |
| 2022 | about 12 | 9 | FY2022 and FY2023 10-Ks; Q2 2025 10-Q |
| 2023 | about 11 | 10 | FY2023 10-K; Q2 2025 10-Q |
| 2024 | about 14 | 16 | Q2 and Q3 2025 10-Qs; Q1 and Q3 2026 10-Qs |
| 2025 | about 24 (6, 6, 5, 7 a quarter) | 21 | Q1, Q2, Q3 2025 10-Qs (6, 12, 17 to date); Q1 and Q3 2026 10-Qs (24) |
| 9M 2026 | about 17 (5, about 6, about 6) | 18 | Q1 2026 10-Q (five) [FACT-SS]; Q2 2026 10-Q (about 11, document 01); Q3 2026 10-Q (17) |

Quarterly builds are [DERIVED] by difference. From 2020 to 9M 2026 builds
ran 94 against 87 launches. The filings read give no count before 2020
[UNKNOWN]; flights before 2020 were 10, so at least 10 were built. The
merger webinar (March 2021, the CEO): "Around about every 30 days a rocket
comes up our production line at the moment." and "We built factories that
are capable of producing one rocket every week." ([Form 425][f425])
[FACT-SS].

**The 2021 merger's projections.** Not reached [UNKNOWN]. The proxy
statement and prospectus ([424B3][p424]) holds them in its business
combination section, past where the fetch tool's page text ends (549,645
characters, in "Appraisal Rights"); the investor presentation (8-K exhibit
99.3, 2021-03-01, [filing index][i8k]) is 40 slide images. The webinar's
text gives management's words, tagged as management's projections then
[FACT-SS]: a 2021 forecast of "$69 million" with "90% of that in backlog";
"it's all electron revenue up until the end of 2024"; Neutron's first launch
targeted "in the second quarter of 2024"; Adjusted EBITDA positive "in 2023";
the deal at "5.4 times the 2025 revenue multiple". No Electron cadence, price,
cost or margin projection appears in that text.

## 4. What cost of revenue holds, and its loose ends

**Q4 2025's implied $3.4M (document 01, open question 1).** The CFO, Q4
2025 call ([transcript][q4c]) [FACT-SS]: "The sequential improvement in gross
margins was primarily driven by an increase in Electron fixed cost
absorption due to the increased launch cadence within the quarter," (four to
seven launches, "including one HASTE mission"); "It is all about absorbing
your fixed overhead or fixed cost related to that program or product." The
call names no one-off, provision or catch-up in launch costs. Q4 2025 was
also the quarter of most builds, 7 [DERIVED]. But absorption over launches
cannot reach $3.4M on its own: from the nine months' $5.5M at 14 launches
(4.67 a quarter) to $3.4M at seven needs a pool of about $118M a year booked
by the quarter [DERIVED: (5.5 - 3.4) / (3 / 14 - 1 / 7) x 4], more than
Electron's whole 2025 cost on the measure ($100.8M, 4.8 x 21). And the segment's own cost that
quarter, $5.69M a launch, shows no drop: $16.0M of Q4's segment cost sat
outside the measure (document 01). So the cause is part absorption (seven
launches, seven builds) and part how the quarter's cost was split between
the launches flown and the segment's other work, in shares the filings do not
give [UNKNOWN].

**The segment's cost outside the measure (open question 2).** $17.0M in
2025 (of it $16.0M in Q4) and $7.0M in 9M 2026 (document 01). The filings'
words point to over-time HASTE work: Q3 2025's cost rose "partially offset
by costs recognized on over-time Electron launch missions incurred in prior
periods", and its revenue held "revenue recognized on over-time Electron
launch missions, which included a cumulative catch-up adjustment to revenue"
([Q3 2025 10-Q][b25q3]); Q2 2025's cost rose "primarily due to cost of
revenues recognized on over-time Electron launch missions" ([Q2 2025
10-Q][b25q2]) [FACT-SS]. Not itemized [UNKNOWN].

**A split of cost of revenue (open question 4).** One number in any filing
read: the [FY2021 10-K][b21k], "Because direct labor costs and manufacturing
overhead comprise more than 60% of cost of revenues" [FACT-SS], company-wide,
when Launch Services was 63% of revenue; from FY2022 the 10-Ks say only "a
significant portion" (document 01, § 2). Depreciation (3.2%) and stock pay
(4.5%) of FY2025's company cost of revenues are the only other elements
(§ 1.1); materials, labor, overhead and freight are not split, and no filing
splits fixed from variable [UNKNOWN]. On the materials side the CFO, Q3 2026
call ([transcript][q3c]) [FACT-SS]: "some of it has come down to BOM cost
reductions, but that's really not what moves the needle in the launch
business. It's really about absorbing those fixed costs over a greater
number of launches, right? So I think if you think about normal BOM
reductions in the, call it, 6% to 10% range on an annualized basis, it
certainly helps"; it does not "move the needle nearly as much as adding
doubling your launch cadence", his example running "from 3 launches a year
to 5 launches a year to 10 launches a year", in a passage that turns to
Neutron's economics. At 2026's pace, about 0.38
cumulative doublings a year (log2((79 + 24) / 79)), 6% to 10% a year is
about 15% to 24% a doubling on the bill of materials [DERIVED; "normal" may
be a general figure, not Electron's measured one]; it sits inside M4's 15%
to 25% at the low pools.

**Launch Services' backlog (open question 9).** "$1,724.7 million is related
to space systems and $1,848.3 million is related to launch services" at
2026-09-30 ([Q3 2026 10-Q][b26q3]); $921.4M for launch services at
2026-03-31 ([Q1 2026 10-Q][b26q1]) [FACT-SS]. The two sum to document 01's
$3,572.965M total [DERIVED]; the launch half was about twice its
2026-03-31 level after Q3 2026, the quarter of 54 launches signed (document
01, § 4).

**What the FY2026 10-K (about February 2027) must show** to settle whether
2026 flattened:

1. The year's cost per launch against 2025's $4.8M. With nine months at
   $4.9M on 18, the year prints $4.7M or less only if Q4 2026's launches cost
   about $4.1M to $4.4M or less on the measure (4 to 8 launches; Q4 2025's
   was $3.4M) [DERIVED: (4.75 x (18 + n) - 4.9 x 18) / n].
2. The year's build count against 2025's 24: 17 in nine months; at the CEO's
   November rate Q4 adds about 8, so about 25. If builds stay near 24 while
   launches rise, the build-rate reading of § 5 explains a flat measure.
3. The segment's cost per launch for the year against FY2025's $5.61M
   (series (b); $5.29M in nine months): if it keeps falling while the
   measure stays flat, the flattening is in how the measure splits the
   segment's cost, not in Electron's economics.
4. The segment's cost outside the measure (2025: $17.0M).

## 5. A new fit of the fixed pool and the learning rate

**The series file.** `research/rocket_lab/electron/scale/measurements/electron_record_w2_12_08.csv`: the
yearly rows FY2020 to 9M 2026 and the quarterly, half-year and nine-month
rows of 2022 to 2026, each with its segment revenue and cost, the one-off
credits, Rocket Lab's measures where stated, builds where stated, the
cumulative count at the period's start, and its sources; Q4 rows are derived
in the script. M1 and M4 are unchanged.

**The method.** M4's model, cost per launch = F / n + V0 x N^b, learning = 1
- 2^b, n launches a year (a quarter's times four), N the cumulative launches
at the period's middle. At each pool F the script fits V0 and b by least
squares in nominal dollars a launch (in 2026 dollars learning runs 7 to 16 points faster: 06 § 2.6) (b scanned, then refined; V0 in closed form),
scans F in steps of $0.5M up to the largest pool that leaves every point a
positive variable cost, and keeps a 95% profile interval (every F whose sum
of squares is within 3.84 / (m - 3) of the best's) [DERIVED]; it shows each
fit unweighted and weighted by launches. A second estimate uses launches'
swings inside each year alone: cost a launch on 1 / n with a level for each
year, so the year's level carries learning and only the swing measures F.
The two series are fitted apart.

**Results** (the fit; learning at the best F):

| Block | Points | Best F, $M a year | 95% interval | Learning at best |
|---|---|---|---|---|
| A, (a) years FY2022 to 9M 2026 | 5 | 39.5 | 10.5 to 59.5 | -1.0% |
| B, (a) years FY2020 to 9M 2026 | 7 | 40.0 | 16.0 to 45.0 | -25.1% |
| B2, (a) years, n = vehicles built | 5 | 16.5 | 0.0 to 48.0 | 23.3% |
| C, (a) quarters Q1 2024 to Q3 2026 | 11 | 7.0 | 0.0 to 57.0 | 17.6% |
| D, (a) quarters as stated (Q4s out) | 9 | 0.0 (edge) | 0.0 to 30.0 | 12.7% |
| E, (b) quarters Q1 2022 to Q4 2024 | 12 | 13.5 | 3.5 to 24.0 | 9.3% |
| E2, as E without Q4 2023 | 11 | 0.0 (edge) | 0.0 to 5.5 | 25.0% |
| F, (b) quarters Q1 2022 to Q3 2026 | 19 | 13.0 | 4.0 to 22.0 | 11.0% |

Weighted by launches: A 42.5 (8.5 to 62.0), C 22.5 (0.0 to 59.5), E 11.5
(0.0 to 23.0; learning 19.8%), F 9.5 (0.0 to 22.5; 14.5%). Within each year
alone (block G): series (b) 2022 to 2024, $11.0M (standard error 5.1; 95%
-0.7 to 22.7); 2022 to 2026, $10.5M (4.9; -0.2 to 21.1); without Q4 2023,
-$2.1M (3.8; -11.0 to 6.9); series (a) 2024 to 2026, $15.4M (27.9; -50.5 to
81.3). On the yearly measures the grid reproduces M4's frontier in nominal dollars:
20.5% at $14M, 14.8% at $24M, 10.1% at $30M, -1.8% at $40M (block A),
against M4's log fit 20.1%, 14.6%, 9.9%, -1.7%.

**Reading.**

1. **The quarters do not separate the pool from the rate.** Rocket Lab's
   quarterly measures leave the pool anywhere from $0M to about $57M. The
   segment series, which carries the launch swings of 2022 and 2023, points
   to about $10M to $14M a year with 9% to 20% learning, but that rests on
   Q4 2023 alone: without it the best pool is $0M and the within-year estimate
   about nil.
2. **What the quarters do bound is the part of the pool booked by the
   quarter.** A quarter with one launch cost $7.34M in all (Q1 2022), so no
   more than about $29M a year can be booked to the quarter regardless of
   launches, and about $9M or less if that launch's vehicle cost $5M or
   more [DERIVED: 4 x (7.34 - 5)]; Q4 2023's $10.46M on one launch puts it
   at about $18M to $24M during a stand-down [DERIVED: a vehicle at $4.5M to
   $6M]. So the period-booked share is $0M to about $24M a
   year, consistent with document 03's $14M to $24M intercept.
3. **The rest of the fixed pool rides inside each vehicle.** Absorption
   loads factory overhead into the vehicles built, at the build rate, and
   costs it at launch; launches' quarterly swings cannot see it. The yearly
   frontier (M4; block A) still describes the whole pool, $14M with 20%
   learning to $40M with none.
4. **Builds as the base of absorption.** With n the vehicles built a year
   (block B2), learning stays 16% to 26% for any pool up to $40M (best $16.5M
   at 23%, R squared 0.965), because 9M 2026's build rate (22.7 a year) fell
   below 2025's 24 while launches rose: flat builds explain part of 2026's
   flat measure. This leans the record toward more learning than the launch
   basis's best ($39.5M, none), but builds and launches moved together until
   2026, and the record cannot tell the two bases apart; the FY2026 10-K's
   build count is the test (§ 4).
5. **2020 and 2021 add noise.** Block B's best ($40M, -25%) is driven by
   2021's $9.2M (stock pay, COVID-19) against 2020's $6.5M, points on another
   cost basis.

What stands for S1: the pool inside cost of revenue and the learning rate
remain linked along M4's frontier; the quarterly points add a bound (at most
about $24M of the pool is booked by the quarter) and a lean toward the
frontier's learning side if absorption runs through builds; neither fixes
the pair. The investor's choice of a pair stays the input.

## 6. The record's loose ends: the launch log and LC-2

**The launch log's count (document 01, open question 6).** Read 2026-12-08
([launch log][wiki]) [FACT-SS]: the introduction, "The rocket has been
launched to orbit 93 times with 89 successes and four failures." and "A
suborbital version of the rocket, HASTE, has been successfully launched nine
times."; the orbital tables list flights 1 to 101 less the nine HASTE flights
(38, 55, 57, 71, 72, 75, 82, 86, 89), 92 orbital flights, four failed (1, 13,
20, 41), the last flight 101, "Night Owls Never Sleep", 27 November 2026; the
HASTE table lists those nine, all from LC-2, all successful. Rocket Lab's
release for that flight is titled "MISSION SUCCESS: Rocket Lab Launches
101st Electron Mission" ([GlobeNewswire via Morningstar][r101]) [FACT-SS, a
search result's title]; the CEO counted "99 launches" on 2026-11-09 with
flight 99 on 2 November (document 01, § 4); a search found no flight after
2026-11-27 ([Satnews, 2026-11-29][sat]). So the tables, 92 orbital and 101 in
all, stand; the introduction's 93 (102 with HASTE) is one ahead of its own
tables and of Rocket Lab's count [DERIVED].

**LC-2 at Wallops (S1 § 10, item 14).** From the tables [FACT-SS]: four
orbital flights from "MARS LC-2", flights 33 ("Virginia Is For Launch
Lovers", 24 January 2023), 34 ("Stronger Together", 16 March 2023), 46 ("Live
and Let Fly", 21 March 2024) and 78 ("Don't Be Such A Square", 18 December
2025); and all nine HASTE flights, from "Scout's Arrow" (18 June 2023) to
"Curveball" (11 June 2026). Thirteen in all, document 03 § 1.1's "about 13"
[DERIVED]; LC-2's orbital use is about one flight a year.

**In passing.** The FY2025 10-K's launch-site
paragraphs, as the fetch tool read them ([FY2025 10-K][b25k]), say of a
Wallops pad "and is licensed to support 8 missions per year" and of the
other "is licensed to support 2 missions per year, with the potential for an
increased number of missions"; document 03 § 1.2 had LC-2 at 12 a year. Resolved in `research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`, § 1.2: LC-2 is licensed for 8; the 2-a-year pad is most likely LC-3, Neutron's [ESTIMATE].

## 7. From lint 1: the build count and the nut's cost basis

**The build count (lint 1, 1.26).** The filings settle 2026: about 5 built in
Q1, about 6 in Q2 (H1 about 11) and about 6 in Q3, 17 in nine months, a
22.7-a-year pace [FACT-SS for 17; quarters DERIVED] (§ 3). 2025 ran 6, 6, 5 and
7, 24 in all. The CEO's rates: "we are banging Electrons out every 11 to 13
days now" (2026-02-26, [Q4 2025 call][q4c]), 28 to 33 a year in calendar
days, which matches Q4 2025's 7 in a quarter (about 28 a year); and "1 every
8 work days" (2026-11-09; document 01), about 32 a year. Neither rate shows
in 2026's nine months; both are line rates at a moment, not the year's
count. If the November rate held, Q4 2026 adds about 8 and the year about 25
[DERIVED]. The CFO, Q4 2025 call: "We have certainly given the production
team direction to produce significantly more rockets in 2026 than in 2025."
[FACT-SS]; through nine months they had not [DERIVED].

**The nut's cost basis (lint 1, 1.5).** § 1.2: HASTE's gross margin is
"relatively consistent" with Electron's; valued at M4's variable, the nut as
all fixed costs is $124M to $150M; as gross profit, $93M to $114M; and in
full context the remark is a gross-margin statement that sizes neither. The
full-cost margin's range comes from the allocation rules (§ 1.3).

## Sources

Filings on sec.gov (Rocket Lab, CIK 0001819994), primary:

- [SEC XBRL, research and development expense, all periods][xrd]
- [SEC XBRL, selling, general and administrative expense, all periods][xsga]
- [SEC XBRL, revenue from contracts with customers, all periods][xrev]
- [10-Q filings list][l10q]; [10-K filings list][l10k]; [8-K filings to 2021-03-31][l8k]
- [Q1 2023 10-Q, filing summary][fs23q1]; [R74, segment detail][r23q1]
- [Q2 2023 10-Q, filing summary][fs23q2]; [R77, segment detail][r23q2]
- [Q3 2023 10-Q, filing summary][fs23q3]; [R78, segment detail][r23q3]
- [Q1 2024 10-Q, filing summary][fs24q1]; [R76, segment detail][r24q1]
- [Q2 2024 10-Q, filing summary][fs24q2]; [R73, segment detail][r24q2]
- [FY2025 10-K, filing summary][fs25k]; [R27, segments note][k25r27]; [R104, segment schedule][k25r104]; [R17, property][k25r17]; [R52, useful lives][k25r52]; [R74, depreciation by line][k25r74]; [R83, stock pay by line][k25r83]
- [Merger webinar transcript, Form 425 (2021)][f425]
- [Proxy statement and prospectus, 424B3 (2021), read to its page-text limit][p424]
- [8-K of 2021-03-01, filing index (investor presentation: slide images)][i8k]

Filings read through a mirror (boardroomalpha renders a filing's full text):

- [Q2 2023 10-Q, MD&A][b23q2]; [Q3 2023 10-Q, MD&A][b23q3]; [Q3 2024 10-Q, MD&A][b24q3]
- [Q1 2025 10-Q, MD&A][b25q1]; [Q2 2025 10-Q, MD&A][b25q2]; [Q3 2025 10-Q, MD&A][b25q3]
- [Q1 2026 10-Q, MD&A][b26q1]; [Q3 2026 10-Q, MD&A][b26q3]
- [FY2021 10-K, MD&A][b21k]; [FY2022 10-K, MD&A][b22k]; [FY2023 10-K, MD&A][b23k]; [FY2025 10-K, business, launch sites, human capital][b25k]

Management's words, third-party transcripts:

- [Q1 2026 earnings call, 2026-05-07 (Motley Fool)][q1c]
- [Q4 2025 earnings call, 2026-02-26 (Motley Fool)][q4c]
- [Q3 2026 earnings call, 2026-11-09 (Mitrade)][q3c]
- [Bank of America Global Industrials Conference, 2025-03-18 (Investing.com)][bofa]

Secondary and the record:

- [Stock Analysis, Rocket Lab annual financials (revenue, gross profit, operating income)][sa]
- [Wikipedia, List of Electron launches (read 2026-12-08)][wiki]
- [GlobeNewswire via Morningstar, the 101st Electron mission (search result title)][r101]
- [Satnews, 2026-11-29, the November 26 flight (search result)][sat]
- [Insider Monkey, Q1 2026 transcript (only its opening was served; not used)][imq1]

Repository and study: document 01 (whole), document 03 § 3, S1 § 1, § 4, § 6,
§ 8 (b) and (c), M1, M4, M6 § 3, § 8 and § 10, and
`research/valuation/rklb_baseline_financials.md` § 4.

[xrd]: https://data.sec.gov/api/xbrl/companyconcept/CIK0001819994/us-gaap/ResearchAndDevelopmentExpense.json
[xsga]: https://data.sec.gov/api/xbrl/companyconcept/CIK0001819994/us-gaap/SellingGeneralAndAdministrativeExpense.json
[xrev]: https://data.sec.gov/api/xbrl/companyconcept/CIK0001819994/us-gaap/RevenueFromContractWithCustomerExcludingAssessedTax.json
[l10q]: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001819994&type=10-Q&dateb=&owner=include&count=40
[l10k]: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001819994&type=10-K&dateb=&owner=include&count=40
[l8k]: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001819994&type=8-K&dateb=20210331&owner=include&count=40
[fs23q1]: https://www.sec.gov/Archives/edgar/data/1819994/000095017023019756/FilingSummary.xml
[r23q1]: https://www.sec.gov/Archives/edgar/data/1819994/000095017023019756/R74.htm
[fs23q2]: https://www.sec.gov/Archives/edgar/data/1819994/000095017023039896/FilingSummary.xml
[r23q2]: https://www.sec.gov/Archives/edgar/data/1819994/000095017023039896/R77.htm
[fs23q3]: https://www.sec.gov/Archives/edgar/data/1819994/000095017023061189/FilingSummary.xml
[r23q3]: https://www.sec.gov/Archives/edgar/data/1819994/000095017023061189/R78.htm
[fs24q1]: https://www.sec.gov/Archives/edgar/data/1819994/000095017024053646/FilingSummary.xml
[r24q1]: https://www.sec.gov/Archives/edgar/data/1819994/000095017024053646/R76.htm
[fs24q2]: https://www.sec.gov/Archives/edgar/data/1819994/000095017024094122/FilingSummary.xml
[r24q2]: https://www.sec.gov/Archives/edgar/data/1819994/000095017024094122/R73.htm
[fs25k]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/FilingSummary.xml
[k25r27]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/R27.htm
[k25r104]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/R104.htm
[k25r17]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/R17.htm
[k25r52]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/R52.htm
[k25r74]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/R74.htm
[k25r83]: https://www.sec.gov/Archives/edgar/data/1819994/000181999426000013/R83.htm
[f425]: https://www.sec.gov/Archives/edgar/data/1819994/000121390021021742/ea139565-425_vectoracq.htm
[p424]: https://www.sec.gov/Archives/edgar/data/1819994/000119312521220660/d169841d424b3.htm
[i8k]: https://www.sec.gov/Archives/edgar/data/1819994/000121390021012372/0001213900-21-012372-index.htm
[b23q2]: https://www.boardroomalpha.com/sec/rklb-10-q-2023-08-08-0000950170-23-039896
[b23q3]: https://www.boardroomalpha.com/sec/rklb-10-q-2023-11-08-0000950170-23-061189
[b24q3]: https://www.boardroomalpha.com/sec/rklb-10-q-2024-11-12-0000950170-24-125529
[b25q1]: https://www.boardroomalpha.com/sec/rklb-10-q-2025-05-08-0001628280-25-023857
[b25q2]: https://www.boardroomalpha.com/sec/rklb-10-q-2025-08-07-0001628280-25-038936
[b25q3]: https://www.boardroomalpha.com/sec/rklb-10-q-2025-11-10-0001819994-25-000021
[b26q1]: https://www.boardroomalpha.com/sec/rklb-10-q-2026-05-07-0001819994-26-000028
[b26q3]: https://www.boardroomalpha.com/sec/rklb-10-q-2026-11-09-0001819994-26-000074
[b21k]: https://www.boardroomalpha.com/sec/rklb-10-k-2022-03-24-0000950170-22-004458
[b22k]: https://www.boardroomalpha.com/sec/rklb-10-k-2023-03-07-0000950170-23-006499
[b23k]: https://www.boardroomalpha.com/sec/rklb-10-k-2024-02-28-0000950170-24-022160
[b25k]: https://www.boardroomalpha.com/sec/rklb-10-k-2026-02-26-0001819994-26-000013
[q1c]: https://www.fool.com/earnings/call-transcripts/2026/05/08/rocket-lab-rklb-q1-2026-earnings-transcript/
[q4c]: https://www.fool.com/earnings/call-transcripts/2026/02/26/rocket-lab-rklb-q4-2025-earnings-call-transcript
[q3c]: https://www.mitrade.com/insights/news/live-news/article-8-2246127-20261110
[bofa]: https://ng.investing.com/news/transcripts/rocket-lab-at-bank-of-america-conference-strategic-expansion-unveiled-93CH-1820855
[sa]: https://stockanalysis.com/stocks/rklb/financials/
[wiki]: https://en.wikipedia.org/wiki/List_of_Electron_launches
[r101]: https://www.morningstar.com/news/globe-newswire/9885760/mission-success-rocket-lab-launches-101st-electron-mission
[sat]: https://satnews.com/2026/11/29/rocket-lab-sets-annual-electron-launch-record-with-nov-26-synspective-flight/
[imq1]: https://www.insidermonkey.com/blog/rocket-lab-usa-inc-nasdaqrklb-q1-2026-earnings-call-transcript-1757864/

## Open questions and uncertainties

**Contradictions with the catalog's documents** (reported, not edited):

- Document 03 § 3.3, S1 § 8 (b) and M6 § 8 read the CFO's nut as the
  Electron business's whole fixed costs ($110M to $122M) and derive $70M to
  $108M of operating costs and today's full-cost margin (-8.0% to +10.2%)
  from it; in full context the remark is a gross-margin statement (§ 1.2).
  The allocation rules (§ 1.3) give today's range as -21% to +19% on the measures (-22% to +17% on the segment totals).
- Document 01, open question 7 ("Builds before 2022: not in the filings
  read"): the FY2021 and FY2022 10-Ks give about 8 in each of 2020 and 2021;
  before 2020 remains open.
- Document 01 open question 6 and the launch log: settled (§ 6).
- Document 03 § 1.2 (LC-2 licensed for 12 a year) against the FY2025 10-K's
  "licensed to support 8 missions per year" for a Wallops pad: resolved in `research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md`, § 1.2: LC-2 is licensed for 8; the 2-a-year pad is most likely LC-3, Neutron's [ESTIMATE].

1. **Electron's share of operating costs** has no filing basis: the rule is
   the investor's. Neutron's R&D in dollars, Electron's own R&D, and a
   headcount split are all [UNKNOWN]. Search results cited totals for
   Neutron's development cost that were not fetched or checked; none is used.
2. **The nut's meaning beyond gross margin**: whether 24 HASTE launches'
   gross profit is meant to cover Electron's operating costs is not said.
3. **Q4 2025's $3.4M**: how much is absorption and how much the split of the
   quarter's segment cost (the $16.0M outside the measure) is [UNKNOWN].
4. **The fixed pool inside cost of revenue** stays on M4's frontier: the
   quarterly bound covers only the period-booked share, and its point
   estimate rests on Q4 2023. Absorbed factory overhead by year is not
   disclosed.
5. **The build basis against the launch basis**: the FY2026 10-K's build
   count and measure decide which reading of 2026's flat cost holds (§ 4).
6. **Quarterly measures before 2024**: the 2023 10-Qs read give none in
   dollars ("lower revenue per launch" only); the 2022 10-Qs were not read.
7. **The 2021 merger's projections**: in the 424B3 past the fetch tool's
   page-text limit, and in the investor deck's images; a reader with the PDF
   or the full HTML could add them.
8. **Launch site assets**: which sites, and their life, are not stated.
9. **Not searched** (10 searches of about 15 used): analyst models of
   Electron's segment profit behind paywalls; the 2023 and 2024 earnings
   calls and releases, for quarterly per-launch figures; the 2022 10-Qs and
   the Q1 2023 10-Q's MD&A; the FY2021 10-K's earlier pages for builds
   before 2020.

## Terms

- **Full-cost margin**: revenue less cost of revenue less an allocated share
  of R&D and SG&A, over revenue; the charter's margin.
- **Allocation rule (R1 to R5)**: how a share of Rocket Lab's operating costs
  is charged to Electron: by revenue or by cost of revenue, with R&D in, out,
  or at the pre-Neutron level.
- **Pre-Neutron R&D anchor**: Rocket Lab's whole R&D in FY2020 ($19.1M),
  before Neutron was announced; rule R3's stand-in for Electron's own R&D.
- **No-leverage variant**: SG&A charged at its current share of revenue at
  every cadence, in place of held dollars.
- **Margin held, price held**: the two pricing conventions at scale (the three scenarios of § 1.3 are these two plus the no-leverage variant above, which changes the pools, not the price): today's 43.7%
  margin on the measures kept (the price falls with cost), or today's $8.7M
  price kept (the margin rises).
- **Period-booked pool**: the part of the fixed pool that the books charge to
  a quarter whatever its launches (launch-site standing costs, unabsorbed
  overhead); the quarterly swing measures it.
- **Absorbed overhead**: fixed factory overhead loaded into each vehicle at
  the build rate and costed when it launches; not visible in a quarter's
  launch swing.
- **Build basis**: absorption spread over vehicles built a year in place of
  launches (block B2).
- **Profile interval**: the pools whose fit is within a chi-squared margin of
  the best; an approximate 95% range for the pool.
- **Within-year estimate**: the pool from launches' swings inside each year,
  each year given its own level.
- **Target margins (Rocket Lab's)**: 45 to 50 points of gross margin, which
  Rocket Lab ties to about 24 launches a year.
- **CODM**: the chief operating decision maker; Rocket Lab's uses gross
  profit and does not review segment operating expenses.
- **BOM**: bill of materials, a vehicle's bought parts and materials.
- **ASC 280, ASU 2023-07**: the US rules for segment reporting and its 2023
  update on segment expenses; Rocket Lab's notes under them give revenue,
  cost of revenues and gross profit only.
- **Form 425, 424B3**: the SEC forms for merger communications and for a
  final prospectus (here, the 2021 merger's proxy statement and prospectus).
- **Vector Acquisition Corporation**: the special-purpose company that merged
  with Rocket Lab in August 2021; Rocket Lab's SEC filer number is its.
