"""Measured learning slopes that HTML sources reach, nominal and real (measurement of wave 2, topic 06).

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I learning_slopes_html_12_08.py
Reads electron_launch_series_12_08.csv beside it (M1, read only) and writes
learning_slopes_html_12_08.txt beside it. Standard library only.

Every slope is a unit-curve rate per doubling of cumulative units: learning = 1 - 2 ** b,
where cost = a * N ** b. A two-point slope uses the two points alone; a fit is least squares
of ln cost on ln N. Where the annual rate rose with the cumulative count, the slope holds
learning and the rate effect together; the output says so per series.
"""

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "learning_slopes_html_12_08.txt"
M1_SERIES = HERE / "electron_launch_series_12_08.csv"

# CPI-U annual averages, Federal Reserve Bank of Minneapolis, "Consumer Price Index, 1913-"
# (fetched 2026-12-08); 2026 is the page's estimate from Q3 2025 to Q3 2026. [FACT-SS]
CPI_U = {
    2015: 237.0, 2016: 240.0, 2017: 245.1, 2018: 251.1, 2019: 255.7, 2020: 258.8,
    2021: 271.0, 2022: 292.7, 2023: 304.7, 2024: 313.7, 2025: 321.9, 2026: 333.2,
}
BASE_YEAR = 2026

# A. Falcon 9 upper stage.
# Cost points, $M nominal: Musk to Aviation Week, May 2020, "the $10 million it costs to
# manufacture a new upper stage" (elonX, 2020-09-19) [FACT-SS]; NextBigFuture (Brian Wang,
# analyst), Feb 2026, about $7M now, $7M to $9M (document 02, section 1.3) [ESTIMATE];
# Satnews 2026-08-27 on Brian Basson's model, "an expendable second stage ($8.0 million
# midpoint)" [ESTIMATE]. The COO's $12M is undated and unconfirmed (document 02; this
# topic's search found no dated source), so it is left out.
F9_US_2020_COST_M = 10.0
F9_US_2026_COSTS_M = (("NextBigFuture low, Feb 2026", 7.0), ("Basson midpoint, Aug 2026", 8.0),
                      ("NextBigFuture high, Feb 2026", 9.0))
# Upper stages flown = Falcon 9 launches + Falcon Heavy launches (one upper stage each).
# Wikipedia, "List of Falcon 9 and Falcon Heavy launches" (fetched 2026-12-08): Falcon 9 77
# launches 2010 to 2019, 117 in 2020 to 2022, 91 in 2023, 132 in 2024, 165 in 2025; Falcon
# Heavy 3 to 2019, 1 in 2020 to 2022, 5 in 2023, 2 in 2024, none in 2025; the Falcon 9
# family 724 times as of 2026-12-07 (710 Falcon 9 and 14 Falcon Heavy). Flight 85 was
# Demo-2 on 2020-05-30 ("List ... (2020-2022)"). Stages lost before launch or kept for
# test are not counted (a few at most).
F9_FLIGHTS_BEFORE_MAY_2020 = (84, 85)
FH_FLIGHTS_TO_2019 = 3
F9_TO_END_2025 = 77 + 117 + 91 + 132 + 165
FH_TO_END_2025 = 3 + 1 + 5 + 2 + 0
FALCON_FAMILY_TO_2026_12_07 = 724
UPPER_STAGES_PER_YEAR = {2020: 26, 2025: 165}

# B. V-2 (Wikipedia, "V-2 rocket", fetched 2026-12-08) [FACT-SS]: unit cost "January 1944:
# 100,000 RM" and "March 1945: 50,000 RM"; "5,789 verifiable Mittelwerk models, plus 150-200
# previous test models built at Peenemunde"; production by period 1,900 to 15 Sep 1944, then
# 900, 600, 1,100 and 700 to 15 Feb 1945 at 600 to 750 a month. The count built by January
# 1944 is not given [UNKNOWN]: at least the 150 to 200 test models, so a grid is run.
V2_COST_JAN_1944_RM = 100_000.0
V2_COST_MAR_1945_RM = 50_000.0
V2_BUILT_BY_JAN_1944_GRID = (150, 200, 300)
V2_BUILT_BY_MAR_1945_GRID = (5_789, 5_989)

# C. JASSM gross budget per missile. HigherGov's page for line item JASSM0, "3020F - Missile
# Procurement, Air Force" (fetched 2026-12-08) [FACT-SS]: dollars by fiscal year (actual to
# FY2025, enacted FY2026, requested FY2027) and quantities. FY2017 shows $431,645,000 with a
# quantity of 0, a gap in the page's table, so FY2017 is left out of the fits and its
# quantity is run at 0 and at FY2018's 360 in the cumulative count. Lots: FY2015 funds Lot 13
# (FY2025 funds Lot 23, FY2026 Lot 24, per the page); the 2,000th JASSM, a baseline missile,
# was delivered 2016-09-06 "under the 12th production lot" (Lockheed Martin, via the search
# result; Air & Space Forces and UPI carry it), so the count before Lot 13 is at least 2,000
# [ESTIMATE: 2,000 and 2,300 are run].
JASSM_DOLLARS = {
    2015: 329_158_000, 2016: 425_578_000, 2017: 431_645_000, 2018: 433_117_000,
    2019: 602_828_000, 2020: 482_507_000, 2021: 493_439_000, 2022: 710_550_000,
    2023: 834_971_000, 2024: 3_498_924_000, 2025: 1_790_102_000, 2026: 1_636_162_000,
    2027: 1_997_314_000,
}
JASSM_QUANTITY = {
    2015: 240, 2016: 340, 2017: 0, 2018: 360, 2019: 360, 2020: 390, 2021: 400, 2022: 525,
    2023: 600, 2024: 1_140, 2025: 594, 2026: 770, 2027: 821,
}
JASSM_FIT_YEARS = (2015, 2016, 2018, 2019, 2020, 2021, 2022, 2023)
JASSM_START_GRID = (2_000, 2_300)
JASSM_FY2017_QTY_GRID = (0, 360)

# D. JASSM flyaway-type unit cost by variant, $M nominal: AGM-158A $0.698M (FY2017) and
# AGM-158B $1.04M (FY2020), AGM-158B-2 $1.665M (FY2024) (Wikipedia, document 02 section 3.3);
# Army Recognition (2026-04-25): "about $0.7 million per missile for the AGM-158A in fiscal
# year 2017" to "between $1.0 million and $1.6 million for AGM-158B variants between fiscal
# years 2020 and 2024". [FACT]
JASSM_FLYAWAY = ((2017, "AGM-158A", 0.698), (2020, "AGM-158B", 1.04), (2024, "AGM-158B-2", 1.665))

# E. Electron's own record (M1's CSV, document 01's series), M4's model run in 2026 dollars.
M1_PERIODS = ("FY2022", "FY2023", "FY2024", "FY2025", "9M_2026")
M1_PERIOD_YEAR = {"FY2022": 2022, "FY2023": 2023, "FY2024": 2024, "FY2025": 2025, "9M_2026": 2026}
LAUNCHES_BEFORE_2020 = 10  # as M4: 1 (2017), 3 (2018), 6 (2019)
NINE_MONTHS = 0.75
REAL_POOLS_M = (0.0, 14.0, 20.0, 24.0, 30.0, 40.0, 50.0)
LAUNCHES_A_YEAR_TODAY = 24  # 9M 2026 annualized, as S1 section 8 (a)
# S1's four pairs on M4's nominal frontier (S1 section 8 (c); research/LIBRARY.md's Glossary).
NOMINAL_PAIRS = ((14.0, 0.20), (24.0, 0.15), (30.0, 0.10), (40.0, 0.05))

# Doublings at which the factors are shown: M2's 100 built to 600, 1,100, 2,100 and 4,100.
M2_DOUBLINGS = (("600 built", math.log2(600 / 100)), ("1,100", math.log2(1_100 / 100)),
                ("2,100", math.log2(2_100 / 100)), ("4,100", math.log2(4_100 / 100)))
SHOWN_RATES = (0.02, 0.05, 0.08, 0.10, 0.12, 0.15, 0.20)


def deflate(value: float, year: int) -> float:
    """A nominal value of `year` in BASE_YEAR dollars by CPI-U."""
    return value * CPI_U[BASE_YEAR] / CPI_U[year]


def two_point_learning(c1: float, n1: float, c2: float, n2: float) -> float:
    """Learning per doubling from two points on a unit curve."""
    doublings = math.log2(n2 / n1)
    return 1.0 - (c2 / c1) ** (1.0 / doublings)


def log_fit(xs: list[float], ys: list[float]) -> tuple[float, float, float]:
    """Least squares of ln y on ln x: slope, intercept, R squared."""
    lx = [math.log(x) for x in xs]
    ly = [math.log(y) for y in ys]
    mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
    sxx = sum((a - mx) ** 2 for a in lx)
    sxy = sum((a - mx) * (b - my) for a, b in zip(lx, ly, strict=True))
    slope = sxy / sxx
    intercept = my - slope * mx
    ss_tot = sum((b - my) ** 2 for b in ly)
    ss_res = sum((b - (intercept + slope * a)) ** 2 for a, b in zip(lx, ly, strict=True))
    return slope, intercept, (1.0 - ss_res / ss_tot) if ss_tot > 0 else float("nan")


def two_variable_fit(x1: list[float], x2: list[float], ys: list[float]) -> tuple[float, float, float]:
    """Least squares of ln y on ln x1 and ln x2 (with an intercept): b1, b2, R squared."""
    a1 = [math.log(v) for v in x1]
    a2 = [math.log(v) for v in x2]
    ly = [math.log(v) for v in ys]
    n = len(ly)
    m1, m2, my = sum(a1) / n, sum(a2) / n, sum(ly) / n
    s11 = sum((u - m1) ** 2 for u in a1)
    s22 = sum((v - m2) ** 2 for v in a2)
    s12 = sum((u - m1) * (v - m2) for u, v in zip(a1, a2, strict=True))
    s1y = sum((u - m1) * (w - my) for u, w in zip(a1, ly, strict=True))
    s2y = sum((v - m2) * (w - my) for v, w in zip(a2, ly, strict=True))
    det = s11 * s22 - s12 * s12
    b1 = (s1y * s22 - s2y * s12) / det
    b2 = (s2y * s11 - s1y * s12) / det
    intercept = my - b1 * m1 - b2 * m2
    ss_tot = sum((w - my) ** 2 for w in ly)
    ss_res = sum((w - (intercept + b1 * u + b2 * v)) ** 2 for u, v, w in zip(a1, a2, ly, strict=True))
    return b1, b2, (1.0 - ss_res / ss_tot) if ss_tot > 0 else float("nan")


def learning_of(slope: float) -> float:
    return 1.0 - 2.0 ** slope


def section_a() -> tuple[list[str], list[float]]:
    lines = ["A. Falcon 9 upper stage, two points (Musk, May 2020; analysts, 2026)"]
    n_2020 = [f + FH_FLIGHTS_TO_2019 for f in F9_FLIGHTS_BEFORE_MAY_2020]
    n_end_2025 = F9_TO_END_2025 + FH_TO_END_2025
    lines.append(f"  upper stages flown by May 2020: {n_2020[0]} to {n_2020[1]}; by the end of 2025: {n_end_2025};"
                 f" by 2026-12-07: {FALCON_FAMILY_TO_2026_12_07}")
    rate_doublings = math.log2(UPPER_STAGES_PER_YEAR[2025] / UPPER_STAGES_PER_YEAR[2020])
    lines.append(f"  annual upper stages: {UPPER_STAGES_PER_YEAR[2020]} (2020) to {UPPER_STAGES_PER_YEAR[2025]} (2025):"
                 f" {rate_doublings:.2f} doublings of the annual rate")
    deflator = CPI_U[BASE_YEAR] / CPI_U[2020]
    lines.append(f"  2020 to 2026 price level (CPI-U): x{deflator:.4f}; $10M of 2020 is ${F9_US_2020_COST_M * deflator:.2f}M of 2026")
    lines.append("  2026 point                     N2    cumulative doublings   nominal learning   real learning")
    rates: list[float] = []
    n1 = sum(n_2020) / 2.0
    lines.append(f"  N1 = {n1} (the middle of May 2020's two counts)")
    for label, cost in F9_US_2026_COSTS_M:
        for n2 in (n_end_2025, FALCON_FAMILY_TO_2026_12_07):
            nominal = two_point_learning(F9_US_2020_COST_M, n1, cost, n2)
            real = two_point_learning(F9_US_2020_COST_M * deflator, n1, cost, n2)
            rates += [nominal, real]
            lines.append(f"  {label:<29} {n2:>5}   {math.log2(n2 / n1):>8.2f}            {nominal:>7.1%}          {real:>7.1%}")
    lines.append("  Reading: the annual rate rose about as fast as the cumulative count (2.7 against 2.7 to 3.0")
    lines.append("  doublings), so each figure holds learning and the rate effect together; the two ends are")
    lines.append("  a CEO's figure and analysts' estimates, not one basis.")
    lines.append("")
    return lines, rates


def section_b() -> tuple[list[str], list[float]]:
    lines = ["B. V-2, two points (unit cost to the Reich, January 1944 and March 1945; Reichsmarks, nominal)"]
    lines.append("  built by Jan 1944   built by Mar 1945   doublings   learning")
    rates: list[float] = []
    for n0 in V2_BUILT_BY_JAN_1944_GRID:
        for n1 in V2_BUILT_BY_MAR_1945_GRID:
            rate = two_point_learning(V2_COST_JAN_1944_RM, n0, V2_COST_MAR_1945_RM, n1)
            rates.append(rate)
            lines.append(f"  {n0:>12}   {n1:>17}   {math.log2(n1 / n0):>9.2f}   {rate:>7.1%}")
    lines.append("  Reading: the rate rose from about 100 a month to 600 to 750 a month over the same span, and")
    lines.append("  the design was simplified; the figure holds learning, the rate effect and simplification,")
    lines.append("  on a wartime price that excluded the warhead, guidance and infrastructure.")
    lines.append("")
    return lines, rates


def jassm_rows(start: int, fy2017_qty: int) -> list[tuple[int, float, float, float, float]]:
    """(fiscal year, mid-lot cumulative, quantity, nominal $M a missile, real $M a missile)."""
    rows = []
    cumulative = float(start)
    for year in sorted(JASSM_DOLLARS):
        qty = JASSM_QUANTITY[year] if year != 2017 else fy2017_qty
        if qty > 0 and year != 2017:
            nominal = JASSM_DOLLARS[year] / qty / 1e6
            real = deflate(nominal, min(year, BASE_YEAR))
            rows.append((year, cumulative + qty / 2.0, float(qty), nominal, real))
        cumulative += qty
    return rows


def section_c() -> tuple[list[str], list[float]]:
    lines = ["C. JASSM, gross budget per missile (line JASSM0, total dollars over quantity), FY2015 to FY2027"]
    base_rows = jassm_rows(JASSM_START_GRID[0], JASSM_FY2017_QTY_GRID[0])
    lines.append("  FY     qty    nominal $M   real $M (2026)   note")
    for year, _mid, qty, nominal, real in base_rows:
        note = ""
        if year >= 2024:
            note = "multiyear, new variants and capacity in the line"
        if year == 2027:
            note = "request; 2027 deflated as 2026"
        lines.append(f"  {year}  {qty:>5.0f}   {nominal:>8.3f}     {real:>8.3f}        {note}")
    lines.append(f"  FY2017: ${JASSM_DOLLARS[2017] / 1e6:.1f}M with no quantity in the page's table (left out of the fits)")
    lines.append("  Fits over FY2015, FY2016 and FY2018 to FY2023 (the years before the multiyear jump):")
    lines.append("  start  FY2017 qty   learning, nominal   learning, real (R^2)   real, with the rate: cumulative, rate (R^2)")
    rates: list[float] = []
    for start in JASSM_START_GRID:
        for fy17 in JASSM_FY2017_QTY_GRID:
            rows = [r for r in jassm_rows(start, fy17) if r[0] in JASSM_FIT_YEARS]
            mids = [r[1] for r in rows]
            qtys = [r[2] for r in rows]
            nominal_slope, _, _ = log_fit(mids, [r[3] for r in rows])
            real_slope, _, real_r2 = log_fit(mids, [r[4] for r in rows])
            b1, b2, r2_two = two_variable_fit(mids, qtys, [r[4] for r in rows])
            rates.append(learning_of(real_slope))
            lines.append(f"  {start:>5}  {fy17:>9}      {learning_of(nominal_slope):>8.1%}           {learning_of(real_slope):>8.1%} ({real_r2:.2f})"
                         f"          {learning_of(b1):>7.1%}, {learning_of(b2):>7.1%} ({r2_two:.2f})")
    lines.append("  Reading: nominal flat, real falling; the gross line holds support, production engineering and")
    lines.append("  a mix moving from the baseline missile to the dearer extended-range one, and quantities")
    lines.append("  rose 2.5 times, so the slope is a budget trend, not a learning rate; the two-variable fit")
    lines.append("  rests on eight points with the rate and the cumulative count rising together.")
    gross_2026 = JASSM_DOLLARS[2026] / JASSM_QUANTITY[2026] / 1e6
    lines.append(f"  FY2026 scope check: this page ${gross_2026:.2f}M a missile; Army Recognition $818.1M for 381,"
                 f" ${818.1 / 381:.2f}M, its 'gross weapon system unit cost' about $2.34M;")
    lines.append("  Air & Space Forces about $2.6M ($1B for 389): system-level figures, against flyaway $1.04M to $1.665M.")
    lines.append("")
    return lines, rates


def section_d() -> list[str]:
    lines = ["D. JASSM flyaway-type unit cost by variant (not one product: each step is a new variant)"]
    lines.append("  FY     variant       nominal $M   real $M (2026)")
    for year, variant, cost in JASSM_FLYAWAY:
        lines.append(f"  {year}  {variant:<12} {cost:>8.3f}      {deflate(cost, year):>8.3f}")
    first, last = JASSM_FLYAWAY[0], JASSM_FLYAWAY[-1]
    lines.append(f"  real change FY2017 to FY2024: {deflate(last[2], last[0]) / deflate(first[2], first[0]) - 1.0:+.0%}"
                 " across variants (capability bought, not learning lost)")
    lines.append("")
    return lines


def read_m1() -> dict[str, dict[str, str]]:
    with M1_SERIES.open(newline="", encoding="utf-8") as handle:
        return {row["period"]: row for row in csv.DictReader(handle)}


def section_e() -> tuple[list[str], dict[float, float]]:
    rows = read_m1()
    cumulative = float(LAUNCHES_BEFORE_2020)
    mids: dict[str, float] = {}
    for period in ("FY2020", "FY2021", "FY2022", "FY2023", "FY2024", "FY2025", "9M_2026"):
        launches = float(rows[period]["launches"])
        mids[period] = cumulative + launches / 2.0
        cumulative += launches
    lines = ["E. Electron's own record (M1, Rocket Lab's cost per launch measure) in 2026 dollars, M4's model:"]
    lines.append("  cost = F / n + V0 * N^b, F the fixed pool in 2026 dollars; M4 ran the same in nominal dollars")
    lines.append("  period    launches/yr   mid N   nominal $M   real $M (2026)")
    real_cost: dict[str, float] = {}
    per_year: dict[str, float] = {}
    for period in M1_PERIODS:
        nominal = float(rows[period]["rl_cost_per_launch_m"])
        real_cost[period] = deflate(nominal, M1_PERIOD_YEAR[period])
        launches = float(rows[period]["launches"])
        per_year[period] = launches / NINE_MONTHS if period == "9M_2026" else launches
        lines.append(f"  {period:<9} {per_year[period]:>9.1f}   {mids[period]:>6.1f}   {nominal:>9.2f}    {real_cost[period]:>9.2f}")
    frontier: dict[float, float] = {}
    for title, periods in (("full years FY2022 to FY2025", M1_PERIODS[:4]), ("with 9M 2026", M1_PERIODS)):
        lines.append(f"  {title}: F $M/yr (2026 $)   learning   R^2    today's whole variable at {LAUNCHES_A_YEAR_TODAY} a year, $M")
        best: tuple[float, float] | None = None
        for pool in REAL_POOLS_M:
            variable = [real_cost[p] - pool / per_year[p] for p in periods]
            if min(variable) <= 0:
                lines.append(f"    {pool:>6.1f}   (a variable cost at or below zero)")
                continue
            slope, intercept, r2 = log_fit([mids[p] for p in periods], variable)
            sse = sum((real_cost[p] - pool / per_year[p] - math.exp(intercept) * mids[p] ** slope) ** 2 for p in periods)
            if best is None or sse < best[1]:
                best = (pool, sse)
            today = real_cost["9M_2026"] - pool / LAUNCHES_A_YEAR_TODAY
            if periods == M1_PERIODS:
                frontier[pool] = learning_of(slope)
            lines.append(f"    {pool:>6.1f}                  {learning_of(slope):>7.1%}   {r2:>5.2f}   {today:.2f}")
        if best is not None:
            lines.append(f"    least squared error on the grid at F = {best[0]:.1f} (the grid's best, not a measured pool)")
    lines.append("  The variable at 600 and 4,100 built (M2's 100 a year for 5 years; 400 a year for 10), $M (2026):")
    lines.append("  pair (with 9M 2026)            today    600 built   4,100 built")
    for pool in (30.0, 40.0, 50.0):
        rate = frontier[pool]
        today = real_cost["9M_2026"] - pool / LAUNCHES_A_YEAR_TODAY
        lines.append(f"  real:    ${pool:>4.0f}M and {rate:>5.1%}       {today:>5.2f}    {today * (1.0 - rate) ** M2_DOUBLINGS[0][1]:>8.2f}"
                     f"    {today * (1.0 - rate) ** M2_DOUBLINGS[3][1]:>9.2f}")
    for pool, rate in NOMINAL_PAIRS:
        today = real_cost["9M_2026"] - pool / LAUNCHES_A_YEAR_TODAY
        lines.append(f"  nominal: ${pool:>4.0f}M and {rate:>5.1%}       {today:>5.2f}    {today * (1.0 - rate) ** M2_DOUBLINGS[0][1]:>8.2f}"
                     f"    {today * (1.0 - rate) ** M2_DOUBLINGS[3][1]:>9.2f}   (S1's pair)")
    lines.append("  Reading: deflated, the record's frontier moves: each pool reads a faster learning rate, or")
    lines.append("  each learning rate a larger pool, than M4's nominal grid; the deflator (CPI-U) is a")
    lines.append("  convention (Electron is built in New Zealand as well as the US, and the exchange rate is not")
    lines.append("  taken out), and the pool and the rate still trade against each other.")
    lines.append("")
    return lines, frontier


def section_f() -> list[str]:
    return [
        "F. Slopes reported by their sources (not fitted here)",
        "  Hellfire II missile: learning slope 98% (2% a cumulative doubling) and production-rate slope 85%",
        "    (15% a doubling of the annual rate); US Army Missile Command analysis, DTIC ADA275873, a PDF",
        "    not fetched: a search excerpt [FACT-SS, excerpt]",
        "  F-35: average unit cost down 15.5% each time output doubles (an 84.5% curve); US Army, 2017-06-15",
        "    [FACT-SS, analogue; document 02 carries F-35A at 9% on unit flyaway cost, FY2007 to FY2015]",
        "  Launch-vehicle cost models (TRANSCOST-type): learning factor 'typically ranging from 0.85 to 0.95',",
        "    0.87 used for production, 0.9 for operations; MDPI Aerospace, 2025-04-22 [FACT-SS, a convention]",
        "  Multiyear procurement against annual buys: estimates 'from less than 5% to more than 15%', 'many",
        "    estimates falling in the range of 5% to 10%'; CAPE's assessed savings 2% to 8%; CRS R41909,",
        "    2025-08-07 [FACT-SS]: a stability and order-quantity effect, not cumulative learning",
        "",
    ]


def section_g() -> list[str]:
    lines = ["G. What each slope does to a unit cost from 100 built (Electron's base, as M2): factor of today's"]
    header = "  slope   " + "   ".join(f"{label:>9}" for label, _ in M2_DOUBLINGS)
    lines.append(header)
    for rate in SHOWN_RATES:
        cells = "   ".join(f"{(1.0 - rate) ** d:>9.3f}" for _, d in M2_DOUBLINGS)
        lines.append(f"  {rate:>5.0%}   {cells}")
    lines.append("")
    return lines


def main() -> None:
    lines = [
        "Measured learning slopes from HTML sources, nominal and real: wave 2, topic 06, 2026-12-08",
        "learning = 1 - 2^b on a unit curve, cost = a * N^b; real = 2026 dollars by CPI-U (Minneapolis Fed;",
        "2026 its estimate). Each series' rate effect is stated with it.",
        "",
    ]
    checks: list[tuple[str, bool]] = []
    block, f9_rates = section_a()
    lines += block
    block, v2_rates = section_b()
    lines += block
    block, jassm_rates = section_c()
    lines += block
    lines += section_d()
    block, frontier = section_e()
    lines += block
    lines += section_f()
    lines += section_g()
    checks.append(("Falcon 9 family count adds up: 582 + 11 to end 2025 and 710 + 14 = 724",
                   F9_TO_END_2025 == 582 and FH_TO_END_2025 == 11 and 710 + 14 == FALCON_FAMILY_TO_2026_12_07))
    checks.append(("V-2 production by period sums to 5,200 by 15 Feb 1945", 1_900 + 900 + 600 + 1_100 + 700 == 5_200))
    checks.append(("every Falcon 9 nominal rate is below its real rate", all(f9_rates[i] < f9_rates[i + 1] for i in range(0, len(f9_rates), 2))))
    checks.append(("V-2 rates fall inside 10% to 16%", all(0.10 <= r <= 0.16 for r in v2_rates)))
    checks.append(("JASSM real fits all show a falling real cost", all(r > 0 for r in jassm_rates)))
    checks.append(("deflated Electron record: the 30M pool reads faster learning than M4's nominal 9.9%", frontier.get(30.0, 0.0) > 0.099))
    lines.append("H. Summary of the slopes (a cumulative doubling; the reach is the cumulative span measured)")
    lines.append(f"  Falcon 9 upper stage: {min(f9_rates[0::2]):.0%} to {max(f9_rates[0::2]):.0%} nominal, {min(f9_rates[1::2]):.0%} to"
                 f" {max(f9_rates[1::2]):.0%} real; about 88 to 593 to 724 stages; learning and rate together")
    lines.append(f"  V-2: {min(v2_rates):.0%} to {max(v2_rates):.0%} (nominal Reichsmarks); about 150 to 300 up to 5,800 to 6,000 rockets;"
                 " learning, rate and simplification together")
    lines.append(f"  JASSM gross budget: {min(jassm_rates):.0%} to {max(jassm_rates):.0%} real, about 0 nominal; about 2,100 to 5,600 missiles;"
                 " a budget trend, not a learning rate")
    lines.append("  Hellfire II (reported): 2% learning beside 15% a rate doubling")
    lines.append("")
    lines.append("Checks")
    for label, ok in checks:
        lines.append(f"  [{'ok' if ok else 'FAILED'}] {label}")
    failed = sum(1 for _, ok in checks if not ok)
    lines.append(f"  {len(checks)} checks, {failed} failed")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
