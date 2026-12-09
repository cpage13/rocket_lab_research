"""Electron's own learning rate, fitted to Rocket Lab's cost per launch (measurement M4).

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I electron_learning_fit_12_08.py
Reads electron_launch_series_12_08.csv beside it (document 01's series, M1) and writes
electron_learning_fit_12_08.txt beside it.

The model: cost per launch = F / n + V(N), with F the year's fixed pool inside cost of
revenue ($M a year), n the year's launches, and V(N) = V0 * N ** b Wright's law on N, the
cumulative launches at the period's middle; learning = 1 - 2 ** b. With only five or seven
points and launches and cumulative rising together, F and b trade against each other, so
the fit is run at each fixed pool on a grid instead of claiming one answer.
"""

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = HERE / "electron_launch_series_12_08.csv"
OUT = HERE / "electron_learning_fit_12_08.txt"

LAUNCHES_BEFORE_2020 = 10
"""Electron flights before 2020: 1 (2017), 3 (2018), 6 (2019); cross-checked below against
document 01's record of 101 flights at 2026-11-27 (the series' cumulative at 9M 2026 is 97,
four more flew in Q4 to 2026-11-27)."""

NINE_MONTHS = 0.75
"""The share of a year the 9M 2026 period covers, to annualize its launches for F / n."""

FIXED_POOLS_MUSD = (0.0, 5.0, 10.0, 14.0, 20.0, 24.0, 30.0, 40.0)
"""Fixed pools tried, $M a year; document 03's fit to cost of revenue gave $14M to $24M."""

FULL_YEARS = ("FY2022", "FY2023", "FY2024", "FY2025")
WITH_2026 = FULL_YEARS + ("9M_2026",)
SEGMENT_SPAN = ("FY2020", "FY2021") + WITH_2026


def read_series() -> dict[str, dict[str, str]]:
    with SERIES.open(newline="", encoding="utf-8") as handle:
        return {row["period"]: row for row in csv.DictReader(handle)}


def mid_cumulative(rows: dict[str, dict[str, str]]) -> dict[str, float]:
    """Cumulative launches at each period's middle, from the yearly counts."""
    cumulative = float(LAUNCHES_BEFORE_2020)
    mids: dict[str, float] = {}
    for period in ("FY2020", "FY2021", "FY2022", "FY2023", "FY2024", "FY2025", "9M_2026"):
        launches = float(rows[period]["launches"])
        mids[period] = cumulative + launches / 2.0
        cumulative += launches
    mids["end_9M_2026"] = cumulative
    return mids


def yearly_launches(rows: dict[str, dict[str, str]], period: str) -> float:
    launches = float(rows[period]["launches"])
    return launches / NINE_MONTHS if period == "9M_2026" else launches


def rl_cost(rows: dict[str, dict[str, str]], period: str) -> float:
    return float(rows[period]["rl_cost_per_launch_m"])


def segment_cost(rows: dict[str, dict[str, str]], period: str) -> float:
    """Segment cost of revenue per launch, $M: revenue less gross profit where no cost is given."""
    row = rows[period]
    cost_k = float(row["ls_cost_k"]) if row["ls_cost_k"] else float(row["ls_revenue_k"]) - float(row["ls_gross_profit_k"])
    return cost_k / 1000.0 / float(row["launches"])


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


def fit_block(title: str, rows: dict[str, dict[str, str]], periods: tuple[str, ...], cost_of) -> list[str]:
    mids = mid_cumulative(rows)
    lines = [title, "  period    launches/yr  mid N   cost $M/launch"]
    for p in periods:
        lines.append(f"  {p:<9} {yearly_launches(rows, p):>8.1f} {mids[p]:>7.1f} {cost_of(rows, p):>10.2f}")
    lines.append("  F $M/yr   learning   progress   R^2    variable $M/launch at the first and last period")
    best: tuple[float, float] | None = None
    for fixed in FIXED_POOLS_MUSD:
        variable = [cost_of(rows, p) - fixed / yearly_launches(rows, p) for p in periods]
        if min(variable) <= 0:
            lines.append(f"  {fixed:>6.1f}   (a variable cost at or below zero: this pool is too large)")
            continue
        slope, intercept, r2 = log_fit([mids[p] for p in periods], variable)
        progress = 2.0 ** slope
        sse = sum((cost_of(rows, p) - fixed / yearly_launches(rows, p) - math.exp(intercept) * mids[p] ** slope) ** 2 for p in periods)
        if best is None or sse < best[1]:
            best = (fixed, sse)
        lines.append(f"  {fixed:>6.1f}   {1.0 - progress:>7.1%}   {progress:>7.3f}  {r2:>6.3f}   {variable[0]:.2f} to {variable[-1]:.2f}")
    if best is not None:
        lines.append(f"  least squared error on the grid at F = {best[0]:.1f} (the grid's best, not a measured pool)")
    lines.append("")
    return lines


def main() -> None:
    rows = read_series()
    mids = mid_cumulative(rows)
    lines = [
        "M4: Electron's own learning rate from Rocket Lab's cost per launch (document 01's series, M1)",
        "cost per launch = F / n + V0 * N^b; learning = 1 - 2^b; N = cumulative launches at mid-period",
        f"check: cumulative at the end of 9M 2026 = {mids['end_9M_2026']:.0f} (101 at 2026-11-27 less four Q4 flights = 97)",
        "",
    ]
    lines += fit_block("A. Rocket Lab's cost per launch measure, FY2022 to FY2025 (full years)", rows, FULL_YEARS, rl_cost)
    lines += fit_block("B. Rocket Lab's cost per launch measure, FY2022 to 9M 2026", rows, WITH_2026, rl_cost)
    lines += fit_block("C. Segment cost of revenue per launch, FY2020 to 9M 2026 (cost line, other launch revenue's cost included)", rows, SEGMENT_SPAN, segment_cost)
    lines.append("Reading: F and the learning rate trade against each other; the series alone cannot fix both.")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
