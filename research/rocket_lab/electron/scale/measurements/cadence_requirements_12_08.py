"""What 100, 200 and 400 Electron launches a year take: licences, pads, sites, lines, engines.

Topic 08 of the Electron-at-scale study (wave 2). Every input is named with its
source and tag; the arithmetic is shown in the output. Run from anywhere:

    PYTHONDONTWRITEBYTECODE=1 python3 -I cadence_requirements_12_08.py

It writes cadence_requirements_12_08.txt beside itself and fails loudly if a
check does not hold.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

OUT = Path(__file__).with_name("cadence_requirements_12_08.txt")

CADENCES = (100, 200, 400)

# --- Inputs: licences ------------------------------------------------------
# LC-1, Mahia: consents permit up to 120 launches a year [FACT]: the Mahia lease
# deed, cl. 9.3 (SEC exhibit 10.14, 2021); FY2024 and FY2025 10-Ks, Item 1.
LC1_ALLOWANCE = 120
# LC-2, Wallops: "currently licensed to launch 8 missions per year" [FACT-SS]:
# FY2025 10-K, Item 1 (9 in the FY2024 10-K; 12 in the 2018 plan, PUG v6.5).
LC2_ALLOWANCE_NOW = 8
LC2_ALLOWANCE_FY2024 = 9
LC2_ALLOWANCE_PLAN = 12
# Wallops site-wide liquid-fuelled launches a year, NASA via TechCrunch 2024 [FACT-SS].
WALLOPS_LIQUID_SITE_WIDE = 6
# Kodiak (PSCA) site-wide, shared: 9 a year approved, 36 requested [FACT]:
# Juneau Empire 2019-02-27; New Space Economy 2026-10-29.
KODIAK_ALLOWANCE = 9
KODIAK_REQUESTED = 36
# Lint 1's sums, for the comparison (lint 1, 1.25).
LINT1_TODAY, LINT1_LC4, LINT1_KODIAK36 = 132, 141, 168

# --- Inputs: pads -------------------------------------------------------------
# LC-1 orbital launches 2025 to 2026 by pad, UTC, from Wikipedia's "List of
# Electron launches" (fetched 2026-12-08) [FACT-SS]; HASTE flights are in a
# separate table and not listed here.
LAUNCHES: tuple[tuple[str, str], ...] = (
    ("2025-02-08 20:43", "LC-1A"),
    ("2025-02-18 23:17", "LC-1B"),
    ("2025-03-15 00:00", "LC-1B"),
    ("2025-03-18 01:31", "LC-1A"),
    ("2025-03-26 15:30", "LC-1B"),
    ("2025-05-17 08:17", "LC-1A"),
    ("2025-06-02 23:57", "LC-1B"),
    ("2025-06-11 15:31", "LC-1A"),
    ("2025-06-26 17:28", "LC-1A"),
    ("2025-06-28 07:08", "LC-1B"),
    ("2025-08-05 04:10", "LC-1B"),
    ("2025-08-23 22:42", "LC-1A"),
    ("2025-10-14 16:33", "LC-1A"),
    ("2025-11-05 19:51", "LC-1B"),
    ("2025-11-20 12:43", "LC-1A"),
    ("2025-12-14 03:09", "LC-1B"),
    ("2025-12-18 05:03", "LC-2"),
    ("2025-12-21 06:36", "LC-1B"),
    ("2026-01-22 10:52", "LC-1A"),
    ("2026-01-30 01:21", "LC-1A"),
    ("2026-03-05 23:53", "LC-1A"),
    ("2026-03-20 18:10", "LC-1B"),
    ("2026-03-28 09:14", "LC-1A"),
    ("2026-04-23 03:09", "LC-1A"),
    ("2026-05-22 09:33", "LC-1B"),
    ("2026-06-19 10:19", "LC-1A"),
    ("2026-06-26 17:43", "LC-1B"),
    ("2026-08-06 09:18", "LC-1A"),
    ("2026-08-20 13:04", "LC-1B"),
    ("2026-09-02 12:01", "LC-1B"),
    ("2026-09-11 03:28", "LC-1A"),
    ("2026-09-19 03:22", "LC-1B"),
    ("2026-09-26 00:39", "LC-1B"),
    ("2026-10-23 07:11", "LC-1A"),
    ("2026-11-02 16:41", "LC-1A"),
    ("2026-11-14 05:30", "LC-1A"),
    ("2026-11-27 00:15", "LC-1B"),
)
# A pad's yearly capacity planned in wave 1: 50 to 60 (document 03 § 2.5) [ESTIMATE].
PAD_RATE_LOW, PAD_RATE_HIGH = 50, 60
# Electron pads once LC-4's two are built: LC-1A, LC-1B, LC-2, LC-4 x2 [FACT, 03 § 2.5].
PADS_WITH_LC4 = 5
# Allowances a new site might hold, for the count of sites: Kodiak's 36 asked,
# Wallops' 52 proposed site-wide, Mahia's 120 [FACT each as a figure; which a
# new site would get is UNKNOWN].
NEW_SITE_ALLOWANCES = (36, 52, 120)

# --- Inputs: New Zealand's debris rule ----------------------------------------
# Launches that may drop debris in the EEZ without a marine consent: 100 since
# 2016, raised to 1,000 in February 2026, a running total [FACT]: DLA Piper
# 2026-02-27; National 2026-02-12; RNZ 2026-02-12.
NZ_DEBRIS_CAP = 1_000
# Counted against it by the end of 2026 [ESTIMATE]: the old cap of 100 "was
# expected to be reached this year" (2026); LC-1 had flown 88 by 2026-11-27.
NZ_COUNTED_END_2026 = 100
NZ_RATES = (20, 52, 120)
# A marine consent for each launch past the cap: NZD 180,000 to 630,000, up to
# 9 months (DLA Piper) [FACT-SS].
NZ_CONSENT_NZD = (180_000, 630_000)

# --- Inputs: Mahia's land ----------------------------------------------------
# Launch fee NZ$55,000 plus GST per successful lift-off, up 2% every lease year;
# lease years from 2015-12-02; annual rent NZ$50,000 plus GST [FACT-SS]: the
# Mahia lease deed (SEC exhibit 10.14), cl. 1.3, 1.5, 9.8.
MAHIA_FEE_BASE_NZD = 55_000
MAHIA_FEE_STEP = 0.02
MAHIA_RENT_NZD = 50_000
LEASE_YEAR_LATE_2026 = 11  # 2025-12-02 to 2026-12-01 [DERIVED]

# --- Inputs: the factory ---------------------------------------------------------
# Electron vehicles built [FACT-SS]: about 14 (2024), 24 (2025); about 17 in the
# nine months to 2026-09-30 (Q3 2026 10-Q); about 11 in H1 2026 (Q2 2026 10-Q,
# document 01 Key figures).
BUILT_2024, BUILT_2025, BUILT_9M_2026, BUILT_H1_2026 = 14, 24, 17, 11
# Stated pace: one every 8 working days (Q3 2026 call); every 11 to 13 days
# (Q4 2025 call) [FACT-SS each].
WORK_DAYS_PER_ROCKET = 8
CAL_DAYS_PER_ROCKET = (11, 13)
# The line's design rate: an Electron every week, 52 a year (2018 opening;
# CEO, Q1 2026 call) [FACT].
LINE_RATE = 52

# --- Inputs: engines and composites -----------------------------------------------
ENGINES_PER_ROCKET = 10  # nine first stage, one second [FACT]
# Machine-days of printing per engine's primary parts [ESTIMATE, a bracket]:
# the parts print in about 24 hours (VoxelMatters 2026-05-16); how many
# machines one engine's set occupies is not published, so 1 to 7 machine-days.
MACHINE_DAYS_PER_ENGINE = (1, 7)
MACHINE_UPTIME = 0.75  # [ESTIMATE] share of the year a machine prints
# Rosie: all composite parts of an Electron in about 12 hours [FACT] (manufacturing study § 1.2).
ROSIE_HOURS_PER_ROCKET = 12
# Electron dry mass about 1,000 to 1,500 kg [ESTIMATE] (document 02 § 3.1);
# world carbon fiber demand 126,500 t in 2024 [FACT-SS] (Composites United).
DRY_MASS_KG_HIGH = 1_500
WORLD_CF_DEMAND_T_2024 = 126_500

# --- Inputs: one site's running cost (a bracket) --------------------------------------
# Standing crew: 30 planned at LC-2 (Virginia Business 2018) to about 40 at LC-1
# (more than 25 in 2019 plus 15 for Pad B, Hawke's Bay Today 2019-12-18) [FACT-SS].
CREW = (30, 40)
# Pay in the mid-$80,000s (LC-2 plan) to a loaded $200,000 a person
# (research/rocket_lab/neutron/launch_cost_economics.md § 4.2) [FACT-SS; ESTIMATE].
COST_PER_PERSON = (85_000, 200_000)
# A site's capital: $10M to $20M (a pad at an existing complex to LC-2's $20M
# complex; documents 03 § 2.4 and this topic's launch site assets) [ESTIMATE],
# written off over 10 to 20 years [ESTIMATE].
SITE_CAPITAL = (10e6, 20e6)
SITE_LIFE_YEARS = (10, 20)

# --- Inputs: launch site assets, gross, $ thousands [FACT-SS, filings' PP&E notes] ---
LAUNCH_SITE_ASSETS = (
    ("2021-12-31", 9_611),
    ("2022-12-31", 12_822),
    ("2023-12-31", 14_193),
    ("2024-12-31", 20_726),
    ("2025-12-31", 25_330),
    ("2026-09-30", 26_917),
)
# The whole company's gross PP&E and its machinery class at 2021-12-31, $ thousands
# [FACT-SS: FY2022 10-K, R69].
PPE_GROSS_2021, MACHINERY_GROSS_2021, BUILDINGS_GROSS_2021 = 87_530, 24_848, 25_075


@dataclass(frozen=True)
class Gap:
    pad: str
    start: datetime
    end: datetime

    @property
    def days(self) -> float:
        return (self.end - self.start).total_seconds() / 86_400


def same_pad_gaps() -> list[Gap]:
    last: dict[str, datetime] = {}
    gaps: list[Gap] = []
    for stamp, pad in LAUNCHES:
        when = datetime.strptime(stamp, "%Y-%m-%d %H:%M")
        if pad in last:
            gaps.append(Gap(pad, last[pad], when))
        last[pad] = when
    return gaps


def any_pad_gap_min() -> Gap:
    times = [datetime.strptime(s, "%Y-%m-%d %H:%M") for s, p in LAUNCHES if p.startswith("LC-1")]
    pairs = [Gap("LC-1 (either pad)", a, b) for a, b in zip(times, times[1:])]
    return min(pairs, key=lambda g: g.days)


def main() -> None:
    lines: list[str] = []
    out = lines.append
    checks: list[tuple[str, bool]] = []

    out("Cadence requirements: what 100, 200 and 400 Electron launches a year take")
    out("Topic 08, wave 2. Inputs, sources and tags are named in the script.")
    out("")

    out("1. The licensed ceiling at Electron's sites (launches a year, upper bounds)")
    today = LC1_ALLOWANCE + LC2_ALLOWANCE_NOW
    with_lc4 = today + KODIAK_ALLOWANCE
    with_k36 = LC1_ALLOWANCE + LC2_ALLOWANCE_NOW + KODIAK_REQUESTED
    liquid_read = LC1_ALLOWANCE + min(LC2_ALLOWANCE_NOW, WALLOPS_LIQUID_SITE_WIDE)
    out(f"   today: LC-1 {LC1_ALLOWANCE} + LC-2 {LC2_ALLOWANCE_NOW} = {today} (lint 1: {LINT1_TODAY})")
    out(f"   once LC-4 flies: {today} + Kodiak {KODIAK_ALLOWANCE} (site-wide, shared) = {with_lc4} (lint 1: {LINT1_LC4})")
    out(f"   if Kodiak's {KODIAK_REQUESTED} is approved: {LC1_ALLOWANCE} + {LC2_ALLOWANCE_NOW} + {KODIAK_REQUESTED} = {with_k36} (lint 1: {LINT1_KODIAK36})")
    out(f"   if Wallops' {WALLOPS_LIQUID_SITE_WIDE} liquid-fuelled launches bound LC-2: {liquid_read} today, {liquid_read + KODIAK_ALLOWANCE} once LC-4 flies")
    out(f"   LC-2's licensed count by filing: plan {LC2_ALLOWANCE_PLAN}, FY2024 10-K {LC2_ALLOWANCE_FY2024}, FY2025 10-K {LC2_ALLOWANCE_NOW}")
    out(f"   Mahia's share of today's ceiling: {LC1_ALLOWANCE / today:.1%}")
    checks.append(("ceiling today below lint 1's 132", today < LINT1_TODAY))
    checks.append(("ceiling with LC-4 is 137", with_lc4 == 137))
    out("")

    out("2. The same-pad interval flown (LC-1 orbital launches, 2025 to 2026, UTC)")
    gaps = same_pad_gaps()
    for pad in ("LC-1A", "LC-1B"):
        pad_gaps = sorted((g for g in gaps if g.pad == pad), key=lambda g: g.days)
        best = pad_gaps[0]
        out(f"   {pad}: shortest {best.days:.2f} days ({best.start:%Y-%m-%d %H:%M} to {best.end:%Y-%m-%d %H:%M}); "
            f"{len(pad_gaps)} intervals; median {sorted(g.days for g in pad_gaps)[len(pad_gaps) // 2]:.1f} days")
    shortest = min((g for g in gaps if g.pad.startswith("LC-1")), key=lambda g: g.days)
    per_pad_year = 365 / shortest.days
    out(f"   shortest same-pad interval: {shortest.pad}, {shortest.days:.2f} days "
        f"({(shortest.end - shortest.start)}) -> 365 / {shortest.days:.2f} = {per_pad_year:.1f} launches a pad a year")
    either = any_pad_gap_min()
    out(f"   shortest interval at LC-1, either pad: {either.end - either.start} ({either.start:%Y-%m-%d} to {either.end:%Y-%m-%d})")
    lc1_2026 = sum(1 for s, p in LAUNCHES if s.startswith("2026") and p.startswith("LC-1"))
    lc1_2025 = sum(1 for s, p in LAUNCHES if s.startswith("2025") and p.startswith("LC-1"))
    out(f"   LC-1 orbital launches: 2025 {lc1_2025}; 2026 to 2026-11-27 {lc1_2026}")
    checks.append(("LC-1's 2026 count matches Orbital Radar's 19", lc1_2026 == 19))
    checks.append(("the shortest same-pad interval is under 7 days", shortest.days < 7))
    out("")

    out("3. Pads and sites for each cadence")
    for c in CADENCES:
        pads_lo = math.ceil(c / PAD_RATE_HIGH)
        pads_hi = math.ceil(c / PAD_RATE_LOW)
        pads_flown = math.ceil(c / per_pad_year)
        beyond = c - with_lc4
        site_counts = ", ".join(
            f"{math.ceil(max(beyond, 0) / a)} at {a}" for a in NEW_SITE_ALLOWANCES
        )
        pads_text = f"{pads_lo}" if pads_lo == pads_hi else f"{pads_lo} to {pads_hi}"
        out(f"   {c} a year: pads {pads_text} at {PAD_RATE_LOW} to {PAD_RATE_HIGH} a pad "
            f"({pads_flown} at the flown {per_pad_year:.0f}); Electron will have {PADS_WITH_LC4}; "
            f"launches past the {with_lc4} ceiling: {max(beyond, 0)}; new licensed sites (each wholly Electron's): {site_counts}")
    out("   (sites hold only if each new allowance is Electron's alone; Wallops' and Kodiak's are shared)")
    out("")

    out("4. New Zealand's debris rule: 1,000 launches in all, a running total")
    remaining = NZ_DEBRIS_CAP - NZ_COUNTED_END_2026
    for r in NZ_RATES:
        years = remaining / r
        reached = 2027 + years  # counted from the start of 2027, after the 100 counted by the end of 2026
        label = f"by the end of {reached - 1:.0f}" if reached == int(reached) else f"during {int(reached)}"
        out(f"   at {r} a year from New Zealand: {remaining} / {r} = {years:.1f} years -> {label}")
    lo, hi = NZ_CONSENT_NZD
    out(f"   past the cap, a marine consent each launch: NZD {lo:,} to {hi:,} (up to 9 months)")
    out("")

    out("5. Mahia's land, by the lease deed")
    fee_2026 = MAHIA_FEE_BASE_NZD * (1 + MAHIA_FEE_STEP) ** (LEASE_YEAR_LATE_2026 - 1)
    out(f"   launch fee in lease year {LEASE_YEAR_LATE_2026}: {MAHIA_FEE_BASE_NZD:,} x 1.02^{LEASE_YEAR_LATE_2026 - 1} = NZD {fee_2026:,.0f} a launch")
    out(f"   at 120 a year: NZD {120 * fee_2026:,.0f} a year in launch fees, plus rent NZD {MAHIA_RENT_NZD:,} (CPI, at most 2% a year)")
    out(f"   at 19 a year (2026): NZD {19 * fee_2026:,.0f}")
    out("")

    out("6. The factory")
    pace_9m = BUILT_9M_2026 / 0.75
    q3 = BUILT_9M_2026 - BUILT_H1_2026
    stated_work = 52 * 5 / WORK_DAYS_PER_ROCKET
    cal_lo, cal_hi = (365 / CAL_DAYS_PER_ROCKET[1], 365 / CAL_DAYS_PER_ROCKET[0])
    out(f"   built: 2024 {BUILT_2024}, 2025 {BUILT_2025}, 9M 2026 {BUILT_9M_2026} (a {pace_9m:.1f}-a-year pace); "
        f"H1 2026 {BUILT_H1_2026}, so Q3 2026 about {q3} (a {q3 * 4}-a-year pace)")
    out(f"   stated: one every {WORK_DAYS_PER_ROCKET} working days = 52 x 5 / {WORK_DAYS_PER_ROCKET} = {stated_work:.1f} a year; "
        f"every 11 to 13 days = {cal_lo:.0f} to {cal_hi:.0f} a year")
    out(f"   Q4 2026 at the stated pace: about {stated_work / 4:.0f} built; FY2026 about {BUILT_9M_2026 + round(stated_work / 4)} [DERIVED]")
    out(f"   the line's use: 2025 {BUILT_2025 / LINE_RATE:.0%}, 9M 2026 {pace_9m / LINE_RATE:.0%} of {LINE_RATE} a year")
    for c in CADENCES:
        out(f"   {c} a year: {math.ceil(c / LINE_RATE)} lines at {LINE_RATE} a line; {c / BUILT_2025:.1f} times 2025's build")
    checks.append(("9M 2026 pace below the stated 28", pace_9m < 28))
    out("")

    out("7. Engines and printing")
    engines_2025 = BUILT_2025 * ENGINES_PER_ROCKET
    out(f"   2025: about {BUILT_2025} rockets x {ENGINES_PER_ROCKET} = {engines_2025} flight engines (above the press's 'about 200 a year' target)")
    for c in CADENCES:
        e = c * ENGINES_PER_ROCKET
        m_lo = e * MACHINE_DAYS_PER_ENGINE[0] / (365 * MACHINE_UPTIME)
        m_hi = e * MACHINE_DAYS_PER_ENGINE[1] / (365 * MACHINE_UPTIME)
        out(f"   {c} a year: {e:,} engines ({e / engines_2025:.1f} times 2025); "
            f"printers at {MACHINE_DAYS_PER_ENGINE[0]} to {MACHINE_DAYS_PER_ENGINE[1]} machine-days an engine and "
            f"{MACHINE_UPTIME:.0%} uptime: {m_lo:.0f} to {m_hi:.0f} machines")
    out("")

    out("8. Composites")
    for c in CADENCES:
        hours = c * ROSIE_HOURS_PER_ROCKET
        out(f"   {c} a year: Rosie {hours:,} hours ({hours / 8760:.2f} of one cell running all year; "
            f"{hours / (16 * 5 * 52):.2f} on two shifts, five days)")
    fiber_t = 400 * DRY_MASS_KG_HIGH / 1000
    out(f"   400 a year at {DRY_MASS_KG_HIGH:,} kg dry, all of it counted as fiber: {fiber_t:,.0f} t = "
        f"{fiber_t / WORLD_CF_DEMAND_T_2024:.2%} of 2024's world demand ({WORLD_CF_DEMAND_T_2024:,} t), an upper bound")
    checks.append(("fiber share under 1%", fiber_t / WORLD_CF_DEMAND_T_2024 < 0.01))
    out("")

    out("9. What a new site adds a year (a bracket, US dollars)")
    crew_lo = CREW[0] * COST_PER_PERSON[0]
    crew_hi = CREW[1] * COST_PER_PERSON[1]
    cap_lo = SITE_CAPITAL[0] / SITE_LIFE_YEARS[1]
    cap_hi = SITE_CAPITAL[1] / SITE_LIFE_YEARS[0]
    site_lo, site_hi = crew_lo + cap_lo, crew_hi + cap_hi
    out(f"   standing crew: {CREW[0]} x ${COST_PER_PERSON[0]:,} = ${crew_lo / 1e6:.2f}M to {CREW[1]} x ${COST_PER_PERSON[1]:,} = ${crew_hi / 1e6:.2f}M")
    out(f"   site capital written off: ${SITE_CAPITAL[0] / 1e6:.0f}M / {SITE_LIFE_YEARS[1]} = ${cap_lo / 1e6:.2f}M to ${SITE_CAPITAL[1] / 1e6:.0f}M / {SITE_LIFE_YEARS[0]} = ${cap_hi / 1e6:.2f}M")
    out(f"   a site, before range fees, upkeep and insurance (UNKNOWN): ${site_lo / 1e6:.1f}M to ${site_hi / 1e6:.1f}M a year")
    for n in (2, 4, 8):
        out(f"   {n} new sites: ${n * site_lo / 1e6:.0f}M to ${n * site_hi / 1e6:.0f}M a year")
    pad_crew_lo, pad_crew_hi = 15 * COST_PER_PERSON[0], 15 * COST_PER_PERSON[1]
    out(f"   a pad added at an existing site (LC-1B's 15 jobs): ${pad_crew_lo / 1e6:.2f}M to ${pad_crew_hi / 1e6:.2f}M a year in crew")
    out("")

    out("10. Launch site assets, gross ($ thousands), and the year's step")
    prev = None
    for date, value in LAUNCH_SITE_ASSETS:
        step = "" if prev is None else f" (+{value - prev:,})"
        out(f"   {date}: {value:,}{step}")
        prev = value
    out(f"   the whole company at 2021-12-31: PP&E {PPE_GROSS_2021:,}; machinery {MACHINERY_GROSS_2021:,}; buildings {BUILDINGS_GROSS_2021:,}")
    checks.append(("launch site assets rise every period", all(
        b[1] > a[1] for a, b in zip(LAUNCH_SITE_ASSETS, LAUNCH_SITE_ASSETS[1:]))))
    out("")

    failed = [name for name, ok in checks if not ok]
    out(f"Checks: {len(checks)}, failed {len(failed)}")
    for name, ok in checks:
        out(f"   {'ok ' if ok else 'FAIL'} {name}")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    if failed:
        raise SystemExit(f"failed checks: {failed}")


if __name__ == "__main__":
    main()
