"""What an Electron's materials cost, bottom up, and where the hardware readings sit (wave 2, topic 06).

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I electron_bottom_up_12_08.py
Writes electron_bottom_up_12_08.txt beside it. Standard library only.

Every input is named with its source and tag. Masses the sources do not publish are
brackets ([ESTIMATE] or [UNKNOWN]), never single values; the output carries each bracket
through to a range.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "electron_bottom_up_12_08.txt"
G0 = 9.80665  # standard gravity, m/s^2

# Masses, kg. Electron Payload User's Guide v6.5 (August 2020, ReadKong's HTML copy):
# "VEHICLE MASS (LIFTOFF) 13,000KG"; "The 1.2 m diameter second stage has approximately
# 2,000 kg of propellant on board"; the kick stage "Dry mass 40 kg"; the fairing "Mass 44 kg";
# "up to 200 kg into a circular SSO at 500 km altitude"; up to 300 kg. Wikipedia agrees on
# 13.0 t and 44 kg. [FACT; the second stage's propellant FACT-SS]
LIFTOFF_KG = 13_000.0
S2_PROPELLANT_KG = 2_000.0
KICK_DRY_KG = 40.0
FAIRING_KG = 44.0
PAYLOAD_KG = (200.0, 300.0)
# Dry mass of the two stages with engines, batteries, kick stage and fairing: document 02
# section 3.1, about 1,000 to 1,500 kg, central 1,300 [ESTIMATE]; Peter Beck called the dry
# weight "less than a Mini Cooper" (Hackaday, 2018-01-29) [FACT-SS, a comparison].
DRY_KG = (1_000.0, 1_300.0, 1_500.0)
ENGINE_KG = 35.0  # Rutherford dry mass, Wikipedia infobox [FACT-SS]
ENGINES = 10
# The kick stage's propellant is not published and is left out (it is small beside 11 t).

# Burn times, s. Stage 1, MECO: T+2:25 (Open Cosmos, 2026-01-22, Space Launch Schedule);
# T+2:34, "after a two-and-a-half minute burn" (Spaceflight Now, 2019-06-26); T+2:37 (Rocket
# Lab's LOXSAT page, a search excerpt; the page refused the fetch). Stage 2, ignition to SECO:
# 2:31 to 8:59 = 388 s (2026-01-22); 2:44 to 8:55 = 371 s (2019); "a burn time of
# approximately five minutes" (user's guide v6.5). [FACT]
S1_BURN_S = (145.0, 157.0)
S2_BURN_S = (300.0, 388.0)
# Pump power. "Each engine has two small motors that generate 37 kW (50 hp)" (Wikipedia:
# Rutherford); "two 50 horsepower brushless motors" (Hackaday): 74 kW of shaft power an
# engine. "The first-stage battery ... can provide over 1 MW" (Wikipedia). [FACT-SS each]
MOTOR_KW = 37.0
MOTORS_PER_ENGINE = 2
S1_BATTERY_MW_CAPABILITY = 1.0
S1_ENGINES = 9

# Thrust and specific impulse for the mass-flow check: 224.3 kN sea level (infobox) and
# 162 kN (body text) for the nine first-stage engines; 311 s sea level; 25.8 kN and 343 s for
# the vacuum engine (Wikipedia: Electron, Rutherford). [FACT-SS; the two first-stage figures
# disagree]
S1_THRUST_KN = (162.0, 224.3)
S1_ISP_S = 311.0
S2_THRUST_KN = 25.8
S2_ISP_S = 343.0

# Prices.
# Propellant, $/kg: LOX $0.20 and RP-1 $0.70 after renegotiation, $2 early (NextBigFuture,
# Feb 2026, unattributed); LOX $0.27 and RP-1 $2.3 from US defense prices (Space Insider,
# 2023-06-13). [FACT: two sources, different bases]
LOX_PER_KG = (0.20, 0.27)
RP1_PER_KG = (0.70, 2.3)
# Battery cells and packs, $/kWh: BloombergNEF, 2026-12-01: LFP cells $58, BEV cells $78,
# the volume-weighted pack average $117, North American packs $145 [FACT-SS; the release];
# high-drain 21700 cells "roughly 6 USD per cell in bulk" (UAV Model blog, 2026-07-27), a
# 5,000 mAh cell holding 18.5 Wh (its 6S1P pack, 111 Wh) [FACT-SS, a hobby market].
CELL_PRICES_PER_KWH = (("LFP cell, BNEF 2026", 58.0), ("BEV cell, BNEF 2026", 78.0),
                       ("pack average, BNEF 2026", 117.0), ("North American pack, BNEF 2026", 145.0),
                       ("high-drain 21700 cell, bulk", 6.0 / (111.0 / 6.0) * 1000.0))
# Specific energy, Wh/kg: a quality 6S LiPo 138; Samsung 50S pack 264; Molicel P50B 270
# (UAV Model blog). [FACT-SS]
SPECIFIC_ENERGY_WH_PER_KG = (138.0, 270.0)
# Carbon fibre, $/kg, September 2026: Germany 40.2, UK 41.6, South Korea 41.9, Thailand 33.7,
# Argentina 32.7 (IMARC's price tracker) [FACT-SS]; fibre only, not prepreg or a finished part.
CARBON_FIBRE_PER_KG = (32.7, 41.9)
# Inconel 718 LPBF powder, $/kg, August 2025 (MWAlloys): OEM long-term contracts of 1,000+ kg
# $50 to $90; aerospace-grade certified lots $140 to $240; retail $80 to $260 [FACT-SS]. The
# Rutherford's alloy is not named in any source fetched (Carpenter supplies the powders, 3D
# Printing Industry, 2026-05-20): a nickel superalloy price stands in [ESTIMATE].
POWDER_PER_KG = (50.0, 260.0)

# Today's whole variable cost a launch, $M: $4.9M less the pool's share at 24 a year, $3.23M
# on a $40M pool to $4.32M on $14M (S1 section 8 (a)) [DERIVED on ESTIMATE].
TODAY_VARIABLE_M = (3.23, 4.32)
# Document 02's hardware readings, $/kg and $M at 1,300 kg [ESTIMATE, analogues].
READING_1_PER_KG = (750.0, 1_400.0)
READING_2_PER_KG = (1_800.0, 3_100.0)
READING_1_M = (1.0, 2.0)
READING_2_M = (2.3, 4.0)
LINT_1_RANGE_M = (1.0, 2.3)
LINT_1_EDGE_M = 3.0
# Per-launch operations inside the variable, an analogue share: the non-contractor share of a
# small launcher's ~$20M flyaway (agency 15%, range 10%, site and other 10%: 35%; The Space
# Review, 2004-09-27) and range, recovery and ground operations in an analyst's Falcon 9
# marginal ($3.0M of $1.488M + $8.0M + $0.25M + $1.0M + $3.0M; Satnews, 2026-08-27). [ESTIMATE]
FALCON_MARGINAL_PARTS_M = (1.488, 8.0, 0.25, 1.0, 3.0)
OPS_SHARE = (0.15, 0.35)


def rng(values: tuple[float, ...]) -> tuple[float, float]:
    return min(values), max(values)


def main() -> None:
    lines = ["Electron bottom up: materials, the battery, and where the hardware readings sit; 2026-12-08",
             "Ranges carry each bracketed input; $ are US dollars of their source's date (2025 to 2026).", ""]
    checks: list[tuple[str, bool]] = []

    # 1. Mass budget.
    lines.append("1. Mass budget (kg)")
    s1_prop = [LIFTOFF_KG - d - S2_PROPELLANT_KG - p for d in DRY_KG for p in PAYLOAD_KG]
    total_prop = [s + S2_PROPELLANT_KG for s in s1_prop]
    lines.append(f"  first-stage propellant = 13,000 - dry - 2,000 - payload: {min(s1_prop):,.0f} to {max(s1_prop):,.0f}")
    lines.append(f"  propellant a launch: {min(total_prop):,.0f} to {max(total_prop):,.0f}")
    lines.append(f"  propellant share of liftoff: {min(total_prop) / LIFTOFF_KG:.1%} to {max(total_prop) / LIFTOFF_KG:.1%}")
    engines_kg = ENGINE_KG * ENGINES
    lines.append(f"  ten Rutherfords: {engines_kg:.0f}, {engines_kg / DRY_KG[0]:.0%} to {engines_kg / DRY_KG[2]:.0%} of the dry mass")
    # Mass-flow check on the first stage.
    mdot_s1 = [p / t for p in s1_prop for t in S1_BURN_S]
    thrust_s1 = [m * S1_ISP_S * G0 / 1000.0 for m in mdot_s1]
    lines.append(f"  check: first-stage mass flow {min(mdot_s1):.1f} to {max(mdot_s1):.1f} kg/s over 145 to 157 s implies"
                 f" {min(thrust_s1):.0f} to {max(thrust_s1):.0f} kN at 311 s,")
    lines.append(f"    between the 162 kN and 224.3 kN Wikipedia gives for the nine engines")
    mdot_s2 = [S2_PROPELLANT_KG / t for t in S2_BURN_S]
    thrust_s2 = [m * S2_ISP_S * G0 / 1000.0 for m in mdot_s2]
    full_thrust_prop = [S2_THRUST_KN * 1000.0 / (S2_ISP_S * G0) * t for t in S2_BURN_S]
    lines.append(f"  check: 2,000 kg over 300 to 388 s is {min(thrust_s2):.1f} to {max(thrust_s2):.1f} kN at 343 s, against 25.8 kN rated;")
    lines.append(f"    at full thrust 300 to 388 s would burn {min(full_thrust_prop):,.0f} to {max(full_thrust_prop):,.0f} kg (the guide's 2,000 is 'approximately')")
    checks.append(("first-stage implied thrust lies between the two published figures",
                   S1_THRUST_KN[0] <= min(thrust_s1) and max(thrust_s1) <= S1_THRUST_KN[1]))
    lines.append("")

    # 2. Propellant cost.
    lines.append("2. Propellant ($ a launch)")
    lowest = min(total_prop) * min(LOX_PER_KG)
    highest = max(total_prop) * max(RP1_PER_KG)
    lines.append(f"  all of it at the lowest LOX price to all of it at the highest RP-1 price: ${lowest:,.0f} to ${highest:,.0f}")
    lines.append("  (no mixture ratio is published in the sources fetched, so the bracket spans both extremes)")
    lines.append("")

    # 3. The battery.
    lines.append("3. The battery: energy the pumps draw (delivered; the packs store more)")
    shaft_engine_kw = MOTOR_KW * MOTORS_PER_ENGINE
    s1_power_mw = (S1_ENGINES * shaft_engine_kw / 1000.0, S1_BATTERY_MW_CAPABILITY)
    s2_power_kw = (shaft_engine_kw, S1_BATTERY_MW_CAPABILITY * 1000.0 / S1_ENGINES)
    s1_kwh = [p * 1000.0 * t / 3600.0 for p in s1_power_mw for t in S1_BURN_S]
    s2_kwh = [p * t / 3600.0 for p in s2_power_kw for t in S2_BURN_S]
    total_kwh = (min(s1_kwh) + min(s2_kwh), max(s1_kwh) + max(s2_kwh))
    lines.append(f"  first stage: {s1_power_mw[0]:.3f} MW (nine engines' shaft power) to {s1_power_mw[1]:.1f} MW (the battery's"
                 f" stated capability) for 145 to 157 s: {min(s1_kwh):.1f} to {max(s1_kwh):.1f} kWh")
    lines.append(f"  second stage: {s2_power_kw[0]:.0f} to {s2_power_kw[1]:.0f} kW for 300 to 388 s: {min(s2_kwh):.1f} to {max(s2_kwh):.1f} kWh")
    lines.append(f"  total: {total_kwh[0]:.0f} to {total_kwh[1]:.0f} kWh; C-rate on the first stage: about"
                 f" {s1_power_mw[0] * 1000.0 / max(s1_kwh):.0f}C to {s1_power_mw[1] * 1000.0 / min(s1_kwh):.0f}C (a high-power cell)")
    lines.append("  cost of that energy at each price:")
    for label, price in CELL_PRICES_PER_KWH:
        lines.append(f"    {label:<32} ${price:>6.0f}/kWh   ${total_kwh[0] * price:>8,.0f} to ${total_kwh[1] * price:>8,.0f}")
    threshold = (1_000_000.0 / total_kwh[1], 1_000_000.0 / total_kwh[0])
    lines.append(f"  to cost $1M the cells would need ${threshold[0]:,.0f} to ${threshold[1]:,.0f} a kWh")
    mass = (total_kwh[0] * 1000.0 / SPECIFIC_ENERGY_WH_PER_KG[1], total_kwh[1] * 1000.0 / SPECIFIC_ENERGY_WH_PER_KG[0])
    lines.append(f"  mass of that energy at 138 to 270 Wh/kg: {mass[0]:.0f} to {mass[1]:.0f} kg (stored capacity and packaging add to it)")
    checks.append(("the battery stays under 2% of $1M at the high-drain bulk price",
                   total_kwh[1] * CELL_PRICES_PER_KWH[-1][1] < 20_000.0))
    lines.append("")

    # 4. Structure and engines' feedstock.
    lines.append("4. Structure and the engines' feedstock")
    remainder = [d - engines_kg - FAIRING_KG - KICK_DRY_KG - b for d in (DRY_KG[0], DRY_KG[2]) for b in mass]
    lines.append(f"  dry mass less engines, fairing, kick stage and battery: {max(0.0, min(remainder)):.0f} to {max(remainder):.0f} kg"
                 " (structure, tanks, avionics, valves, pressurization)")
    fibre = (max(0.0, min(remainder)) * CARBON_FIBRE_PER_KG[0], max(remainder) * CARBON_FIBRE_PER_KG[1])
    lines.append(f"  all of it as carbon fibre at $32.7 to $41.9/kg: ${fibre[0]:,.0f} to ${fibre[1]:,.0f} (fibre only)")
    fibre_threshold = 1_000_000.0 / max(remainder)
    lines.append(f"  to cost $1M that mass would need ${fibre_threshold:,.0f}/kg, {fibre_threshold / CARBON_FIBRE_PER_KG[1]:.0f} times the fibre price")
    powder = (engines_kg * POWDER_PER_KG[0], engines_kg * POWDER_PER_KG[1])
    lines.append(f"  the ten engines' 350 kg as printing powder at $50 to $260/kg: ${powder[0]:,.0f} to ${powder[1]:,.0f}"
                 " (an upper bound of the metal: not every part is printed)")
    lines.append("")

    # 5. The raw-commodity floor.
    lines.append("5. The raw-commodity floor (materials alone)")
    battery_cost = (total_kwh[0] * CELL_PRICES_PER_KWH[0][1], total_kwh[1] * CELL_PRICES_PER_KWH[-1][1])
    floor = (lowest + battery_cost[0] + fibre[0] + powder[0], highest + battery_cost[1] + fibre[1] + powder[1])
    lines.append(f"  propellant + cells + fibre + powder: ${floor[0]:,.0f} to ${floor[1]:,.0f}")
    lines.append(f"  share of today's whole variable ($3.23M to $4.32M): {floor[0] / (TODAY_VARIABLE_M[1] * 1e6):.1%} to"
                 f" {floor[1] / (TODAY_VARIABLE_M[0] * 1e6):.1%}")
    lines.append("  everything else (conversion labor, machine time, bought parts, avionics, test and per-launch")
    lines.append(f"  operations) is {1.0 - floor[1] / (TODAY_VARIABLE_M[0] * 1e6):.0%} to {1.0 - floor[0] / (TODAY_VARIABLE_M[1] * 1e6):.0%} of today's variable, and no source prices it")
    checks.append(("materials stay under 10% of today's variable", floor[1] / (TODAY_VARIABLE_M[0] * 1e6) < 0.10))
    lines.append("")

    # 6. Where Electron sits today, per kilogram.
    lines.append("6. Today's whole variable per kilogram of dry rocket ($/kg)")
    lines.append("  dry kg     $3.23M     $4.32M")
    for d in DRY_KG:
        lines.append(f"  {d:>6,.0f}   {TODAY_VARIABLE_M[0] * 1e6 / d:>8,.0f}   {TODAY_VARIABLE_M[1] * 1e6 / d:>8,.0f}")
    lines.append(f"  reading 1: ${READING_1_PER_KG[0]:,.0f} to ${READING_1_PER_KG[1]:,.0f}/kg; reading 2: ${READING_2_PER_KG[0]:,.0f} to ${READING_2_PER_KG[1]:,.0f}/kg")
    falcon_marginal = sum(FALCON_MARGINAL_PARTS_M)
    ops_falcon = FALCON_MARGINAL_PARTS_M[-1] / falcon_marginal
    lines.append(f"  per-launch operations inside the variable [ESTIMATE, analogues]: 35% (small launchers, 2004);"
                 f" {ops_falcon:.0%} (an analyst's Falcon 9 marginal, ${falcon_marginal:.2f}M)")
    hw = [v * (1.0 - s) for v in TODAY_VARIABLE_M for s in OPS_SHARE]
    lines.append(f"  hardware alone at a 15% to 35% operations share: ${min(hw):.2f}M to ${max(hw):.2f}M;"
                 f" at 1,300 kg ${min(hw) * 1e6 / 1300:,.0f} to ${max(hw) * 1e6 / 1300:,.0f}/kg")
    lines.append("")

    # 7. The readings tested on S1's pairs.
    lines.append("7. S1's four pairs (M4's nominal frontier), the whole variable at each volume, $M, and the band it lands in")
    pairs = ((14.0, 0.20, 4.32), (24.0, 0.15, 3.90), (30.0, 0.10, 3.65), (40.0, 0.05, 3.23))
    volumes = (("600 built", 600), ("1,100", 1_100), ("2,100", 2_100), ("4,100", 4_100))

    def band(cost: float) -> str:
        if cost < READING_1_M[0]:
            return "below R1"
        if cost <= READING_1_M[1]:
            return "R1"
        if cost < READING_2_M[0]:
            return "R1-R2 gap"
        if cost <= LINT_1_EDGE_M:
            return "R2 low half"
        if cost <= READING_2_M[1]:
            return "R2 upper half"
        return "above R2"

    lines.append("  pair             " + "".join(f"{label:>22}" for label, _ in volumes))
    landed_4100: list[float] = []
    for pool, rate, today in pairs:
        cells = []
        for _, n in volumes:
            cost = today * (1.0 - rate) ** math.log2(n / 100)
            cells.append(f"{cost:>8.2f} {band(cost):<13}")
            if n == 4_100:
                landed_4100.append(cost)
        lines.append(f"  ${pool:>4.0f}M, {rate:>4.0%}     " + "".join(f"{c:>22}" for c in cells))
    lines.append(f"  R1 = reading 1 ($1.0M to $2.0M); R2 = reading 2 ($2.3M to $4.0M), its low half to lint 1's $3.0M edge")
    lines.append(f"  today ($3.23M to $4.32M) already sits in reading 2; its upper half (above $3.0M) is where Electron is now,")
    lines.append("  not where it stops")
    inside = sum(1 for c in landed_4100 if LINT_1_RANGE_M[0] <= c <= LINT_1_RANGE_M[1])
    lines.append(f"  at 4,100 built: {inside} of {len(landed_4100)} pairs inside lint 1's $1.0M to $2.3M; every pair under its $3.0M edge")
    checks.append(("at 4,100 built three pairs land in $1.0M to $2.3M and all four under $3.0M",
                   inside == 3 and all(LINT_1_RANGE_M[0] <= c <= LINT_1_EDGE_M for c in landed_4100)))
    lines.append("")

    lines.append("Checks")
    for label, ok in checks:
        lines.append(f"  [{'ok' if ok else 'FAILED'}] {label}")
    lines.append(f"  {len(checks)} checks, {sum(1 for _, ok in checks if not ok)} failed")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
