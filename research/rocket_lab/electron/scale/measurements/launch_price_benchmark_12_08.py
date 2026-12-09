#!/usr/bin/env python3
"""Launch price benchmark for a small satellite, 2029 to 2035, by kind of ride.

What a small satellite pays a kilogram to SSO and to a mid-inclination LEO:
SpaceX's rideshare, aggregators' chartered rockets, dedicated small and
medium launchers, and rideshare with a tug; then Electron against them.
Every input is restated here with its source and tag (the sources in full:
research/rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md); no other file is read. The
anchors are dated prices, costs and targets from 2025 to 2027; nothing is
projected to 2029 to 2035, where every SpaceX and aggregator price is unknown.

Run: PYTHONDONTWRITEBYTECODE=1 python3 -I launch_price_benchmark_12_08.py
Writes launch_price_benchmark_12_08.txt beside this script.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path

OUT_PATH = Path(__file__).resolve().with_suffix(".txt")

# Exchange rates: Federal Reserve H.10, released 2026-12-07, the rates for
# 2026-12-04 [FACT]. A foreign price keeps its own currency beside the dollar
# figure; the price's own year can differ from the rate's (stated per row).
CNY_PER_USD = 6.6701
USD_PER_EUR = 1.0841
INR_PER_USD = 92.97
RUPEES_PER_CRORE = 10_000_000

KG_BLOCK = 50  # rideshare's minimum purchase: the first 50 kg, bought as a block
SATELLITE_MASSES_KG = (10, 50, 100, 200)  # lone satellites, as in M5 and document 04


class Kind(Enum):
    """What a price anchor is, so a cost is never read as a price."""

    LIST = "published price"
    INDEX = "a third-party index's price"
    TARGET = "a target price, rocket not yet in service"
    COST = "a cost, not a price"
    STATED_PER_KG = "the maker's stated launch cost a kilogram"
    MEASURE = "revenue per launch on the maker's own measures"


class Group(Enum):
    """The benchmark's groups of dedicated launchers (document 07, section 5)."""

    WEST_FLYING = "Western small launchers flying"
    WEST_NOT_IN_SERVICE = "Western small launchers not yet in service"
    CHINA = "Chinese small launchers flying"
    INDIA = "India's SSLV"
    MEDIUM = "medium rockets sold whole (not a small satellite's ride alone)"


@dataclass(frozen=True)
class RidesharePoint:
    when: str
    orbit: str
    per_kg: float
    block_usd: float | None
    tag: str
    source: str


# SpaceX's rideshare, dated anchors only (document 07, section 1).
RIDESHARE_POINTS: tuple[RidesharePoint, ...] = (
    RidesharePoint("late 2019", "SSO", 5_000, None, "[FACT]",
                   "Teslarati 2022-10-19; MEXC 2026-06-10 (document 04, section 1)"),
    RidesharePoint("Oct 2022", "SSO", 5_500, 275_000, "[FACT]",
                   "Teslarati 2022-10-19; New Space Economy 2026-02-27 (market analysis)"),
    RidesharePoint("Mar 2023", "SSO", 6_500, None, "[FACT-SS]",
                   "Payload 2023-03-01 ('from $5,500 per kg to $6,500 per kg')"),
    RidesharePoint("through 2024", "SSO", 6_000, 300_000, "[FACT]",
                   "Via Satellite 2024-08-21; New Space Economy 2026-02-27 (market analysis)"),
    RidesharePoint("early 2025", "mid-inclination (Bandwagon)", 6_000, 300_000, "[FACT]",
                   "New Space Economy 2026-02-27; Next Spaceflight, Bandwagon-4 listing"),
    RidesharePoint("Nov 2025 (Transporter-15)", "SSO", 6_500, 325_000, "[FACT]",
                   "New Space Economy 2026-01-09 and 2026-02-27"),
    RidesharePoint("2026", "SSO", 7_000, 350_000, "[FACT]",
                   "New Space Economy 2026-02-27; Orbital Intel (to 2026-10-02); SpaceNexus"),
    RidesharePoint("2026", "mid-inclination (Bandwagon)", 7_000, None, "[FACT-SS]",
                   "SpaceNexus (others: mid-inclination 'not published')"),
    RidesharePoint("2027", "SSO", 7_500, None, "[FACT]",
                   "SpaceNexus (checked 2026-10-11); Advanced Television 2026-11-24 (excerpt)"),
)
BANDWAGON_2025_PER_KG = 6_000
BANDWAGON_2026_PER_KG = 7_000

# Dedicated medium rockets an aggregator can charter (document 07, section 2).
FALCON9_PRICE_USD = 74_000_000  # 2026 list [FACT], document 04, section 2
FALCON9_SSO_KG = 13_000  # reused booster [ESTIMATE], document 04, section 2
FALCON9_LEO_KG = 17_500  # reused booster [ESTIMATE], document 04, section 2
NEUTRON_PRICE_USD = 70_000_000  # base price, Q3 2026 [FACT], document 04
NEUTRON_LEO_KG = 13_000  # downrange landing [FACT], research/rocket_lab/neutron/neutron_specs.md
# Reusable to SSO, a working estimate [ESTIMATE]: research/rocket_lab/neutron/payload_and_block_upgrade.md,
# as research/rocket_lab/neutron/neutron_specs.md's cross-reference gives it (about 9.5 t, 8.5 to 10.5 t).
NEUTRON_SSO_KG = (8_500, 9_500, 10_500)
KINETICA2_CNY_PER_KG = 30_000  # [FACT-SS] SCMP via document 04; Yicai 2025-10-23 (a projection)
NOVA_BLOCK2_LEO_KG = 15_000  # Stoke's design figure [FACT-SS], Payload 2026-11-17; price [UNKNOWN]
# RIDE's reservation on Waymaker-1 [FACT-SS], Orbital Intel; Waymaker-1 is the SSO flight by Payload's
# account (2026-08-17: 'the previously announced SSO mission'); the mid-inclination flight is new.
RIDE_RESERVED_ON_WAYMAKER1_KG = 1_000


def eur(amount: float) -> float:
    return amount * USD_PER_EUR


def crore_inr(amount: float) -> float:
    return amount * RUPEES_PER_CRORE / INR_PER_USD


def cny(amount: float) -> float:
    return amount / CNY_PER_USD


ELECTRON_PRICE_USD = 8_700_000  # document 01: revenue per launch, 9M 2026 [FACT]
ELECTRON_SSO_KG = 200  # 500 km SSO [FACT], document 03
# A working 500 km LEO from Mahia (S1 section 8 (e)): 200 kg plus an exchange
# ratio of 0.163 or 0.192 kg a m/s over the 428.8 m/s a direct SSO needs beyond
# it; a 45 degree plane costs 31 m/s more [DERIVED on ESTIMATE]. Rounded to the
# kilogram, as S1 states them.
# The tier arithmetic (electron/measurements/tier_arithmetic_w2_12_08.py) computes the
# 45-degree loss by M3's vector formula, 32.76 m/s (264.68 to 276.16 kg); this script's
# rounder 31 m/s gives the same 265 to 276 kg at the kilogram, and the tier arithmetic's
# figure is the one the tables use.
EXCHANGE_RATIOS_KG_PER_MS = (0.163, 0.192)
SSO_BEYOND_LEO_MS = 428.8
PLANE_45_EXTRA_MS = 31.0


def electron_leo_kg(extra_ms: float) -> tuple[int, int]:
    low, high = (round(ELECTRON_SSO_KG + r * (SSO_BEYOND_LEO_MS - extra_ms)) for r in EXCHANGE_RATIOS_KG_PER_MS)
    return (low, high)


ELECTRON_LEO_39_KG = electron_leo_kg(0.0)
ELECTRON_LEO_45_KG = electron_leo_kg(PLANE_45_EXTRA_MS)


@dataclass(frozen=True)
class Launcher:
    name: str
    region: str
    group: Group
    status: str
    price_low_usd: float
    price_high_usd: float
    price_native: str
    kind: Kind
    price_tag: str
    sso_kg: float
    sso_note: str
    leo_kg: float | None
    leo_note: str


LAUNCHERS: tuple[Launcher, ...] = (
    Launcher("Electron", "US/NZ", Group.WEST_FLYING, "flying: 101 flights to 2026-11-27",
             ELECTRON_PRICE_USD, ELECTRON_PRICE_USD, "$8.7M (NewSpace Index lists $7.5M)",
             Kind.MEASURE, "[FACT]", ELECTRON_SSO_KG, "500 km [FACT]",
             None, "see section 6 (a working 500 km LEO)"),
    Launcher("Firefly Alpha", "US", Group.WEST_FLYING, "flying: 7 flights, 3 successes; last 2026-03-12",
             15_000_000, 17_600_000, "$15M to $17.6M (NewSpace Index: $15M)", Kind.LIST, "[FACT]",
             630, "500 km [FACT-SS]", 1_030, "altitude not stated"),
    Launcher("Isar Spectrum", "DE", Group.WEST_FLYING,
             "reached orbit 2026-09-05; first commercial NET 2026-11-26",
             10_000_000, 10_000_000, "$10M (the FT, via NewSpace Index)", Kind.INDEX, "[FACT-SS]",
             700, "SSO [FACT]", 1_000, "LEO [FACT]"),
    Launcher("RFA One", "DE/UK", Group.WEST_NOT_IN_SERVICE, "not flown; first flight slipped into 2027",
             eur(3_000_000), 3_600_000, "EUR 3M (2021 announcement); $3.6M (NewSpace Index)",
             Kind.TARGET, "[FACT-SS]", 500, "500 km (ESA, Aug 2026; the index); Wikipedia's 1,300 kg disagrees",
             1_600, "altitude not stated"),
    Launcher("Astra Rocket 4", "US", Group.WEST_NOT_IN_SERVICE, "not flown; NET Q1 2027",
             5_000_000, 5_000_000, "$5M (NewSpace Index)", Kind.TARGET, "[FACT-SS]",
             350, "500 km [FACT-SS]", 550, "300 km [FACT-SS]"),
    Launcher("Gilmour Eris", "AU", Group.WEST_NOT_IN_SERVICE,
             "1 flight, failed 2025-07-29 (UTC); second NET Q1 2027",
             7_000_000, 7_000_000, "$7M (NewSpace Index)", Kind.TARGET, "[FACT-SS]",
             215, "the index's figure, orbit not named", 300, "Block 1, altitude not stated"),
    Launcher("Ceres-1", "CN", Group.CHINA, "flying: 24 launches, 22 successes; last 2026-10-21",
             4_500_000, 4_500_000, "$4.5M (Wikipedia; NewSpace Index)", Kind.LIST, "[FACT]",
             300, "500 km [FACT-SS]", 400, "LEO [FACT-SS]"),
    Launcher("SSLV", "IN", Group.INDIA, "3 flights, 2 successes; last 2024-08-16; moving to HAL",
             4_200_000, 4_200_000, "$4.2M (NewSpace Index)", Kind.INDEX, "[FACT-SS]",
             300, "SSO [FACT-SS]", 500, "500 km, 35 to 55 degrees [FACT-SS]"),
    Launcher("Vega-C", "EU", Group.MEDIUM, "flying: 8 launches, 7 successes; last 2026-09-15",
             eur(48_000_000), eur(48_000_000), "EUR 48M (2022)", Kind.LIST, "[FACT-SS]",
             2_250, "500 km polar [FACT-SS]", None, "no LEO figure on the page"),
    Launcher("PSLV (dedicated)", "IN", Group.MEDIUM,
             "stage failures on PSLV-C61 and C62 (Wikipedia; its last flights 2025-05-18 and 2026-01-12)",
             crore_inr(130), crore_inr(200), "Rs 130 to 200 crore (Wikipedia; in its 2026 terms $18M to $27M)",
             Kind.COST, "[FACT-SS]", 1_750, "620 km, XL [FACT-SS]", 3_800, "200 km, 30 degrees, XL"),
)

SSLV_COST_CRORE = (30, 35)  # expected manufacturing cost (Wikipedia, via document 04) [FACT-SS]
# Kinetica-1: 'CAS Space's launches cost about CNY50,000 (USD6,900) per kilogram' (the CFO, Yicai
# 2025-10-23) [FACT-SS]: a stated cost a kilogram, its orbit not given, so it joins no SSO or LEO range.
KINETICA1_CNY_PER_KG = 50_000

UNPRICED = (
    "PLD Miura 5 (540 kg SSO; inaugural flight still pending on 2026-11-18)",
    "MaiaSpace Maia (500 kg SSO per Wikipedia, 1,500 kg per the index; first launch April 2027 reported)",
    "Zhuque-2E (1,500 kg SSO per the infobox; 10 launches, 8 successes; last 2026-10-14)",
    "Stoke Nova Block 2 (15 t to LEO, reusable; flying from 2029, SEOPS rideshare)",
    "Neutron rideshare (none announced; Neutron's manifest 'toward full capacity through the end of the decade')",
)

# Unnamed Chinese commercial launch, a satellite maker's executive (Yicai 2025-08-21) [FACT-SS].
CHINA_UNNAMED_CNY_PER_KG = 150_000

# Tugs (document 07, section 4).
ORBITER_ALL_IN_PER_KG = (8_000, 25_000)  # Launcher, historical, ride included [FACT-SS]
MOMENTUS_STATED_PER_KG = 15_000  # 'roughly $15,000 per kg' (Wikipedia; year and scope not stated) [FACT-SS]
VIGORIDE_EXTENDED_USD = 4_800_000  # 300 kg LEO to GTO, preliminary (SpaceNews, 2020; excerpt) [FACT-SS]
VIGORIDE_EXTENDED_KG = 300

# Electron at scale, central pair ($30M pool, 10% learning), today's margin held (M6's section 5,
# tier_arithmetic_w1_12_08.txt) [DERIVED]: 400 a year after 10 years, and 200 a year after 5 years.
ELECTRON_AT_SCALE_SSO_PER_KG = (20_646, 26_944)
ELECTRON_AT_SCALE_LEO_PER_KG = (14_618, 19_957)  # the same rows' LEO, at 39 degrees, unrounded masses
M6_TODAY_LEO_PER_KG = (30_801, 32_219)  # M6's today's LEO, on unrounded masses

checks: list[tuple[str, bool]] = []


def check(label: str, ok: bool) -> None:
    checks.append((label, ok))


def usd(value: float) -> str:
    return f"${value:,.0f}"


def span(low: float, high: float) -> str:
    return usd(low) if round(low) == round(high) else f"{usd(low)} to {usd(high)}"


def main() -> None:
    lines: list[str] = []
    add = lines.append

    add("Launch price benchmark, 2029 to 2035 (document 07). Money in US dollars.")
    add(f"Rates: CNY {CNY_PER_USD} a dollar, ${USD_PER_EUR} a euro, Rs {INR_PER_USD} a dollar "
        "(Federal Reserve H.10, 2026-12-04).")
    add("")

    # 1. SpaceX rideshare
    add("1. SpaceX rideshare, dated anchors (no projection)")
    for p in RIDESHARE_POINTS:
        block = f"; block {usd(p.block_usd)} for {KG_BLOCK} kg" if p.block_usd is not None else ""
        add(f"   {p.when:<26} {p.orbit:<28} {usd(p.per_kg)}/kg{block}  {p.tag}  {p.source}")
        if p.block_usd is not None:
            check(f"block over {KG_BLOCK} kg equals the rate at {p.when}, {p.orbit}",
                  abs(p.block_usd / KG_BLOCK - p.per_kg) < 1e-9)
    sso = {p.when: p.per_kg for p in RIDESHARE_POINTS if p.orbit == "SSO"}
    add(f"   late 2019 to 2027: x{sso['2027'] / sso['late 2019']:.2f}; "
        f"2024 to 2027: {usd(sso['through 2024'])}, {usd(sso['Nov 2025 (Transporter-15)'])}, "
        f"{usd(sso['2026'])}, {usd(sso['2027'])} (steps of $500)")
    add(f"   Mar 2023's {usd(sso['Mar 2023'])} stands against 2024's {usd(sso['through 2024'])}: unsettled")
    add("   2028: flights continue on existing manifests; price not found [UNKNOWN]")
    add("   2029 to 2035: bookings reported closed past late 2028, SpaceX silent; no price [UNKNOWN]")
    add("   a lone satellite to SSO, 2027 ($7,500/kg; the block ASSUMED 50 x $7,500, not published)")
    for m in SATELLITE_MASSES_KG:
        price = max(KG_BLOCK, m) * sso["2027"]
        add(f"      {m:>4} kg: {usd(price):>11} = {usd(price / m)}/kg")
    add("")

    # 2. Aggregators' chartered rockets
    add("2. Aggregators: the chartered rocket's price over the mass sold (before margin)")
    f9_sso = FALCON9_PRICE_USD / FALCON9_SSO_KG
    f9_leo = FALCON9_PRICE_USD / FALCON9_LEO_KG
    add(f"   Falcon 9 at $74M: full to SSO (13,000 kg est.) {usd(f9_sso)}/kg; "
        f"full to LEO (17,500 kg est.) {usd(f9_leo)}/kg")
    for rate in (sso["2026"], sso["2027"]):
        breakeven = FALCON9_PRICE_USD / rate
        add(f"   mass to sell to match {usd(rate)}/kg: {breakeven:,.0f} kg "
            f"({breakeven / FALCON9_SSO_KG:.0%} of the SSO estimate, {breakeven / FALCON9_LEO_KG:.0%} of the LEO)")
    check("Falcon 9 SSO full fill matches M5 ($5,692/kg)", round(f9_sso) == 5_692)
    check("Falcon 9 LEO full fill matches M5 ($4,229/kg)", round(f9_leo) == 4_229)
    n_leo = NEUTRON_PRICE_USD / NEUTRON_LEO_KG
    n_sso = [NEUTRON_PRICE_USD / kg for kg in NEUTRON_SSO_KG]
    add(f"   Neutron at $70M: full to LEO (13,000 kg) {usd(n_leo)}/kg; full to SSO "
        f"(8,500 to 10,500 kg est.) {usd(min(n_sso))} to {usd(max(n_sso))}/kg, central {usd(n_sso[1])}")
    k2 = cny(KINETICA2_CNY_PER_KG)
    add(f"   Kinetica-2 (China, medium): CNY {KINETICA2_CNY_PER_KG:,}/kg = {usd(k2)}/kg at the rate "
        f"(SCMP's own conversion: $4,350)")
    add(f"   Stoke Nova Block 2: {NOVA_BLOCK2_LEO_KG:,} kg to LEO; price [UNKNOWN]. "
        f"RIDE holds {RIDE_RESERVED_ON_WAYMAKER1_KG:,} kg on Waymaker-1 (the SSO flight); price [UNKNOWN]")
    add("   aggregators' prices: none published; SEOPS: likely more than SpaceX-run rideshares [FACT-SS]")
    add("")

    # 3. Dedicated launchers
    add("3. Dedicated launchers: price a launch over the payload (full rocket), and a lone satellite")
    add("   SSO figures are like for like where an altitude is given; LEO figures are maxima as published")
    group_ranges: dict[Group, tuple[float, float]] = {}
    leo_ranges: dict[Group, tuple[float, float]] = {}
    for r in LAUNCHERS:
        s_lo, s_hi = r.price_low_usd / r.sso_kg, r.price_high_usd / r.sso_kg
        old = group_ranges.get(r.group, (s_lo, s_hi))
        group_ranges[r.group] = (min(old[0], s_lo), max(old[1], s_hi))
        leo = ""
        if r.leo_kg is not None:
            l_lo, l_hi = r.price_low_usd / r.leo_kg, r.price_high_usd / r.leo_kg
            if r.group is not Group.MEDIUM:
                old_l = leo_ranges.get(r.group, (l_lo, l_hi))
                leo_ranges[r.group] = (min(old_l[0], l_lo), max(old_l[1], l_hi))
            leo = f"; LEO {span(l_lo, l_hi)}/kg ({r.leo_kg:,.0f} kg, {r.leo_note})"
        add(f"   {r.name} ({r.region}; {r.group.value}), {r.status}")
        add(f"      price {r.price_native} = {span(r.price_low_usd, r.price_high_usd)}; {r.kind.value} {r.price_tag}")
        add(f"      SSO {span(s_lo, s_hi)}/kg ({r.sso_kg:,.0f} kg, {r.sso_note}){leo}")
        if r.group is not Group.MEDIUM:
            lone = ", ".join(f"{m} kg {usd(r.price_high_usd / m)}/kg" for m in SATELLITE_MASSES_KG[1:])
            add(f"      a lone satellite buying the whole rocket (at {usd(r.price_high_usd)}): {lone}")
    sslv_cost = [crore_inr(c) for c in SSLV_COST_CRORE]
    add(f"   SSLV's expected manufacturing cost, Rs {SSLV_COST_CRORE[0]} to {SSLV_COST_CRORE[1]} crore: "
        f"{usd(sslv_cost[0])} to {usd(sslv_cost[1])}, {usd(sslv_cost[0] / 300)} to {usd(sslv_cost[1] / 300)}/kg SSO")
    k1 = cny(KINETICA1_CNY_PER_KG)
    add(f"   Kinetica-1 (CN), flying: 17 launches, 16 successes; last 2026-12-01: CNY {KINETICA1_CNY_PER_KG:,}/kg "
        f"stated cost (Oct 2025) = {usd(k1)}/kg (Yicai's own conversion: $6,900); orbit not given, in no range")
    unnamed = cny(CHINA_UNNAMED_CNY_PER_KG)
    add(f"   China, rocket unnamed (a satellite maker, Aug 2025): CNY {CHINA_UNNAMED_CNY_PER_KG:,}/kg "
        f"= {usd(unnamed)}/kg (Yicai's own conversion: $20,900)")
    for u in UNPRICED:
        add(f"   no price found: {u}")
    check("Electron SSO at $8.7M is $43,500/kg", round(ELECTRON_PRICE_USD / ELECTRON_SSO_KG) == 43_500)
    check("Kinetica-1 CNY 50,000/kg is about $7,496/kg", round(cny(50_000)) == 7_496)
    check("Electron working LEO is 270 to 282 kg (S1 section 8 (e))", ELECTRON_LEO_39_KG == (270, 282))
    add("")

    # 4. Tugs
    add("4. Rideshare with a tug")
    add(f"   Launcher Orbiter, all-in with the ride (historical; no longer on Launcher's site): "
        f"{usd(ORBITER_ALL_IN_PER_KG[0])} to {usd(ORBITER_ALL_IN_PER_KG[1])}/kg")
    vig = VIGORIDE_EXTENDED_USD / VIGORIDE_EXTENDED_KG
    add(f"   Momentus: 'roughly $15,000 per kg' (scope not stated); Vigoride Extended 2020: "
        f"{usd(VIGORIDE_EXTENDED_USD)} for {VIGORIDE_EXTENDED_KG} kg LEO to GTO = {usd(vig)}/kg")
    add("   a lone satellite, 2027 ride ($7,500/kg, block assumed) plus a tug:")
    for m in SATELLITE_MASSES_KG[1:]:
        ride = max(KG_BLOCK, m) * sso["2027"]
        orbiter = (ORBITER_ALL_IN_PER_KG[0] * m, ORBITER_ALL_IN_PER_KG[1] * m)
        additive = ride + MOMENTUS_STATED_PER_KG * m
        add(f"      {m:>4} kg: Orbiter list {usd(orbiter[0])} to {usd(orbiter[1])}; "
            f"Momentus as all-in {usd(MOMENTUS_STATED_PER_KG * m)}; ride + Momentus {usd(additive)} "
            f"({usd(additive / m)}/kg)")
    add("   D-Orbit, Exotrail, Impulse: no price published [UNKNOWN]; tugs ride on rideshare")
    add("")

    # 5. The benchmark, as ranges
    add("5. The benchmark, a kilogram, by kind of ride (anchors 2025 to 2027; 2029 to 2035 beside them)")
    add(f"   SSO, SpaceX rideshare:          {usd(sso['2026'])} (2026) to {usd(sso['2027'])} (2027); "
        "2029 to 2035 [UNKNOWN], reported closed")
    add(f"   SSO, aggregator:                none published; above SpaceX's past prices (SEOPS); "
        f"the rocket alone, full: Falcon 9 {usd(f9_sso)}, Neutron {usd(min(n_sso))} to {usd(max(n_sso))}")
    for g in (Group.WEST_FLYING, Group.CHINA, Group.INDIA, Group.WEST_NOT_IN_SERVICE):
        lo, hi = group_ranges[g]
        add(f"   SSO, dedicated, {g.value}: {span(lo, hi)}")
    add(f"   SSO, dedicated, Kinetica-1's stated cost (orbit not given): {usd(k1)}")
    for r in LAUNCHERS:
        if r.group is Group.MEDIUM:
            add(f"   SSO, medium rocket sold whole, {r.name}: {span(r.price_low_usd / r.sso_kg, r.price_high_usd / r.sso_kg)} "
                f"({r.kind.value})")
    add(f"   SSO, rideshare with a tug:      {usd(ORBITER_ALL_IN_PER_KG[0])} to {usd(ORBITER_ALL_IN_PER_KG[1])} "
        "(historical list); 2029 to 2035 [UNKNOWN], rides on rideshare")
    add(f"   mid-inclination LEO, SpaceX:    {usd(BANDWAGON_2025_PER_KG)} (2025 entry) to "
        f"{usd(BANDWAGON_2026_PER_KG)} (2026, one source); 2029 to 2035 [UNKNOWN]")
    add(f"   mid-inclination LEO, aggregator: none published (SEOPS's mid-inclination flight, 2028, on the Falcon 9 "
        f"bought for Darkstar-1; Stoke Nova from 2029); the rocket alone, full: Falcon 9 {usd(f9_leo)}, Neutron {usd(n_leo)}")
    for g in (Group.WEST_FLYING, Group.CHINA, Group.INDIA, Group.WEST_NOT_IN_SERVICE):
        lo, hi = leo_ranges[g]
        add(f"   mid-inclination LEO, dedicated, {g.value} (published maxima, orbits differ): {span(lo, hi)}")
    add("   mid-inclination LEO, rideshare with a tug: the same list as SSO (it names no orbit)")
    wf_lo, wf_hi = group_ranges[Group.WEST_FLYING]
    check("the Western flying range runs from Spectrum to Electron", (round(wf_lo), round(wf_hi)) == (14_286, 43_500))
    check("Kinetica-1 joins no SSO range", all(r.name != "Kinetica-1" for r in LAUNCHERS))
    add("")

    # 6. Electron against the benchmark
    add("6. Electron against the benchmark (200 kg SSO; a working 500 km LEO, not the 300 kg)")
    e_sso = ELECTRON_PRICE_USD / ELECTRON_SSO_KG
    e_leo = [ELECTRON_PRICE_USD / kg for kg in ELECTRON_LEO_39_KG]
    e_leo45 = [ELECTRON_PRICE_USD / kg for kg in ELECTRON_LEO_45_KG]
    add(f"   today, $8.7M: SSO {usd(e_sso)}/kg; LEO at 39 degrees ({ELECTRON_LEO_39_KG[0]} to "
        f"{ELECTRON_LEO_39_KG[1]} kg) {usd(min(e_leo))} to {usd(max(e_leo))}/kg; "
        f"at 45 degrees ({ELECTRON_LEO_45_KG[0]} to {ELECTRON_LEO_45_KG[1]} kg) "
        f"{usd(min(e_leo45))} to {usd(max(e_leo45))}/kg")
    add(f"   document 04's $29,000/kg LEO divides by 300 kg: {usd(ELECTRON_PRICE_USD / 300)}/kg")
    add(f"   today over SpaceX SSO rideshare: x{e_sso / sso['2026']:.2f} (2026), x{e_sso / sso['2027']:.2f} (2027)")
    add(f"   today over Bandwagon: x{min(e_leo45) / BANDWAGON_2026_PER_KG:.2f} to "
        f"x{max(e_leo45) / BANDWAGON_2025_PER_KG:.2f} (45 degree payload over $7,000 and $6,000)")
    lo_s, hi_s = ELECTRON_AT_SCALE_SSO_PER_KG
    add(f"   at scale, central, today's margin: {usd(lo_s)} to {usd(hi_s)}/kg SSO")
    add(f"      over SpaceX SSO rideshare: x{lo_s / sso['2027']:.2f} to x{hi_s / sso['2026']:.2f}")
    for g in (Group.WEST_FLYING, Group.WEST_NOT_IN_SERVICE, Group.CHINA):
        lo, hi = group_ranges[g]
        add(f"      over {g.value} ({span(lo, hi)}): x{lo_s / hi:.2f} to x{hi_s / lo:.2f}")
    add(f"      over Kinetica-1's stated cost ({usd(k1)}, orbit not given): x{lo_s / k1:.2f} to x{hi_s / k1:.2f}")
    lo_l, hi_l = ELECTRON_AT_SCALE_LEO_PER_KG
    add(f"   at scale, LEO (M6, 39 degrees): {usd(lo_l)} to {usd(hi_l)}/kg; over Bandwagon's last prices "
        f"($7,000 and $6,000): x{lo_l / BANDWAGON_2026_PER_KG:.2f} to x{hi_l / BANDWAGON_2025_PER_KG:.2f}")
    add(f"   M6 gives today's LEO as {usd(M6_TODAY_LEO_PER_KG[0])} to {usd(M6_TODAY_LEO_PER_KG[1])}/kg on unrounded "
        "masses; the difference from the line above is rounding")
    check("at-scale ratios over SpaceX match M6's x27 2.75 and x26 3.85",
          (round(lo_s / sso["2027"], 2), round(hi_s / sso["2026"], 2)) == (2.75, 3.85))
    add(f"      over Falcon 9 full to SSO ({usd(f9_sso)}): x{lo_s / f9_sso:.2f} to x{hi_s / f9_sso:.2f}")
    check("document 04's LEO figure is the 300 kg division", round(ELECTRON_PRICE_USD / 300) == 29_000)
    check("Electron LEO a kilogram is about $30.9k to $32.2k", (round(max(e_leo), -2), round(min(e_leo), -2)) == (32_200, 30_900))
    add("")

    failed = [label for label, ok in checks if not ok]
    add(f"checks: {len(checks)}, failed: {len(failed)}")
    for label in failed:
        add(f"   FAILED: {label}")

    OUT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
