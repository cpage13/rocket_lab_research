"""The saturation curve's Walker shell: the pattern its inclination sets.

Unit tests of an edge the fixed inputs cannot reach: the shipped curve flies one shell, so its
drift tests see one side of the coverage study's rule only. Synthetic data, no grid: each
plane's ascending node is recovered from the module's own sub-satellite points at time 0,
before the Earth turns, as the normal of the orbit through the plane's first two slots.
"""

import numpy as np
import pytest

import communications.saturation as sat
from communications.saturation_curve import SaturationInputs, ShellInputs, walker_shape

POLAR_INCLINATION_DEG = 86.4
"""The shipped shell's inclination, Iridium NEXT's (COMM-635)."""

EVEN_PLANES_FLEET = 576
"""A requested fleet of 24 planes of 24: an even plane count."""

ODD_PLANES_FLEET = 529
"""A requested fleet of 23 planes of 23: an odd plane count."""

NODE_TOLERANCE_DEG = 1e-9
"""How far a recovered node may sit from its rule's place, degrees (rounding only)."""

LINE_QUANTUM_DEG = 1e-6
"""The step two equator-crossing lines are told apart at, degrees."""


def plane_nodes_deg(shell: ShellInputs, requested_fleet: int) -> np.ndarray:
    """Each plane's ascending node, degrees, from the shell the module builds at time 0."""
    planes, per_plane = walker_shape(requested_fleet)
    points = sat._walker_positions(shell, requested_fleet, 0.0)
    lat = points.lat_rad.reshape(planes, per_plane)
    lon = points.lon_rad.reshape(planes, per_plane)
    vectors = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
    normal = np.cross(vectors[:, 0, :], vectors[:, 1, :])
    return np.degrees(np.arctan2(normal[:, 0], -normal[:, 1]))


@pytest.mark.parametrize(
    ("inclination_deg", "pattern", "node_spread_deg"),
    [
        (53.0, "Delta", 360.0),
        (79.9, "Delta", 360.0),
        (80.0, "Star", 180.0),
        (POLAR_INCLINATION_DEG, "Star", 180.0),
        (90.0, "Star", 180.0),
    ],
)
def test_the_shell_is_a_walker_delta_below_80_degrees_and_a_star_at_or_above(
    inclination_deg: float, pattern: str, node_spread_deg: float
) -> None:
    """Objective: the curve's shell follows the coverage study's rule, which the Iridium floor's
    polar column was simulated by (COMM-727): a Walker Delta, its planes' ascending nodes over a
    full turn, below 80 degrees of inclination, and a Walker Star, over half a turn, at or above
    it; and the curve's published method names the pattern built.

    Sample: 576 requested satellites (24 planes of 24) at 53, 79.9, 80, 86.4 and 90 degrees.

    Expected outcome: plane p's node at 360 x p / 24 degrees below 80 and at 180 x p / 24 at or
    above, within 1e-9 degrees; the method names a "Walker Delta shell" below and a "Walker Star
    shell" at or above, at the shell's altitude and inclination.
    """
    shell = ShellInputs(inclination_deg=inclination_deg)
    planes, _ = walker_shape(EVEN_PLANES_FLEET)
    nodes = plane_nodes_deg(shell, EVEN_PLANES_FLEET)
    expected = node_spread_deg * np.arange(planes) / planes
    off = (nodes - expected + 180.0) % 360.0 - 180.0
    assert np.abs(off).max() <= NODE_TOLERANCE_DEG
    method = sat._method(SaturationInputs(shell=shell))
    assert (
        f"Walker {pattern} shell at {shell.altitude_km:g} km and {inclination_deg:g} degrees"
        in method
    )


@pytest.mark.parametrize("requested_fleet", [EVEN_PLANES_FLEET, ODD_PLANES_FLEET])
def test_the_polar_shell_crosses_the_equator_on_as_many_lines_as_planes(
    requested_fleet: int,
) -> None:
    """Objective: at the shipped 86.4 degrees no two planes share an equator crossing, so the
    equator is crossed by as many tracks as there are planes. A Delta there would put planes p
    and p + P / 2 of an even plane count on the same two crossings, 7.2 degrees apart, and
    thin the equator's coverage in a way no end-to-end check would point to.

    Sample: 576 requested satellites (24 planes, even) and 529 (23 planes, odd) at 86.4 degrees.

    Expected outcome: the planes' nodes, taken modulo 180 degrees and told apart at 1e-6
    degrees, fall on 24 and 23 distinct lines.
    """
    planes, _ = walker_shape(requested_fleet)
    nodes = plane_nodes_deg(ShellInputs(inclination_deg=POLAR_INCLINATION_DEG), requested_fleet)
    half_turn_quanta = round(180.0 / LINE_QUANTUM_DEG)
    lines = np.round(nodes / LINE_QUANTUM_DEG).astype(np.int64) % half_turn_quanta
    assert np.unique(lines).size == planes
