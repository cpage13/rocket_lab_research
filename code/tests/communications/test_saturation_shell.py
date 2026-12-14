"""The saturation curve's Walker shell: the pattern and phasing its inclination sets.

A unit test of an edge the fixed inputs cannot reach: the shipped curve flies one shell, so its
drift tests see one side of the coverage study's rule only. Synthetic data, no grid: each
plane's ascending node and its first slot's argument of latitude are recovered from the
module's own sub-satellite points at time 0, before the Earth turns.
"""

import numpy as np
import numpy.typing as npt
import pytest

import communications.saturation as sat
from communications.saturation_curve import SaturationInputs, ShellInputs, walker_shape

POLAR_INCLINATION_DEG = 86.4
"""The shipped shell's inclination, Iridium NEXT's (COMM-635)."""

EVEN_PLANES_FLEET = 576
"""A requested fleet of 24 planes of 24: an even plane count."""

ODD_PLANES_FLEET = 529
"""A requested fleet of 23 planes of 23: an odd plane count, where a Star's phasing rounds down."""

ANGLE_TOLERANCE_DEG = 1e-9
"""How far a recovered angle may sit from its rule's place, degrees (rounding only)."""


def plane_geometry_deg(
    shell: ShellInputs, requested_fleet: int
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """Each plane's ascending node and its first slot's argument of latitude, degrees, from the
    shell the module builds at time 0: the orbit's normal through the plane's first two slots
    gives the node, and the first slot's angle from the node, in the orbit's plane, its
    argument."""
    planes, per_plane = walker_shape(requested_fleet)
    points = sat._walker_positions(shell, requested_fleet, 0.0)
    lat = points.lat_rad.reshape(planes, per_plane)
    lon = points.lon_rad.reshape(planes, per_plane)
    vectors = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
    normal = np.cross(vectors[:, 0, :], vectors[:, 1, :])
    normal /= np.linalg.norm(normal, axis=1, keepdims=True)
    node = np.arctan2(normal[:, 0], -normal[:, 1])
    toward_node = np.stack([np.cos(node), np.sin(node), np.zeros_like(node)], -1)
    first = vectors[:, 0, :]
    argument = np.arctan2(
        np.einsum("ij,ij->i", first, np.cross(normal, toward_node)),
        np.einsum("ij,ij->i", first, toward_node),
    )
    return np.degrees(node), np.degrees(argument)


def off_deg(
    found: npt.NDArray[np.float64], expected: npt.NDArray[np.float64]
) -> npt.NDArray[np.float64]:
    """The signed difference of two angles, degrees, folded into [-180, 180)."""
    return (found - expected + 180.0) % 360.0 - 180.0


@pytest.mark.parametrize(
    ("inclination_deg", "requested_fleet", "pattern"),
    [
        (53.0, EVEN_PLANES_FLEET, "Delta"),
        (79.9, EVEN_PLANES_FLEET, "Delta"),
        (80.0, EVEN_PLANES_FLEET, "Star"),
        (POLAR_INCLINATION_DEG, EVEN_PLANES_FLEET, "Star"),
        (POLAR_INCLINATION_DEG, ODD_PLANES_FLEET, "Star"),
        (90.0, EVEN_PLANES_FLEET, "Star"),
    ],
)
def test_the_shell_is_a_walker_delta_below_80_degrees_and_a_staggered_star_at_or_above(
    inclination_deg: float, requested_fleet: int, pattern: str
) -> None:
    """Objective: the curve's shell follows the coverage study's rule, which the Iridium floor's
    polar column was simulated by (COMM-727): below 80 degrees of inclination a Walker Delta, its
    planes' ascending nodes over a full turn, at phasing F = 1; at or above, a Walker Star, its
    nodes over half a turn, at F = floor(P / 2), so adjacent planes are staggered by about half a
    slot. A Delta at 86.4 degrees would put planes p and p + P / 2, which share their two equator
    crossings at any inclination, only 7.2 degrees apart, so an even plane count would lay
    doubled tracks; a Star at F = 1 would leave adjacent planes' gaps side by side. The curve's
    published method names the pattern built.

    Sample: 576 requested satellites (24 planes of 24) at 53, 79.9, 80, 86.4 and 90 degrees, and
    529 (23 planes of 23) at 86.4, where the Star's phasing rounds down to 11.

    Expected outcome: plane p's node at 360 x p / P degrees below 80 and at 180 x p / P at or
    above, and its first slot's argument of latitude at F x 360 x p / N, F = 1 below 80 and
    floor(P / 2) at or above, each within 1e-9 degrees; the method names a "Walker Delta shell"
    or a "Walker Star shell" at the shell's altitude and inclination.
    """
    shell = ShellInputs(inclination_deg=inclination_deg)
    planes, per_plane = walker_shape(requested_fleet)
    star = pattern == "Star"
    node_spread_deg = 180.0 if star else 360.0
    phasing = planes // 2 if star else 1
    nodes, arguments = plane_geometry_deg(shell, requested_fleet)
    plane = np.arange(planes)
    assert np.abs(off_deg(nodes, node_spread_deg * plane / planes)).max() <= ANGLE_TOLERANCE_DEG
    expected_arguments = phasing * 360.0 * plane / (planes * per_plane)
    assert np.abs(off_deg(arguments, expected_arguments)).max() <= ANGLE_TOLERANCE_DEG
    method = sat._method(SaturationInputs(shell=shell))
    assert (
        f"Walker {pattern} shell at {shell.altitude_km:g} km and {inclination_deg:g} degrees"
        in method
    )
