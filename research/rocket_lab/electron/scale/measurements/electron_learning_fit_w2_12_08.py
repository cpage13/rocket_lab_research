"""Electron's record refit for wave 2 (document 05): the fixed pool against the learning rate on
quarterly and yearly points, Electron's share of Rocket Lab's operating costs under stated rules,
and the CFO's nut read three ways.

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I electron_learning_fit_w2_12_08.py
Reads electron_record_w2_12_08.csv beside it and writes electron_learning_fit_w2_12_08.txt beside it.

The model is M4's: cost per launch = F / n + V0 * N ** b, with F the year's fixed pool inside cost of
revenue ($M a year), n the period's launches at a yearly rate, N the cumulative launches (HASTE
included) at the period's middle, and learning = 1 - 2 ** b. Series (a), Rocket Lab's per-launch
measures, and series (b), the segment totals over launches, are fitted apart, never mixed (document
01, section 1). M4's own method (a log fit of the variable cost at each pool) is rerun as a check; the
blocks here fit cost per launch by least squares in dollars, the pool scanned, b and V0 fitted at each.
"""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = HERE / "electron_record_w2_12_08.csv"
OUT = HERE / "electron_learning_fit_w2_12_08.txt"

YEAR_RATE = {"FY": 1.0, "9M": 4.0 / 3.0, "H1": 2.0, "Q": 4.0}
"""A period's launches times this is its yearly rate, the n of F / n."""

ROUNDING = 0.05
"""Rocket Lab states its per-launch measures to $0.1M, so each is within $0.05M of its true value."""

GRID = (0.0, 5.0, 10.0, 14.0, 20.0, 24.0, 30.0, 40.0, 50.0, 60.0)
"""Pools shown in each block's table, $M a year: M4's grid and two larger values."""

PROFILE_STEP = 0.5
"""Step of the scan of F for each block's least-squares best, $M a year."""

CHI2_1_95 = 3.84
"""Chi-squared with one degree of freedom at 95%: the profile interval keeps every F whose sum of
squares is at most SSE_min * (1 + 3.84 / (m - 3)), m points and three fitted values."""

B_COARSE = tuple(i / 100.0 for i in range(-300, 301))
"""Exponents b scanned first (-3.00 to 3.00, wide enough that no fit rests on the edge); the best
is then refined to 0.0001."""

T_975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262,
         10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110}
"""Student's t at 97.5% by degrees of freedom, for the within-year pool's 95% interval."""

M4_BLOCK_B = {0.0: 25.3, 5.0: 23.7, 10.0: 21.8, 14.0: 20.1, 20.0: 17.0, 24.0: 14.6, 30.0: 9.9,
              40.0: -1.7}
"""M4's learning (%) on Rocket Lab's measure, FY2022 to 9M 2026, by its log method (block B of
electron_learning_fit_12_08.txt): the reproduction check."""

QUARTERS = tuple(f"Q{q}_{y}" for y in (2022, 2023, 2024, 2025) for q in (1, 2, 3, 4)) + (
    "Q1_2026", "Q2_2026", "Q3_2026")
YEARS = ("FY2020", "FY2021", "FY2022", "FY2023", "FY2024", "FY2025", "9M_2026")

OPERATING_K = {
    "FY2022": (65168.0, 89026.0, 210996.0, None),
    "FY2023": (119054.0, 110273.0, 244592.0, 193183.0),
    "FY2024": (174394.0, 131556.0, 436214.0, 320065.0),
    "FY2025": (270716.0, 165303.0, 601799.0, 394618.0),
    "9M_2026": (261330.0, 182482.0, 702248.0, 451108.0),
}
"""Rocket Lab's whole-company research and development, net; selling, general and administrative;
total revenues; total cost of revenues ($K). R&D, SG&A and revenues: SEC XBRL companyconcept
(ResearchAndDevelopmentExpense, SellingGeneralAndAdministrativeExpense,
RevenueFromContractWithCustomerExcludingAssessedTax) from the 10-Ks and the Q3 2026 10-Q [FACT-SS];
cost of revenues: FY2025 10-K segment schedule (R104) for 2023 to 2025, the Q3 2026 release for 9M
2026 (document 01, section 2) [FACT-SS]; FY2022's was not read."""

PRE_NEUTRON_RD_K = 19142.0
"""Rocket Lab's whole R&D in FY2020, before Neutron was announced in March 2021 [FACT-SS, XBRL]:
rule R3 gives Electron this much a year [ESTIMATE: an anchor for Electron's own R&D, not a bound]."""

SGA_SHARE_9M_2026 = 182482.0 / 702248.0
"""SG&A over total revenues, 9M 2026 [DERIVED]: the no-leverage variant charges Electron this share
of its price as SG&A at every cadence."""

SCALE_COST_M = {24: (4.9, 4.9), 100: (3.06, 3.31), 200: (2.80, 3.04), 400: (2.33, 2.55)}
"""Cost per launch ($M) at each cadence after 10 and 5 years, the central pair ($30M, 10%) at the
reference floor and the central at-scale pool (M6, tier_arithmetic_w1_12_08.txt, section 3)
[ESTIMATE]; 24 a year is today's measure, $4.9M (document 01) [FACT]."""

PAIRS_RANGE_M = {100: (2.41, 3.43), 400: (1.75, 2.83)}
"""The same across M6's four pairs: the $14M and 20% pair after 10 years to the $40M and 5% pair
after 5 years (M6, section 3) [ESTIMATE]."""

PRICE_M = 8.7
"""Rocket Lab's revenue per launch, 9M 2026 [FACT] (document 01): the price held."""

HASTE_PRICE_M = 9.5
"""$190M for 20 HASTE launches (document 03, section 3.3) [DERIVED]."""

TARGET_GROSS_MARGIN = (0.45, 0.50)
"""Rocket Lab's targeted gross margin for Electron at about 24 launches a year (its VP of finance,
Bank of America conference, 2025-03-18, Investing.com transcript) [FACT-SS]."""

TODAY_GROSS_MARGIN = (0.410, 0.437)
"""Launch Services' reported segment gross profit over revenue, 9M 2026, and the measures' spread
(document 01) [DERIVED]: HASTE's gross margin is "relatively consistent" with Electron's (the CFO,
Q4 2025 call) [FACT-SS]."""

SLOPE_V_M = (4.4, 4.9)
"""Document 03's slope, the cost of one more launch (section 3.2) [DERIVED]."""

M4_V_M = (3.23, 4.32)
"""M4's variable at today's count, from the $40M to the $14M pool (M6, section 1) [DERIVED]."""


@dataclass(frozen=True)
class Period:
    """One row of the series: a year, a nine months, a half or a quarter of Launch Services."""

    name: str
    kind: str
    start_cum: float
    launches: float
    haste: float
    revenue_k: float
    cost_k: float
    one_off_k: float
    rl_rev: float | None
    rl_cost: float | None
    built: float | None
    implied: bool = False
    rl_cost_low: float | None = None
    rl_cost_high: float | None = None

    @property
    def year(self) -> str:
        return self.name[-4:]

    @property
    def rate(self) -> float:
        return self.launches * YEAR_RATE[self.kind]

    @property
    def mid(self) -> float:
        return self.start_cum + self.launches / 2.0

    @property
    def end_cum(self) -> float:
        return self.start_cum + self.launches

    @property
    def cost_b(self) -> float:
        """Segment cost of revenue a launch ($M), one-off credits added back (the measure's basis)."""
        return (self.cost_k + self.one_off_k) / 1000.0 / self.launches

    @property
    def cost_b_raw(self) -> float:
        return self.cost_k / 1000.0 / self.launches


@dataclass(frozen=True)
class Point:
    """One fitted point: a period's cost a launch at its yearly rate and mid-period count."""

    label: str
    rate: float
    mid: float
    cost: float
    launches: float
    year: str
    implied: bool


def number(text: str) -> float | None:
    return float(text) if text.strip() else None


def read_periods() -> dict[str, Period]:
    periods: dict[str, Period] = {}
    with SERIES.open(newline="", encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            periods[raw["period"]] = Period(
                name=raw["period"], kind=raw["kind"], start_cum=float(raw["start_cum"]),
                launches=float(raw["launches"]), haste=float(raw["haste"]),
                revenue_k=float(raw["ls_revenue_k"]), cost_k=float(raw["ls_cost_k"]),
                one_off_k=number(raw["one_off_k"]) or 0.0,
                rl_rev=number(raw["rl_rev_per_launch_m"]), rl_cost=number(raw["rl_cost_per_launch_m"]),
                built=number(raw["built"]))
    return periods


def add_fourth_quarters(periods: dict[str, Period]) -> None:
    """Q4 is the year less its nine months; Rocket Lab's Q4 measures are implied, with rounding bounds."""
    for year in ("2022", "2023", "2024", "2025"):
        fy, nine = periods[f"FY{year}"], periods[f"9M_{year}"]
        n = fy.launches - nine.launches
        rev = cost = low = high = None
        if None not in (fy.rl_cost, nine.rl_cost, fy.rl_rev, nine.rl_rev):
            assert fy.rl_cost is not None and nine.rl_cost is not None
            assert fy.rl_rev is not None and nine.rl_rev is not None
            rev = (fy.rl_rev * fy.launches - nine.rl_rev * nine.launches) / n
            cost = (fy.rl_cost * fy.launches - nine.rl_cost * nine.launches) / n
            low = ((fy.rl_cost - ROUNDING) * fy.launches - (nine.rl_cost + ROUNDING) * nine.launches) / n
            high = ((fy.rl_cost + ROUNDING) * fy.launches - (nine.rl_cost - ROUNDING) * nine.launches) / n
        built = fy.built - nine.built if fy.built is not None and nine.built is not None else None
        periods[f"Q4_{year}"] = Period(
            name=f"Q4_{year}", kind="Q", start_cum=nine.end_cum, launches=n, haste=fy.haste - nine.haste,
            revenue_k=fy.revenue_k - nine.revenue_k, cost_k=fy.cost_k - nine.cost_k,
            one_off_k=fy.one_off_k - nine.one_off_k, rl_rev=rev, rl_cost=cost, built=built,
            implied=True, rl_cost_low=low, rl_cost_high=high)


def run_checks(periods: dict[str, Period]) -> list[str]:
    results: list[tuple[bool, str, float, float]] = []

    def close(label: str, expected: float, found: float, tol: float) -> None:
        results.append((abs(expected - found) <= tol + 1e-9, label, expected, found))

    for year, tol in (("2022", 0.5), ("2023", 0.5), ("2024", 100.5), ("2025", 0.5)):
        q1, q2, q3 = (periods[f"Q{i}_{year}"] for i in (1, 2, 3))
        h1, nine = periods[f"H1_{year}"], periods[f"9M_{year}"]
        close(f"{year} revenue: Q1 + Q2 = H1 ($K)", h1.revenue_k, q1.revenue_k + q2.revenue_k, 0.5)
        close(f"{year} cost: Q1 + Q2 = H1 ($K)", h1.cost_k, q1.cost_k + q2.cost_k, 0.5)
        close(f"{year} launches: Q1 + Q2 = H1", h1.launches, q1.launches + q2.launches, 0.0)
        close(f"{year} revenue: H1 + Q3 = 9M ($K; 2024 to $0.1M)", nine.revenue_k, h1.revenue_k + q3.revenue_k, tol)
        close(f"{year} cost: H1 + Q3 = 9M ($K; 2024 to $0.1M)", nine.cost_k, h1.cost_k + q3.cost_k, tol)
        close(f"{year} launches: H1 + Q3 = 9M", nine.launches, h1.launches + q3.launches, 0.0)
        close(f"{year} HASTE: Q1 + Q2 + Q3 = 9M", nine.haste, q1.haste + q2.haste + q3.haste, 0.0)
        close(f"{year} one-offs: H1 + Q3 = 9M ($K)", nine.one_off_k, h1.one_off_k + q3.one_off_k, 0.0)
    q26 = [periods[f"Q{i}_2026"] for i in (1, 2, 3)]
    nine = periods["9M_2026"]
    close("2026 revenue: Q1 + Q2 + Q3 = 9M ($K)", nine.revenue_k, sum(p.revenue_k for p in q26), 0.5)
    close("2026 cost: Q1 + Q2 + Q3 = 9M ($K)", nine.cost_k, sum(p.cost_k for p in q26), 0.5)
    close("2026 launches: Q1 + Q2 + Q3 = 9M", nine.launches, sum(p.launches for p in q26), 0.0)
    close("2026 HASTE: Q1 + Q2 + Q3 = 9M", nine.haste, sum(p.haste for p in q26), 0.0)
    for this, nxt in zip(QUARTERS, QUARTERS[1:], strict=False):
        close(f"cumulative: end of {this} = start of {nxt}", periods[nxt].start_cum, periods[this].end_cum, 0.0)
    for this, nxt in zip(YEARS, YEARS[1:], strict=False):
        close(f"cumulative: end of {this} = start of {nxt}", periods[nxt].start_cum, periods[this].end_cum, 0.0)
    close("Q1 2022 starts where FY2022 starts", periods["FY2022"].start_cum, periods["Q1_2022"].start_cum, 0.0)
    close("cumulative at 2025-12-31 = the 10-K's 75 successes + 4 failures", 79.0, periods["FY2025"].end_cum, 0.0)
    close("cumulative at 2026-09-30 = the launch log's flight 97", 97.0, periods["Q3_2026"].end_cum, 0.0)
    for year, parts, whole in (("2024", (1, 2), "H1_2024"), ("2024", (1, 2, 3), "9M_2024"),
                               ("2025", (1, 2), "H1_2025"), ("2025", (1, 2, 3), "9M_2025"),
                               ("2026", (1, 2, 3), "9M_2026")):
        parts_ = [periods[f"Q{i}_{year}"] for i in parts]
        n = sum(p.launches for p in parts_)
        for attr in ("rl_rev", "rl_cost"):
            found = sum(float(getattr(p, attr)) * p.launches for p in parts_) / n
            close(f"{whole} {attr}: launch-weighted quarters ($M)", float(getattr(periods[whole], attr)), found,
                  2 * ROUNDING)
    close("FY2023 segment cost a launch with the one-offs added back = the measure ($M)", 7.0,
          periods["FY2023"].cost_b, ROUNDING)
    close("Q4 2025 implied cost a launch = document 01's ($M)", 3.4, float(periods["Q4_2025"].rl_cost or 0.0), 0.005)
    m4 = series_a(periods, ("FY2022", "FY2023", "FY2024", "FY2025", "9M_2026"))
    for fixed, expected in M4_BLOCK_B.items():
        close(f"M4 block B reproduced by its log method at F = {fixed:.0f} (learning %)", expected,
              round(100.0 * m4_log_learning(m4, fixed), 1), 0.05)
    lines = ["Checks"]
    for ok, label, expected, found in results:
        lines.append(f"  {'ok  ' if ok else 'FAIL'} {label}: expected {expected:.3f}, found {found:.3f}")
    failed = sum(1 for ok, *_ in results if not ok)
    lines.append(f"{len(results)} checks, {failed} failed")
    return lines


def series_a(periods: dict[str, Period], names: tuple[str, ...]) -> list[Point]:
    return [Point(n, periods[n].rate, periods[n].mid, float(periods[n].rl_cost or 0.0), periods[n].launches,
                  periods[n].year, periods[n].implied) for n in names]


def series_a_built(periods: dict[str, Period], names: tuple[str, ...]) -> list[Point]:
    """Series (a) with n the vehicles built a year: absorption by the build rate, not the launch rate."""
    return [Point(n, float(periods[n].built or 0.0) * YEAR_RATE[periods[n].kind], periods[n].mid,
                  float(periods[n].rl_cost or 0.0), periods[n].launches, periods[n].year, periods[n].implied)
            for n in names]


def series_b(periods: dict[str, Period], names: tuple[str, ...]) -> list[Point]:
    return [Point(n, periods[n].rate, periods[n].mid, periods[n].cost_b, periods[n].launches,
                  periods[n].year, periods[n].implied) for n in names]


def m4_log_learning(points: list[Point], fixed: float) -> float:
    """M4's method: the slope of ln(variable) on ln(N) at a fixed pool, as learning."""
    lx = [math.log(p.mid) for p in points]
    ly = [math.log(p.cost - fixed / p.rate) for p in points]
    mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
    slope = sum((a - mx) * (b - my) for a, b in zip(lx, ly, strict=True)) / sum((a - mx) ** 2 for a in lx)
    return 1.0 - 2.0 ** slope


def fit_at(points: list[Point], fixed: float, weighted: bool) -> tuple[float, float, float]:
    """Least squares in $M a launch at a fixed pool: b, V0 and the sum of squares."""
    ys = [p.cost - fixed / p.rate for p in points]
    ws = [p.launches if weighted else 1.0 for p in points]
    lns = [math.log(p.mid) for p in points]

    def sse_for(b: float) -> tuple[float, float]:
        xs = [math.exp(b * ln) for ln in lns]
        v0 = sum(w * x * y for w, x, y in zip(ws, xs, ys, strict=True)) / sum(w * x * x for w, x in zip(ws, xs, strict=True))
        return sum(w * (y - v0 * x) ** 2 for w, x, y in zip(ws, xs, ys, strict=True)), v0

    coarse = min(B_COARSE, key=lambda b: sse_for(b)[0])
    if coarse in (B_COARSE[0], B_COARSE[-1]):
        raise ValueError(f"the exponent sits on the scan's edge at F = {fixed}")
    best = min((coarse + i / 10000.0 for i in range(-100, 101)), key=lambda b: sse_for(b)[0])
    sse, v0 = sse_for(best)
    return best, v0, sse


def total_squares(points: list[Point], weighted: bool) -> float:
    ws = [p.launches if weighted else 1.0 for p in points]
    mean = sum(w * p.cost for w, p in zip(ws, points, strict=True)) / sum(ws)
    return sum(w * (p.cost - mean) ** 2 for w, p in zip(ws, points, strict=True))


def pool_cap(points: list[Point]) -> float:
    """The largest pool that leaves every point a positive variable cost."""
    return min(p.cost * p.rate for p in points)


def profile(points: list[Point], weighted: bool) -> list[str]:
    cap = pool_cap(points)
    rows = []
    step = 0
    while step * PROFILE_STEP < cap:
        fixed = step * PROFILE_STEP
        b, v0, sse = fit_at(points, fixed, weighted)
        rows.append((fixed, b, v0, sse))
        step += 1
    best = min(rows, key=lambda r: r[3])
    limit = best[3] * (1.0 + CHI2_1_95 / (len(points) - 3))
    inside = [r for r in rows if r[3] <= limit]
    low, high = inside[0], inside[-1]
    edge = " (at the scan's edge)" if best is rows[0] or best is rows[-1] else ""
    kind = "weighted by launches" if weighted else "unweighted"
    return [
        f"  least squares, {kind}: best F = {best[0]:.1f}{edge}, learning {1.0 - 2.0 ** best[1]:.1%}, "
        f"R^2 {1.0 - best[3] / total_squares(points, weighted):.3f};",
        f"    95% profile interval F = {low[0]:.1f} to {high[0]:.1f} "
        f"(learning {1.0 - 2.0 ** low[1]:.1%} to {1.0 - 2.0 ** high[1]:.1%}); "
        f"pools of {cap:.1f} or more leave a variable cost at or below zero",
    ]


def fit_block(title: str, note: str, points: list[Point]) -> list[str]:
    lines = [title, f"  {note}", "  period      launches/yr   mid N   cost $M/launch"]
    for p in points:
        mark = "  (implied)" if p.implied else ""
        lines.append(f"  {p.label:<10} {p.rate:>10.1f} {p.mid:>8.1f} {p.cost:>12.2f}{mark}")
    cap = pool_cap(points)
    lines.append("  F $M/yr   learning   progress    R^2      SSE    V0 * N^b at the first and last point ($M)")
    sst = total_squares(points, False)
    for fixed in GRID:
        if fixed >= cap:
            lines.append(f"  {fixed:>6.1f}   (a variable cost at or below zero at some point: the pool is too large)")
            continue
        b, v0, sse = fit_at(points, fixed, False)
        first, last = v0 * points[0].mid ** b, v0 * points[-1].mid ** b
        lines.append(f"  {fixed:>6.1f}   {1.0 - 2.0 ** b:>7.1%}   {2.0 ** b:>7.3f}   {1.0 - sse / sst:>6.3f}  "
                     f"{sse:>7.3f}    {first:.2f} to {last:.2f}")
    lines += profile(points, False)
    lines += profile(points, True)
    lines.append("")
    return lines


def within_year(title: str, points: list[Point]) -> list[str]:
    """The pool from launches' swings inside each year: cost a launch on 1 / n with a level for each year,
    so the year's level carries its learning and only the within-year swing measures F."""
    groups: dict[str, list[Point]] = {}
    for p in points:
        groups.setdefault(p.year, []).append(p)
    sxx = sxy = 0.0
    for group in groups.values():
        xm = sum(1.0 / p.rate for p in group) / len(group)
        ym = sum(p.cost for p in group) / len(group)
        sxx += sum((1.0 / p.rate - xm) ** 2 for p in group)
        sxy += sum((1.0 / p.rate - xm) * (p.cost - ym) for p in group)
    fixed = sxy / sxx
    ssr = 0.0
    for group in groups.values():
        xm = sum(1.0 / p.rate for p in group) / len(group)
        ym = sum(p.cost for p in group) / len(group)
        ssr += sum((p.cost - ym - fixed * (1.0 / p.rate - xm)) ** 2 for p in group)
    df = len(points) - len(groups) - 1
    se = math.sqrt(ssr / df / sxx)
    t = T_975[df]
    return [f"  {title}: F = {fixed:.1f} $M a year, standard error {se:.1f}, 95% interval {fixed - t * se:.1f} "
            f"to {fixed + t * se:.1f} ({len(points)} points, {len(groups)} years, {df} degrees of freedom)"]


def allocation(periods: dict[str, Period]) -> list[str]:
    rules = (
        ("R1", "by revenue, R&D and SG&A (Neutron's R&D in)"),
        ("R2", "by revenue, SG&A only (all R&D out)"),
        ("R3", "by revenue, SG&A, plus the pre-Neutron R&D, $19.1M a year"),
        ("R4", "by cost of revenue, R&D and SG&A"),
        ("R5", "by cost of revenue, SG&A only"),
    )

    def parts(rule: str, name: str) -> tuple[float, float] | None:
        """Electron's allocated R&D and SG&A for a period ($K), or None where the rule's basis is missing."""
        rd, sga, revenue, cost = OPERATING_K[name]
        p = periods[name]
        months = 9.0 if name.startswith("9M") else 12.0
        rev_share = p.revenue_k / revenue
        if rule in ("R4", "R5") and cost is None:
            return None
        cost_share = p.cost_k / cost if cost is not None else 0.0
        return {
            "R1": (rev_share * rd, rev_share * sga),
            "R2": (0.0, rev_share * sga),
            "R3": (PRE_NEUTRON_RD_K * months / 12.0, rev_share * sga),
            "R4": (cost_share * rd, cost_share * sga),
            "R5": (0.0, cost_share * sga),
        }[rule]

    lines = ["Electron's share of operating costs: each rule [ESTIMATE, its rule stated; the investor sets it]",
             "  Launch Services' share of Rocket Lab's revenue and of its cost of revenue, and the operating costs",
             "  period      LS/revenue  LS/cost of rev   R&D $M   SG&A $M   launches"]
    for name in OPERATING_K:
        rd, sga, revenue, cost = OPERATING_K[name]
        p = periods[name]
        cost_share = f"{p.cost_k / cost:>13.1%}" if cost is not None else "          n/a"
        lines.append(f"  {name:<10} {p.revenue_k / revenue:>10.1%} {cost_share}  {rd / 1000:>8.1f} {sga / 1000:>9.1f}"
                     f" {p.launches:>8.0f}")
    lines += ["", "  Electron's operating costs a year ($M), a launch ($M) and the full-cost margin, by period:",
              "  the margin on Rocket Lab's measures, (revenue - cost - share) / revenue a launch, and on the",
              "  segment totals, (segment gross profit - share) / segment revenue"]
    for code, text in rules:
        lines.append(f"  {code}: {text}")
        for name in OPERATING_K:
            got = parts(code, name)
            p = periods[name]
            if got is None:
                lines.append(f"    {name:<10} n/a (company cost of revenue not read)")
                continue
            pool_k = sum(got)
            a_launch = pool_k / 1000.0 / p.launches
            rev, cost = float(p.rl_rev or 0.0), float(p.rl_cost or 0.0)
            on_measures = (rev - cost - a_launch) / rev
            on_segment = (p.revenue_k - p.cost_k - pool_k) / p.revenue_k
            lines.append(f"    {name:<10} {pool_k / 1000.0:>7.1f} $M   {a_launch:>5.2f} a launch   measures "
                         f"{on_measures:>6.1%}   segment {on_segment:>6.1%}")
    margin_today = (PRICE_M - 4.9) / PRICE_M
    lines += ["", "  At scale: 9M 2026's pools a year (x 4/3), held in dollars as the cadence grows (amortization);",
              "  price held at $8.7M, or the measures' margin held at "
              f"{margin_today:.1%} (the price falls with cost); cost a launch from M6's central pair, 10 to 5 years",
              "  rule   pool $M/yr   a launch at 24 / 100 / 200 / 400 a year   margin today   100/yr held price"
              "   400/yr held price   100/yr held margin   400/yr held margin"]
    for code, _ in rules:
        rd_k, sga_k = parts(code, "9M_2026") or (0.0, 0.0)
        pool = (rd_k + sga_k) / 1000.0 * 4.0 / 3.0
        shares = {n: pool / n for n in (24, 100, 200, 400)}

        def held_price(cadence: int, cost: float, share: float) -> float:
            return (PRICE_M - cost - share) / PRICE_M

        def held_margin(cadence: int, cost: float, share: float) -> float:
            price = cost / (1.0 - margin_today)
            return (price - cost - share) / price

        today = held_price(24, 4.9, shares[24])
        hp100 = sorted(held_price(100, c, shares[100]) for c in SCALE_COST_M[100])
        hp400 = sorted(held_price(400, c, shares[400]) for c in SCALE_COST_M[400])
        hm100 = sorted(held_margin(100, c, shares[100]) for c in SCALE_COST_M[100])
        hm400 = sorted(held_margin(400, c, shares[400]) for c in SCALE_COST_M[400])
        lines.append(f"  {code}   {pool:>9.1f}    {shares[24]:.2f} / {shares[100]:.2f} / {shares[200]:.2f} / "
                     f"{shares[400]:.2f}          {today:>6.1%}      {hp100[0]:.1%} to {hp100[1]:.1%}"
                     f"      {hp400[0]:.1%} to {hp400[1]:.1%}      {hm100[0]:.1%} to {hm100[1]:.1%}"
                     f"       {hm400[0]:.1%} to {hm400[1]:.1%}")
    lines += ["", "  Across M6's four pairs (held price): the full-cost margin at 100 and 400 a year",
              "  rule   100/yr               400/yr"]
    for code, _ in rules:
        rd_k, sga_k = parts(code, "9M_2026") or (0.0, 0.0)
        pool = (rd_k + sga_k) / 1000.0 * 4.0 / 3.0
        r100 = [(PRICE_M - c - pool / 100.0) / PRICE_M for c in PAIRS_RANGE_M[100]]
        r400 = [(PRICE_M - c - pool / 400.0) / PRICE_M for c in PAIRS_RANGE_M[400]]
        lines.append(f"  {code}   {min(r100):.1%} to {max(r100):.1%}     {min(r400):.1%} to {max(r400):.1%}")
    lines += ["", f"  No-leverage variant: SG&A at its 9M 2026 share of revenue ({SGA_SHARE_9M_2026:.1%}) of the price "
              "at every cadence,", "  each rule's R&D part held in dollars; price held at $8.7M (central pair, 10 to 5 years)",
              "  rule   SG&A a launch   R&D a launch at 100 / 400   100/yr          400/yr"]
    sga_launch = SGA_SHARE_9M_2026 * PRICE_M
    for code, _ in rules:
        rd_k, _sga = parts(code, "9M_2026") or (0.0, 0.0)
        rd_year = rd_k / 1000.0 * 4.0 / 3.0
        m100 = sorted((PRICE_M - c - sga_launch - rd_year / 100.0) / PRICE_M for c in SCALE_COST_M[100])
        m400 = sorted((PRICE_M - c - sga_launch - rd_year / 400.0) / PRICE_M for c in SCALE_COST_M[400])
        lines.append(f"  {code}   {sga_launch:>10.2f}      {rd_year / 100.0:.2f} / {rd_year / 400.0:.2f}"
                     f"               {m100[0]:.1%} to {m100[1]:.1%}   {m400[0]:.1%} to {m400[1]:.1%}")
    lines += ["  By headcount: no rule; Rocket Lab gives only its total (over 2,600 full-time employees at",
              "  2025-12-31, FY2025 10-K), no split by segment or function [UNKNOWN].", ""]
    return lines


def nut_readings() -> list[str]:
    """The CFO's 24 HASTE launches a year read three ways, in $M a year."""
    lines = ["The CFO's nut, 24 HASTE launches a year at $9.5M, read three ways ($M a year) [ESTIMATE]"]
    for v in SLOPE_V_M:
        lines.append(f"  (i) all fixed costs = 24 x (price - variable), variable {v:.2f} (document 03's slope): "
                     f"{24 * (HASTE_PRICE_M - v):.0f}")
    for v in M4_V_M:
        lines.append(f"  (i) all fixed costs = 24 x (price - variable), variable {v:.2f} (M4's): "
                     f"{24 * (HASTE_PRICE_M - v):.0f}")
    for m in TODAY_GROSS_MARGIN + TARGET_GROSS_MARGIN:
        lines.append(f"  (ii) gross profit of 24 HASTE launches at a {m:.1%} gross margin, what is left for operating "
                     f"costs: {24 * HASTE_PRICE_M * m:.0f}; HASTE's cost a launch {HASTE_PRICE_M * (1 - m):.2f}")
    for m in TARGET_GROSS_MARGIN:
        extra = 24 * (HASTE_PRICE_M * (1 - m) - 4.9)
        lines.append(f"  (iii) the pool 24 launches absorb at a {m:.0%} target gross margin gives no size of its own: "
                     f"with M4's variable (4.9 - F / 24) it returns the pool assumed plus {extra:.1f} (circular)")
    lines.append("")
    return lines


def main() -> None:
    periods = read_periods()
    add_fourth_quarters(periods)
    lines = [
        "Electron's record refit, wave 2 (document 05): the fixed pool against the learning rate",
        "cost per launch = F / n + V0 * N^b; learning = 1 - 2^b; n launches a year; N cumulative launches at mid-period",
        "Series (a): Rocket Lab's measures (MD&A); series (b): Launch Services' cost of revenue over launches, one-off",
        "credits added back (Q2 2023 $4.1M, Q3 2023 $2.1M) as the measure excludes them; the two are never mixed.",
        "",
        "The quarters ($M; Q4 rows are the year less its nine months, Q4 measures implied from rounded values)",
        "  period    launches  HASTE  start N  revenue  cost (b)  (b)/launch  adjusted  (a) rev  (a) cost  built",
    ]
    for name in QUARTERS:
        p = periods[name]
        a_rev = f"{p.rl_rev:>7.2f}" if p.rl_rev is not None else "      -"
        a_cost = f"{p.rl_cost:>7.2f}" if p.rl_cost is not None else "      -"
        built = f"{p.built:>5.0f}" if p.built is not None else "    -"
        lines.append(f"  {name:<9} {p.launches:>6.0f} {p.haste:>6.0f} {p.start_cum:>8.0f} {p.revenue_k / 1000:>8.3f}"
                     f" {p.cost_k / 1000:>8.3f} {p.cost_b_raw:>10.2f} {p.cost_b:>9.2f}  {a_rev}  {a_cost}  {built}")
    for name in ("Q4_2024", "Q4_2025"):
        p = periods[name]
        lines.append(f"  {name} implied cost a launch {p.rl_cost:.2f}, rounding bounds {p.rl_cost_low:.2f} to "
                     f"{p.rl_cost_high:.2f}; revenue a launch {p.rl_rev:.2f}")
    lines.append("")
    a_years_22 = ("FY2022", "FY2023", "FY2024", "FY2025", "9M_2026")
    a_quarters = tuple(f"Q{q}_{y}" for y in (2024, 2025) for q in (1, 2, 3, 4)) + ("Q1_2026", "Q2_2026", "Q3_2026")
    a_stated = tuple(n for n in a_quarters if not periods[n].implied)
    b_early = tuple(f"Q{q}_{y}" for y in (2022, 2023, 2024) for q in (1, 2, 3, 4))
    lines += fit_block("A. Series (a), years FY2022 to 9M 2026 (M4's block B points)",
                       "M4's points, fitted in dollars here", series_a(periods, a_years_22))
    lines += fit_block("B. Series (a), years FY2020 to 9M 2026",
                       "adds 2020 and 2021 (FY2021 and FY2022 10-Ks); 2021 carries the merger's stock pay and COVID-19",
                       series_a(periods, ("FY2020", "FY2021") + a_years_22))
    lines += fit_block("B2. Series (a), years FY2022 to 9M 2026, n = vehicles built a year",
                       "builds 12, 11, 14, 24 and 22.7 (9M 2026's 17 a year's rate) carry the pool in place of launches",
                       series_a_built(periods, a_years_22))
    lines += fit_block("B3. Series (a), years FY2020 to 9M 2026, n = vehicles built a year",
                       "adds 2020 and 2021 (about eight built in each)",
                       series_a_built(periods, ("FY2020", "FY2021") + a_years_22))
    lines += fit_block("C. Series (a), quarters Q1 2024 to Q3 2026",
                       "Rocket Lab's quarterly measures (2025 and 2026 10-Qs), Q4 2024 and Q4 2025 implied",
                       series_a(periods, a_quarters))
    lines += fit_block("D. Series (a), quarters as stated (Q4s left out)", "nine stated quarters",
                       series_a(periods, a_stated))
    lines += fit_block("E. Series (b), quarters Q1 2022 to Q4 2024, one-offs added back",
                       "before over-time HASTE booking grew (2025 on); 2022 and 2023 have no quarterly measure",
                       series_b(periods, b_early))
    lines += fit_block("F. Series (b), quarters Q1 2022 to Q3 2026, one-offs added back",
                       "all 19 quarters; from 2025 HASTE's over-time booking moves cost between quarters",
                       series_b(periods, QUARTERS))
    no_q4_23 = tuple(n for n in b_early if n != "Q4_2023")
    no_single = tuple(n for n in no_q4_23 if n != "Q1_2022")
    lines += fit_block("E2. Series (b), as E without Q4 2023 (one launch, after the September 2023 failure)",
                       "how much E's pool rests on that one quarter", series_b(periods, no_q4_23))
    lines += ["G. The pool from launches' swings inside each year alone (a level for each year carries learning)"]
    lines += within_year("series (a), 2024 to 2026, Q4s implied", series_a(periods, a_quarters))
    lines += within_year("series (a), 2024 to 2026, stated quarters only", series_a(periods, a_stated))
    lines += within_year("series (b), 2022 to 2024, one-offs added back", series_b(periods, b_early))
    lines += within_year("series (b), 2022 to 2026, one-offs added back", series_b(periods, QUARTERS))
    lines += within_year("series (b), 2022 to 2024, without Q4 2023", series_b(periods, no_q4_23))
    lines += within_year("series (b), 2022 to 2024, without Q1 2022 and Q4 2023 (both one-launch quarters)",
                         series_b(periods, no_single))
    lines.append("")
    lines += allocation(periods)
    lines += nut_readings()
    lines += run_checks(periods)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
