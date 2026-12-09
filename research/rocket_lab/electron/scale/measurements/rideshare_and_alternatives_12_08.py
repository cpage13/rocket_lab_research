"""Rideshare, the alternatives and captive capacity: the arithmetic topic 04 relies on.

Every input is a sourced value from
`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md` (its section and tag noted
beside each); nothing here is a new estimate. Run from the repository root:

    PYTHONDONTWRITEBYTECODE=1 python3 -I \
        research/rocket_lab/electron/scale/measurements/rideshare_and_alternatives_12_08.py

It writes `rideshare_and_alternatives_12_08.txt` beside itself.
"""

import math
from collections import Counter
from pathlib import Path

OUT = Path(__file__).with_suffix(".txt")
lines: list[str] = []


def out(text: str = "") -> None:
    lines.append(text)


def money(x: float) -> str:
    return f"${x:,.0f}"


# --- Section 1: SpaceX rideshare to SSO -------------------------------------
BLOCK_KG = 50.0  # the first 50 kg is bought as a block (FACT-SS)
RIDESHARE = {  # when: (block price for 50 kg, price per extra kg)
    "late 2019": (None, 5_000.0),  # $1M for 200 kg, $5,000/kg (FACT)
    "Oct 2022": (275_000.0, 5_500.0),  # FACT-SS, Teslarati
    "Mar 2023 (Payload)": (None, 6_500.0),  # FACT-SS, dated
    "undated page copy": (300_000.0, 6_000.0),  # FACT-SS, search excerpt; date unknown
    "Transporter-15, Nov 2025": (325_000.0, 6_500.0),  # FACT-SS, dated
    "2026": (350_000.0, 7_000.0),  # FACT
    "2027 (reported)": (None, 7_500.0),  # FACT-SS, search excerpt, not fetched
}

out("1. SpaceX rideshare to SSO")
out("   price per kg by date, and the block's own rate")
for when, (block, per_kg) in RIDESHARE.items():
    block_rate = "n/a" if block is None else money(block / BLOCK_KG) + "/kg"
    out(f"   {when:<26} extra mass {money(per_kg)}/kg; 50 kg block at {block_rate}")
ratio = 7_000.0 / 5_000.0
cagr = ratio ** (1 / 7) - 1
out(f"   late 2019 to 2026 (dated points): x{ratio:.2f}, {cagr * 100:.1f}% a year over 7 years")
out("   Mar 2023 to Nov 2025: the dated points both read $6,500; the undated $6,000 copy is unsettled")


def rideshare_cost(mass_kg: float, block: float, per_kg: float) -> float:
    return block + max(0.0, mass_kg - BLOCK_KG) * per_kg


MASSES = [10.0, 50.0, 100.0, 150.0, 200.0, 300.0]
out("   what a satellite pays, 2026 ($350k block + $7,000/kg)")
for m in MASSES:
    c = rideshare_cost(m, 350_000.0, 7_000.0)
    out(f"     {m:>5.0f} kg: {money(c):>11}  = {money(c / m)}/kg")
out("   2027, ASSUMING the block scales to 50 kg x $7,500 = $375,000 (not published)")
for m in MASSES:
    c = rideshare_cost(m, 375_000.0, 7_500.0)
    out(f"     {m:>5.0f} kg: {money(c):>11}  = {money(c / m)}/kg")
out()

# --- Section 2: Falcon 9 dedicated ------------------------------------------
F9_PRICE_2026 = 74e6  # FACT, SpaceX's price list as quoted by KeepTrack and MEXC
F9_INTERNAL = 15e6  # ESTIMATE, Ars Technica via Spaceflight Now (KeepTrack)
F9_PAYLOADS = {  # KeepTrack ties the $74M to "up to 5.5 metric tons" to GTO (recovered)
    "GTO, booster recovered (5,500 kg; the price's basis)": 5_500.0,
    "LEO, booster reused (17,500 kg, estimate)": 17_500.0,  # repository, § 6
    "SSO, booster reused (13,000 kg, estimate)": 13_000.0,  # repository, § 6
    "LEO, expendable max (22,800 kg; not what $74M buys)": 22_800.0,  # repository, § 7
}
out("2. Falcon 9 dedicated, per kg")
for label, kg in F9_PAYLOADS.items():
    out(
        f"   {label:<54} list {money(F9_PRICE_2026 / kg)}/kg;"
        f" internal (est.) {money(F9_INTERNAL / kg)}/kg"
    )
out(
    f"   rideshare 2026 over dedicated Falcon 9 to SSO: "
    f"x{7_000.0 / (F9_PRICE_2026 / 13_000.0):.2f}"
)
out()

# --- Section 3: orbital mechanics of a tug ---------------------------------
MU = 398_600.4418  # km^3/s^2
RE = 6_378.137  # km
J2 = 1.08263e-3
SIDEREAL_YEAR_DAYS = 365.2422
H0 = 500.0  # km, a typical rideshare drop-off altitude


def circ_v(h_km: float) -> float:
    return math.sqrt(MU / (RE + h_km))  # km/s


def plane_change_dv(h_km: float, angle_deg: float) -> float:
    return 2 * circ_v(h_km) * math.sin(math.radians(angle_deg) / 2) * 1000  # m/s


def hohmann_dv(h1: float, h2: float) -> float:
    r1, r2 = RE + h1, RE + h2
    dv1 = math.sqrt(MU / r1) * (math.sqrt(2 * r2 / (r1 + r2)) - 1)
    dv2 = math.sqrt(MU / r2) * (1 - math.sqrt(2 * r1 / (r1 + r2)))
    return (abs(dv1) + abs(dv2)) * 1000  # m/s


def raan_rate_deg_day(h_km: float, inc_deg: float) -> float:
    a = RE + h_km
    n = math.sqrt(MU / a**3)  # rad/s
    rate = -1.5 * n * J2 * (RE / a) ** 2 * math.cos(math.radians(inc_deg))
    return math.degrees(rate) * 86_400


def sso_inclination(h_km: float) -> float:
    a = RE + h_km
    n = math.sqrt(MU / a**3)
    target = math.radians(360.0 / SIDEREAL_YEAR_DAYS) / 86_400  # rad/s
    return math.degrees(math.acos(-target / (1.5 * n * J2 * (RE / a) ** 2)))


out("3. What a tug's delta-v buys, from a 500 km circular drop-off")
out(f"   orbital speed at {H0:.0f} km: {circ_v(H0):.3f} km/s")
for ang in [1, 3, 5, 10, 30]:
    out(f"   inclination change {ang:>2} deg: {plane_change_dv(H0, ang):>6.0f} m/s")
for dv in [500.0, 1_000.0]:
    ang = math.degrees(2 * math.asin(dv / 1000 / (2 * circ_v(H0))))
    out(f"   {dv:>5.0f} m/s buys an inclination change of {ang:.2f} deg")
for h2 in [600.0, 800.0, 1_000.0]:
    out(f"   altitude {H0:.0f} to {h2:.0f} km (Hohmann): {hohmann_dv(H0, h2):.0f} m/s")
i_sso = sso_inclination(H0)
out(f"   SSO inclination at {H0:.0f} km: {i_sso:.2f} deg")
# one hour of local time (LTAN) is 15 deg of right ascension (RAAN)
d_raan = 15.0
theta = 2 * math.degrees(
    math.asin(math.sin(math.radians(i_sso)) * math.sin(math.radians(d_raan / 2)))
)
out(
    f"   1 hour of LTAN by a direct burn: plane angle {theta:.2f} deg,"
    f" {plane_change_dv(H0, theta):.0f} m/s"
)
base_rate = raan_rate_deg_day(H0, i_sso)
for dh in [100.0, 200.0]:
    drift = raan_rate_deg_day(H0 - dh, i_sso) - base_rate
    days = d_raan / abs(drift)
    dv_round_trip = 2 * hohmann_dv(H0 - dh, H0)
    out(
        f"   1 hour of LTAN by drifting {dh:.0f} km lower: {abs(drift):.4f} deg/day,"
        f" {days:.0f} days, about {dv_round_trip:.0f} m/s down and back"
    )
out()

# --- Section 3: rideshare plus a tug against a dedicated Electron ----------
ELECTRON_PRICE = 8.7e6  # document 01 (economics): revenue per launch on Rocket Lab's measures, 9M 2026; the repository's "commonly cited" $8.4M is kept in document 04 only
ELECTRON_RANGE = (7.5e6, 9.5e6)  # $7.5M earlier citation; $9.5M HASTE block buy
ELECTRON_LEO_KG, ELECTRON_SSO_KG = 300.0, 200.0  # repository, electron_specs § 7 table
ORBITER_ALL_IN = (8_000.0, 25_000.0)  # Launcher Orbiter, shared, incl. the SpaceX ride
MIRA_PER_VEHICLE = 28e6 / 2  # Space Force: $28M for two Mira vehicles (demonstrations)

out("3b. One small satellite to its own orbit: rideshare + tug against a dedicated Electron")
out(
    f"   Electron at {money(ELECTRON_PRICE)}: {money(ELECTRON_PRICE / ELECTRON_LEO_KG)}/kg LEO"
    f" full, {money(ELECTRON_PRICE / ELECTRON_SSO_KG)}/kg SSO full"
)
lo, hi = ELECTRON_RANGE
out(
    f"   Electron range {money(lo)} to {money(hi)}: "
    f"{money(lo / ELECTRON_SSO_KG)} to {money(hi / ELECTRON_SSO_KG)}/kg SSO full"
)
out(
    f"   Mira: {money(MIRA_PER_VEHICLE)} a vehicle, a purchase for demonstrations,"
    " not a ride price; launch inclusion unknown"
)
for m in [50.0, 100.0, 200.0]:
    rs = rideshare_cost(m, 350_000.0, 7_000.0)
    t_lo, t_hi = m * ORBITER_ALL_IN[0], m * ORBITER_ALL_IN[1]
    out(
        f"   {m:>4.0f} kg: rideshare alone {money(rs)};"
        f" rideshare + Orbiter-class tug {money(t_lo)} to {money(t_hi)};"
        f" Electron {money(ELECTRON_PRICE)} ({money(ELECTRON_PRICE / m)}/kg);"
        f" Electron over tug x{ELECTRON_PRICE / t_hi:.1f} to x{ELECTRON_PRICE / t_lo:.1f}"
    )
out()

# --- Section 4: other small launchers, per kg -------------------------------
LAUNCHERS = {  # name: (price low, price high, SSO kg, LEO kg, basis)
    "Electron (01's measure)": (ELECTRON_PRICE, ELECTRON_PRICE, 200.0, 300.0, "price, revenue per launch, 9M 2026"),
    "Firefly Alpha": (15e6, 17.6e6, 630.0, 1_030.0, "price, Wikipedia infobox"),
    "Ceres-1": (4.5e6, 4.5e6, 300.0, 400.0, "price, Wikipedia infobox"),
    "SSLV": (3.2e6, 3.7e6, 300.0, 500.0, "expected manufacturing COST, not a price"),
}
out("4. Small launchers per kg (full rocket)")
for name, (p_lo, p_hi, sso, leo, basis) in LAUNCHERS.items():
    out(
        f"   {name:<22} SSO {money(p_lo / sso)} to {money(p_hi / sso)}/kg;"
        f" LEO {money(p_lo / leo)} to {money(p_hi / leo)}/kg ({basis})"
    )
out()

# --- Section 5: Starship's 2026 payloads ------------------------------------
STARSHIP_2026 = {"13 (did not reach orbit)": 20, "14": 26, "15": 26}  # Starlink V3
in_orbit = STARSHIP_2026["14"] + STARSHIP_2026["15"]
out("5. Starship's 2026 Starlink V3 deployments")
out(f"   in orbit (flights 14, 15): {in_orbit}; on Flight 13, pre-orbital: {STARSHIP_2026['13 (did not reach orbit)']}")
out()

# --- Section 6: captive capacity --------------------------------------------
STARLINK = {  # year: (Starlink missions, launches, denominator)
    "2024": (89, 134, "Falcon family; 132 Falcon 9 + 2 Falcon Heavy"),
    "2024, Falcon 9 only": (89, 132, "both Falcon Heavy flights were non-Starlink"),
    "2025": (123, 165, "Falcon 9"),
    "2026 to Aug 22": (76, 99, "Falcon 9"),
}
out("6. Starlink's share of Falcon launches")
for year, (s, n, denom) in STARLINK.items():
    out(f"   {year:<20} {s:>3} of {n:>3} = {s / n * 100:.1f}%  ({denom}); others {n - s}")

KUIPER_BASE = {  # vehicle: launches bought (Wikipedia, Amazon, Motley Fool)
    "Atlas V": 9,
    "Vulcan": 38,
    "Ariane 6": 18 + 6,
    "New Glenn (firm, 2022)": 12,
    "New Glenn (options, 2022)": 15,
    "Falcon 9 (2023)": 3,
    "Falcon 9 (later)": 10,
}
NG_LATER = 12  # "12 additional New Glenn": separate (high) or drawn from the options (low)
low = sum(KUIPER_BASE.values())
high = low + NG_LATER
f9 = KUIPER_BASE["Falcon 9 (2023)"] + KUIPER_BASE["Falcon 9 (later)"]
ng_low = KUIPER_BASE["New Glenn (firm, 2022)"] + KUIPER_BASE["New Glenn (options, 2022)"]
ng_high = ng_low + NG_LATER
out(f"   Kuiper launches bought before 2026-12-03: {low} to {high} (options counted)")
out(
    f"     Falcon 9 {f9} ({f9 / high * 100:.1f}% to {f9 / low * 100:.1f}%);"
    f" New Glenn {ng_low} to {ng_high} ({ng_low / low * 100:.1f}% to {ng_high / high * 100:.1f}%)"
)
out(f"     plus the 2026-12-03 Blue Origin contract: 120 launches; then {low + 120} to {high + 120} in all")
out()

# --- Section 7: who buys Electron (every orbital row, 2025 and 2026) --------
ROWS_2025 = [  # flights 59 to 79, less HASTE flights 71, 72, 75
    "Kineis", "BlackSky", "iQPS", "Kineis", "OroraTech", "iQPS", "BlackSky",
    "iQPS", "HawkEye 360", "EchoStar", "iQPS", "E-Space", "Synspective",
    "iQPS", "BlackSky", "JAXA", "U.S. Space Force", "iQPS",
]
ROWS_2026 = [  # flights 80 to 101, less HASTE flights 82, 86, 89
    "Open Cosmos", "KAIST", "BlackSky", "Synspective", "ESA", "JAXA",
    "Synspective", "Space Systems Command", "Synspective", "iQPS", "iQPS",
    "Synspective", "BlackSky", "Synspective", "Synspective", "HawkEye 360",
    "iQPS", "iQPS", "Synspective",
]
HASTE = {"2025": ["Unknown", "Unknown", "DIU"], "2026": ["DIU and Hypersonix", "Unknown", "Unknown"]}
GOVERNMENT = {"JAXA", "U.S. Space Force", "KAIST", "ESA", "Space Systems Command"}
out("7. Electron's customers: every orbital flight in 2025 and 2026 (to flight 101)")
for year, rows in [("2025", ROWS_2025), ("2026", ROWS_2026)]:
    c = Counter(rows)
    gov = sum(v for k, v in c.items() if k in GOVERNMENT)
    jp_sar = c["Synspective"] + c["iQPS"]
    out(
        f"   {year}: {len(rows)} orbital + {len(HASTE[year])} HASTE = {len(rows) + len(HASTE[year])} launches;"
        f" orbital commercial {len(rows) - gov}, government or agency {gov};"
        f" Synspective + iQPS {jp_sar} ({jp_sar / len(rows) * 100:.0f}%)"
    )
    out("     " + ", ".join(f"{k} {v}" for k, v in c.most_common()))
    out("     HASTE customers: " + ", ".join(HASTE[year]))
BACKLOG, NEUTRON_BACKLOG = 117, 16
out(f"   launch backlog Q3 2026: {BACKLOG} missions, {NEUTRON_BACKLOG} Neutron, so {BACKLOG - NEUTRON_BACKLOG} Electron and HASTE")
out(f"   HASTE block buy: $190M / 20 = {money(190e6 / 20)} a flight (repository, electron_specs § 7)")
gmi_2025, gmi_rl_share = 367e6, 0.422
out(f"   GMI's 2025 market x Rocket Lab's share: {money(gmi_2025 * gmi_rl_share)}")
out(f"   GMI 2026 to 2035 check: 430M x 1.122^9 = {money(430e6 * 1.122**9)} (stated 1.16B)")
out(f"   Market Intelo 2025 to 2034 implied rate: {((6.4 / 1.8) ** (1 / 9) - 1) * 100:.1f}% (stated 14.2%)")
out()

# --- The earlier analysis's comparison, on one orbit -----------------------
out("A5. The earlier analysis: Electron's top-tier price against rideshare, same orbit")
for price in [1.6e6, 2.49e6, 2.7e6]:
    leo, sso = price / ELECTRON_LEO_KG, price / ELECTRON_SSO_KG
    out(
        f"   {money(price)}: LEO {money(leo)}/kg, SSO {money(sso)}/kg;"
        f" SSO over rideshare 2026 x{sso / 7_000:.2f}, 2027 x{sso / 7_500:.2f}"
    )
out("   (the earlier analysis set $8,300/kg LEO, i.e. about $2.49M, against $6,500/kg SSO)")
out(f"   its own ratio: x{8_300 / 6_500:.2f}; same orbit (SSO) at 2026 rideshare: x{(2.49e6 / 200) / 7_000:.2f}")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
