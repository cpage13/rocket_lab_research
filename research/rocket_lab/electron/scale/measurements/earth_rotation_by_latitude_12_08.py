"""The Earth's spin at each launch site, and what a due-east launch gains or an SSO launch gives up.

Run from anywhere: PYTHONDONTWRITEBYTECODE=1 python3 -I earth_rotation_by_latitude_12_08.py
Writes earth_rotation_by_latitude_12_08.txt beside this file. Standard library only.
"""

import logging
import math
from dataclasses import dataclass
from pathlib import Path

# WGS84 ellipsoid and the Earth's spin (NIMA TR8350.2, the WGS84 definition).
EQUATORIAL_RADIUS_M = 6_378_137.0
FLATTENING = 1.0 / 298.257223563
ECCENTRICITY_SQUARED = FLATTENING * (2.0 - FLATTENING)
SPIN_RATE_RAD_PER_S = 7.292115e-5
GRAVITATIONAL_PARAMETER_M3_PER_S2 = 3.986004418e14

# The study's reference SSO: 97.4 degrees is the sun-synchronous inclination near 500 km.
SSO_INCLINATION_DEG = 97.4
SSO_ALTITUDE_M = 500_000.0
# The low end of Electron's published performance: the user's guide charts a 180 km perigee orbit
# at 39 degrees, due east from Mahia (Payload User's Guide v6.5, its Figure 13 caption).
LOW_ORBIT_ALTITUDE_M = 180_000.0
# Rocket Lab's two published figures (August 2020 upgrade): "up to 300 kg to lower orbits" and
# "200 kg to 500 km SSO".
ELECTRON_LOW_ORBIT_KG = 300.0
ELECTRON_SSO_500_KG = 200.0


@dataclass(frozen=True)
class Site:
    """A launch site and the geodetic latitude its source gives (south negative)."""

    name: str
    latitude_deg: float
    source: str


SITES: tuple[Site, ...] = (
    Site("Equator (reference)", 0.0, "definition"),
    Site("Mahia, LC-1 (NZ)", -39.262, "Electron PUG v6.5: 39.262 S"),
    Site("Wallops, LC-2 (VA)", 37.834, "Electron PUG v6.5: 37.834 N"),
    Site("Kodiak, PSCA (AK)", 57.4353, "Wikipedia PSCA: 57 26 07 N"),
    Site("SaxaVord (UK)", 60.8183, "Wikipedia SaxaVord: 60 49 06 N"),
    Site("Esrange (SE)", 67.8939, "Wikipedia Esrange: 67 53 38 N"),
    Site("Andoya, Pad A (NO)", 69.1086, "Wikipedia Andoya Space: 69 06 31 N"),
)


@dataclass(frozen=True)
class SiteResult:
    """The Earth's spin at one site and its share along each launch direction, in m/s."""

    site: Site
    surface_speed: float
    due_east_component: float
    sso_azimuth_deg: float
    sso_component: float
    swing: float
    dv_due_east_at_500km: float
    dv_sso_at_500km: float


def surface_speed(latitude_deg: float) -> float:
    """The site's eastward speed from the spin: omega times its distance from the axis (WGS84)."""
    phi = math.radians(latitude_deg)
    distance_from_axis = (
        EQUATORIAL_RADIUS_M
        * math.cos(phi)
        / math.sqrt(1.0 - ECCENTRICITY_SQUARED * math.sin(phi) ** 2)
    )
    return SPIN_RATE_RAD_PER_S * distance_from_axis


def circular_speed(altitude_m: float) -> float:
    """The inertial speed of a circular orbit at this altitude above the equatorial radius."""
    return math.sqrt(GRAVITATIONAL_PARAMETER_M3_PER_S2 / (EQUATORIAL_RADIUS_M + altitude_m))


def hohmann_dv(from_altitude_m: float, to_altitude_m: float) -> float:
    """The two burns that raise a circular orbit to a higher circular orbit."""
    r1 = EQUATORIAL_RADIUS_M + from_altitude_m
    r2 = EQUATORIAL_RADIUS_M + to_altitude_m
    mu = GRAVITATIONAL_PARAMETER_M3_PER_S2
    transfer_semi_major = (r1 + r2) / 2.0
    perigee_speed = math.sqrt(mu * (2.0 / r1 - 1.0 / transfer_semi_major))
    apogee_speed = perigee_speed * r1 / r2
    return (perigee_speed - math.sqrt(mu / r1)) + (math.sqrt(mu / r2) - apogee_speed)


def circularize_dv(perigee_altitude_m: float, apogee_altitude_m: float) -> float:
    """The one burn at apogee that turns an ellipse into a circle at its apogee."""
    rp = EQUATORIAL_RADIUS_M + perigee_altitude_m
    ra = EQUATORIAL_RADIUS_M + apogee_altitude_m
    mu = GRAVITATIONAL_PARAMETER_M3_PER_S2
    apogee_speed = math.sqrt(mu * (2.0 / ra - 2.0 / (rp + ra)))
    return math.sqrt(mu / ra) - apogee_speed


def measure(site: Site) -> SiteResult:
    """The spin's share along a due-east launch and along a direct launch into the reference SSO."""
    v = surface_speed(site.latitude_deg)
    phi = math.radians(site.latitude_deg)
    sin_azimuth = math.cos(math.radians(SSO_INCLINATION_DEG)) / math.cos(phi)
    sso_component = v * sin_azimuth
    orbit_speed = circular_speed(SSO_ALTITUDE_M)
    dv_sso = math.sqrt(orbit_speed**2 + v**2 - 2.0 * orbit_speed * v * sin_azimuth)
    return SiteResult(
        site=site,
        surface_speed=v,
        due_east_component=v,
        sso_azimuth_deg=180.0 - math.degrees(math.asin(sin_azimuth)),
        sso_component=sso_component,
        swing=v - sso_component,
        dv_due_east_at_500km=orbit_speed - v,
        dv_sso_at_500km=dv_sso,
    )


def render(results: tuple[SiteResult, ...]) -> str:
    """The measurement as text: formulas, the table, the altitude term and the exchange ratio."""
    lines: list[str] = [
        "The Earth's spin by latitude (measured 2026-12-08)",
        "",
        "Formulas (WGS84 ellipsoid; phi the geodetic latitude, i the inclination):",
        "  surface speed     v(phi) = omega * a * cos(phi) / sqrt(1 - e^2 sin^2(phi))",
        "  due east          gain   = v(phi)            (the launch runs along the spin)",
        "  into inclination  sin(beta) = cos(i) / cos(phi)  (inertial launch azimuth beta, from north)",
        "                    share  = v(phi) * sin(beta) = v(phi) * cos(i) / cos(phi)",
        "                    (negative: the launch runs partly against the spin)",
        "  swing             = gain due east - share into SSO (what an SSO launch gives up)",
        "  vector check      dv = |V_orbit - v_site| = sqrt(V^2 + v^2 - 2 V v sin(beta)),",
        "                    V = sqrt(mu / (a + h)), h = 500 km; due east, dv = V - v",
        f"  omega = {SPIN_RATE_RAD_PER_S:.6e} rad/s, a = {EQUATORIAL_RADIUS_M:.0f} m, "
        f"1/f = {1.0 / FLATTENING:.9f}, mu = {GRAVITATIONAL_PARAMETER_M3_PER_S2:.10e} m^3/s^2",
        f"  reference SSO: i = {SSO_INCLINATION_DEG} deg, h = {SSO_ALTITUDE_M / 1000:.0f} km",
        "",
        "All speeds in m/s. SSO az: the southbound launch azimuth x, in degrees from north; the",
        "northbound solution is 540 - x, and both carry the same share of the spin.",
        "",
        f"{'Site':<22}{'lat':>9}{'v(phi)':>9}{'due-east':>10}{'SSO az':>9}"
        f"{'SSO share':>11}{'swing':>8}{'dv east':>9}{'dv SSO':>9}{'dv gap':>8}",
    ]
    for r in results:
        lines.append(
            f"{r.site.name:<22}{r.site.latitude_deg:>9.3f}{r.surface_speed:>9.1f}"
            f"{r.due_east_component:>10.1f}{r.sso_azimuth_deg:>9.1f}{r.sso_component:>11.1f}"
            f"{r.swing:>8.1f}{r.dv_due_east_at_500km:>9.1f}{r.dv_sso_at_500km:>9.1f}"
            f"{r.dv_sso_at_500km - r.dv_due_east_at_500km:>8.1f}"
        )
    lines.append("")
    lines.append("Latitude sources:")
    for r in results:
        lines.append(f"  {r.site.name}: {r.site.source}")

    mahia = next(r for r in results if r.site.name.startswith("Mahia"))
    lines += [
        "",
        "Direct SSO launch, each site against Mahia (dv SSO at 500 km; lower is better):",
    ]
    for r in results:
        if r.site.latitude_deg == 0.0:
            continue
        lines.append(
            f"  {r.site.name:<22} {r.dv_sso_at_500km:8.1f}   "
            f"vs Mahia {r.dv_sso_at_500km - mahia.dv_sso_at_500km:+6.1f}"
        )
    lines.append(
        "  Wallops is physics only: its range allows 38 to 60 degrees (PUG v6.5), so an SSO from"
    )
    lines.append("  there needs a dogleg, whose cost this measurement does not count.")

    hohmann = hohmann_dv(LOW_ORBIT_ALTITUDE_M, SSO_ALTITUDE_M)
    circularize = circularize_dv(LOW_ORBIT_ALTITUDE_M, SSO_ALTITUDE_M)
    rotation_gap = mahia.dv_sso_at_500km - mahia.dv_due_east_at_500km
    total_high = rotation_gap + hohmann
    total_low = rotation_gap + circularize
    drop_kg = ELECTRON_LOW_ORBIT_KG - ELECTRON_SSO_500_KG
    lines += [
        "",
        "The altitude term (the orbit's other share; no site changes it):",
        f"  180 km circular -> 500 km circular (Hohmann, two burns): {hohmann:6.1f}",
        f"  180 x 500 km ellipse -> 500 km circular (one burn):       {circularize:6.1f}",
        "",
        "Electron's exchange ratio, from Rocket Lab's two published figures (an estimate:",
        "payload is not linear in dv, and the 300 kg orbit's apogee is not published):",
        f"  drop: {ELECTRON_LOW_ORBIT_KG:.0f} kg (lower orbits, due east from Mahia at 39 deg) -> "
        f"{ELECTRON_SSO_500_KG:.0f} kg (500 km SSO) = {drop_kg:.0f} kg",
        f"  rotation gap at Mahia (dv SSO - dv east, both at 500 km): {rotation_gap:6.1f}",
        f"  plus altitude, from a 180 km circle:   total {total_high:6.1f}  -> "
        f"{drop_kg / total_high:.3f} kg per m/s",
        f"  plus altitude, from a 180 x 500 ellipse: total {total_low:6.1f}  -> "
        f"{drop_kg / total_low:.3f} kg per m/s",
        f"  rotation's share of the drop: {rotation_gap / total_high:.0%} to {rotation_gap / total_low:.0%};"
        f" altitude's: {hohmann / total_high:.0%} to {circularize / total_low:.0%}",
    ]
    for r in results:
        if r.site.latitude_deg == 0.0 or r is mahia:
            continue
        gain = mahia.dv_sso_at_500km - r.dv_sso_at_500km
        lines.append(
            f"  a direct SSO launch from {r.site.name:<20} saves {gain:5.1f} m/s against Mahia"
            f" = {gain * drop_kg / total_high:4.1f} to {gain * drop_kg / total_low:4.1f} kg"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Measure every site and write the text beside this script."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    results = tuple(measure(site) for site in SITES)
    output = Path(__file__).with_suffix(".txt")
    output.write_text(render(results), encoding="utf-8")
    logging.info("wrote %s", output)


if __name__ == "__main__":
    main()
