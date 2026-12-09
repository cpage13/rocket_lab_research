"""Wright's law sensitivity for Electron's variable cost (illustrative).

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I wright_law_sensitivity_12_08.py
Writes wright_law_sensitivity_12_08.txt beside this script. Standard library only.
"""

import math
from pathlib import Path

# About 100 Electrons built by the end of 2026: 101 flown by 27 Nov 2026 (UTC)
# (Satnews 29 Nov 2026; Wikipedia "flown 101 times"), rounded down; vehicles
# built (test articles, inventory) are a few more and not published.
BASE_BUILT_END_2026 = 100
CADENCES_PER_YEAR = (100, 200, 400)
HORIZONS_YEARS = (5, 10)
LEARNING_RATES = (0.05, 0.10, 0.15, 0.20, 0.25)
# The earlier analysis's illustrative variable cost per launch (2026), with no
# source: never a verified value, used only to put dollars on the factors.
UNVERIFIED_VARIABLE_BASE_M = 3.2
# The earlier analysis's "rate doubling" reading starts from about 24 a year.
EARLIER_ANALYSIS_BASE_RATE = 24
EARLIER_ANALYSIS_RATES = (0.15, 0.20)
# Cost targets the earlier analysis names for the variable cost (Tier 3) and
# this document's hardware floor band ([ESTIMATE], section 3).
TARGETS_M = (1.5, 1.3, 1.0, 0.9)
HARDWARE_FLOOR_BAND_M = (1.0, 2.0)
# Past this many cumulative units a target is out of reach in any horizon
# the study considers (over two centuries at 400 a year).
UNITS_SHOWN_CAP = 100_000
OUTPUT_NAME = "wright_law_sensitivity_12_08.txt"


def doublings(cumulative: float, base: float) -> float:
    """Cumulative doublings from base to cumulative."""
    return math.log2(cumulative / base)


def factor(rate: float, n_doublings: float) -> float:
    """Unit-cost factor after n doublings at a learning rate (Wright, unit curve)."""
    return (1.0 - rate) ** n_doublings


def floor_mark(cost_m: float) -> str:
    """Where a pure-Wright cost sits against the hardware floor band."""
    low, high = HARDWARE_FLOOR_BAND_M
    if cost_m < low:
        return " <floor"
    if cost_m <= high:
        return " (band)"
    return ""


def build_report() -> list[str]:
    lines: list[str] = []
    add = lines.append
    add("Wright's law sensitivity for Electron's variable cost: ILLUSTRATIVE")
    add("Measurement of wave 1, seat 02, 2026-12-08. Wright's law, unit curve:")
    add("cost(N) = cost(base) * (1 - rate) ** log2(N / base).")
    add(f"Base: {BASE_BUILT_END_2026} Electrons built by the end of 2026 (101 flown by")
    add("27 Nov 2026 (UTC), Satnews and Wikipedia; rounded down). Dollar base, where used:")
    add(f"the earlier analysis's UNVERIFIED ${UNVERIFIED_VARIABLE_BASE_M}M variable cost per launch.")
    add("")
    add("1. Cumulative Electrons built and doublings from the base")
    add(f"{'cadence/yr':>10} {'years':>5} {'cumulative':>10} {'doublings':>9}")
    cases: list[tuple[int, int, float]] = []
    for cadence in CADENCES_PER_YEAR:
        for years in HORIZONS_YEARS:
            cumulative = BASE_BUILT_END_2026 + cadence * years
            n = doublings(cumulative, BASE_BUILT_END_2026)
            cases.append((cadence, years, n))
            add(f"{cadence:>10} {years:>5} {cumulative:>10} {n:>9.2f}")
    add("")
    add("2. Variable-cost factor (cost of the last unit over today's), by learning rate a doubling")
    header = "".join(f"{f'{int(r * 100)}%':>8}" for r in LEARNING_RATES)
    add(f"{'cadence/yr':>10} {'years':>5}{header}")
    for cadence, years, n in cases:
        cells = "".join(f"{factor(r, n):>8.3f}" for r in LEARNING_RATES)
        add(f"{cadence:>10} {years:>5}{cells}")
    add("")
    add(f"3. In dollars on the UNVERIFIED ${UNVERIFIED_VARIABLE_BASE_M}M base ($M a launch, variable only)")
    low, high = HARDWARE_FLOOR_BAND_M
    add(f"   '<floor' = below ${low}M, under the low end of the hardware floor band")
    add(f"   [ESTIMATE, section 3], where pure Wright cannot go; '(band)' = within ${low}M to ${high}M.")
    add(f"{'cadence/yr':>10} {'years':>5}" + "".join(f"{f'{int(r * 100)}%':>14}" for r in LEARNING_RATES))
    for cadence, years, n in cases:
        cells = ""
        for r in LEARNING_RATES:
            cost = UNVERIFIED_VARIABLE_BASE_M * factor(r, n)
            cells += f"{f'{cost:.2f}{floor_mark(cost)}':>14}"
        add(f"{cadence:>10} {years:>5}{cells}")
    add("")
    add("4. Cumulative units (and years at 400 a year from the end of 2026) to reach a")
    add(f"   target from the UNVERIFIED ${UNVERIFIED_VARIABLE_BASE_M}M, by learning rate")
    add(f"   (a cell past {UNITS_SHOWN_CAP:,} units reads 'never': centuries at 400 a year)")
    add(f"{'target $M':>9} " + "".join(f"{f'{int(r * 100)}%':>20}" for r in LEARNING_RATES))
    for target in TARGETS_M:
        cells = ""
        for r in LEARNING_RATES:
            n_needed = math.log(target / UNVERIFIED_VARIABLE_BASE_M) / math.log(1.0 - r)
            units = BASE_BUILT_END_2026 * 2.0**n_needed
            years_at_400 = (units - BASE_BUILT_END_2026) / 400.0
            cell = "never" if units > UNITS_SHOWN_CAP else f"{units:,.0f} ({years_at_400:,.1f} y)"
            cells += f"{cell:>20}"
        add(f"{target:>9.1f} {cells}")
    add("")
    add("5. The earlier analysis's own reading: 15 to 20% a doubling of the ANNUAL RATE")
    add(f"   from {EARLIER_ANALYSIS_BASE_RATE} a year (a rate effect, not Wright's cumulative law), on the")
    add(f"   UNVERIFIED ${UNVERIFIED_VARIABLE_BASE_M}M. It states Tier 2 (100/yr) $2.1M to $2.3M and")
    add("   Tier 3 (200 to 400/yr) $0.9M to $1.3M variable.")
    add(f"{'rate/yr':>8} {'rate doublings':>14}" + "".join(f"{f'{int(r * 100)}%':>10}" for r in EARLIER_ANALYSIS_RATES))
    for cadence in CADENCES_PER_YEAR:
        n = doublings(cadence, EARLIER_ANALYSIS_BASE_RATE)
        cells = "".join(f"{UNVERIFIED_VARIABLE_BASE_M * factor(r, n):>10.2f}" for r in EARLIER_ANALYSIS_RATES)
        add(f"{cadence:>8} {n:>14.2f}{cells}")
    add("   Reading: Tier 2 follows from its own rates; Tier 3's $1.3M top is reached only")
    add("   at 20% and 400 a year, and its $0.9M low end follows from neither rate.")
    add("")
    add("All values illustrative: the learning rates are analogues (section 1), the")
    add("dollar base is unverified, and the floor band is an estimate.")
    return lines


def main() -> None:
    out_path = Path(__file__).resolve().parent / OUTPUT_NAME
    out_path.write_text("\n".join(build_report()) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
