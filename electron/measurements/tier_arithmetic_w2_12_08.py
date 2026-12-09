"""Tier arithmetic for Electron at 24, 100, 200 and 400 launches a year (wave 2 synthesis, M13).

Run from anywhere: python3 -I -B tier_arithmetic_w2_12_08.py (if a check fails, it stops with an
error and leaves its output as it was)
Reads M1's series, research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv (read only), and writes
tier_arithmetic_w2_12_08.txt beside it. Standard library only and no clock, so a second run
writes the same bytes. It extends M6 (research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.py, left unchanged) with
(a) the dollar basis of the fit taken from Electron's record, (b) the full-cost margin under
document 05's allocation rules, (c) the comparison price by kind of ride, (d) the cadence's limits
against the horizon and (e) the pool at scale from document 08's site and line costs.

Per launch, in a year at R launches a year after Y years at that rate (R and Y are the
investor's to set; Y counts from the end of 2026), in constant 2026 dollars (no inflation path is set):
  cost    = pool(R) / R + max(V0 * (N / N0) ** log2(1 - L), floor),  N = N0 + R * Y
  V0      = today's cost per launch less P0 / 24, so every pair returns today's $4.9M
  pool(R) = P0 up to 52 a year; document 03's at-scale pool at 200 and 400 a year, held
            flat between them; at 100 a year, linear between the two (S1's interpolation)
Prices: margin held, cost / (1 - today's margin); price held, today's revenue per launch.
Per kilogram: the price over the payload of a full rocket; to LEO, a 500 km circle at Bandwagon's
45 degrees, the plane it is set against (M8's method, the plane's extra speed by M3's vector formula).
Operating costs in 2026 dollars: R3's FY2020 R&D anchor is carried by CPI-U like every other input.
Document paths are from the repository's root (the study's under research/rocket_lab/electron/scale/); "doc 01" is
research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md, and so on (the header of the output).
"""

import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "tier_arithmetic_w2_12_08.txt"
M1_SERIES = Path(__file__).resolve().parents[2] / "research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv"

# --- Today (doc 01, Key figures) --------------------------------------------------------------
TODAY_COST_M = 4.9
"""Rocket Lab's cost per launch, 9M 2026 [FACT] (doc 01): the same number in nominal and 2026 dollars."""
TODAY_REVENUE_M = 8.7
"""Rocket Lab's revenue per launch, 9M 2026, as flown [FACT] (doc 01): the price held in both settings."""
LAUNCHES_9M_2026 = 18.0
NINE_MONTHS = 0.75
TODAY_CADENCE = LAUNCHES_9M_2026 / NINE_MONTHS
TODAY_MARGIN = (TODAY_REVENUE_M - TODAY_COST_M) / TODAY_REVENUE_M
SEGMENT_PROFIT_9M_2026_M = 66.082
SEGMENT_REVENUE_9M_2026_M = 161.323
SEGMENT_MARGIN = SEGMENT_PROFIT_9M_2026_M / SEGMENT_REVENUE_9M_2026_M

BASE_BUILT = 100.0
"""Electrons built at the end of 2026: M2's base [DERIVED] (doc 02, section 6)."""
MEASURED_MID_BUILT = 88.0
KNEE_PER_YEAR = 52.0
"""Today's factory and three pads carry 52 a year (the CEO) [FACT-SS] (doc 03, section 2.5)."""
AT_SCALE_FROM = 200.0
POOL_AT_SCALE_LOW_M = 60.0
POOL_AT_SCALE_CENTRAL_M = 100.0
POOL_AT_SCALE_HIGH_M = 150.0
"""Document 03's at-scale pool, $M a year at 200 to 400 a year [ESTIMATE] (doc 03, section 3.6)."""

CADENCES = (24.0, 100.0, 200.0, 400.0)
SCALE_CADENCES = (100.0, 200.0, 400.0)
HORIZONS = (5.0, 10.0)

SSO_KG = 200.0
LEO_HEADLINE_KG = 300.0
ROTATION_GAP_MS = 428.8
ALTITUDE_FROM_CIRCLE_MS = 183.5
ALTITUDE_FROM_ELLIPSE_MS = 91.2
"""M3 and doc 03 section 4.4, as in M6: the LEO payload's two exchange ratios [DERIVED on ESTIMATE]."""
EQUATORIAL_RADIUS_M = 6_378_137.0
FLATTENING = 1.0 / 298.257223563
SPIN_RAD_PER_S = 7.292115e-5
GM_M3_PER_S2 = 3.986004418e14
MAHIA_LATITUDE_DEG = -39.262
ORBIT_ALTITUDE_M = 500_000.0
SSO_INCLINATION_DEG = 97.4
BANDWAGON_INCLINATION_DEG = 45.0
"""M3's constants (WGS84; Mahia LC-1 from the user's guide v6.5; the 97.4 degree reference SSO) and Bandwagon's
plane (doc 07; M8): M3's vector formula gives the speed into each plane, so the 45-degree payload takes M8's method
on the basis of the 428.8 m/s gap [DERIVED on ESTIMATE]."""

# --- (a) The dollar basis ---------------------------------------------------------------------
CPI_U = {2020: 258.8, 2022: 292.7, 2023: 304.7, 2024: 313.7, 2025: 321.9, 2026: 333.2}
"""CPI-U annual averages (Minneapolis Fed; 2026 its estimate) [FACT-SS], as M9's script holds them
(doc 06, Key figures, lists 2022, 2025 and 2026); 2020's, which carries R3's anchor into 2026 dollars, as the
validation confirmed it (row 16 of the validation's report, kept locally)."""
BASE_YEAR = 2026
LAUNCHES_BEFORE_2020 = 10
FIT_PERIODS = ("FY2022", "FY2023", "FY2024", "FY2025", "9M_2026")
FULL_YEARS = FIT_PERIODS[:4]
PERIOD_YEAR = {"FY2022": 2022, "FY2023": 2023, "FY2024": 2024, "FY2025": 2025, "9M_2026": 2026}
GRID_POOLS_M = (0.0, 5.0, 10.0, 14.0, 20.0, 24.0, 30.0, 40.0, 50.0)
M4_GRID = (0.0, 5.0, 10.0, 14.0, 20.0, 24.0, 30.0, 40.0)
M9_GRID = (0.0, 14.0, 20.0, 24.0, 30.0, 40.0, 50.0)
M4_PRINTED_WITH_2026 = {0.0: 25.3, 5.0: 23.7, 10.0: 21.8, 14.0: 20.1, 20.0: 17.0, 24.0: 14.6, 30.0: 9.9, 40.0: -1.7}
M4_PRINTED_FULL_YEARS = {0.0: 29.7, 5.0: 28.2, 10.0: 26.4, 14.0: 24.7, 20.0: 21.6, 24.0: 19.1, 30.0: 14.4, 40.0: 2.3}
M9_PRINTED_REAL_COST = {"FY2022": 8.54, "FY2023": 7.65, "FY2024": 6.05, "FY2025": 4.97, "9M_2026": 4.90}
M9_PRINTED_WITH_2026 = {0.0: 30.6, 14.0: 27.2, 20.0: 25.2, 24.0: 23.6, 30.0: 20.8, 40.0: 14.3, 50.0: 3.4}
M9_PRINTED_FULL_YEARS = {0.0: 34.6, 14.0: 31.3, 20.0: 29.3, 24.0: 27.8, 30.0: 25.1, 40.0: 18.5, 50.0: 7.2}
M9_PRINTED_4100 = {30.0: 1.04, 40.0: 1.41, 50.0: 2.34}
M11_BLOCK_A = (39.5, -1.0, 10.5, 59.5)
"""M11 block A (nominal, unweighted): best pool, its learning (%), the 95% profile interval's ends."""
B_COARSE = tuple(i / 100.0 for i in range(-300, 301))
PROFILE_STEP = 0.5
CHI2_1_95 = 3.84
ANALOGUE_REAL = (0.10, 0.15, 0.20)
"""The analogues in 2026 dollars, 10% to 20% a doubling (doc 06, section 2.8) [DERIVED on FACT-SS];
15% is that bracket's middle [DERIVED], where the record's two fits on the deflated series also sit."""

# --- (c) The comparison price (doc 07, section 5; M8; doc 09, section 2.4; M12) ----------------------
RIDESHARE_SSO_2026 = 7000.0
RIDESHARE_SSO_2027 = 7500.0
BANDWAGON_2025 = 6000.0
BANDWAGON_2026 = 7000.0
FALCON9_LIST_M = 74.0
FALCON9_SSO_KG = 13000.0
FALCON9_LEO_KG = 17500.0
NEUTRON_PRICE_M = 70.0
NEUTRON_SSO_KG = (10500.0, 8500.0)
NEUTRON_LEO_KG = 13000.0
DEDICATED_FLYING_SSO = (("SSLV", 14000.0), ("Spectrum", 14286.0), ("Ceres-1", 15000.0), ("Alpha, low", 23810.0),
                        ("Alpha, high", 27937.0))
NOT_IN_SERVICE_SSO = (6505.0, 32558.0)
KINETICA1_STATED_COST = 7496.0
LONE_SATELLITE_KG = 100.0
TODAY_PRICE_RANGE_M = (7.8, 8.7, 9.3)
"""Q3 2026 as flown, $7.8M, the 2026 quarters' low (doc 01, Key figures; Q3's bookings give orbital
Electron about the same as signed, doc 09, section 2); as flown, 9M 2026, $8.7M; Q1 2026 as flown,
$9.3M, the 2026 quarters' high (doc 01; doc 09, sections 1.3 and 2.4) [FACT]."""

# --- (b) Operating costs (doc 05, section 1.3; M11's allocation block) ------------------------
RD_9M_2026_M = 261.330
SGA_9M_2026_M = 182.482
RKLB_REVENUE_9M_2026_M = 702.248
RKLB_COST_9M_2026_M = 451.108
LS_COST_9M_2026_M = 95.241
PRE_NEUTRON_RD_M = 19.142
PRE_NEUTRON_RD_YEAR = 2020
PRE_NEUTRON_RD_2026_M = PRE_NEUTRON_RD_M * CPI_U[BASE_YEAR] / CPI_U[PRE_NEUTRON_RD_YEAR]
"""R3's anchor: Rocket Lab's whole R&D in FY2020 [FACT-SS] (doc 05, section 1.3), in 2020 dollars; carried into
2026 dollars like every input here (the validation, row 29)."""
ANNUALIZE = 4.0 / 3.0
REV_SHARE = SEGMENT_REVENUE_9M_2026_M / RKLB_REVENUE_9M_2026_M
COST_SHARE = LS_COST_9M_2026_M / RKLB_COST_9M_2026_M
SGA_SHARE_OF_REVENUE = SGA_9M_2026_M / RKLB_REVENUE_9M_2026_M

# --- (d) The cadence's limits (doc 08, sections 1.6, 3.4, Summary; M7) ------------------------
CEILINGS = (("today: LC-1 120 + LC-2 8", 128.0), ("once LC-4 flies: + Kodiak 9", 137.0),
            ("if Kodiak's 36 is approved", 164.0))
LINT1_CEILINGS = (132.0, 141.0, 168.0)
MAHIA_CONSENT = 120.0
DEBRIS_TOTAL = 1000.0
DEBRIS_COUNTED_END_2026 = 100.0
NZ_CASES = (20.0, 52.0, 100.0, 120.0)
PAD_RATE = (50.0, 60.0)
LINE_RATE = 52.0
ENGINES_A_ROCKET = 10.0
ENGINES_2025 = 240.0

# --- (e) The pool at scale (doc 08, sections 1.6, 2.4, 3.3, 3.4) ------------------------------
SITE_YEAR_M = (3.0, 10.0)
LINE_CAPITAL_M = (10.0, 50.0)
WRITE_OFF_YEARS = (20.0, 10.0)
NEW_SITES = {200.0: (1, 2), 400.0: (3, 8)}
LINES = {100.0: 2, 200.0: 4, 400.0: 8}
TOLERANCE = 0.006


@dataclass(frozen=True)
class Point:
    """One period of Rocket Lab's cost per launch measure, with its launches a year and mid count."""

    period: str
    per_year: float
    mid: float
    cost: float


@dataclass(frozen=True)
class Pair:
    """One reading of today's split on a frontier: the pool inside cost of revenue and the learning rate."""

    label: str
    pool_today_m: float
    learning: float
    reads: str
    basis: str


@dataclass(frozen=True)
class Cost:
    pool_share_m: float
    wright_m: float
    variable_m: float
    floor_binds: bool
    total_m: float


@dataclass(frozen=True)
class Rule:
    code: str
    text: str
    rd_year_m: float
    sga_year_m: float


def deflate(value: float, year: int) -> float:
    return value * CPI_U[BASE_YEAR] / CPI_U[year]


def read_record(deflated: bool) -> list[Point]:
    with M1_SERIES.open(newline="", encoding="utf-8") as handle:
        rows = {row["period"]: row for row in csv.DictReader(handle)}
    cumulative = float(LAUNCHES_BEFORE_2020)
    points = []
    for period in ("FY2020", "FY2021") + FIT_PERIODS:
        launches = float(rows[period]["launches"])
        mid = cumulative + launches / 2.0
        cumulative += launches
        if period in FIT_PERIODS:
            nominal = float(rows[period]["rl_cost_per_launch_m"])
            cost = deflate(nominal, PERIOD_YEAR[period]) if deflated else nominal
            per_year = launches / NINE_MONTHS if period == "9M_2026" else launches
            points.append(Point(period, per_year, mid, cost))
    return points


NOMINAL = read_record(deflated=False)
REAL = read_record(deflated=True)


def log_fit(points: list[Point], pool: float) -> tuple[float, float] | None:
    """M4's and M9's method: ln(cost - F / n) on ln(N); learning and the sum of squares in $M a launch."""
    variable = [p.cost - pool / p.per_year for p in points]
    if min(variable) <= 0.0:
        return None
    lx = [math.log(p.mid) for p in points]
    ly = [math.log(v) for v in variable]
    mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
    slope = sum((a - mx) * (b - my) for a, b in zip(lx, ly, strict=True)) / sum((a - mx) ** 2 for a in lx)
    intercept = my - slope * mx
    sse = sum((p.cost - pool / p.per_year - math.exp(intercept) * p.mid ** slope) ** 2 for p in points)
    return 1.0 - 2.0 ** slope, sse


def learning_at(points: list[Point], pool: float) -> float:
    fit = log_fit(points, pool)
    if fit is None:
        raise ValueError(f"no positive variable at a pool of {pool}")
    return fit[0]


def grid_best(points: list[Point], grid: tuple[float, ...]) -> float:
    fits = [(pool, log_fit(points, pool)) for pool in grid]
    return min((pool for pool, fit in fits if fit is not None), key=lambda pool: dict(fits)[pool][1])


def pool_at_rate(points: list[Point], target: float) -> float:
    """The pool at which the log-method frontier reads `target` (learning falls as the pool rises)."""
    low, high = 0.0, 50.0
    for _ in range(80):
        middle = (low + high) / 2.0
        if learning_at(points, middle) > target:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


def dollar_fit(points: list[Point], pool: float) -> tuple[float, float]:
    """M11's method: least squares in $M a launch at a fixed pool, b scanned then refined; V0 closed form."""
    ys = [p.cost - pool / p.per_year for p in points]
    lns = [math.log(p.mid) for p in points]

    def sse_for(b: float) -> float:
        xs = [math.exp(b * ln) for ln in lns]
        v0 = sum(x * y for x, y in zip(xs, ys, strict=True)) / sum(x * x for x in xs)
        return sum((y - v0 * x) ** 2 for x, y in zip(xs, ys, strict=True))

    coarse = min(B_COARSE, key=sse_for)
    best = min((coarse + i / 10000.0 for i in range(-100, 101)), key=sse_for)
    return 1.0 - 2.0 ** best, sse_for(best)


def dollar_profile(points: list[Point]) -> tuple[tuple[float, float], tuple[float, float], tuple[float, float], float]:
    cap = min(p.cost * p.per_year for p in points)
    rows = []
    step = 0
    while step * PROFILE_STEP < cap:
        pool = step * PROFILE_STEP
        learning, sse = dollar_fit(points, pool)
        rows.append((pool, learning, sse))
        step += 1
    best = min(rows, key=lambda r: r[2])
    limit = best[2] * (1.0 + CHI2_1_95 / (len(points) - 3))
    inside = [r for r in rows if r[2] <= limit]
    return (best[0], best[1]), (inside[0][0], inside[0][1]), (inside[-1][0], inside[-1][1]), cap


NOMINAL_PAIRS = (
    Pair("$14M, 20%", 14.0, 0.20, f"{learning_at(NOMINAL, 14.0):.1%}", "doc 03's lowest line; doc 02's optimistic edge (M6)"),
    Pair("$24M, 15%", 24.0, 0.15, f"{learning_at(NOMINAL, 24.0):.1%}", "doc 03's highest line; doc 02's ceiling (M6)"),
    Pair("$30M, 10%", 30.0, 0.10, f"{learning_at(NOMINAL, 30.0):.1%}", "S1's central: doc 02's central on M4's frontier (M6)"),
    Pair("$40M, 5%", 40.0, 0.05, f"{learning_at(NOMINAL, 40.0):.1%}", "the earlier analysis's split; doc 02's analogue low (M6)"),
)
NOMINAL_CENTRAL = NOMINAL_PAIRS[2]


def deflated_pairs() -> tuple[Pair, ...]:
    edge_rate = learning_at(REAL, 14.0)
    pairs = [Pair(f"$14M, {edge_rate:.1%}", 14.0, edge_rate, f"{edge_rate:.1%}",
                  "the record's fast end: above every analogue (doc 06 section 2.8: nothing measured supports 25%)")]
    notes = {0.20: "the analogues' top in 2026 dollars (doc 06 section 2.8)",
             0.15: "the central: the bracket's middle, where M9's grid best and M11's method also sit",
             0.10: "the analogues' bottom in 2026 dollars (doc 06 section 2.8)"}
    for rate in (0.20, 0.15, 0.10):
        pool = float(round(pool_at_rate(REAL, rate)))
        pairs.append(Pair(f"${pool:.0f}M, {rate:.0%}", pool, rate, f"{learning_at(REAL, pool):.1%}", notes[rate]))
    return tuple(pairs)


REAL_PAIRS = deflated_pairs()
REAL_CENTRAL = REAL_PAIRS[2]
REAL_ANALOGUE_PAIRS = REAL_PAIRS[1:]


@dataclass(frozen=True)
class Floor:
    value_m: float
    reading: str


FLOORS = (
    Floor(1.0, "reading 1 low: the low-cost missile target, about $750/kg"),
    Floor(1.5, "reading 1 middle: JASSM-ER $1.1M-$1.8M, Falcon 9 booster $1.5M (the reference)"),
    Floor(2.0, "reading 1 high"),
    Floor(2.3, "reading 2 low: Falcon 9 upper stage at $1,800/kg"),
    Floor(3.0, "reading 2 middle: lint 1's pessimistic edge"),
    Floor(4.0, "reading 2 high: Falcon 9 upper stage at $3,100/kg"),
)
REFERENCE_FLOOR_M = 1.5


def variable_today(pair: Pair) -> float:
    return TODAY_COST_M - pair.pool_today_m / TODAY_CADENCE


def pool_m(pair: Pair, cadence: float, pool_at_scale_m: float) -> float:
    if cadence <= KNEE_PER_YEAR:
        return pair.pool_today_m
    if cadence >= AT_SCALE_FROM:
        return pool_at_scale_m
    share = (cadence - KNEE_PER_YEAR) / (AT_SCALE_FROM - KNEE_PER_YEAR)
    return pair.pool_today_m + (pool_at_scale_m - pair.pool_today_m) * share


def built(cadence: float, years: float) -> float:
    return BASE_BUILT + cadence * years


def wright(pair: Pair, units: float) -> float:
    return variable_today(pair) * (units / BASE_BUILT) ** math.log2(1.0 - pair.learning)


def cost(pair: Pair, cadence: float, years: float, floor_m: float = REFERENCE_FLOOR_M,
         pool_at_scale_m: float = POOL_AT_SCALE_CENTRAL_M, pool_year_m: float | None = None) -> Cost:
    """The cost a launch; a pool a year given outright replaces the rule's (pool_m)."""
    wright_m = wright(pair, built(cadence, years))
    variable_m = max(wright_m, floor_m)
    share = (pool_m(pair, cadence, pool_at_scale_m) if pool_year_m is None else pool_year_m) / cadence
    return Cost(share, wright_m, variable_m, wright_m < floor_m, share + variable_m)


def margin_held_price(cost_m: float, margin: float = TODAY_MARGIN) -> float:
    return cost_m / (1.0 - margin)


def price_held_margin(cost_m: float, price_m: float = TODAY_REVENUE_M) -> float:
    return (price_m - cost_m) / price_m


def per_kg(price_m: float, kg: float) -> float:
    return price_m * 1.0e6 / kg


def leo_payload(altitude_ms: float, plane_ms: float = 0.0) -> float:
    """M3's exchange ratio over the rotation gap, less what the plane needs beyond due east (M8's method)."""
    ratio = (LEO_HEADLINE_KG - SSO_KG) / (ROTATION_GAP_MS + altitude_ms)
    return SSO_KG + ratio * (ROTATION_GAP_MS - plane_ms)


def into_plane_ms(inclination_deg: float) -> float:
    """M3's vector formula: the speed a 500 km circle at this inclination needs from Mahia, the spin taken off."""
    phi = math.radians(MAHIA_LATITUDE_DEG)
    e2 = FLATTENING * (2.0 - FLATTENING)
    spin = SPIN_RAD_PER_S * EQUATORIAL_RADIUS_M * math.cos(phi) / math.sqrt(1.0 - e2 * math.sin(phi) ** 2)
    orbit = math.sqrt(GM_M3_PER_S2 / (EQUATORIAL_RADIUS_M + ORBIT_ALTITUDE_M))
    sin_azimuth = math.cos(math.radians(inclination_deg)) / math.cos(phi)
    return math.sqrt(orbit ** 2 + spin ** 2 - 2.0 * orbit * spin * sin_azimuth)


DUE_EAST_MS = into_plane_ms(abs(MAHIA_LATITUDE_DEG))
PLANE_45_MS = into_plane_ms(BANDWAGON_INCLINATION_DEG) - DUE_EAST_MS
LEO_EAST_LOW_KG = leo_payload(ALTITUDE_FROM_CIRCLE_MS)
LEO_EAST_HIGH_KG = leo_payload(ALTITUDE_FROM_ELLIPSE_MS)
LEO_LOW_KG = leo_payload(ALTITUDE_FROM_CIRCLE_MS, PLANE_45_MS)
LEO_HIGH_KG = leo_payload(ALTITUDE_FROM_ELLIPSE_MS, PLANE_45_MS)
F9_FULL_SSO = per_kg(FALCON9_LIST_M, FALCON9_SSO_KG)
F9_FULL_LEO = per_kg(FALCON9_LIST_M, FALCON9_LEO_KG)
NEUTRON_FULL_SSO = tuple(per_kg(NEUTRON_PRICE_M, kg) for kg in NEUTRON_SSO_KG)
NEUTRON_FULL_LEO = per_kg(NEUTRON_PRICE_M, NEUTRON_LEO_KG)


def rows_all() -> list[tuple[float, float]]:
    return [(TODAY_CADENCE, 0.0), (TODAY_CADENCE, 5.0), (TODAY_CADENCE, 10.0)] + [(r, y) for r in SCALE_CADENCES for y in HORIZONS]


def horizon_label(cadence: float, years: float) -> str:
    return f"{cadence:>4.0f}/yr, {years:>2.0f} y"


RULES = (
    Rule("R1", "by revenue, R&D and SG&A (Neutron's R&D in)", REV_SHARE * RD_9M_2026_M * ANNUALIZE,
         REV_SHARE * SGA_9M_2026_M * ANNUALIZE),
    Rule("R2", "by revenue, SG&A only (all R&D out)", 0.0, REV_SHARE * SGA_9M_2026_M * ANNUALIZE),
    Rule("R3", f"by revenue, SG&A plus the pre-Neutron R&D, ${PRE_NEUTRON_RD_2026_M:.1f}M a year in 2026 dollars (the middle rule)",
         PRE_NEUTRON_RD_2026_M, REV_SHARE * SGA_9M_2026_M * ANNUALIZE),
    Rule("R4", "by cost of revenue, R&D and SG&A", COST_SHARE * RD_9M_2026_M * ANNUALIZE,
         COST_SHARE * SGA_9M_2026_M * ANNUALIZE),
    Rule("R5", "by cost of revenue, SG&A only", 0.0, COST_SHARE * SGA_9M_2026_M * ANNUALIZE),
)
MIDDLE_RULE = RULES[2]
R3_IN_2020_DOLLARS = Rule("R3", "R3 on its anchor in 2020 dollars (doc 05's tables' basis)", PRE_NEUTRON_RD_M,
                          REV_SHARE * SGA_9M_2026_M * ANNUALIZE)
CONVENTIONS = ("price held, pools held", "margin held, pools held", "price held, no leverage", "margin held, no leverage")


def full_cost_margin(cost_m: float, cadence: float, rule: Rule, convention: str) -> float:
    price = TODAY_REVENUE_M if convention.startswith("price held") else margin_held_price(cost_m)
    sga = SGA_SHARE_OF_REVENUE * price if convention.endswith("no leverage") else rule.sga_year_m / cadence
    return (price - cost_m - sga - rule.rd_year_m / cadence) / price


# --- Sections -------------------------------------------------------------------------------------

def header() -> list[str]:
    return [
        "Tier arithmetic, wave 2 synthesis (M13): Electron at 24, 100, 200 and 400 launches a year",
        "Per launch, $M unless stated, in constant 2026 dollars. 'After Y years' means Y years at that rate from the",
        "end of 2026; the launch rate, the years at it, the learning rate, the floor, the pool at scale, the pricing setting, the",
        "operating-cost rule and the comparison price are the investor's to set. It extends M6 (left unchanged).",
        "Documents, by path from the repository's root:",
        "  doc 01 = research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md",
        "  doc 02 = research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md",
        "  doc 03 = research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md",
        "  doc 04 = research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md",
        "  doc 05 = research/rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md",
        "  doc 06 = research/rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md",
        "  doc 07 = research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md",
        "  doc 08 = research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md",
        "  doc 09 = research/rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md",
        "  M1, M2, M4, M6 to M12 = research/rocket_lab/electron/scale/measurements/ electron_launch_series, wright_law_sensitivity,",
        "    electron_learning_fit, tier_arithmetic_w1, cadence_requirements, launch_price_benchmark,",
        "    learning_slopes_html, electron_bottom_up, electron_learning_fit_w2, dedicated_market_evidence (_12_08)",
        "",
    ]


def inputs_section() -> list[str]:
    lines = [
        "1. Inputs, each with its source and tag",
        f"   today's cost per launch      ${TODAY_COST_M:.1f}M  Rocket Lab's measure, 9M 2026 [FACT] (doc 01, Key figures)",
        f"   today's revenue per launch   ${TODAY_REVENUE_M:.1f}M  as flown, 9M 2026 [FACT] (doc 01); no new price published,",
        "                                       a rise stated (doc 09, section 1.3): held at $8.7M in both settings",
        f"   today's margin               {TODAY_MARGIN:.1%}  on the measures [DERIVED] (doc 01, section 3); Rocket Lab's",
        f"                                       reported segment gross margin {SEGMENT_MARGIN:.1%}; neither is a full-cost margin",
        f"   today's cadence              {TODAY_CADENCE:.0f}/yr  18 launches in 9M 2026 x 12 / 9 [DERIVED] (doc 01)",
        f"   rockets built, end of 2026   {BASE_BUILT:.0f}  M2's base [DERIVED] (doc 02, section 6)",
        f"   the knee                     {KNEE_PER_YEAR:.0f}/yr  [FACT-SS] (doc 03, section 2.5)",
        f"   pool at 200 to 400/yr        ${POOL_AT_SCALE_LOW_M:.0f}M / ${POOL_AT_SCALE_CENTRAL_M:.0f}M / ${POOL_AT_SCALE_HIGH_M:.0f}M a year [ESTIMATE] (doc 03, section 3.6),",
        "                                       held flat; the investor's to set (section 11 here: doc 08's costs)",
        "   floor under the variable     $1.0M to $4.0M at 1,300 kg [ESTIMATE] (doc 02, section 3.3); lint 1's $1.0M to $2.3M,",
        "                                       $3.0M the pessimistic edge, stands (doc 06, section 6); the investor's to set",
        f"   payload, 500 km SSO          {SSO_KG:.0f} kg  [FACT] (doc 03, section 4.1)",
        f"   payload, LEO at 45 degrees   {LEO_LOW_KG:.2f} to {LEO_HIGH_KG:.2f} kg  a 500 km circle in Bandwagon's plane [DERIVED on ESTIMATE]:",
        f"                                       M8's method, the plane {PLANE_45_MS:.2f} m/s beyond due east by M3's vector formula (validation, section 2.2)",
        f"   payload, LEO due east        {LEO_EAST_LOW_KG:.2f} to {LEO_EAST_HIGH_KG:.2f} kg  a 500 km circle at about 39 degrees [DERIVED on ESTIMATE] (S1 section 8 (e)); the sections below take the 45-degree payload",
        f"   CPI-U, 2020, 2022 to 2026    {', '.join(f'{CPI_U[y]:.1f}' for y in sorted(CPI_U))} [FACT-SS] (M9's script; doc 06, Key figures; 2020: validation, row 16)",
        f"   rideshare to SSO             ${RIDESHARE_SSO_2026:,.0f}/kg (2026), ${RIDESHARE_SSO_2027:,.0f}/kg (2027) [FACT] (doc 07, sections 1.5, 1.6);",
        "                                       past 2028 [UNKNOWN] (doc 07, section 1.2)",
        "   Electron's operating costs   R&D $261.3M, SG&A $182.5M, revenue $702.2M, cost of revenues $451.1M (9M 2026,",
        "                                       Rocket Lab) [FACT-SS] (doc 05, section 1.3; M11's script); the rule is the investor's",
        "",
    ]
    return lines


def basis_section() -> list[str]:
    lines = ["2. The dollar basis (a): the fit taken from Electron's record, nominal (as reported) or deflated to 2026",
             "2.1 M1's series, Rocket Lab's cost per launch measure, nominal and deflated by CPI-U to 2026 dollars",
             "   period    launches/yr   mid N   nominal $M   2026 $M   M9 printed"]
    for nominal, real in zip(NOMINAL, REAL, strict=True):
        lines.append(f"   {nominal.period:<9} {nominal.per_year:>9.1f}   {nominal.mid:>6.1f}   {nominal.cost:>9.2f}   {real.cost:>7.2f}"
                     f"   {M9_PRINTED_REAL_COST[real.period]:>8.2f}")
    lines += ["", "2.2 The frontier by M4's method (ln of cost less F / n on ln N), learning a cumulative doubling",
              "   F $M a year   nominal, with 9M 2026   nominal, full years   2026 $, with 9M 2026   2026 $, full years"]
    for pool in GRID_POOLS_M:
        cells = []
        for points in (NOMINAL, NOMINAL[:4], REAL, REAL[:4]):
            fit = log_fit(points, pool)
            cells.append("n/a" if fit is None else f"{fit[0]:.1%}")
        lines.append(f"   {pool:>8.1f}       {cells[0]:>10}             {cells[1]:>10}            {cells[2]:>10}             {cells[3]:>10}")
    lines.append(f"   least squared error ($M a launch) on M4's grid: nominal, with 9M 2026, F = {grid_best(NOMINAL, M4_GRID):.0f};"
                 f" full years, F = {grid_best(NOMINAL[:4], M4_GRID):.0f}")
    lines.append(f"   on M9's grid: 2026 $, with 9M 2026, F = {grid_best(REAL, M9_GRID):.0f}; full years, F = {grid_best(REAL[:4], M9_GRID):.0f}")
    lines.append("   the frontier's pool at each analogue rate in 2026 dollars (with 9M 2026; the pool is rounded to $1M for the pair):")
    for rate in ANALOGUE_REAL:
        pool = pool_at_rate(REAL, rate)
        lines.append(f"     {rate:.0%}: F = {pool:.1f}; the nominal frontier at this rate: F = {pool_at_rate(NOMINAL, rate):.1f}")
    lines.append("")
    nominal_profile = dollar_profile(NOMINAL)
    real_profile = dollar_profile(REAL)
    lines += ["2.3 The frontier by M11's method (least squares in $M a launch, b refined, 95% profile interval), with 9M 2026"]
    for label, (best, low, high, cap) in (("nominal (M11 block A)", nominal_profile), ("2026 dollars", real_profile)):
        lines.append(f"   {label:<22} best F = {best[0]:.1f}, learning {best[1]:.1%}; interval F = {low[0]:.1f} to {high[0]:.1f}"
                     f" (learning {low[1]:.1%} to {high[1]:.1%}); pools of {cap:.1f} or more leave no variable")
    lines += [
        "",
        "2.4 What each script does with the dollars (read in their code)",
        "   M9 (learning_slopes_html_12_08.py, section E) deflates each period's cost per launch by CPI-U to 2026",
        "   dollars and subtracts a pool F stated in 2026 dollars (F / n) before its fit: the pool and the cost",
        "   are on one basis, the pool constant in 2026 dollars (in nominal dollars it rose with prices). Its",
        "   series and frontier are reproduced above from M1's CSV (the checks below).",
        "   M11 (electron_learning_fit_w2_12_08.py) fits the measures as reported, in nominal dollars: its script",
        "   holds no price index, and its block A is M4's nominal frontier refitted (reproduced above).",
        "   M2 applies learning, and M6 and this arithmetic project, with no inflation: in 2026 dollars. Today's",
        "   $4.9M and $8.7M are 2026 dollars on either basis; the bases differ only in the frontier fitted.",
        "",
        "2.5 The pairs (each returns today's $4.9M at 24 a year)",
        "   pair            P0/24 $M   V0 $M   the record reads at this pool   basis"]
    for title, pairs in (("nominal fit (M6's four; M4's frontier)", NOMINAL_PAIRS), ("deflated fit (2026 dollars; M9's frontier)", REAL_PAIRS)):
        lines.append(f"   {title}")
        for p in pairs:
            lines.append(f"   {p.label:<14} {p.pool_today_m / TODAY_CADENCE:>8.2f} {variable_today(p):>8.2f}   {p.reads:<29}   {p.basis}")
    lines.append(f"   centrals: nominal {NOMINAL_CENTRAL.label} (S1, M6); deflated {REAL_CENTRAL.label}")
    lines.append("")
    return lines


def pool_section() -> list[str]:
    lines = ["3. The pool a year and its share a launch ($M), at the central at-scale pool ($100M)",
             "   pair           24/yr          100/yr         200/yr         400/yr"]
    for p in (NOMINAL_CENTRAL,) + REAL_PAIRS:
        cells = [f"{pool_m(p, r, POOL_AT_SCALE_CENTRAL_M):>6.1f} ({pool_m(p, r, POOL_AT_SCALE_CENTRAL_M) / r:.2f})" for r in CADENCES]
        lines.append(f"   {p.label:<12}" + "".join(f" {c:>14}" for c in cells))
    by_rule = pool_m(REAL_CENTRAL, 100.0, POOL_AT_SCALE_CENTRAL_M)
    lines.append(f"   the rule: today's pool up to {KNEE_PER_YEAR:.0f}/yr, the at-scale pool from {AT_SCALE_FROM:.0f}/yr, linear between;"
                 f" at 100/yr the deflated central's is ${by_rule:.1f}M (S1's interpolation)")
    whole = cost(REAL_CENTRAL, 100.0, 10.0, pool_year_m=POOL_AT_SCALE_CENTRAL_M).total_m
    price = margin_held_price(whole)
    sso, leo_low, leo_high = per_kg(price, SSO_KG), per_kg(price, LEO_HIGH_KG), per_kg(price, LEO_LOW_KG)
    lines.append(f"   100/yr after 10 y on the whole ${POOL_AT_SCALE_CENTRAL_M:.0f}M pool, not the rule's ${by_rule:.1f}M (deflated central):"
                 f" cost {whole:.2f}, price {price:.2f}; $/kg SSO {sso:,.0f} (x{sso / RIDESHARE_SSO_2026:.2f});"
                 f" $/kg LEO at 45 degrees {leo_low:,.0f}-{leo_high:,.0f} (x{leo_low / BANDWAGON_2026:.2f}-{leo_high / BANDWAGON_2026:.2f});"
                 f" price held: margin {price_held_margin(whole):.1%} on launch cost,"
                 f" R3 {full_cost_margin(whole, 100.0, MIDDLE_RULE, CONVENTIONS[0]):.1%} (2026 dollars)")
    lines.append("   the share a launch at the low and high at-scale pools ($60M, $150M):")
    for r in (200.0, 400.0):
        lines.append(f"     {r:.0f}/yr: {POOL_AT_SCALE_LOW_M / r:.2f} to {POOL_AT_SCALE_HIGH_M / r:.2f}")
    lines.append("")
    return lines


def cost_section() -> list[str]:
    lines = [f"4. Cost per launch ($M) by pair, both fits, at the reference floor ${REFERENCE_FLOOR_M:.1f}M and the central pool",
             "   'f' marks a floor that binds; the variable is Wright's law from 100 built, never below the floor",
             "   pair         cadence, years  built   pool/launch  Wright  variable   cost"]
    for title, pairs in (("nominal fit", NOMINAL_PAIRS), ("deflated fit", REAL_PAIRS)):
        lines.append(f"   {title}")
        for p in pairs:
            for r, y in rows_all():
                c = cost(p, r, y)
                mark = "f" if c.floor_binds else " "
                lines.append(f"   {p.label:<12} {horizon_label(r, y)}  {built(r, y):>6.0f}  {c.pool_share_m:>10.2f}  {c.wright_m:>6.2f}"
                             f"  {c.variable_m:>7.2f}{mark}  {c.total_m:>6.2f}")
            lines.append("")
    lines.append("   the two centrals side by side (cost $M; deflated over nominal):")
    for r, y in rows_all():
        a, b = cost(NOMINAL_CENTRAL, r, y).total_m, cost(REAL_CENTRAL, r, y).total_m
        lines.append(f"     {horizon_label(r, y)}: nominal {a:.2f}, deflated {b:.2f} ({b / a - 1.0:+.0%})")
    lines.append("")
    return lines


def floor_section() -> list[str]:
    lines = ["5. The floor crossed with the deflated pairs: cost per launch ($M) at the central pool",
             "   'w' Wright's law sets the variable; 'f' the floor binds; 'ruled out' a floor above the pair's V0"]
    for f in FLOORS:
        lines.append(f"   floor ${f.value_m:.1f}M: {f.reading}")
    header_line = "   pair        " + "".join(f"  ${f.value_m:.1f}M    " for f in FLOORS)
    for r in SCALE_CADENCES:
        for y in HORIZONS:
            lines.append(f"   at {horizon_label(r, y)}")
            lines.append(header_line)
            for p in (NOMINAL_CENTRAL,) + REAL_PAIRS:
                cells = []
                for f in FLOORS:
                    if f.value_m > variable_today(p):
                        cells.append(f"{'ruled out':>10}")
                        continue
                    c = cost(p, r, y, f.value_m)
                    cells.append(f"{c.total_m:>9.2f}{'f' if c.floor_binds else 'w'}")
                name = p.label + (" (nom.)" if p is NOMINAL_CENTRAL else "")
                lines.append(f"   {name:<12}" + "".join(f" {cell}" for cell in cells))
    c = cost(REAL_CENTRAL, 400.0, 10.0)
    lines.append(f"   the deflated central at 400/yr after 10 y: Wright's law gives ${c.wright_m:.2f}M, under the ${REFERENCE_FLOOR_M:.1f}M"
                 f" reference floor, so the floor sets that cell (${c.total_m:.2f}M)")
    lines.append("")
    return lines


def price_section() -> list[str]:
    lines = [f"6. Prices and the comparison price (c), at the reference floor ${REFERENCE_FLOOR_M:.1f}M and the central pool; a full rocket",
             f"6.1 Margin held: price = cost / (1 - {TODAY_MARGIN:.4f}); price held: ${TODAY_REVENUE_M:.1f}M, the margin on the measures rising",
             "   x26, x27: Electron's $/kg to SSO over SpaceX's rideshare to SSO in 2026 and 2027 (the last published)",
             f"   $/kg LEO: a 500 km circle at Bandwagon's 45 degrees ({LEO_LOW_KG:.0f} to {LEO_HIGH_KG:.0f} kg; section 1)",
             "   pair         cadence, years   cost  price  $/kg SSO   x26   x27    $/kg LEO      price held: margin"]
    for title, pairs in (("nominal fit", NOMINAL_PAIRS), ("deflated fit", REAL_PAIRS)):
        lines.append(f"   {title}")
        for p in pairs:
            for r, y in rows_all():
                c = cost(p, r, y).total_m
                price = margin_held_price(c)
                sso = per_kg(price, SSO_KG)
                leo = f"{per_kg(price, LEO_HIGH_KG):,.0f}-{per_kg(price, LEO_LOW_KG):,.0f}"
                lines.append(f"   {p.label:<12} {horizon_label(r, y)}  {c:>5.2f}  {price:>5.2f}  {sso:>8,.0f}  {sso / RIDESHARE_SSO_2026:>4.2f}"
                             f"  {sso / RIDESHARE_SSO_2027:>4.2f}  {leo:>13}   {price_held_margin(c):>6.1%}")
            lines.append("")
    held_sso = per_kg(TODAY_REVENUE_M, SSO_KG)
    lines.append(f"   price held at every cadence: ${held_sso:,.0f}/kg to SSO, x{held_sso / RIDESHARE_SSO_2026:.2f} (2026); "
                 f"${per_kg(TODAY_REVENUE_M, LEO_HIGH_KG):,.0f}-{per_kg(TODAY_REVENUE_M, LEO_LOW_KG):,.0f}/kg to LEO")
    lines.append("")
    lines += [
        "6.2 The comparison price by kind of ride, a kilogram (doc 07, section 5; M8, sections 2, 3, 5), 2029 to 2035 [UNKNOWN] for every row",
        f"   SpaceX rideshare to SSO, last published      ${RIDESHARE_SSO_2026:,.0f} (2026) to ${RIDESHARE_SSO_2027:,.0f} (2027) [FACT]; reported closed past late 2028",
        f"   a chartered rocket, the rocket alone, full  Falcon 9 ${F9_FULL_SSO:,.0f}; Neutron ${NEUTRON_FULL_SSO[0]:,.0f} to ${NEUTRON_FULL_SSO[1]:,.0f} to SSO",
        "     [DERIVED on ESTIMATE]; plus an aggregator's margin, unpublished [UNKNOWN]: above SpaceX's past prices by",
        "     the seller's word [FACT-SS] (doc 07, section 2.1), so the seat sits above $7,000 to $7,500, upper end unpublished",
        "   dedicated small launchers flying, a full rocket to SSO (Electron aside): "
        + ", ".join(f"{name} ${v:,.0f}" for name, v in DEDICATED_FLYING_SSO) + " [DERIVED on FACT-SS]",
        f"     not yet in service ${NOT_IN_SERVICE_SSO[0]:,.0f} (RFA One's 2021 target) to ${NOT_IN_SERVICE_SSO[1]:,.0f} (Eris); Kinetica-1's stated cost"
        f" ${KINETICA1_STATED_COST:,.0f} (orbit not given)",
        f"   to a mid-inclination LEO: Bandwagon ${BANDWAGON_2025:,.0f} (2025) to ${BANDWAGON_2026:,.0f} (2026, one source); Falcon 9 full"
        f" ${F9_FULL_LEO:,.0f}; Neutron full ${NEUTRON_FULL_LEO:,.0f}",
        f"   what dedicated buyers pay today: Electron at $8.7M over a 2026 rideshare for one {LONE_SATELLITE_KG:.0f} kg satellite,"
        f" x{TODAY_REVENUE_M * 1.0e6 / (RIDESHARE_SSO_2026 * LONE_SATELLITE_KG):.2f}",
        "     (doc 09, section 2.4: about 8 to 15 across the masses and rides; M12, section 3)",
        "",
        "   Electron at scale against each kind of ride, to SSO, margin held (both centrals; the price held column after)",
        "   fit       cadence, years  $/kg SSO  x7,000  x7,500  x F9 full  x Neutron full   x dedicated flying   price held $/kg x7,000"]
    for fit_label, p in (("nominal", NOMINAL_CENTRAL), ("deflated", REAL_CENTRAL)):
        for r, y in rows_all():
            c = cost(p, r, y).total_m
            sso = per_kg(margin_held_price(c), SSO_KG)
            neutron = f"{sso / NEUTRON_FULL_SSO[1]:.2f}-{sso / NEUTRON_FULL_SSO[0]:.2f}"
            dedicated = f"{sso / DEDICATED_FLYING_SSO[-1][1]:.2f}-{sso / DEDICATED_FLYING_SSO[0][1]:.2f}"
            lines.append(f"   {fit_label:<9} {horizon_label(r, y)}  {sso:>8,.0f}  {sso / RIDESHARE_SSO_2026:>6.2f}  {sso / RIDESHARE_SSO_2027:>6.2f}"
                         f"  {sso / F9_FULL_SSO:>8.2f}  {neutron:>14}   {dedicated:>18}   {held_sso:>8,.0f} {held_sso / RIDESHARE_SSO_2026:>5.2f}")
    lines.append(f"   to a 500 km LEO at Bandwagon's 45 degrees ({LEO_LOW_KG:.0f} to {LEO_HIGH_KG:.0f} kg), margin held, against Bandwagon's"
                 " last prices and a full Falcon 9:")
    for fit_label, p in (("nominal", NOMINAL_CENTRAL), ("deflated", REAL_CENTRAL)):
        for r, y in ((100.0, 10.0), (400.0, 10.0)):
            price = margin_held_price(cost(p, r, y).total_m)
            low, high = per_kg(price, LEO_HIGH_KG), per_kg(price, LEO_LOW_KG)
            lines.append(f"     {fit_label:<9} {horizon_label(r, y)}: ${low:,.0f}-{high:,.0f}/kg; x{low / BANDWAGON_2026:.2f}-{high / BANDWAGON_2025:.2f}"
                         f" Bandwagon; x{low / F9_FULL_LEO:.2f}-{high / F9_FULL_LEO:.2f} a full Falcon 9")
    lines.append("")
    lines += [f"6.3 A lone {LONE_SATELLITE_KG:.0f} kg satellite on a dedicated Electron against a 2026 rideshare (${RIDESHARE_SSO_2026 * LONE_SATELLITE_KG:,.0f}),"
              " what dedicated buyers pay",
              "   fit       cadence, years   margin held: price $M, x   price held: x"]
    for fit_label, p in (("nominal", NOMINAL_CENTRAL), ("deflated", REAL_CENTRAL)):
        for r, y in ((TODAY_CADENCE, 0.0), (100.0, 10.0), (200.0, 10.0), (400.0, 10.0)):
            price = margin_held_price(cost(p, r, y).total_m)
            ride = RIDESHARE_SSO_2026 * LONE_SATELLITE_KG / 1.0e6
            lines.append(f"   {fit_label:<9} {horizon_label(r, y)}    {price:>5.2f}, x{price / ride:>5.2f}          x{TODAY_REVENUE_M / ride:.2f}")
    lines.append("")
    lines += ["6.4 What an aggregator's seat would have to cost to match Electron: the markup over the rocket alone, full",
              "   (margin held, deflated central; the markup is Electron's $/kg over the chartered rocket's, less one)"]
    for r, y in ((100.0, 10.0), (400.0, 10.0)):
        sso = per_kg(margin_held_price(cost(REAL_CENTRAL, r, y).total_m), SSO_KG)
        lines.append(f"   {horizon_label(r, y)}: Electron ${sso:,.0f}/kg; over Falcon 9 full {sso / F9_FULL_SSO - 1.0:+.0%};"
                     f" over Neutron full {sso / NEUTRON_FULL_SSO[1] - 1.0:+.0%} to {sso / NEUTRON_FULL_SSO[0] - 1.0:+.0%};"
                     f" over SpaceX's $7,500 {sso / RIDESHARE_SSO_2027 - 1.0:+.0%}")
    lines.append("")
    lines += ["6.5 Today's price: 2026's spread, $7.8M (Q3 as flown) to $9.3M (Q1 as flown);",
              "   the stated rise's size is [UNKNOWN], so the range is the investor's (HASTE, sold whole, stays out)",
              "   today's price   price held: $/kg SSO, x7,000; deflated central's margin at 100 and 400/yr, 10 y"
              "   margin held: today's margin; deflated central's price and $/kg SSO at 400/yr, 10 y"]
    c100, c400 = cost(REAL_CENTRAL, 100.0, 10.0).total_m, cost(REAL_CENTRAL, 400.0, 10.0).total_m
    for price in TODAY_PRICE_RANGE_M:
        m0 = (price - TODAY_COST_M) / price
        at_scale = margin_held_price(c400, m0)
        lines.append(f"   ${price:.1f}M          ${per_kg(price, SSO_KG):,.0f}, x{per_kg(price, SSO_KG) / RIDESHARE_SSO_2026:.2f};"
                     f" {price_held_margin(c100, price):.1%} and {price_held_margin(c400, price):.1%}"
                     f"            {m0:.1%}; ${at_scale:.2f}M, ${per_kg(at_scale, SSO_KG):,.0f}/kg (x{per_kg(at_scale, SSO_KG) / RIDESHARE_SSO_2026:.2f})")
    lines.append("   under margin held the at-scale price scales with today's price (price at scale = cost x today's price / $4.9M)")
    lines.append("")
    lines += ["6.6 Demand's scale (demand is assumed, never forecast): Electron revenue a year after 10 y at each cadence, $B",
              "   beside the market studies' sizes (M12, section 7; doc 09, section 5): GMI $0.367B (2025); BIS $0.4715B (2025) and",
              "   $7.0531B (2035), rockets up to 2,200 kg; Market Intelo $1.8B (2025) and $6.4B (2034), small satellites' dedicated launches",
              "   fit       cadence   margin held   price held"]
    for fit_label, p in (("nominal", NOMINAL_CENTRAL), ("deflated", REAL_CENTRAL)):
        for r in SCALE_CADENCES:
            price = margin_held_price(cost(p, r, 10.0).total_m)
            lines.append(f"   {fit_label:<9} {r:>4.0f}/yr      {r * price / 1000.0:>6.2f}       {r * TODAY_REVENUE_M / 1000.0:>6.2f}")
    lines.append("")
    return lines


def conversion_section() -> list[str]:
    lines = ["7. Any cost to its price and its price per kilogram to SSO (margin held), and the parity lines",
             "   cost $M   price $M   $/kg SSO   x2026   x2027   price held: margin"]
    for c in (1.0, 1.15, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0, TODAY_COST_M):
        price = margin_held_price(c)
        sso = per_kg(price, SSO_KG)
        lines.append(f"   {c:>7.2f}   {price:>8.2f}   {sso:>8,.0f}   {sso / RIDESHARE_SSO_2026:>5.2f}   {sso / RIDESHARE_SSO_2027:>5.2f}   {price_held_margin(c):>8.1%}")
    lines.append("   to match rideshare per kg to SSO, the price must be $/kg x 200 kg; the cost that allows it:")
    for label, per in (("2026", RIDESHARE_SSO_2026), ("2027", RIDESHARE_SSO_2027)):
        for multiple in (1.0, 2.0):
            price = per * multiple * SSO_KG / 1.0e6
            lines.append(f"     {multiple:.0f}x {label} rideshare: price ${price:.2f}M; cost ${price * (1.0 - TODAY_MARGIN):.2f}M at today's margin, ${price:.2f}M at zero margin")
    lines.append("   the horizon at 400/yr on the deflated pairs (floor $1.0M), past 10 years if need be: built, and years at 400/yr")
    for p in REAL_PAIRS:
        for pool_label, pool_at_scale in (("$60M", POOL_AT_SCALE_LOW_M), ("$100M", POOL_AT_SCALE_CENTRAL_M)):
            share = pool_at_scale / 400.0
            cells = []
            for target_label, target_cost in (("1x 2026 at zero margin", RIDESHARE_SSO_2026 * SSO_KG / 1.0e6),
                                              ("2x 2026 at today's margin", 2.0 * RIDESHARE_SSO_2026 * SSO_KG / 1.0e6 * (1.0 - TODAY_MARGIN))):
                target_variable = target_cost - share
                if target_variable <= 1.0:
                    cells.append(f"{target_label}: never (needs a variable of ${target_variable:.2f}M, at or under the floor)")
                    continue
                doublings = math.log(target_variable / variable_today(p)) / math.log(1.0 - p.learning)
                units = BASE_BUILT * 2.0 ** doublings
                cells.append(f"{target_label}: {units:,.0f} built, {(units - BASE_BUILT) / 400.0:.1f} y")
            lines.append(f"     {p.label:<12} pool {pool_label:<5} " + "; ".join(cells))
    floor_alone = per_kg(margin_held_price(FLOORS[0].value_m), SSO_KG)
    limit_cost = FLOORS[0].value_m + POOL_AT_SCALE_LOW_M / 400.0
    limit_sso = per_kg(margin_held_price(limit_cost), SSO_KG)
    lines.append(f"   at today's margin no horizon reaches parity: the $1.0M floor alone prices at ${floor_alone:,.0f}/kg,"
                 f" x{floor_alone / RIDESHARE_SSO_2026:.2f}; with the $60M pool at 400/yr the limit is ${limit_cost:.2f}M,"
                 f" ${limit_sso:,.0f}/kg, x{limit_sso / RIDESHARE_SSO_2026:.2f} (2026)")
    lines.append("")
    return lines


def sensitivity_section() -> list[str]:
    c_low = cost(REAL_CENTRAL, 400.0, 10.0, REFERENCE_FLOOR_M, POOL_AT_SCALE_LOW_M).total_m
    c_mid = cost(REAL_CENTRAL, 400.0, 10.0).total_m
    c_high = cost(REAL_CENTRAL, 400.0, 10.0, REFERENCE_FLOOR_M, POOL_AT_SCALE_HIGH_M).total_m
    c100 = [cost(REAL_CENTRAL, 100.0, 10.0, REFERENCE_FLOOR_M, pool).total_m for pool in (POOL_AT_SCALE_LOW_M, POOL_AT_SCALE_CENTRAL_M, POOL_AT_SCALE_HIGH_M)]
    seg_factor = 1.0 / (1.0 - SEGMENT_MARGIN)
    held_factor = 1.0 / (1.0 - TODAY_MARGIN)
    lines = [f"8. Sensitivities around the deflated central ({REAL_CENTRAL.label}), floor $1.5M",
             f"   the at-scale pool, 400/yr after 10 y: ${c_low:.2f}M ($60M) / ${c_mid:.2f}M ($100M) / ${c_high:.2f}M ($150M)",
             f"   the at-scale pool, 100/yr after 10 y: ${c100[0]:.2f}M / ${c100[1]:.2f}M / ${c100[2]:.2f}M",
             f"   the margin held: on Rocket Lab's segment {SEGMENT_MARGIN:.1%} the price factor is {seg_factor:.3f}, against {held_factor:.3f}"
             f" on the measures ({seg_factor / held_factor - 1.0:+.1%})",
             f"   the payload to LEO: on the 300 kg headline, $/kg LEO falls {1.0 - LEO_LOW_KG / LEO_HEADLINE_KG:.0%} to {1.0 - LEO_HIGH_KG / LEO_HEADLINE_KG:.0%} below the 45-degree payload's",
             f"   the anchor: measuring from {MEASURED_MID_BUILT:.0f} built instead of 100 lowers every variable by"
             f" {1.0 - (1.0 - REAL_CENTRAL.learning) ** math.log2(BASE_BUILT / MEASURED_MID_BUILT):.1%} at 15%",
             "",
             "   the corners at 400/yr after 10 y (and 100/yr after 10 y), every input at its end; the best uses the analogues' top",
             "   (20%), not the record's fast end, which no analogue supports"]
    best_pair, worst_pair, edge = REAL_PAIRS[1], REAL_PAIRS[3], REAL_PAIRS[0]
    for r in (100.0, 400.0):
        for label, p, floor_m, pool in ((f"best: pair {best_pair.label}, floor $1.0M, pool $60M", best_pair, 1.0, POOL_AT_SCALE_LOW_M),
                                         (f"worst on reading 2's middle: pair {worst_pair.label}, floor $3.0M, pool $150M", worst_pair, 3.0, POOL_AT_SCALE_HIGH_M),
                                         (f"the record's fast end, no analogue: pair {edge.label}, floor $1.0M, pool $60M", edge, 1.0, POOL_AT_SCALE_LOW_M)):
            c = cost(p, r, 10.0, floor_m, pool).total_m
            price = margin_held_price(c)
            sso = per_kg(price, SSO_KG)
            lines.append(f"     {horizon_label(r, 10.0)}, {label}: cost ${c:.2f}M; margin held ${price:.2f}M,"
                         f" ${sso:,.0f}/kg SSO, x{sso / RIDESHARE_SSO_2026:.2f} (2026); price held: margin {price_held_margin(c):.1%}")
    lines += ["", "   the fall from today's $4.9M to 400/yr after 10 y, floor $1.0M, central pool: amortization against learning",
              "   pair         pool part $M   learning part $M   cost after $M   amortization's share of the fall"]
    for p in (NOMINAL_CENTRAL,) + REAL_PAIRS:
        c = cost(p, 400.0, 10.0, FLOORS[0].value_m)
        pool_part = p.pool_today_m / TODAY_CADENCE - c.pool_share_m
        learning_part = variable_today(p) - c.variable_m
        name = p.label + (" (nom.)" if p is NOMINAL_CENTRAL else "")
        lines.append(f"   {name:<16} {pool_part:>8.2f}   {learning_part:>16.2f}   {c.total_m:>13.2f}   {pool_part / (pool_part + learning_part):>10.0%}")
    lines.append("")
    return lines


def full_cost_section() -> list[str]:
    lines = ["9. The full-cost margin (b) under document 05's allocation rules (the rule and the convention are the investor's)",
             "   Electron's share of Rocket Lab's R&D and SG&A, 9M 2026 annualized (doc 05, section 1.3; M11) [ESTIMATE]:",
             f"   Launch Services' share of revenue {REV_SHARE:.1%}, of cost of revenues {COST_SHARE:.1%}; SG&A {SGA_SHARE_OF_REVENUE:.1%} of revenue",
             "   rule  R&D $M/yr  SG&A $M/yr  total $M/yr   a launch at 24 / 100 / 200 / 400   what it charges"]
    for rule in RULES:
        total = rule.rd_year_m + rule.sga_year_m
        lines.append(f"   {rule.code}    {rule.rd_year_m:>7.1f}    {rule.sga_year_m:>7.1f}    {total:>8.1f}       "
                     f"{total / TODAY_CADENCE:.2f} / {total / 100:.2f} / {total / 200:.2f} / {total / 400:.2f}        {rule.text}")
    in_2020 = R3_IN_2020_DOLLARS
    cells_2020 = " / ".join(f"{full_cost_margin(cost(REAL_CENTRAL, r, 10.0).total_m, r, in_2020, CONVENTIONS[0]):.1%}" for r in SCALE_CADENCES)
    lines.append(f"   R3's anchor: FY2020's ${PRE_NEUTRON_RD_M:.1f}M of R&D is in 2020 dollars; x CPI-U {CPI_U[BASE_YEAR]:.1f} /"
                 f" {CPI_U[PRE_NEUTRON_RD_YEAR]:.1f} it is ${PRE_NEUTRON_RD_2026_M:.1f}M in 2026 dollars, the basis of every R3 figure here; in"
                 f" 2020 dollars (doc 05's tables' basis) R3 is ${in_2020.rd_year_m + in_2020.sga_year_m:.1f}M a year and, on the deflated"
                 f" central with the price held, {full_cost_margin(TODAY_COST_M, TODAY_CADENCE, in_2020, CONVENTIONS[0]):.1%} today and"
                 f" {cells_2020} at 100 / 200 / 400/yr after 10 y")
    lines += ["   conventions: price held at $8.7M or margin held at 43.7% on the measures; operating costs held in 2026 dollars",
              "   (pools held: amortization) or SG&A at its 26.0% of revenue at every cadence (no leverage), R&D held in dollars;",
              "   the cost a launch is this arithmetic's at the reference floor and central pool. One caution (doc 05, section 1.3):",
              "   document 03's at-scale pool lists sustaining engineering and G&A among its fixed costs, so the stack may count",
              "   some operating cost twice and these margins may be low by that much.", ""]
    for fit_label, p in (("deflated central " + REAL_CENTRAL.label, REAL_CENTRAL), ("nominal central " + NOMINAL_CENTRAL.label + " (doc 05's basis)", NOMINAL_CENTRAL)):
        lines.append(f"   on the {fit_label}:")
        for convention in CONVENTIONS:
            lines.append(f"   {convention}")
            lines.append("     cadence, years   cost    " + "".join(f"{rule.code:>9}" for rule in RULES))
            for r, y in rows_all():
                c = cost(p, r, y).total_m if (r, y) != (TODAY_CADENCE, 0.0) else TODAY_COST_M
                cells = "".join(f"{full_cost_margin(c, r, rule, convention):>9.1%}" for rule in RULES)
                lines.append(f"     {horizon_label(r, y)}   {c:>5.2f}   {cells}")
        lines.append("")
    lines.append("   the range across the deflated analogue pairs (20% to 10%), the middle rule R3, after 5 and 10 y:")
    for convention in CONVENTIONS:
        for r in SCALE_CADENCES:
            values = [full_cost_margin(cost(p, r, y).total_m, r, MIDDLE_RULE, convention) for p in REAL_ANALOGUE_PAIRS for y in HORIZONS]
            lines.append(f"     {convention:<26} {r:>4.0f}/yr: {min(values):.1%} to {max(values):.1%}")
    lines.append("   against M6 section 8's nut reading (now replaced): today's full-cost margin -8.0% to +10.2% (M6) against the rules'"
                 f" {min(full_cost_margin(TODAY_COST_M, TODAY_CADENCE, rule, CONVENTIONS[0]) for rule in RULES):.1%} to"
                 f" {max(full_cost_margin(TODAY_COST_M, TODAY_CADENCE, rule, CONVENTIONS[0]) for rule in RULES):+.1%}")
    lines.append("")
    return lines


def cadence_limits_section() -> list[str]:
    lines = ["10. The cadence's limits against the horizon (d): window-scoped assumptions the investor's pads setting carries",
             "   the licensed ceiling at Electron's sites, launches a year [DERIVED] (doc 08, section 1.6; M7, section 1); each an upper bound:"]
    for (label, value), lint in zip(CEILINGS, LINT1_CEILINGS, strict=True):
        lines.append(f"     {label}: {value:.0f} (lint 1, S1 and Revision 1a: {lint:.0f})")
    lines.append("   cadence   past 128   past 137   past 164   pads (50 to 60 a pad)   lines (52 a line)   Rutherfords a year (x 2025's 240)")
    for r in SCALE_CADENCES:
        pads_low, pads_high = math.ceil(r / PAD_RATE[1]), math.ceil(r / PAD_RATE[0])
        pads = f"{pads_low}" if pads_low == pads_high else f"{pads_low} to {pads_high}"
        lines.append(f"   {r:>4.0f}/yr   {max(0.0, r - 128.0):>8.0f}   {max(0.0, r - 137.0):>8.0f}   {max(0.0, r - 164.0):>8.0f}   {pads:>21}"
                     f"   {math.ceil(r / LINE_RATE):>17}   {r * ENGINES_A_ROCKET:>8,.0f} (x{r * ENGINES_A_ROCKET / ENGINES_2025:.1f})")
    lines += ["   cumulative launches from 2027, by cadence and horizon (the 10 y horizon ends 2036-12-31; Mahia's lease ends",
              "   2036-11-30 at the latest, every renewal taken: a month before the 10 y horizon's end) [FACT] (doc 08, Key figures)"]
    for r in SCALE_CADENCES:
        lines.append(f"     {r:>4.0f}/yr: {r * 5:,.0f} by the end of 2031 (5 y), {r * 10:,.0f} by the end of 2036 (10 y)")
    left = DEBRIS_TOTAL - DEBRIS_COUNTED_END_2026
    lines += [f"   New Zealand's debris total: {DEBRIS_TOTAL:,.0f} launches in all, about {DEBRIS_COUNTED_END_2026:.0f} counted by the end of 2026 [ESTIMATE],"
              f" {left:.0f} left (doc 08, Key figures; M7, section 4)",
              "   reached, by launches a year from New Zealand (a stated case each, never a choice; Mahia's consent allows 120):"]
    for nz in NZ_CASES:
        years = left / nz
        whole = abs(years - round(years)) < 1.0e-9
        when = f"by the end of {2027 + round(years) - 1}" if whole else f"during {2027 + math.floor(years)}"
        lines.append(f"     {nz:>4.0f} a year from NZ: {years:.1f} years from the start of 2027, {when}"
                     f" ({'inside' if years <= 10.0 else 'past'} the 10 y horizon)")
    lines += ["     past it, each launch from New Zealand needs a marine consent: NZD 180,000 to 630,000, up to 9 months [FACT-SS]",
              "     (doc 08, Key figures); the wiki carries no NZD rate, so no US-dollar figure is given here [UNKNOWN]",
              f"   Mahia's share of today's ceiling: {MAHIA_CONSENT / 128.0:.1%}; at 200/yr and 400/yr, past Mahia's 120 the rest flies from",
              "   other sites or a raised Mahia consent: the share is the investor's pads setting", ""]
    return lines


def pool_at_scale_section() -> list[str]:
    lines = ["11. The pool at scale (e) from document 08's costs, against S1's $60M to $150M a year (doc 03, section 3.6)",
             "   priced by document 08 [ESTIMATE]: a new site $3M to $10M a year (standing crew and written-off capital, before range",
             "   fees, upkeep and insurance, unpublished) (section 2.4); a line's capital $10M to $50M (section 3.3), written off on",
             "   document 08's own convention ($10M over 20 years to $20M over 10) at $0.5M to $5.0M a year [DERIVED on ESTIMATE];",
             "   a line's semi-variable overhead, which document 08 calls the larger part, is not priced anywhere [UNKNOWN]",
             "   counts (doc 08, sections 1.6, 3.4): new licensed sites past 137, 1 to 2 at 200/yr and 3 to 8 at 400/yr; LC-4 at Kodiak,",
             "   inside 137 but outside today's pool, counted as one more site; lines 4 at 200/yr and 8 at 400/yr (3 and 7 added)"]
    for r in (200.0, 400.0):
        sites = (NEW_SITES[r][0] + 1, NEW_SITES[r][1] + 1)
        added_lines = LINES[r] - 1
        site_cost = (sites[0] * SITE_YEAR_M[0], sites[1] * SITE_YEAR_M[1])
        line_cost = (added_lines * LINE_CAPITAL_M[0] / WRITE_OFF_YEARS[0], added_lines * LINE_CAPITAL_M[1] / WRITE_OFF_YEARS[1])
        priced = (site_cost[0] + line_cost[0], site_cost[1] + line_cost[1])
        lines.append(f"   {r:.0f}/yr: sites {sites[0]} to {sites[1]}, ${site_cost[0]:.1f}M to ${site_cost[1]:.1f}M; {added_lines} added lines' capital"
                     f" ${line_cost[0]:.1f}M to ${line_cost[1]:.1f}M; priced, added to today's pool: ${priced[0]:.1f}M to ${priced[1]:.1f}M a year")
        for p in (NOMINAL_CENTRAL, REAL_CENTRAL):
            total = (p.pool_today_m + priced[0], p.pool_today_m + priced[1])
            per_line = ((POOL_AT_SCALE_LOW_M - total[1]) / added_lines, (POOL_AT_SCALE_HIGH_M - total[0]) / added_lines)
            lines.append(f"     with today's pool ${p.pool_today_m:.0f}M ({p.label}): ${total[0]:.1f}M to ${total[1]:.1f}M before the lines' overhead,"
                         f" range fees and insurance; S1's $60M to $150M leaves {max(0.0, per_line[0]):.1f} to {per_line[1]:.1f} $M a year"
                         " for each added line's overhead")
    p = REAL_CENTRAL
    lines.append(f"   if each added line carried today's whole pool (${p.pool_today_m:.0f}M, the deflated central; an upper reading, since today's pool also")
    lines.append("   carries LC-1 and LC-2), the pool would be:")
    for r in (200.0, 400.0):
        sites = (NEW_SITES[r][0] + 1, NEW_SITES[r][1] + 1)
        upper = LINES[r] * p.pool_today_m + sites[1] * SITE_YEAR_M[1]
        c = cost(p, r, 10.0, REFERENCE_FLOOR_M, upper).total_m
        lines.append(f"     {r:.0f}/yr: up to ${upper:.0f}M a year, ${upper / r:.2f}M a launch; the deflated central after 10 y would cost ${c:.2f}M"
                     f" (against ${cost(p, r, 10.0).total_m:.2f}M at $100M)")
    lines.append("")
    return lines


def earlier_section() -> list[str]:
    c100 = {p.label: [cost(p, 100.0, y).total_m for y in HORIZONS] for p in (NOMINAL_CENTRAL, REAL_CENTRAL)}
    c_scale = {p.label: [cost(p, r, y).total_m for r in (200.0, 400.0) for y in HORIZONS] for p in (NOMINAL_CENTRAL, REAL_CENTRAL)}
    analog100 = [cost(p, 100.0, y).total_m for p in REAL_ANALOGUE_PAIRS for y in HORIZONS]
    analog_scale = [cost(p, r, y).total_m for p in REAL_ANALOGUE_PAIRS for r in (200.0, 400.0) for y in HORIZONS]
    n, d = NOMINAL_CENTRAL.label, REAL_CENTRAL.label
    return [
        "12. The earlier analysis beside both centrals (unverified; never a source)",
        "   its tier         its cost $M     nominal central, $M      deflated central, $M     deflated analogue pairs (20% to 10%)",
        f"   about 100/yr     2.5 to 2.7      {min(c100[n]):.2f} to {max(c100[n]):.2f}             {min(c100[d]):.2f} to {max(c100[d]):.2f}"
        f"             {min(analog100):.2f} to {max(analog100):.2f}",
        f"   200 to 400/yr    1.0 to 1.5      {min(c_scale[n]):.2f} to {max(c_scale[n]):.2f}             {min(c_scale[d]):.2f} to {max(c_scale[d]):.2f}"
        f"             {min(analog_scale):.2f} to {max(analog_scale):.2f}",
        "   (5 to 10 years at each rate; reference floor $1.5M; central at-scale pool $100M)",
        "",
    ]


def checks() -> tuple[list[str], int]:
    results: list[tuple[str, float, float]] = []
    for p in NOMINAL_PAIRS + REAL_PAIRS:
        results.append((f"pair {p.label}: today's cost per launch, $M", TODAY_COST_M, cost(p, TODAY_CADENCE, 0.0, 0.0).total_m))
    for point in REAL:
        results.append((f"M9's real cost, {point.period}, $M", M9_PRINTED_REAL_COST[point.period], round(point.cost, 2)))
    for pool, printed in M4_PRINTED_WITH_2026.items():
        results.append((f"M4 block B (nominal, with 9M 2026) at ${pool:.0f}M, learning %", printed, round(100.0 * learning_at(NOMINAL, pool), 1)))
    for pool, printed in M4_PRINTED_FULL_YEARS.items():
        results.append((f"M4 block A (nominal, full years) at ${pool:.0f}M, learning %", printed, round(100.0 * learning_at(NOMINAL[:4], pool), 1)))
    for pool, printed in M9_PRINTED_WITH_2026.items():
        results.append((f"M9 E (2026 $, with 9M 2026) at ${pool:.0f}M, learning %", printed, round(100.0 * learning_at(REAL, pool), 1)))
    for pool, printed in M9_PRINTED_FULL_YEARS.items():
        results.append((f"M9 E (2026 $, full years) at ${pool:.0f}M, learning %", printed, round(100.0 * learning_at(REAL[:4], pool), 1)))
    results.append(("M4's grid best, nominal with 9M 2026 ($40M edge)", 40.0, grid_best(NOMINAL, M4_GRID)))
    results.append(("M4's grid best, nominal full years ($30M)", 30.0, grid_best(NOMINAL[:4], M4_GRID)))
    results.append(("M9's grid best, 2026 $ with 9M 2026 ($40M)", 40.0, grid_best(REAL, M9_GRID)))
    results.append(("M9's grid best, 2026 $ full years ($30M)", 30.0, grid_best(REAL[:4], M9_GRID)))
    for pool, printed in M9_PRINTED_4100.items():
        rate = learning_at(REAL, pool)
        variable = (TODAY_COST_M - pool / TODAY_CADENCE) * (1.0 - rate) ** math.log2(4100.0 / 100.0)
        results.append((f"M9's variable at 4,100 built, ${pool:.0f}M pair, $M", printed, round(variable, 2)))
    best, low, high, _cap = dollar_profile(NOMINAL)
    results.append(("M11 block A best pool, $M", M11_BLOCK_A[0], best[0]))
    results.append(("M11 block A learning at the best, %", M11_BLOCK_A[1], round(100.0 * best[1], 1)))
    results.append(("M11 block A interval, low, $M", M11_BLOCK_A[2], low[0]))
    results.append(("M11 block A interval, high, $M", M11_BLOCK_A[3], high[0]))
    for p in REAL_ANALOGUE_PAIRS:
        within = 1.0 if abs(learning_at(REAL, p.pool_today_m) - p.learning) <= 0.01 else 0.0
        results.append((f"deflated pair {p.label}: the record reads {learning_at(REAL, p.pool_today_m):.1%}, within a point (1 = yes)", 1.0, within))
    results.append(("M6's central at 400/yr, 10 y, $M (S1: 2.33)", 2.33, round(cost(NOMINAL_CENTRAL, 400.0, 10.0).total_m, 2)))
    results.append(("M6's best corner at 400/yr, 10 y, $M (S1: 1.46)", 1.46,
                    round(cost(NOMINAL_PAIRS[0], 400.0, 10.0, 1.0, POOL_AT_SCALE_LOW_M).total_m, 2)))
    results.append(("M6's central margin-held $/kg SSO at 400/yr, 10 y (20,646)", 20646.0,
                    round(per_kg(margin_held_price(cost(NOMINAL_CENTRAL, 400.0, 10.0).total_m), SSO_KG))))
    for r, y, printed in ((100.0, 5.0, 2.58), (400.0, 10.0, 5.36)):
        results.append((f"doublings at {r:.0f}/yr for {y:.0f} y equal M2's", printed, round(math.log2(built(r, y) / BASE_BUILT), 2)))
    results.append(("LEO payload due east from a 180 km circle (M3's 0.163 kg per m/s)", round(SSO_KG + 0.163 * ROTATION_GAP_MS), round(LEO_EAST_LOW_KG)))
    results.append(("LEO payload due east from a 180 x 500 km ellipse (M3's 0.192)", round(SSO_KG + 0.192 * ROTATION_GAP_MS), round(LEO_EAST_HIGH_KG)))
    results.append(("M3's rotation gap by the same vector formula, m/s", ROTATION_GAP_MS, round(into_plane_ms(SSO_INCLINATION_DEG) - DUE_EAST_MS, 1)))
    results.append(("the 45-degree LEO payload, low, rounds to M8's printed kg", 265.0, float(round(LEO_LOW_KG))))
    results.append(("the 45-degree LEO payload, high, rounds to M8's printed kg", 276.0, float(round(LEO_HIGH_KG))))
    results.append(("the 45-degree LEO payload, low, kg (validation section 2.2: 264.68)", 264.68, round(LEO_LOW_KG, 2)))
    results.append(("the 45-degree LEO payload, high, kg (validation section 2.2: 276.16)", 276.16, round(LEO_HIGH_KG, 2)))
    for code, printed in (("R1", 135.9), ("R2", 55.9), ("R4", 124.9), ("R5", 51.4)):
        rule = next(r for r in RULES if r.code == code)
        results.append((f"doc 05's {code} pool a year, $M", printed, round(rule.rd_year_m + rule.sga_year_m, 1)))
    r3_total = MIDDLE_RULE.rd_year_m + MIDDLE_RULE.sga_year_m
    results.append(("M13's own R3 pool a year in 2026 dollars, $M", 80.5, round(r3_total, 1)))
    results.append(("doc 05 section 1.3's R3 charge for 9M 2026 in 2026 dollars, $M", 60.4, round(r3_total / ANNUALIZE, 1)))
    in_2020 = R3_IN_2020_DOLLARS
    results.append(("doc 05's R3 pool a year on its 2020-dollar anchor (its tables' basis), $M", 75.0,
                    round(in_2020.rd_year_m + in_2020.sga_year_m, 1)))
    results.append(("doc 05's R3 full-cost margin today on its 2020-dollar anchor, %", 7.7,
                    round(100.0 * full_cost_margin(TODAY_COST_M, TODAY_CADENCE, in_2020, CONVENTIONS[0]), 1)))
    for code, printed in (("R1", -21.4), ("R3", 5.1), ("R5", 19.1)):
        rule = next(r for r in RULES if r.code == code)
        source = "doc 05 section 1.3's R3 in 2026 dollars" if code == "R3" else f"doc 05's {code}"
        results.append((f"{source}: full-cost margin today, %", printed, round(100.0 * full_cost_margin(TODAY_COST_M, TODAY_CADENCE, rule, CONVENTIONS[0]), 1)))
    for code, convention, r, y, printed in (("R3", CONVENTIONS[0], 100.0, 5.0, 52.7), ("R3", CONVENTIONS[0], 100.0, 10.0, 55.6),
                                            ("R1", CONVENTIONS[1], 400.0, 5.0, 36.2), ("R1", CONVENTIONS[1], 400.0, 10.0, 35.5),
                                            ("R3", CONVENTIONS[2], 100.0, 5.0, 33.1), ("R1", CONVENTIONS[2], 400.0, 10.0, 44.9)):
        rule = next(x for x in RULES if x.code == code)
        found = 100.0 * full_cost_margin(round(cost(NOMINAL_CENTRAL, r, y).total_m, 2), r, rule, convention)
        source = "M13's own R3 in 2026 dollars" if code == "R3" else f"doc 05's {code}"
        results.append((f"{source}, {convention}, {r:.0f}/yr {y:.0f} y on M6's cost, %", printed, round(found, 1)))
    whole = cost(REAL_CENTRAL, 100.0, 10.0, pool_year_m=POOL_AT_SCALE_CENTRAL_M).total_m
    results.append(("the 100/yr row on the whole $100M pool: cost, $M (validation section 3.2: 2.87)", 2.87, round(whole, 2)))
    results.append(("the 100/yr row on the whole $100M pool: price, $M (validation section 3.2: 5.09)", 5.09, round(margin_held_price(whole), 2)))
    results.append(("M8: Electron today to SSO, $/kg", 43500.0, per_kg(TODAY_REVENUE_M, SSO_KG)))
    results.append(("M8: a full Falcon 9 to SSO, $/kg", 5692.0, round(F9_FULL_SSO)))
    results.append(("M8: a full Neutron to SSO, high, $/kg", 8235.0, round(NEUTRON_FULL_SSO[1])))
    results.append(("M12: dedicated Electron over a 2026 rideshare at 100 kg", 12.43,
                    round(TODAY_REVENUE_M * 1.0e6 / (RIDESHARE_SSO_2026 * LONE_SATELLITE_KG), 2)))
    results.append(("M7: debris total reached at 120 a year from NZ, years", 7.5, (DEBRIS_TOTAL - DEBRIS_COUNTED_END_2026) / 120.0))
    results.append(("M7: debris total reached at 52 a year from NZ, years", 17.3, round((DEBRIS_TOTAL - DEBRIS_COUNTED_END_2026) / 52.0, 1)))
    results.append(("M7: lines at 400/yr", 8.0, float(math.ceil(400.0 / LINE_RATE))))
    results.append(("M7: 8 new sites a year, high, $M", 80.0, 8 * SITE_YEAR_M[1]))
    results.append(("doc 08: today's ceiling, launches a year", 128.0, CEILINGS[0][1]))
    lines = ["Checks"]
    failed = 0
    for label, expected, found in results:
        ok = math.isclose(expected, found, rel_tol=TOLERANCE, abs_tol=0.051)
        failed += 0 if ok else 1
        lines.append(f"  {'ok  ' if ok else 'FAIL'} {label}: expected {expected:,.3f}, found {found:,.3f}")
    lines.append(f"{len(results)} checks, {failed} failed")
    return lines, failed


def main() -> None:
    lines = header()
    for section in (inputs_section, basis_section, pool_section, cost_section, floor_section, price_section,
                    conversion_section, sensitivity_section, full_cost_section, cadence_limits_section,
                    pool_at_scale_section, earlier_section):
        lines += section()
    check_lines, failed = checks()
    lines += check_lines
    if failed:
        sys.stderr.write("".join(f"{line}\n" for line in check_lines if line.startswith("  FAIL")))
        raise SystemExit(f"{check_lines[-1]}; {OUT.name} left as it was")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
