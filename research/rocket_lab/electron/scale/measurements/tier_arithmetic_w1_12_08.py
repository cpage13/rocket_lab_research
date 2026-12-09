"""Tier arithmetic for Electron at 24, 100, 200 and 400 launches a year (wave 1 synthesis).

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I tier_arithmetic_w1_12_08.py
Writes tier_arithmetic_w1_12_08.txt beside it. Standard library only and no clock, so a
second run writes the same bytes.

Per launch, in a year at cadence R after Y years at that rate (the timing is the investor's
to set; Y counts from the end of 2026):
  cost    = pool(R) / R + max(V0 * (N / N0) ** log2(1 - L), floor),  N = N0 + R * Y
  V0      = today's cost per launch less P0 / 24, so every pair returns today's $4.9M
  pool(R) = P0 up to 52 a year; document 03's at-scale pool at 200 and 400 a year, held
            flat between them as its own table does; at 100 a year, linear between the
            two (this synthesis's interpolation)
Prices: margin held, cost / (1 - today's margin); price held, today's revenue per launch.
Per kilogram: the price over the payload of a full rocket.
Document paths are from the repository's root (the study's under research/rocket_lab/electron/scale/); "doc 01" is
research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md, and so on.
"""

import math
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "tier_arithmetic_w1_12_08.txt"

TODAY_COST_M = 4.9
TODAY_REVENUE_M = 8.7
LAUNCHES_9M_2026 = 18.0
NINE_MONTHS = 0.75
TODAY_CADENCE = LAUNCHES_9M_2026 / NINE_MONTHS
TODAY_MARGIN = (TODAY_REVENUE_M - TODAY_COST_M) / TODAY_REVENUE_M
SEGMENT_PROFIT_9M_2026_M = 66.082
SEGMENT_REVENUE_9M_2026_M = 161.323
SEGMENT_MARGIN = SEGMENT_PROFIT_9M_2026_M / SEGMENT_REVENUE_9M_2026_M

BASE_BUILT = 100.0
"""Electrons built at the end of 2026: M2's base (101 flown by 2026-11-27, rounded down)."""
MEASURED_MID_BUILT = 88.0
"""The cumulative count at the middle of 9M 2026, where the $4.9M was measured (M4)."""

KNEE_PER_YEAR = 52.0
"""Today's factory and three pads carry 52 a year (the CEO, doc 03 section 2.5)."""
AT_SCALE_FROM = 200.0
POOL_AT_SCALE_LOW_M = 60.0
POOL_AT_SCALE_CENTRAL_M = 100.0
POOL_AT_SCALE_HIGH_M = 150.0

CADENCES = (24.0, 100.0, 200.0, 400.0)
SCALE_CADENCES = (100.0, 200.0, 400.0)
HORIZONS = (5.0, 10.0)

SSO_KG = 200.0
LEO_HEADLINE_KG = 300.0
ROTATION_GAP_MS = 428.8
"""M3: the extra speed a direct 97.4 degree SSO needs over a due-east orbit, both at 500 km, at Mahia."""
ALTITUDE_FROM_CIRCLE_MS = 183.5
ALTITUDE_FROM_ELLIPSE_MS = 91.2

RIDESHARE_SSO_2026 = 7000.0
RIDESHARE_SSO_2027 = 7500.0
FALCON9_LIST_M = 74.0
FALCON9_LEO_REUSED_KG = 17500.0
FALCON9_SSO_REUSED_KG = 13000.0

NUT_LOW_M = 110.0
NUT_HIGH_M = 122.0

ELECTRON_DRY_KG = 1300.0
FALCON9_UPPER_BUILT = 710.0
FALCON9_UPPER_KG = 3900.0
FALCON9_UPPER_NOW_M = (7.0, 9.0)
FALCON9_UPPER_ALL_M = (7.0, 12.0)
JASSM_ER_BUILT = 3360.0
JASSM_ER_KG = 1200.0
JASSM_ER_M = (1.04, 1.665)

M2_DOUBLINGS = ((100.0, 5.0, 2.58), (100.0, 10.0, 3.46), (200.0, 5.0, 3.46), (200.0, 10.0, 4.39), (400.0, 5.0, 4.39), (400.0, 10.0, 5.36))
"""M2's printed doublings (cadence, years, doublings), the check's expected values."""
M2_DOLLAR_BASE_M = 3.2
M2_400_10_PRINTED = ((0.10, 1.82), (0.15, 1.34), (0.20, 0.97))
EARLIER_PRICE_TOP_TIER_M = (1.6, 2.49, 2.7)
M5_PRINTED_SSO_PER_KG = (8000.0, 12450.0, 13500.0)
M5_PRINTED_RATIO_2026 = (1.14, 1.78, 1.93)
TOLERANCE = 0.006


@dataclass(frozen=True)
class Pair:
    """One reading of today's split on M4's frontier: the pool inside cost of revenue and the learning rate."""

    label: str
    pool_today_m: float
    learning: float
    m4_reads: str
    basis: str


PAIRS = (
    Pair("$14M, 20%", 14.0, 0.20, "20.1% (FY22-FY25: 24.7%)", "doc 03 section 3.2's lowest line ($14.2M); doc 02's optimistic edge"),
    Pair("$24M, 15%", 24.0, 0.15, "14.6% (FY22-FY25: 19.1%)", "doc 03 section 3.2's highest line ($23.6M); doc 02's ceiling"),
    Pair("$30M, 10%", 30.0, 0.10, "9.9% (FY22-FY25: 14.4%)", "M4's grid best on FY2022-FY2025 (not a measured pool); doc 02's central"),
    Pair("$40M, 5%", 40.0, 0.05, "-1.7% (FY22-FY25: 2.3%)", "the earlier analysis's split, unsourced; 5% is doc 02's analogue low"),
)
CENTRAL = PAIRS[2]


@dataclass(frozen=True)
class Floor:
    """A floor under the variable cost: Electron's hardware at volume, by analogue, at 1,300 kg dry."""

    value_m: float
    reading: str


FLOORS = (
    Floor(1.0, "reading 1 low: the low-cost missile target, about $750/kg"),
    Floor(1.5, "reading 1 middle: JASSM-ER $1.1M-$1.8M, Falcon 9 booster $1.5M"),
    Floor(2.0, "reading 1 high"),
    Floor(2.3, "reading 2 low: Falcon 9 upper stage at $1,800/kg"),
    Floor(3.0, "reading 2 middle"),
    Floor(4.0, "reading 2 high: Falcon 9 upper stage at $3,100/kg"),
)
REFERENCE_FLOOR_M = 1.5


@dataclass(frozen=True)
class Cost:
    """One cost per launch, $M, split into its parts."""

    pool_share_m: float
    wright_m: float
    variable_m: float
    floor_binds: bool
    total_m: float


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


def cost(pair: Pair, cadence: float, years: float, floor_m: float, pool_at_scale_m: float = POOL_AT_SCALE_CENTRAL_M) -> Cost:
    wright_m = wright(pair, built(cadence, years))
    variable_m = max(wright_m, floor_m)
    share = pool_m(pair, cadence, pool_at_scale_m) / cadence
    return Cost(share, wright_m, variable_m, wright_m < floor_m, share + variable_m)


def margin_held_price(cost_m: float) -> float:
    return cost_m / (1.0 - TODAY_MARGIN)


def price_held_margin(cost_m: float) -> float:
    return (TODAY_REVENUE_M - cost_m) / TODAY_REVENUE_M


def per_kg(price_m: float, kg: float) -> float:
    return price_m * 1.0e6 / kg


def leo_payload(altitude_ms: float) -> float:
    """Payload to a 500 km circle due east from Mahia, between the 300 kg reference and the 200 kg SSO."""
    ratio = (LEO_HEADLINE_KG - SSO_KG) / (ROTATION_GAP_MS + altitude_ms)
    return SSO_KG + ratio * ROTATION_GAP_MS


LEO_LOW_KG = leo_payload(ALTITUDE_FROM_CIRCLE_MS)
LEO_HIGH_KG = leo_payload(ALTITUDE_FROM_ELLIPSE_MS)


def horizon_label(cadence: float, years: float) -> str:
    return f"{cadence:>4.0f}/yr, {years:>2.0f} y"


def inputs_section() -> list[str]:
    return [
        "1. Inputs, each with its source and tag",
        f"   today's cost per launch      ${TODAY_COST_M:.1f}M  Rocket Lab's measure, 9M 2026 [FACT] (doc 01, Key figures)",
        f"   today's revenue per launch   ${TODAY_REVENUE_M:.1f}M  Rocket Lab's measure, 9M 2026 [FACT] (doc 01, Key figures)",
        f"   today's margin               {TODAY_MARGIN:.1%}  (8.7 - 4.9) / 8.7 on the measures [DERIVED] (doc 01, section 3);",
        f"                                       Rocket Lab's reported segment gross profit is {SEGMENT_MARGIN:.1%} of revenue;",
        "                                       neither is a full-cost margin (R&D and SG&A sit outside: doc 01, section 2)",
        f"   today's cadence              {TODAY_CADENCE:.0f}/yr  18 launches in 9M 2026 x 12 / 9 [DERIVED] (doc 01)",
        f"   rockets built, end of 2026   {BASE_BUILT:.0f}  M2's base [DERIVED] (doc 02, section 6); the $4.9M was measured at",
        f"                                       about {MEASURED_MID_BUILT:.0f} built (M4), so anchoring it at 100 leaves every result 2 to 4% high",
        "   pool today P0, learning L    the four pairs below, on M4's frontier [DERIVED]; L is the investor's to set",
        f"   the knee                     {KNEE_PER_YEAR:.0f}/yr  factory and three pads carry it [FACT-SS] (doc 03, section 2.5)",
        f"   pool at 200 to 400/yr        ${POOL_AT_SCALE_LOW_M:.0f}M / ${POOL_AT_SCALE_CENTRAL_M:.0f}M / ${POOL_AT_SCALE_HIGH_M:.0f}M a year [ESTIMATE] (doc 03, section 3.6), held flat",
        "   pool at 100/yr               linear from P0 at 52/yr to the at-scale pool at 200/yr [DERIVED: this synthesis's rule]",
        "   floor under the variable     $1.0M to $4.0M, doc 02's two readings at 1,300 kg [ESTIMATE] (doc 02, section 3.3);",
        "                                       the investor's to set",
        f"   payload, 500 km SSO          {SSO_KG:.0f} kg  [FACT] (doc 03, section 4.1)",
        f"   payload, 500 km LEO          {LEO_LOW_KG:.0f} to {LEO_HIGH_KG:.0f} kg  a circle at 39 degrees, due east from Mahia [DERIVED on ESTIMATE]",
        "                                       from M3 (doc 03, section 4.4); the 300 kg headline is likely a 180 km perigee maximum",
        f"   rideshare to SSO             ${RIDESHARE_SSO_2026:,.0f}/kg (2026) [FACT]; ${RIDESHARE_SSO_2027:,.0f}/kg (2027) [FACT-SS] (doc 04, section 1);",
        "                                       past late 2028 [UNKNOWN]: bookings reported closed (doc 04, section 1)",
        "   rideshare to LEO             [UNKNOWN]: Bandwagon publishes no price (doc 04, section 1)",
        f"   a whole Falcon 9             ${FALCON9_LIST_M:.0f}M list [FACT]; {FALCON9_LEO_REUSED_KG:,.0f} kg LEO and {FALCON9_SSO_REUSED_KG:,.0f} kg SSO reused [ESTIMATE] (doc 04, section 2)",
        "",
        "   The four pairs: each reproduces today's $4.9M and Electron's FY2022 to 9M 2026 record (M4)",
        "   pair          P0/24 $M   V0 $M   M4 reads at this pool             basis",
    ] + [
        f"   {p.label:<12} {p.pool_today_m / TODAY_CADENCE:>8.2f} {variable_today(p):>8.2f}   {p.m4_reads:<32}  {p.basis}"
        for p in PAIRS
    ] + [""]


def pool_section() -> list[str]:
    lines = ["2. The pool a year and its share a launch ($M), by pair, at the central at-scale pool ($100M)",
             "   pair           24/yr          100/yr         200/yr         400/yr"]
    for p in PAIRS:
        cells = [f"{pool_m(p, r, POOL_AT_SCALE_CENTRAL_M):>6.1f} ({pool_m(p, r, POOL_AT_SCALE_CENTRAL_M) / r:.2f})" for r in CADENCES]
        lines.append(f"   {p.label:<12}" + "".join(f" {c:>14}" for c in cells))
    lines.append("   the share a launch at the low and high at-scale pools ($60M, $150M):")
    for r in (200.0, 400.0):
        lines.append(f"     {r:.0f}/yr: {POOL_AT_SCALE_LOW_M / r:.2f} to {POOL_AT_SCALE_HIGH_M / r:.2f}")
    for p in (PAIRS[0], PAIRS[3]):
        low = pool_m(p, 100.0, POOL_AT_SCALE_LOW_M) / 100.0
        high = pool_m(p, 100.0, POOL_AT_SCALE_HIGH_M) / 100.0
        lines.append(f"     100/yr, pair {p.label}: {low:.2f} to {high:.2f}")
    lines.append("")
    return lines


def cost_section() -> list[str]:
    lines = [f"3. Cost per launch ($M) by pair, at the reference floor ${REFERENCE_FLOOR_M:.1f}M (reading 1's middle) and the central pool",
             "   'f' marks a floor that binds; the variable is Wright's law from 100 built, never below the floor",
             "   pair         cadence, years  built   pool/launch  Wright  variable   cost"]
    for p in PAIRS:
        rows = [(TODAY_CADENCE, 0.0)] + [(r, y) for r in CADENCES for y in HORIZONS]
        for r, y in rows:
            c = cost(p, r, y, REFERENCE_FLOOR_M)
            mark = "f" if c.floor_binds else " "
            lines.append(f"   {p.label:<12} {horizon_label(r, y)}  {built(r, y):>6.0f}  {c.pool_share_m:>10.2f}  {c.wright_m:>6.2f}  {c.variable_m:>7.2f}{mark}  {c.total_m:>6.2f}")
        lines.append("")
    return lines


def floor_section() -> list[str]:
    lines = ["4. The floor crossed with the pairs: cost per launch ($M) at the central pool",
             "   'w' Wright's law sets the variable; 'f' the floor binds; 'ruled out' marks a floor above the pair's",
             "   whole variable cost today (V0), which today's $4.9M already contradicts as a floor"]
    for f in FLOORS:
        lines.append(f"   floor ${f.value_m:.1f}M: {f.reading}")
    header = "   pair        " + "".join(f"  ${f.value_m:.1f}M    " for f in FLOORS)
    for r in SCALE_CADENCES:
        for y in HORIZONS:
            lines.append(f"   at {horizon_label(r, y)}")
            lines.append(header)
            for p in PAIRS:
                cells = []
                for f in FLOORS:
                    if f.value_m > variable_today(p):
                        cells.append(f"{'ruled out':>10}")
                        continue
                    c = cost(p, r, y, f.value_m)
                    cells.append(f"{c.total_m:>9.2f}{'f' if c.floor_binds else 'w'}")
                lines.append(f"   {p.label:<12}" + "".join(f" {cell}" for cell in cells))
    lines.append("")
    return lines


def price_section() -> list[str]:
    lines = [f"5. Prices, at the reference floor ${REFERENCE_FLOOR_M:.1f}M and the central pool; a full rocket",
             f"   margin held: price = cost / (1 - {TODAY_MARGIN:.4f}); price held: ${TODAY_REVENUE_M:.1f}M, the margin rising",
             "   x26, x27: Electron's $/kg to SSO over rideshare to SSO in 2026 and 2027; the benchmark at",
             "   these horizons (2031 to 2036) is [UNKNOWN]; rideshare to LEO is [UNKNOWN]",
             "   pair         cadence, years   cost  price  $/kg SSO   x26   x27    $/kg LEO      price held: margin"]
    for p in PAIRS:
        rows = [(TODAY_CADENCE, 0.0)] + [(r, y) for r in CADENCES for y in HORIZONS]
        for r, y in rows:
            c = cost(p, r, y, REFERENCE_FLOOR_M).total_m
            price = margin_held_price(c)
            sso = per_kg(price, SSO_KG)
            leo = f"{per_kg(price, LEO_HIGH_KG):,.0f}-{per_kg(price, LEO_LOW_KG):,.0f}"
            lines.append(f"   {p.label:<12} {horizon_label(r, y)}  {c:>5.2f}  {price:>5.2f}  {sso:>8,.0f}  {sso / RIDESHARE_SSO_2026:>4.2f}  {sso / RIDESHARE_SSO_2027:>4.2f}  {leo:>13}   {price_held_margin(c):>6.1%}")
        lines.append("")
    held_sso = per_kg(TODAY_REVENUE_M, SSO_KG)
    lines += [f"   price held at every cadence: ${held_sso:,.0f}/kg to SSO, x{held_sso / RIDESHARE_SSO_2026:.2f} on 2026 rideshare; "
              f"${per_kg(TODAY_REVENUE_M, LEO_HIGH_KG):,.0f}-{per_kg(TODAY_REVENUE_M, LEO_LOW_KG):,.0f}/kg to LEO",
              f"   a whole Falcon 9 for scale: ${per_kg(FALCON9_LIST_M, FALCON9_LEO_REUSED_KG):,.0f}/kg LEO, "
              f"${per_kg(FALCON9_LIST_M, FALCON9_SSO_REUSED_KG):,.0f}/kg SSO (a whole rocket, not rideshare)",
              ""]
    return lines


def conversion_section() -> list[str]:
    lines = ["6. Any cost to its price and its price per kilogram to SSO (margin held), and the parity lines",
             "   cost $M   price $M   $/kg SSO   x2026   x2027   price held: margin"]
    for c in (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0, TODAY_COST_M):
        price = margin_held_price(c)
        sso = per_kg(price, SSO_KG)
        lines.append(f"   {c:>7.2f}   {price:>8.2f}   {sso:>8,.0f}   {sso / RIDESHARE_SSO_2026:>5.2f}   {sso / RIDESHARE_SSO_2027:>5.2f}   {price_held_margin(c):>8.1%}")
    lines.append("   to match rideshare per kg to SSO, the price must be $/kg x 200 kg; the cost that allows it:")
    for label, per in (("2026", RIDESHARE_SSO_2026), ("2027", RIDESHARE_SSO_2027)):
        for multiple in (1.0, 2.0):
            price = per * multiple * SSO_KG / 1.0e6
            lines.append(f"     {multiple:.0f}x {label} rideshare: price ${price:.2f}M; cost ${price * (1.0 - TODAY_MARGIN):.2f}M at today's margin, ${price:.2f}M at zero margin")
    best = PAIRS[0]
    pool_share = POOL_AT_SCALE_LOW_M / 400.0
    lines.append(f"   the horizon: the best corner (pair {best.label}, floor $1.0M, pool $60M) at 400/yr, past 10 years")
    for label, per in (("2026", RIDESHARE_SSO_2026), ("2027", RIDESHARE_SSO_2027)):
        target_variable = per * SSO_KG / 1.0e6 - pool_share
        doublings = math.log(target_variable / variable_today(best)) / math.log(1.0 - best.learning)
        units = BASE_BUILT * 2.0 ** doublings
        lines.append(f"     meets {label} rideshare per kg at zero margin at {units:,.0f} built, {(units - BASE_BUILT) / 400.0:.1f} years at 400/yr"
                     f" (variable ${target_variable:.2f}M, above the $1.0M floor)")
    floor_alone = per_kg(margin_held_price(FLOORS[0].value_m), SSO_KG)
    limit_cost = FLOORS[0].value_m + pool_share
    limit_sso = per_kg(margin_held_price(limit_cost), SSO_KG)
    lines.append(f"     at today's margin no horizon reaches parity: the $1.0M floor alone prices at ${floor_alone:,.0f}/kg,"
                 f" x{floor_alone / RIDESHARE_SSO_2026:.2f}; with the $60M pool at 400/yr the limit is ${limit_cost:.2f}M,"
                 f" ${limit_sso:,.0f}/kg, x{limit_sso / RIDESHARE_SSO_2026:.2f} (2026)")
    lines.append("")
    return lines


def sensitivity_section() -> list[str]:
    c_low = cost(CENTRAL, 400.0, 10.0, REFERENCE_FLOOR_M, POOL_AT_SCALE_LOW_M).total_m
    c_mid = cost(CENTRAL, 400.0, 10.0, REFERENCE_FLOOR_M).total_m
    c_high = cost(CENTRAL, 400.0, 10.0, REFERENCE_FLOOR_M, POOL_AT_SCALE_HIGH_M).total_m
    seg_factor = 1.0 / (1.0 - SEGMENT_MARGIN)
    held_factor = 1.0 / (1.0 - TODAY_MARGIN)
    year_last = wright(CENTRAL, built(400.0, 10.0))
    year_units = [wright(CENTRAL, built(400.0, 9.0) + k) for k in range(1, 401)]
    year_mean = sum(year_units) / len(year_units)
    early_last = wright(PAIRS[0], built(100.0, 5.0))
    early_units = [wright(PAIRS[0], built(100.0, 4.0) + k) for k in range(1, 101)]
    early_mean = sum(early_units) / len(early_units)
    return [
        "7. Sensitivities around the central pair ($30M, 10%), floor $1.5M",
        f"   the at-scale pool, 400/yr after 10 y: ${c_low:.2f}M ($60M) / ${c_mid:.2f}M ($100M) / ${c_high:.2f}M ($150M)",
        f"   the margin held: on Rocket Lab's segment {SEGMENT_MARGIN:.1%} the price factor is {seg_factor:.3f}, against {held_factor:.3f}"
        f" on the measures ({seg_factor / held_factor - 1.0:+.1%})",
        f"   the payload to LEO: on the 300 kg headline, $/kg LEO falls {1.0 - LEO_LOW_KG / LEO_HEADLINE_KG:.0%} to {1.0 - LEO_HIGH_KG / LEO_HEADLINE_KG:.0%} below this table's",
        f"   the year's average against its last rocket: 400/yr in year 10, central pair, {year_mean / year_last - 1.0:+.1%};"
        f" 100/yr in year 5, pair $14M 20%, {early_mean / early_last - 1.0:+.1%}",
        f"   the anchor: measuring from {MEASURED_MID_BUILT:.0f} built instead of 100 lowers every variable by"
        f" {1.0 - 0.9 ** math.log2(BASE_BUILT / MEASURED_MID_BUILT):.1%} (10%) to {1.0 - 0.8 ** math.log2(BASE_BUILT / MEASURED_MID_BUILT):.1%} (20%)",
        "",
    ] + corners_section() + split_section()


def corners_section() -> list[str]:
    best_pair, worst_pair = PAIRS[0], PAIRS[3]
    lines = ["   the corners, every input at its end (the floor never above the pair's V0):"]
    for r, y in ((100.0, 10.0), (400.0, 10.0)):
        best = cost(best_pair, r, y, FLOORS[0].value_m, POOL_AT_SCALE_LOW_M).total_m
        worst_mid = cost(worst_pair, r, y, 3.0, POOL_AT_SCALE_HIGH_M).total_m
        worst_top = cost(best_pair, r, y, 4.0, POOL_AT_SCALE_HIGH_M).total_m
        for label, c in ((f"best: pair {best_pair.label}, floor $1.0M, pool $60M", best),
                         (f"worst on reading 2's middle: pair {worst_pair.label}, floor $3.0M, pool $150M", worst_mid),
                         (f"worst on reading 2's top: pair {best_pair.label}, floor $4.0M, pool $150M", worst_top)):
            price = margin_held_price(c)
            sso = per_kg(price, SSO_KG)
            lines.append(f"     {horizon_label(r, y)}, {label}: cost ${c:.2f}M; margin held ${price:.2f}M,"
                         f" ${sso:,.0f}/kg SSO, x{sso / RIDESHARE_SSO_2026:.2f} (2026)")
    lines.append("")
    return lines


def split_section() -> list[str]:
    lines = ["   the fall from today's $4.9M to 400/yr after 10 y, floor $1.0M, central pool: amortization against learning",
             "   pair         pool part $M   learning part $M   cost after $M   amortization's share of the fall"]
    for p in PAIRS:
        c = cost(p, 400.0, 10.0, FLOORS[0].value_m)
        pool_part = p.pool_today_m / TODAY_CADENCE - c.pool_share_m
        learning_part = variable_today(p) - c.variable_m
        lines.append(f"   {p.label:<12} {pool_part:>12.2f}   {learning_part:>16.2f}   {c.total_m:>13.2f}   {pool_part / (pool_part + learning_part):>10.0%}")
    lines.append("")
    return lines


def full_cost_section() -> list[str]:
    lines = ["8. What a full-cost margin needs: Electron's share of R&D and SG&A (the investor's to set)",
             "   No filing allocates it (doc 01, section 2). One grounded bracket: the CFO's nut, 24 HASTE launches,",
             f"   read as ${NUT_LOW_M:.0f}M to ${NUT_HIGH_M:.0f}M a year all-in [ESTIMATE, one sentence, low confidence] (doc 03, section 3.3),",
             "   less the pool inside cost of revenue, leaves the operating costs outside it. It is not in the cost above:",
             f"   ${NUT_LOW_M:.0f}M / 24 = ${NUT_LOW_M / TODAY_CADENCE:.2f}M a launch, more than fits inside today's $4.9M.",
             "   pair         operating costs $M/yr   a launch at 24/yr   100/yr   200/yr   400/yr   today's full-cost margin"]
    for p in PAIRS:
        low, high = NUT_LOW_M - p.pool_today_m, NUT_HIGH_M - p.pool_today_m
        today = [(TODAY_REVENUE_M - TODAY_COST_M - o / TODAY_CADENCE) / TODAY_REVENUE_M for o in (high, low)]
        lines.append(f"   {p.label:<12} {low:>8.0f} to {high:<8.0f}   {low / TODAY_CADENCE:>5.2f} to {high / TODAY_CADENCE:<5.2f}"
                     f"   {low / 100:.2f}-{high / 100:.2f}  {low / 200:.2f}-{high / 200:.2f}  {low / 400:.2f}-{high / 400:.2f}   {today[0]:>6.1%} to {today[1]:.1%}")
    lines.append("   held flat as the cadence grows (doc 03, section 3.5: fixed, growing slowly). With the central pair's")
    lines.append("   margin held on the measures, the full-cost margin after 10 years at each cadence would be:")
    low, high = NUT_LOW_M - CENTRAL.pool_today_m, NUT_HIGH_M - CENTRAL.pool_today_m
    for r in SCALE_CADENCES:
        c = cost(CENTRAL, r, 10.0, REFERENCE_FLOOR_M).total_m
        price = margin_held_price(c)
        lines.append(f"     {r:>4.0f}/yr: {(price - c - high / r) / price:.1%} to {(price - c - low / r) / price:.1%}")
    lines.append("")
    return lines


def place(value: float, band: tuple[float, float]) -> str:
    return "inside" if band[0] <= value <= band[1] else ("below" if value < band[0] else "above")


def matched_volume_section() -> list[str]:
    f9_now = tuple(m * 1.0e6 / FALCON9_UPPER_KG for m in FALCON9_UPPER_NOW_M)
    f9_all = tuple(m * 1.0e6 / FALCON9_UPPER_KG for m in FALCON9_UPPER_ALL_M)
    jassm = tuple(m * 1.0e6 / JASSM_ER_KG for m in JASSM_ER_M)
    lines = ["9. The floor's two readings at their own volumes: Electron's variable cost per kg",
             "   Electron's dry mass: 1,300 kg, the middle of 1,000 to 1,500 kg [ESTIMATE] (doc 02 section 3.1)",
             f"   Falcon 9 upper stage: about {FALCON9_UPPER_BUILT:.0f} built [DERIVED: 710 flights by 2026-12-07, one upper stage",
             "     expended a flight, FACT-SS] (doc 02 section 1.3); 3,900 kg empty [FACT-SS]; $7M-$9M in 2026 [ESTIMATE, an analyst],",
             f"     ${f9_now[0]:,.0f}-{f9_now[1]:,.0f}/kg; with the older $10M (2020) and $12M (undated) [FACT-SS each], "
             f"${f9_all[0]:,.0f}-{f9_all[1]:,.0f}/kg (doc 02's band)",
             f"   JASSM-ER: {JASSM_ER_BUILT:,.0f} built [FACT] (doc 02 section 3.3); $1.04M-$1.665M [FACT] on about 1,200 kg [FACT-SS]",
             f"     (doc 02 section 4.2): ${jassm[0]:,.0f}-{jassm[1]:,.0f}/kg, prices to the government",
             "   the variable holds per-launch operations as well as hardware, so it overstates hardware",
             "   pair         at 710 built   against the upper stage (2026)   at 3,360 built   against JASSM-ER"]
    for p in PAIRS:
        at_f9 = wright(p, FALCON9_UPPER_BUILT) * 1.0e6 / ELECTRON_DRY_KG
        at_jassm = wright(p, JASSM_ER_BUILT) * 1.0e6 / ELECTRON_DRY_KG
        lines.append(f"   {p.label:<12} {at_f9:>10,.0f}   {place(at_f9, f9_now):<31}  {at_jassm:>13,.0f}   {place(at_jassm, jassm)}")
    lines.append("")
    return lines


def earlier_section() -> list[str]:
    c100 = [cost(CENTRAL, 100.0, y, REFERENCE_FLOOR_M).total_m for y in HORIZONS]
    c_scale = [cost(CENTRAL, r, y, REFERENCE_FLOOR_M).total_m for r in (200.0, 400.0) for y in HORIZONS]
    return [
        "10. The earlier analysis beside the central pair (unverified; never a source)",
        "   its tier         its cost $M     the central pair here, $M",
        f"   about 24/yr      4.9             {TODAY_COST_M:.2f} (today, by construction)",
        f"   about 100/yr     2.5 to 2.7      {min(c100):.2f} to {max(c100):.2f} (5 to 10 y)",
        f"   200 to 400/yr    1.0 to 1.5      {min(c_scale):.2f} to {max(c_scale):.2f} (5 to 10 y)",
        "",
    ]


def checks() -> list[str]:
    results: list[tuple[str, float, float]] = []
    for p in PAIRS:
        results.append((f"pair {p.label}: today's cost per launch, $M", TODAY_COST_M, cost(p, TODAY_CADENCE, 0.0, 0.0).total_m))
        results.append((f"pair {p.label}: the pool at 24/yr equals P0, $M", p.pool_today_m, pool_m(p, TODAY_CADENCE, POOL_AT_SCALE_CENTRAL_M)))
    for r in (200.0, 400.0):
        results.append((f"the pool at {r:.0f}/yr equals doc 03's central, $M", POOL_AT_SCALE_CENTRAL_M, pool_m(CENTRAL, r, POOL_AT_SCALE_CENTRAL_M)))
    for r, y, printed in M2_DOUBLINGS:
        results.append((f"doublings at {r:.0f}/yr for {y:.0f} y equal M2's", printed, round(math.log2(built(r, y) / BASE_BUILT), 2)))
    for rate, printed in M2_400_10_PRINTED:
        factor = (built(400.0, 10.0) / BASE_BUILT) ** math.log2(1.0 - rate)
        results.append((f"M2's $3.2M at 400/yr, 10 y, {rate:.0%}, $M", printed, round(M2_DOLLAR_BASE_M * factor, 2)))
    results.append(("today's margin on the measures (doc 01: 43.7%)", 0.437, round(TODAY_MARGIN, 3)))
    results.append(("LEO payload from a 180 km circle equals M3's 0.163 kg per m/s", round(SSO_KG + 0.163 * ROTATION_GAP_MS, 0), round(LEO_LOW_KG, 0)))
    results.append(("LEO payload from a 180 x 500 km ellipse equals M3's 0.192 kg per m/s", round(SSO_KG + 0.192 * ROTATION_GAP_MS, 0), round(LEO_HIGH_KG, 0)))
    results.append(("200 kg on 2026 rideshare, $M (M5: $1,400,000)", 1.4, RIDESHARE_SSO_2026 * SSO_KG / 1.0e6))
    for price, printed_kg, printed_ratio in zip(EARLIER_PRICE_TOP_TIER_M, M5_PRINTED_SSO_PER_KG, M5_PRINTED_RATIO_2026, strict=True):
        results.append((f"the earlier analysis's ${price:.2f}M to SSO, $/kg (M5)", printed_kg, per_kg(price, SSO_KG)))
        results.append((f"the earlier analysis's ${price:.2f}M over 2026 rideshare (M5)", printed_ratio, round(per_kg(price, SSO_KG) / RIDESHARE_SSO_2026, 2)))
    lines = ["Checks"]
    failed = 0
    for label, expected, found in results:
        ok = math.isclose(expected, found, rel_tol=TOLERANCE, abs_tol=1.0e-9)
        failed += 0 if ok else 1
        lines.append(f"  {'ok  ' if ok else 'FAIL'} {label}: expected {expected:,.3f}, found {found:,.3f}")
    lines.append(f"{len(results)} checks, {failed} failed")
    return lines


def main() -> None:
    lines = [
        "Tier arithmetic, wave 1 synthesis: Electron at 24, 100, 200 and 400 launches a year",
        "Per launch, $M unless stated. 'After Y years' means Y years at that rate from the end of 2026; the",
        "timing, the learning rate, the floor and the pricing setting are the investor's to set.",
        "Documents, by path from the repository's root:",
        "  doc 01 = research/rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md",
        "  doc 02 = research/rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md",
        "  doc 03 = research/rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md",
        "  doc 04 = research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md",
        "  M2, M3, M4, M5 = research/rocket_lab/electron/scale/measurements/ wright_law_sensitivity, earth_rotation_by_latitude,",
        "    electron_learning_fit and rideshare_and_alternatives, each _12_08.txt",
        "",
    ]
    for section in (inputs_section, pool_section, cost_section, floor_section, price_section, conversion_section,
                    sensitivity_section, full_cost_section, matched_volume_section, earlier_section):
        lines += section()
    lines += checks()
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
