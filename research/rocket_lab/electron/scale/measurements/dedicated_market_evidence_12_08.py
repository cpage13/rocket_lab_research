#!/usr/bin/env python3
"""Evidence of a lasting dedicated Electron market: the arithmetic behind document 09.

Rocket Lab's launch backlog by period and its share of the whole backlog; revenue
per launch as flown (a lagging series) beside prices per launch from contracts
signed (the evidence on new prices); the Q3 2026 bookings; the multiple of
rideshare that dedicated customers pay at their satellites' stated masses (lint 1,
3.5); the big rockets' captive shares; the remaining Electron launches two repeat
customers hold; the Space Force's responsive-space budget; and the market
studies' scopes. Every input is restated here with its source and tag (the
sources in full: research/rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md); no other file is
read. Nothing here is a forecast: demand is assumed by the study.

Run: PYTHONDONTWRITEBYTECODE=1 python3 -I dedicated_market_evidence_12_08.py
Writes dedicated_market_evidence_12_08.txt beside this script.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

OUT_PATH = Path(__file__).resolve().with_suffix(".txt")

MILLION = 1_000_000
ROUNDING_TOLERANCE_M = 0.15  # $M: filings state each amount to $0.1M, so sums may differ by rounding


@dataclass(frozen=True)
class BacklogPoint:
    """Rocket Lab's backlog at a period end, $M, from the 10-K or 10-Q MD&A [FACT]."""

    as_of: str
    total_m: float
    launch_m: float
    space_systems_m: float
    source: str


BACKLOG: tuple[BacklogPoint, ...] = (
    BacklogPoint("2023-12-31", 1046.1, 248.3, 797.8, "FY2023 10-K (boardroomalpha)"),
    BacklogPoint("2024-12-31", 1067.0, 386.3, 680.7, "FY2024 10-K (boardroomalpha)"),
    BacklogPoint("2025-12-31", 1847.3, 475.6, 1371.7, "FY2025 10-K (boardroomalpha)"),
    BacklogPoint("2026-03-31", 2219.8, 921.4, 1298.3, "Q1 2026 10-Q (boardroomalpha)"),
    BacklogPoint("2026-06-30", 2355.9, 940.2, 1415.8, "Q2 2026 10-Q (boardroomalpha)"),
    BacklogPoint("2026-09-30", 3573.0, 1848.3, 1724.7, "Q3 2026 10-Q (boardroomalpha)"),
)
# The whole backlog only, segments not found: about $500M to $504M at 2022-12-31
# (the Q4 2022 call, "more than $500 million"; Payload, $504M) [FACT]; $241M at
# 2021-12-31 (the same call) [FACT-SS].
BACKLOG_2022_TOTAL_M = (500.0, 504.0)

# Launch missions in the backlog at 2026-09-30: 117, 16 of them Neutron (the Q3
# 2026 call, Beck; 24/7 Wall St) [FACT]. Signed in Q3 2026: 54 launches, 8 Neutron
# (the call, Spice) [FACT-SS]; Electron launches flown in Q3 2026: 6 (Q3 2026 10-Q)
# [FACT]. The repository's Neutron page has "70+ missions" in May 2026.
MISSIONS_Q3_2026 = 117
NEUTRON_MISSIONS_Q3_2026 = 16
SIGNED_Q3_2026 = 54
NEUTRON_SIGNED_Q3_2026 = 8
FLOWN_Q3_2026 = 6


@dataclass(frozen=True)
class RevenuePerLaunch:
    """Revenue per launch on Rocket Lab's measure, $M: the average contract price of
    the launches flown in the period, whenever signed (the 10-K and 10-Q MD&A) [FACT]."""

    period: str
    value_m: float


REVENUE_PER_LAUNCH: tuple[RevenuePerLaunch, ...] = (
    RevenuePerLaunch("FY2021", 8.1),
    RevenuePerLaunch("FY2022", 6.7),
    RevenuePerLaunch("FY2023", 7.1),
    RevenuePerLaunch("FY2024", 7.8),
    RevenuePerLaunch("FY2025", 8.5),
    RevenuePerLaunch("Q1 2025", 7.1),
    RevenuePerLaunch("Q2 2025", 7.9),
    RevenuePerLaunch("H1 2025", 7.5),
    RevenuePerLaunch("Q3 2025", 10.1),
    RevenuePerLaunch("9M 2025", 8.2),
    RevenuePerLaunch("Q1 2026", 9.3),
    RevenuePerLaunch("Q2 2026", 9.1),
    RevenuePerLaunch("H1 2026", 9.2),
    RevenuePerLaunch("Q3 2026", 7.8),
    RevenuePerLaunch("9M 2026", 8.7),
)

# Contracts signed, the prices per launch they imply.
HASTE_MACH_TB_M = 190.0  # March 2026, 20 HASTE flights over four years (repository's Electron page; search excerpts) [FACT]
HASTE_MACH_TB_LAUNCHES = 20
SSC_RSLP_M = 266.0  # July 2026, Space Systems Command, 12 suborbital launches plus up to 6 options (The Defense Post) [FACT-SS]
SSC_RSLP_BASE = 12
SSC_RSLP_WITH_OPTIONS = 18  # Beck counts "18 HASTE launches for the Space Force Systems Command" among Q3's orders
Q3_LAUNCH_CONTRACTS_M = 1000.0  # "More than $1 billion" (Beck, the call); "nearly $1B" (24/7 Wall St): about $1,000M
NEUTRON_Q3_M = 515.0  # "Eight launches signed for a total of roughly $515 million" (Beck, the call) [FACT-SS]
SYNSPECTIVE_Q3_LAUNCHES = 20  # signed 2026-09-30, 2028 to 2031 (Rocket Lab; Wikipedia) [FACT]

ELECTRON_PRICE_M = 8.7  # revenue per launch, 9M 2026 (document 01's measure; lint 1, 1.4) [FACT]
ELECTRON_PRICE_RANGE_M = (7.8, 9.3)  # the 2026 quarters, Q3 and Q1 [FACT]


@dataclass(frozen=True)
class RideshareRate:
    """SpaceX's rideshare rate a kilogram; the 50 kg block costs 50 times the rate."""

    label: str
    usd_per_kg: float
    tag: str


RIDESHARE_RATES: tuple[RideshareRate, ...] = (
    RideshareRate("Transporter (SSO) 2026, $350,000 for 50 kg", 7000.0, "[FACT] document 07"),
    RideshareRate("Transporter (SSO) 2027", 7500.0, "[FACT] document 07"),
    RideshareRate("Bandwagon (about 45 degrees) 2025, $300,000 for 50 kg", 6000.0, "[FACT] document 07"),
    RideshareRate("Bandwagon 2026, one source", 7000.0, "[FACT-SS] document 07"),
)
RIDESHARE_BLOCK_KG = 50.0

# Stated satellite masses: StriX (Synspective) "100kg class" (search excerpt of
# Synspective's page) and 100 kg dry (WMO OSCAR, StriX-2); a typical launch mass of
# 150 kg (KeepTrack, an aggregator) [FACT for 100 kg, FACT-SS for 150 kg].
# QPS-SAR (iQPS) "in the 100 kg range" (iQPS's own page) and 100 kg dry (WMO OSCAR)
# [FACT]. The lint's 200 kg is Electron's SSO capacity, an upper bound.
SATELLITE_MASSES_KG = (100.0, 150.0, 200.0)


@dataclass(frozen=True)
class CaptiveYear:
    """Falcon 9 launches and the Starlink missions among them."""

    period: str
    starlink: int
    falcon9: int
    basis: str


CAPTIVE: tuple[CaptiveYear, ...] = (
    CaptiveYear("2024", 89, 132, "89: Space.com, search excerpts only [FACT-SS]; 132: Wikipedia, Spaceflight Now [FACT]"),
    CaptiveYear("2025", 123, 165, "Jalopnik; Space.com excerpt; Wikipedia's 165 [FACT]"),
    CaptiveYear("2026 to 08-22", 76, 99, "Le360 [FACT-SS]"),
)
# 2026 to date: the 81st Starlink mission of the year flew on 2026-09-19 (Spaceflight
# Now) [FACT-SS]; the last Falcon 9 Starlink of 2026 flew 2026-10-31 and none flew in
# November (Wikipedia's Starlink list; Space.com excerpt in document 04) [FACT]; 128
# Falcon 9 launches in 2026 to 2026-12-07 (Wikipedia) [FACT-SS].
STARLINK_MISSIONS_BY_0919 = 81
FALCON9_2026_TO_1207 = 128
# Starship, 2026 (Wikipedia, SpaceX Starship flight tests) [FACT-SS]: flight 12 two
# modified Starlink V3 (and 20 mass simulators), flight 13 twenty V3, flights 14 and
# 15 twenty-six V3 each; no customer payload.
STARSHIP_2026_V3 = (2, 20, 26, 26)
NEUTRON_BOOKED = 16  # "Neutron's first 16 launches are booked" (Beck, Q3 2026 call) [FACT-SS]
ROCKET_LAB_OWN_SHARE = 0.5  # "50% of Neutron is for everybody else and 50% is for us" (Beck) [FACT-SS, a stated aim]


@dataclass(frozen=True)
class RepeatCustomer:
    """A repeat Electron customer's launches: contracted in all, and flown on Electron."""

    name: str
    contracted_total: int
    flown: int
    basis: str


REPEAT_CUSTOMERS: tuple[RepeatCustomer, ...] = (
    RepeatCustomer(
        "Synspective",
        47,  # Rocket Lab, 2026-09-30: 20 more "brings the total number of Electron missions for Synspective to 47"
        14,  # 4 by June 2024 (Satnews), 2 more in 2024, 1 in 2025, 7 in 2026 to 11-27 (Wikipedia)
        "27 satellites in all with 21 more missions at 2025-10-14 (space-travel.com) plus 20 (2026-09-30) = 47",
    ),
    RepeatCustomer(
        "iQPS",
        18,  # Rocket Lab, 2026-07-30: "the total number of Electron missions booked ... to 18"
        11,  # 1 in 2023, 6 in 2025, 4 in 2026 to 11-14 (Wikipedia; iQPS's page lists the 2023 to 2026-08 flights)
        "the release's total read as including the flights flown (it says Electron had deployed seven by July 2026)",
    ),
)
SYNSPECTIVE_PAST_2028 = 20  # the 2026-09-30 contract: 2028 to 2031


@dataclass(frozen=True)
class TacrsYear:
    """The Space Force's Tactically Responsive Space (TacRS) funding, $M."""

    label: str
    value_m: float
    basis: str


TACRS: tuple[TacrsYear, ...] = (
    TacrsYear("before FY2026, a year", 35.0, "New Space Economy, 2026-03-29: '$30-40M in prior years' (midpoint) [FACT-SS]"),
    TacrsYear("FY2026 spend plan", 29.8 + 135.0, "Breaking Defense, 2026-07-13, from the FY2027 budget documents [FACT-SS]"),
    TacrsYear("FY2026, other reading", 33.0 + 135.0, "New Space Economy: $33M base and $135M reconciliation, '$168M' [FACT-SS]"),
    TacrsYear("FY2027 request", 86.0, "Breaking Defense [FACT-SS]"),
)
TACRS_FY27_TO_FY31_M = 300.0  # "a total of $300 million requested through FY31" (Breaking Defense) [FACT-SS]
TACRS_LATER_YEARS = 4  # FY2028 to FY2031


@dataclass(frozen=True)
class MarketStudy:
    """A market study's 2025 size and forecast, $M (document 04; the GII listing for BIS)."""

    name: str
    counts: str
    base_year: int
    base_m: float
    forecast_year: int
    forecast_m: float
    stated_cagr: float
    cagr_from_year: int | None  # None: the study's growth window is not stated


STUDIES: tuple[MarketStudy, ...] = (
    MarketStudy("GMI (Oct 2026)", "small launch vehicles' revenue", 2025, 367.0, 2035, 1160.0, 0.122, 2026),
    MarketStudy(
        "BIS (2026-11-18)",
        "orbital rockets of up to 2,200 kg, dedicated or multi-payload",
        2025,
        471.5,
        2035,
        7053.1,
        0.2938,
        2026,
    ),
    MarketStudy(
        "Market Intelo (2026-06-11)",
        "dedicated launches of small satellites, any rocket",
        2025,
        1800.0,
        2034,
        6400.0,
        0.142,
        None,
    ),
)
LAUNCH_SERVICES_REVENUE_FY2025_M = 199.0  # Rocket Lab FY2025 10-K [FACT]
GMI_ROCKET_LAB_SHARE = 0.422  # "Rocket Lab USA held 42.2% of global market revenue in 2025" (GMI, document 04) [FACT-SS]


class Report:
    """Collects the output lines and the checks."""

    def __init__(self) -> None:
        self.lines: list[str] = []
        self.checks_run = 0
        self.checks_failed = 0

    def line(self, text: str = "") -> None:
        self.lines.append(text)

    def check(self, condition: bool, name: str) -> None:
        self.checks_run += 1
        if not condition:
            self.checks_failed += 1
            self.lines.append(f"CHECK FAILED: {name}")


def backlog_section(r: Report) -> None:
    r.line("1. Launch backlog by period ($M; launch services against the whole backlog)")
    r.line("   as of        total     launch   space sys  launch share  source")
    for p in BACKLOG:
        share = p.launch_m / p.total_m
        r.check(abs(p.launch_m + p.space_systems_m - p.total_m) <= ROUNDING_TOLERANCE_M, f"segments sum, {p.as_of}")
        r.line(
            f"   {p.as_of}  {p.total_m:8.1f}  {p.launch_m:8.1f}  {p.space_systems_m:8.1f}"
            f"     {share:6.1%}     {p.source}"
        )
    first, last = BACKLOG[0], BACKLOG[-1]
    end_2025 = next(p for p in BACKLOG if p.as_of == "2025-12-31")
    r.line(
        f"   launch backlog 2025-12-31 to 2026-09-30: x{last.launch_m / end_2025.launch_m:.2f}"
        f" (+${last.launch_m - end_2025.launch_m:,.1f}M in nine months)"
    )
    r.line(f"   launch backlog 2023-12-31 to 2026-09-30: x{last.launch_m / first.launch_m:.2f}")
    r.line(f"   whole backlog 2022-12-31: ${BACKLOG_2022_TOTAL_M[0]:.0f}M to ${BACKLOG_2022_TOTAL_M[1]:.0f}M (segments not found)")
    electron_haste = MISSIONS_Q3_2026 - NEUTRON_MISSIONS_Q3_2026
    implied_q2 = MISSIONS_Q3_2026 - SIGNED_Q3_2026 + FLOWN_Q3_2026
    r.line(f"   missions 2026-09-30: {MISSIONS_Q3_2026} ({electron_haste} Electron and HASTE, {NEUTRON_MISSIONS_Q3_2026} Neutron)")
    r.line(
        f"   missions 2026-06-30, implied: {MISSIONS_Q3_2026} - {SIGNED_Q3_2026} signed + {FLOWN_Q3_2026} flown"
        f" = {implied_q2} (if no launch left the backlog otherwise)"
    )
    r.check(electron_haste == 101, "101 Electron and HASTE missions (lint 1, catalog item 7)")
    r.check(last.launch_m / last.total_m > 0.5, "launch is over half the backlog at 2026-09-30")
    r.line()


def price_section(r: Report) -> None:
    r.line("2. Prices: revenue per launch as flown (lagging) and per launch as signed")
    for p in REVENUE_PER_LAUNCH:
        r.line(f"   {p.period:8s} ${p.value_m:4.1f}M flown")
    fy22 = next(p for p in REVENUE_PER_LAUNCH if p.period == "FY2022").value_m
    fy25 = next(p for p in REVENUE_PER_LAUNCH if p.period == "FY2025").value_m
    growth = (fy25 / fy22) ** (1 / 3) - 1
    r.line(f"   FY2022 to FY2025: x{fy25 / fy22:.3f}, {growth:.1%} a year")
    mach_tb = HASTE_MACH_TB_M / HASTE_MACH_TB_LAUNCHES
    rslp_all = SSC_RSLP_M / SSC_RSLP_WITH_OPTIONS
    rslp_base = SSC_RSLP_M / SSC_RSLP_BASE
    r.line(f"   HASTE, MACH-TB block (Mar 2026): ${HASTE_MACH_TB_M:.0f}M / {HASTE_MACH_TB_LAUNCHES} = ${mach_tb:.2f}M a launch")
    r.line(
        f"   HASTE, SSC RSLP (Jul 2026): ${SSC_RSLP_M:.0f}M / {SSC_RSLP_WITH_OPTIONS} = ${rslp_all:.2f}M"
        f" (if the value covers the options); / {SSC_RSLP_BASE} = ${rslp_base:.2f}M (if the base alone)"
    )
    r.line(f"   SSC against MACH-TB, per launch: x{rslp_all / mach_tb:.2f} to x{rslp_base / mach_tb:.2f}")
    electron_haste_signed = SIGNED_Q3_2026 - NEUTRON_SIGNED_Q3_2026
    eh_value = Q3_LAUNCH_CONTRACTS_M - NEUTRON_Q3_M
    neutron_each = NEUTRON_Q3_M / NEUTRON_SIGNED_Q3_2026
    r.line(f"   Q3 2026 Neutron: ${NEUTRON_Q3_M:.0f}M / {NEUTRON_SIGNED_Q3_2026} = ${neutron_each:.1f}M a launch")
    r.line(
        f"   Q3 2026 Electron and HASTE: (${Q3_LAUNCH_CONTRACTS_M:,.0f}M - ${NEUTRON_Q3_M:.0f}M) / {electron_haste_signed}"
        f" = ${eh_value / electron_haste_signed:.2f}M a launch (rises with 'more than', falls with 'nearly')"
    )
    orbital = electron_haste_signed - SSC_RSLP_WITH_OPTIONS
    orbital_value = eh_value - SSC_RSLP_M
    r.line(
        f"   of it, if the 18 HASTE are the $266M award: {orbital} other launches"
        f" ({SYNSPECTIVE_Q3_LAUNCHES} Synspective and {orbital - SYNSPECTIVE_Q3_LAUNCHES} more)"
        f" share ${orbital_value:.0f}M = ${orbital_value / orbital:.2f}M a launch"
    )
    r.check(electron_haste_signed == 46, "46 Electron and HASTE launches signed in Q3 2026")
    r.check(abs(mach_tb - 9.5) < 0.01, "MACH-TB at $9.5M a launch")
    r.line()


def multiple_section(r: Report) -> None:
    r.line("3. What a dedicated customer pays against rideshare, per satellite (lint 1, 3.5)")
    lo, hi = ELECTRON_PRICE_RANGE_M
    r.line(f"   Electron at ${ELECTRON_PRICE_M}M (9M 2026), in brackets ${lo}M to ${hi}M (the 2026 quarters)")
    for rate in RIDESHARE_RATES:
        for mass in SATELLITE_MASSES_KG:
            ride = rate.usd_per_kg * max(mass, RIDESHARE_BLOCK_KG) / MILLION
            r.line(
                f"   {rate.label:52s} {mass:5.0f} kg: ride ${ride:5.3f}M;"
                f" Electron x{ELECTRON_PRICE_M / ride:5.2f} (x{lo / ride:5.2f} to x{hi / ride:5.2f})"
            )
    base = ELECTRON_PRICE_M / (RIDESHARE_RATES[0].usd_per_kg * 100.0 / MILLION)
    lint_floor = ELECTRON_PRICE_M / (RIDESHARE_RATES[0].usd_per_kg * 200.0 / MILLION)
    r.line(f"   at 100 kg against 2026's Transporter: x{base:.2f}; the lint's floor at 200 kg: x{lint_floor:.2f}")
    r.line(f"   Electron a kilogram for a lone 100 kg satellite: ${ELECTRON_PRICE_M * MILLION / 100.0:,.0f}/kg")
    r.check(abs(lint_floor - 6.21) < 0.01, "the lint's 6.2 at $8.7M and 200 kg")
    r.check(base > lint_floor, "a 100 kg satellite pays a larger multiple than the 200 kg floor")
    r.line()


def captive_section(r: Report) -> None:
    r.line("4. Captive capacity")
    for c in CAPTIVE:
        r.line(f"   {c.period:14s} Starlink {c.starlink:3d} of {c.falcon9:3d} Falcon 9: {c.starlink / c.falcon9:.1%}  ({c.basis})")
        r.line(f"   {'':14s} launches for others: {c.falcon9 - c.starlink}")
    lower = STARLINK_MISSIONS_BY_0919 / FALCON9_2026_TO_1207
    r.line(
        f"   2026 to 12-07: at least {STARLINK_MISSIONS_BY_0919} Starlink of {FALCON9_2026_TO_1207} Falcon 9"
        f" = at least {lower:.1%} (Starlink after 09-19 uncounted; the year-end count unpublished)"
    )
    r.line(f"   Starship 2026: {len(STARSHIP_2026_V3)} flights, {sum(STARSHIP_2026_V3)} Starlink V3 satellites, no customer payload")
    r.line(
        f"   Neutron: {NEUTRON_BOOKED} launches booked; at Beck's 50/50, Rocket Lab's own share of a year's"
        f" Neutrons is {ROCKET_LAB_OWN_SHARE:.0%}"
    )
    r.check(sum(STARSHIP_2026_V3) == 74, "74 V3 satellites on Starship in 2026")
    r.check(CAPTIVE[1].falcon9 - CAPTIVE[1].starlink == 42, "42 Falcon 9 for others in 2025 (document 04)")
    r.line()


def customers_section(r: Report) -> None:
    r.line("5. Repeat customers: Electron launches contracted and still to fly")
    for c in REPEAT_CUSTOMERS:
        r.line(f"   {c.name:12s} contracted {c.contracted_total}, flown {c.flown}, to fly {c.contracted_total - c.flown}  ({c.basis})")
    syn = REPEAT_CUSTOMERS[0]
    r.line(
        f"   Synspective's still to fly: {SYNSPECTIVE_PAST_2028} in 2028 to 2031 and"
        f" {syn.contracted_total - syn.flown - SYNSPECTIVE_PAST_2028} before (the 2024 and 2025 contracts)"
    )
    r.check(27 + 20 == syn.contracted_total, "27 + 20 = 47 Synspective satellites")
    r.line()


def tacrs_section(r: Report) -> None:
    r.line("6. Tactically Responsive Space (TacRS) funding, $M")
    for t in TACRS:
        r.line(f"   {t.label:26s} {t.value_m:6.1f}  ({t.basis})")
    fy27 = next(t for t in TACRS if t.label == "FY2027 request").value_m
    later = (TACRS_FY27_TO_FY31_M - fy27) / TACRS_LATER_YEARS
    r.line(f"   FY2028 to FY2031 average, from $300M in all: ({TACRS_FY27_TO_FY31_M:.0f} - {fy27:.0f}) / {TACRS_LATER_YEARS} = {later:.1f}")
    r.check(later < fy27, "the later years average below the FY2027 request")
    r.line()


def studies_section(r: Report) -> None:
    r.line("7. Market studies")
    for s in STUDIES:
        years_total = s.forecast_year - s.base_year
        cagr_total = (s.forecast_m / s.base_m) ** (1 / years_total) - 1
        if s.cagr_from_year is None:
            window = f"stated {s.stated_cagr:.2%}, its window not stated"
        else:
            years_stated = s.forecast_year - s.cagr_from_year + 1
            implied_first = s.forecast_m / (1 + s.stated_cagr) ** (years_stated - 1)
            window = (
                f"stated {s.stated_cagr:.2%} from {s.cagr_from_year}"
                f" (implies {s.cagr_from_year} at ${implied_first:,.0f}M)"
            )
        r.line(
            f"   {s.name:26s} {s.base_year} ${s.base_m:7.1f}M to {s.forecast_year} ${s.forecast_m:7.1f}M:"
            f" {cagr_total:.1%} a year from {s.base_year}; {window}; counts {s.counts}"
        )
        r.line(f"   {'':26s} Rocket Lab's FY2025 launch revenue, $199.0M, is {LAUNCH_SERVICES_REVENUE_FY2025_M / s.base_m:.1%} of its 2025")
    gmi, bis, intelo = STUDIES
    r.line(f"   2025 ratios: Market Intelo / GMI x{intelo.base_m / gmi.base_m:.2f}; Market Intelo / BIS x{intelo.base_m / bis.base_m:.2f}; BIS / GMI x{bis.base_m / gmi.base_m:.2f}")
    r.line(f"   2035: BIS / GMI x{bis.forecast_m / gmi.forecast_m:.2f}")
    on_gmi = GMI_ROCKET_LAB_SHARE * gmi.base_m
    on_bis = GMI_ROCKET_LAB_SHARE * bis.base_m
    r.line(f"   the 42.2% share: of GMI's $367M = ${on_gmi:.1f}M; of BIS's $471.5M = ${on_bis:.1f}M (the filing: $199.0M)")
    r.check(abs(on_bis - LAUNCH_SERVICES_REVENUE_FY2025_M) < 0.1, "42.2% of BIS's 2025 equals Rocket Lab's FY2025 launch revenue")
    r.line()


def main() -> None:
    r = Report()
    r.line("Dedicated market evidence (document 09), written by dedicated_market_evidence_12_08.py")
    r.line("Sources and tags: in the script's comments and document 09. Money in US dollars.")
    r.line()
    backlog_section(r)
    price_section(r)
    multiple_section(r)
    captive_section(r)
    customers_section(r)
    tacrs_section(r)
    studies_section(r)
    r.line(f"{r.checks_run} checks, {r.checks_failed} failed")
    OUT_PATH.write_text("\n".join(r.lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
