"""Electron's launch series: per-launch values, closure checks and cumulative launches.

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I electron_launch_series_12_08.py
Reads electron_launch_series_12_08.csv beside this file and writes
electron_launch_series_12_08.txt beside it. Money in the CSV is in thousands
of US dollars (the filings' unit); Rocket Lab's own per-launch measures are
in millions, rounded by Rocket Lab to one decimal.
"""

from __future__ import annotations

import csv
import logging
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Optional

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "electron_launch_series_12_08.csv"
TXT_PATH = HERE / "electron_launch_series_12_08.txt"

THOUSANDS_PER_MILLION = 1000.0
# Rocket Lab rounds each per-launch measure to $0.1M, so a reported value is
# within half a step of the true one; a weighted average of rounded quarters
# can differ from the rounded half-year or nine-month figure by two half steps.
MEASURE_HALF_STEP_M = 0.05
MEASURE_TOLERANCE_M = 2 * MEASURE_HALF_STEP_M + 1e-9
# The MD&A states segment totals to $0.1M; a half step plus float slack.
TEXT_TOLERANCE_M = 0.05 + 1e-9

# Launches at the end of 2025, every Electron flight counted, HASTE included:
# the FY2025 10-K's 75 successful launches plus the four failures (flights 1,
# 13, 20 and 41 in the launch log); the 80th flight flew on 2026-01-22.
CUMULATIVE_AT_END_2025 = 79
FAILURES_TO_DATE = 4
# Successful launches through a date, as the filings state them (HASTE included).
FILING_SUCCESS_ANCHORS = {
    "2024-12-31": 54,  # FY2024 10-K
    "2025-12-31": 75,  # FY2025 10-K
    "2026-03-31": 81,  # Q1 2026 10-Q
    "2026-06-30": 87,  # Q2 2026 10-Q
}
# The last flight number in each 2026 quarter and the latest, from the launch log.
FLIGHT_NUMBER_ANCHORS = {
    "2026-03-31": 85,  # flight 85, 2026-03-28
    "2026-06-30": 91,  # flight 91, 2026-06-26
    "2026-09-30": 97,  # flight 97, 2026-09-26
}
LATEST_FLIGHT = ("2026-11-27", 101)
HASTE_FLIGHTS_TO_DATE = 9  # the launch log: HASTE "successfully launched nine times"


class SeriesError(Exception):
    """The CSV is missing a row or a field the series needs."""


@dataclass(frozen=True)
class Period:
    label: str
    kind: str
    end_date: str
    revenue_k: Optional[float]
    cost_k: Optional[float]
    gross_profit_k: Optional[float]
    launches: Optional[int]
    haste: Optional[int]
    built_approx: Optional[int]
    rl_rev_m: Optional[float]
    rl_cost_m: Optional[float]
    rev_text_m: Optional[float]
    cost_text_m: Optional[float]
    derived: str


@dataclass(frozen=True)
class Check:
    name: str
    expected: float
    found: float
    tolerance: float

    @property
    def passed(self) -> bool:
        return abs(self.expected - self.found) <= self.tolerance


def _num(text: str) -> Optional[float]:
    text = text.strip()
    return float(text) if text else None


def _int(text: str) -> Optional[int]:
    text = text.strip()
    return int(text) if text else None


def load_periods(csv_path: Path) -> dict[str, Period]:
    """Read the CSV into periods keyed by label; blanks stay None, never zero."""
    try:
        with csv_path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
    except OSError as error:
        raise SeriesError(f"cannot read {csv_path}: {error}") from error
    periods: dict[str, Period] = {}
    for row in rows:
        period = Period(
            label=row["period"],
            kind=row["kind"],
            end_date=row["end_date"],
            revenue_k=_num(row["ls_revenue_k"]),
            cost_k=_num(row["ls_cost_k"]),
            gross_profit_k=_num(row["ls_gross_profit_k"]),
            launches=_int(row["launches"]),
            haste=_int(row["haste"]),
            built_approx=_int(row["built_approx"]),
            rl_rev_m=_num(row["rl_rev_per_launch_m"]),
            rl_cost_m=_num(row["rl_cost_per_launch_m"]),
            rev_text_m=_num(row["rev_text_m"]),
            cost_text_m=_num(row["cost_text_m"]),
            derived="",
        )
        periods[period.label] = period
    return periods


def _need(periods: dict[str, Period], label: str) -> Period:
    if label not in periods:
        raise SeriesError(f"the CSV has no row {label}")
    return periods[label]


def _value(value: Optional[float], label: str, field: str) -> float:
    if value is None:
        raise SeriesError(f"{label} has no {field}")
    return value


def complete_from_revenue_and_profit(period: Period) -> Period:
    """Fill cost from revenue less gross profit, or gross profit from revenue less cost."""
    if period.cost_k is None and period.revenue_k is not None and period.gross_profit_k is not None:
        return replace(
            period,
            cost_k=period.revenue_k - period.gross_profit_k,
            derived="cost = revenue - gross profit",
        )
    if period.gross_profit_k is None and period.revenue_k is not None and period.cost_k is not None:
        return replace(period, gross_profit_k=period.revenue_k - period.cost_k)
    return period


def derive_second_quarter(periods: dict[str, Period], year: str) -> None:
    """Q2 cost is the nine months less Q1 less Q3; the half year is Q1 plus Q2."""
    q1 = _need(periods, f"Q1_{year}")
    q2 = _need(periods, f"Q2_{year}")
    q3 = _need(periods, f"Q3_{year}")
    nine = _need(periods, f"9M_{year}")
    half = _need(periods, f"H1_{year}")
    q2_cost = (
        _value(nine.cost_k, nine.label, "cost")
        - _value(q1.cost_k, q1.label, "cost")
        - _value(q3.cost_k, q3.label, "cost")
    )
    q2_revenue = _value(q2.revenue_k, q2.label, "revenue")
    periods[q2.label] = replace(
        q2,
        cost_k=q2_cost,
        gross_profit_k=q2_revenue - q2_cost,
        derived="cost = 9M - Q1 - Q3",
    )
    half_cost = _value(q1.cost_k, q1.label, "cost") + q2_cost
    half_revenue = _value(half.revenue_k, half.label, "revenue")
    periods[half.label] = replace(
        half,
        cost_k=half_cost,
        gross_profit_k=half_revenue - half_cost,
        derived="cost = Q1 + Q2",
    )


def derive_fourth_quarter(periods: dict[str, Period], year: str) -> Period:
    """Q4 is the full year less the nine months, for the segment totals and launches."""
    full = _need(periods, f"FY{year}")
    nine = _need(periods, f"9M_{year}")
    revenue = _value(full.revenue_k, full.label, "revenue") - _value(nine.revenue_k, nine.label, "revenue")
    cost = _value(full.cost_k, full.label, "cost") - _value(nine.cost_k, nine.label, "cost")
    launches = (full.launches or 0) - (nine.launches or 0)
    if full.launches is None or nine.launches is None:
        raise SeriesError(f"FY{year} or 9M_{year} lacks a launch count")
    return Period(
        label=f"Q4_{year}",
        kind="Q",
        end_date=full.end_date,
        revenue_k=revenue,
        cost_k=cost,
        gross_profit_k=revenue - cost,
        launches=launches,
        haste=None,
        built_approx=None,
        rl_rev_m=None,
        rl_cost_m=None,
        rev_text_m=None,
        cost_text_m=None,
        derived="FY - 9M",
    )


def implied_fourth_quarter_measure(
    full_value: float, full_launches: int, nine_value: float, nine_launches: int
) -> tuple[float, float, float]:
    """The Q4 per-launch measure the full year and nine months imply, with its rounding bounds."""
    q4_launches = full_launches - nine_launches
    central = (full_value * full_launches - nine_value * nine_launches) / q4_launches
    low = (
        (full_value - MEASURE_HALF_STEP_M) * full_launches
        - (nine_value + MEASURE_HALF_STEP_M) * nine_launches
    ) / q4_launches
    high = (
        (full_value + MEASURE_HALF_STEP_M) * full_launches
        - (nine_value - MEASURE_HALF_STEP_M) * nine_launches
    ) / q4_launches
    return central, low, high


def closure_checks(periods: dict[str, Period]) -> list[Check]:
    checks: list[Check] = []
    for year in ("2025", "2026"):
        q1, q2, q3 = (periods[f"Q{n}_{year}"] for n in (1, 2, 3))
        nine, half = periods[f"9M_{year}"], periods[f"H1_{year}"]
        quarters = (q1, q2, q3)
        checks.append(
            Check(
                f"{year} revenue: Q1 + Q2 + Q3 = 9M ($K)",
                _value(nine.revenue_k, nine.label, "revenue"),
                sum(_value(p.revenue_k, p.label, "revenue") for p in quarters),
                0.5,
            )
        )
        checks.append(
            Check(
                f"{year} revenue: Q1 + Q2 = H1 ($K)",
                _value(half.revenue_k, half.label, "revenue"),
                _value(q1.revenue_k, q1.label, "revenue") + _value(q2.revenue_k, q2.label, "revenue"),
                0.5,
            )
        )
        checks.append(
            Check(
                f"{year} launches: Q1 + Q2 + Q3 = 9M",
                float(nine.launches or 0),
                float(sum(p.launches or 0 for p in quarters)),
                0.0,
            )
        )
        checks.append(
            Check(
                f"{year} launches: Q1 + Q2 = H1",
                float(half.launches or 0),
                float((q1.launches or 0) + (q2.launches or 0)),
                0.0,
            )
        )
        haste_parts = [p.haste for p in quarters]
        if nine.haste is not None and half.haste is not None and all(h is not None for h in haste_parts):
            checks.append(
                Check(
                    f"{year} HASTE: Q1 + Q2 + Q3 = 9M",
                    float(nine.haste),
                    float(sum(h or 0 for h in haste_parts)),
                    0.0,
                )
            )
            checks.append(
                Check(
                    f"{year} HASTE: Q1 + Q2 = H1",
                    float(half.haste),
                    float((q1.haste or 0) + (q2.haste or 0)),
                    0.0,
                )
            )
        for metric, field in (("revenue", "rl_rev_m"), ("cost", "rl_cost_m")):
            for whole, parts in ((half, (q1, q2)), (nine, quarters)):
                weighted = sum(
                    _value(getattr(p, field), p.label, field) * (p.launches or 0) for p in parts
                ) / sum(p.launches or 0 for p in parts)
                checks.append(
                    Check(
                        f"{year} RL {metric} per launch: launch-weighted quarters = {whole.label} ($M)",
                        _value(getattr(whole, field), whole.label, field),
                        weighted,
                        MEASURE_TOLERANCE_M,
                    )
                )
    for period in periods.values():
        if period.rev_text_m is not None and period.revenue_k is not None:
            checks.append(
                Check(
                    f"{period.label} revenue: table = MD&A text ($M)",
                    period.rev_text_m,
                    period.revenue_k / THOUSANDS_PER_MILLION,
                    TEXT_TOLERANCE_M,
                )
            )
        if period.cost_text_m is not None and period.cost_k is not None:
            checks.append(
                Check(
                    f"{period.label} cost of revenues: derived = MD&A text ($M)",
                    period.cost_text_m,
                    period.cost_k / THOUSANDS_PER_MILLION,
                    TEXT_TOLERANCE_M,
                )
            )
    return checks


def cumulative_launches(periods: dict[str, Period]) -> list[tuple[str, int]]:
    """Launches flown by each period's end, back from the end-2025 anchor and forward through 2026."""
    full_years = sorted(
        (p for p in periods.values() if p.kind == "FY"), key=lambda p: p.end_date
    )
    ends: dict[str, int] = {"2025-12-31": CUMULATIVE_AT_END_2025}
    running = CUMULATIVE_AT_END_2025
    for period in reversed(full_years):
        if period.launches is None:
            raise SeriesError(f"{period.label} lacks a launch count")
        running -= period.launches
        ends[f"{int(period.end_date[:4]) - 1}-12-31"] = running
    running = CUMULATIVE_AT_END_2025
    for label in ("Q1_2026", "Q2_2026", "Q3_2026"):
        period = _need(periods, label)
        running += period.launches or 0
        ends[period.end_date] = running
    return sorted(ends.items())


def _m(value_k: Optional[float]) -> str:
    return "" if value_k is None else f"{value_k / THOUSANDS_PER_MILLION:.3f}"


def _r(value: Optional[float], digits: int = 2) -> str:
    return "" if value is None else f"{value:.{digits}f}"


def render(periods: dict[str, Period], q4: Period) -> str:
    order = [
        "FY2020", "FY2021", "FY2022", "FY2023", "FY2024", "FY2025",
        "Q1_2025", "Q2_2025", "H1_2025", "Q3_2025", "9M_2025", "Q4_2025",
        "Q1_2026", "Q2_2026", "H1_2026", "Q3_2026", "9M_2026",
    ]
    table = dict(periods)
    table[q4.label] = q4
    lines: list[str] = []
    lines.append("Electron launch series, Launch Services segment (Rocket Lab filings), $M")
    lines.append("Overlapping rows: FY, H1, 9M and Q rows overlap; never sum across them.")
    lines.append("")
    header = (
        f"{'period':<9}{'revenue':>10}{'cost':>10}{'profit':>10}{'GP/rev%':>9}"
        f"{'launch':>8}{'HASTE':>7}{'built':>7}  derived"
    )
    lines.append(header)
    for label in order:
        p = table[label]
        share = (
            ""
            if p.revenue_k in (None, 0) or p.gross_profit_k is None
            else f"{100 * p.gross_profit_k / p.revenue_k:.1f}"
        )
        lines.append(
            f"{p.label:<9}{_m(p.revenue_k):>10}{_m(p.cost_k):>10}{_m(p.gross_profit_k):>10}"
            f"{share:>9}{'' if p.launches is None else p.launches:>8}"
            f"{'' if p.haste is None else p.haste:>7}"
            f"{'' if p.built_approx is None else p.built_approx:>7}  {p.derived}"
        )
    lines.append("")
    lines.append("Per launch, $M: (b) segment total / launches [DERIVED] beside (a) Rocket Lab's measures")
    lines.append(
        f"{'period':<9}{'rev/l (b)':>10}{'cost/l (b)':>11}{'RL rev (a)':>11}{'RL cost (a)':>12}"
        f"{'rev gap':>9}{'cost gap':>10}"
    )
    for label in order:
        p = table[label]
        if not p.launches:
            continue
        rev_b = None if p.revenue_k is None else p.revenue_k / THOUSANDS_PER_MILLION / p.launches
        cost_b = None if p.cost_k is None else p.cost_k / THOUSANDS_PER_MILLION / p.launches
        rev_gap = (
            None
            if p.revenue_k is None or p.rl_rev_m is None
            else p.revenue_k / THOUSANDS_PER_MILLION - p.rl_rev_m * p.launches
        )
        cost_gap = (
            None
            if p.cost_k is None or p.rl_cost_m is None
            else p.cost_k / THOUSANDS_PER_MILLION - p.rl_cost_m * p.launches
        )
        lines.append(
            f"{p.label:<9}{_r(rev_b):>10}{_r(cost_b):>11}{_r(p.rl_rev_m, 1):>11}"
            f"{_r(p.rl_cost_m, 1):>12}{_r(rev_gap, 1):>9}{_r(cost_gap, 1):>10}"
        )
    lines.append("Gap = segment total less measure x launches ($M): what the segment books")
    lines.append("outside the launches flown (over-time HASTE, study and other launch revenue and cost).")
    lines.append("")
    full, nine = periods["FY2025"], periods["9M_2025"]
    for metric, field in (("revenue", "rl_rev_m"), ("cost", "rl_cost_m")):
        central, low, high = implied_fourth_quarter_measure(
            _value(getattr(full, field), full.label, field),
            full.launches or 0,
            _value(getattr(nine, field), nine.label, field),
            nine.launches or 0,
        )
        lines.append(
            f"Implied Q4 2025 RL {metric} per launch: {central:.2f} (rounding bounds {low:.2f} to {high:.2f})"
        )
    lines.append("")
    lines.append("Cumulative Electron launches flown at each period's end (all flights, HASTE included)")
    cumulative = cumulative_launches(periods)
    for end, count in cumulative:
        flight = FLIGHT_NUMBER_ANCHORS.get(end)
        success = FILING_SUCCESS_ANCHORS.get(end)
        notes = []
        if success is not None:
            notes.append(f"filing successes {success} + failures {FAILURES_TO_DATE} = {success + FAILURES_TO_DATE}")
        if flight is not None:
            notes.append(f"launch log's last flight in the quarter: {flight}")
        lines.append(f"  {end}: {count:>3}   {'; '.join(notes)}")
    latest_date, latest_flight = LATEST_FLIGHT
    end_q3 = dict(cumulative)["2026-09-30"]
    lines.append(
        f"  {latest_date}: {latest_flight:>3}   launch log; 2026 to date {latest_flight - CUMULATIVE_AT_END_2025}"
        f" flights, {latest_flight - end_q3} since 2026-09-30"
    )
    haste_known = sum(p.haste or 0 for p in periods.values() if p.kind == "FY")
    lines.append(
        f"  HASTE: {haste_known} flown 2023 to 2025 (FY rows); the launch log's {HASTE_FLIGHTS_TO_DATE} to date"
        f" leaves {HASTE_FLIGHTS_TO_DATE - haste_known} in 2026"
    )
    lines.append("")
    lines.append("Checks")
    checks = closure_checks(periods)
    checks.append(
        Check(
            "HASTE: 2023 to 2025 plus 2026 to 2026-09-30 = the launch log's total (none flew after)",
            float(HASTE_FLIGHTS_TO_DATE),
            float(haste_known + (periods["9M_2026"].haste or 0)),
            0.0,
        )
    )
    for end, count in cumulative:
        if end in FILING_SUCCESS_ANCHORS:
            checks.append(
                Check(
                    f"cumulative at {end} = filing successes + failures",
                    float(FILING_SUCCESS_ANCHORS[end] + FAILURES_TO_DATE),
                    float(count),
                    0.0,
                )
            )
        if end in FLIGHT_NUMBER_ANCHORS:
            checks.append(
                Check(
                    f"cumulative at {end} = launch log flight number",
                    float(FLIGHT_NUMBER_ANCHORS[end]),
                    float(count),
                    0.0,
                )
            )
    for check in checks:
        status = "ok  " if check.passed else "FAIL"
        lines.append(
            f"  {status} {check.name}: expected {check.expected:.3f}, found {check.found:.3f}"
        )
    failed = sum(not c.passed for c in checks)
    lines.append(f"{len(checks)} checks, {failed} failed")
    return "\n".join(lines) + "\n"


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        periods = load_periods(CSV_PATH)
        periods = {label: complete_from_revenue_and_profit(p) for label, p in periods.items()}
        for year in ("2025", "2026"):
            derive_second_quarter(periods, year)
        q4 = derive_fourth_quarter(periods, "2025")
        text = render(periods, q4)
    except SeriesError as error:
        logging.error("%s", error)
        return 1
    try:
        TXT_PATH.write_text(text, encoding="utf-8")
    except OSError as error:
        logging.error("cannot write %s: %s", TXT_PATH, error)
        return 1
    logging.info("wrote %s", TXT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
