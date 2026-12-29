"""Volume model: the folded panel and radiator vs the Neutron fairing.

Volume is computed and surfaced but does NOT gate N (D6 mass-only
binding). The binding_constraint enum surfaces which envelope is
active per year.

Stowed-volume physics: a folded wing is a stack of panels, so its volume is its
area times how thick one folded panel is. The areas are the satellite's own
(:class:`data_center.spacecraft.Spacecraft`). The node volume adds the mounting
overhead and the bus's fixed volume (``gospel.node_volume_fixed_m3``).

Binding rule: the mass envelope binds when the leftover mass budget after
packing N packages is smaller than one more package (the engine decides this
where it computes N); the fairing binds when the stowed node fills it
(:data:`FAIRING_FULL_UTILIZATION_PCT`).

See `research/SOURCE_INDEX.md` for claim IDs and
`research/node_design/solar_radiator_trajectory.md` for the solar/radiator
dial narrative.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Final

from common.provenance import FieldPath, ProvenanceCell, cell
from data_center.config import BindingConstraint
from data_center.constants import MM_PER_M

logger = logging.getLogger(__name__)

FAIRING_FULL_UTILIZATION_PCT: Final[float] = 100.0
"""Volume utilization, in percent of the usable fairing volume, at which the
fairing is full. At or above it the volume envelope binds; above it the
stowed node no longer fits, which V15 fails."""


@dataclass(frozen=True)
class VolumeBreakdown:
    """Volume calculation breakdown per node.

    Attributes:
        solar_area_per_pkg_m2: Solar panel area per package, m2.
        radiator_area_per_pkg_m2: Radiator area per package, m2.
        volume_per_pkg_m3: Stowed volume per package, m3.
        volume_per_node_m3: Total node stowed volume, m3.
        volume_utilization_pct: Volume used as percent of Neutron fairing.
        binding_constraint: Which envelope (mass/volume/both/neither) binds.
    """

    solar_area_per_pkg_m2: ProvenanceCell
    radiator_area_per_pkg_m2: ProvenanceCell
    volume_per_pkg_m3: ProvenanceCell
    volume_per_node_m3: ProvenanceCell
    volume_utilization_pct: ProvenanceCell
    binding_constraint: ProvenanceCell


def compute_volume_per_pkg(
    solar_area_m2: float,
    solar_pitch_mm: float,
    radiator_area_m2: float,
    radiator_pitch_mm: float,
    *,
    uses: list[FieldPath],
) -> ProvenanceCell:
    """Folded volume per package: each wing's area times how thick it folds.

    Args:
        solar_area_m2: Panel area per package, m2.
        solar_pitch_mm: Thickness of one folded panel, mm.
        radiator_area_m2: Radiator area per package, m2.
        radiator_pitch_mm: Thickness of one folded radiator panel, mm.
        uses: JSON paths of the two areas and the two pitches.

    Returns:
        A :class:`ProvenanceCell` carrying the per-package folded volume, m3.
    """
    solar_m3 = solar_area_m2 * (solar_pitch_mm / MM_PER_M)
    radiator_m3 = radiator_area_m2 * (radiator_pitch_mm / MM_PER_M)
    return cell(
        value=solar_m3 + radiator_m3,
        unit="m3",
        formula_name="volume_per_pkg_stowed",
        uses=uses,
        sources=[
            "research/SOURCE_INDEX.md#THR-006",
            "research/node_design/solar_radiator_trajectory.md",
        ],
        description="Folded volume of one package's solar panel and radiator.",
    )


def compute_volume_per_node(
    n_packages: int,
    volume_per_pkg_m3: float,
    mounting_overhead_pct: float,
    node_volume_fixed_m3: float,
    *,
    n_path: FieldPath,
    vol_per_pkg_path: FieldPath,
    mounting_path: FieldPath,
    node_volume_fixed_path: FieldPath,
) -> ProvenanceCell:
    """Total node stowed volume including bus and mounting overhead.

    Args:
        n_packages: Packages per node.
        volume_per_pkg_m3: Stowed volume per package, m3.
        mounting_overhead_pct: Volume overhead from hinges, yokes, motors
            (a 0-1 fraction of the wings' volume).
        node_volume_fixed_m3: Fixed per-node stowed volume (bus and
            structure), m3: the configured ``gospel.node_volume_fixed_m3``.
        n_path: JSON path of the upstream package-count cell.
        vol_per_pkg_path: JSON path of the upstream per-package-volume cell.
        mounting_path: JSON path of the mounting-overhead dial.
        node_volume_fixed_path: JSON path of the fixed node volume dial.

    Returns:
        A :class:`ProvenanceCell` carrying the total node stowed volume, m3.
    """
    wings = n_packages * volume_per_pkg_m3
    total = wings * (1.0 + mounting_overhead_pct) + node_volume_fixed_m3
    return cell(
        value=total,
        unit="m3",
        formula_name="volume_per_node_from_n_and_vol_per_pkg",
        uses=[n_path, vol_per_pkg_path, mounting_path, node_volume_fixed_path],
        sources=[
            "research/SOURCE_INDEX.md#THR-006",
            "research/node_design/node_mass_model.md",
        ],
        description="Total node stowed volume: both wings with their overhead, and the bus.",
    )


def compute_volume_utilization(
    volume_per_node_m3: float,
    neutron_fairing_usable_volume_m3: float,
    *,
    node_volume_path: FieldPath,
    fairing_volume_path: FieldPath,
) -> ProvenanceCell:
    """Fraction of Neutron fairing volume used by stowed node.

    Args:
        volume_per_node_m3: Total node stowed volume, m3.
        neutron_fairing_usable_volume_m3: Neutron fairing usable volume, m3.
        node_volume_path: JSON path of the upstream node-volume cell.
        fairing_volume_path: JSON path of the fairing-volume dial.

    Returns:
        A :class:`ProvenanceCell` carrying volume utilization as a percent.
    """
    util = volume_per_node_m3 / neutron_fairing_usable_volume_m3 * 100.0
    return cell(
        value=util,
        unit="percent",
        formula_name="volume_utilization",
        uses=[node_volume_path, fairing_volume_path],
        sources=[
            "research/node_design/node_mass_model.md",
            "research/rocket_lab/neutron/neutron_specs.md",
        ],
        description="Volume utilization as percent of Neutron fairing usable volume.",
    )


def compute_binding_constraint(
    mass_bound: bool,
    volume_util_pct: float,
    *,
    mass_bound_uses: list[FieldPath],
    volume_util_path: FieldPath,
) -> ProvenanceCell:
    """Which envelope (mass / volume / both / neither) binds at this year.

    The mass verdict is decided by the engine where it computes N: mass binds
    when the leftover mass budget is smaller than one more package. The
    volume envelope binds when the stowed node fills the fairing
    (``volume_util_pct >= FAIRING_FULL_UTILIZATION_PCT``). Both binding is
    ``BOTH``; neither is ``NEITHER``.

    Args:
        mass_bound: Whether the mass envelope binds (leftover budget below
            one package).
        volume_util_pct: Volume utilization as a percent of the fairing.
        mass_bound_uses: JSON paths of the cells and dials the mass verdict
            derives from.
        volume_util_path: JSON path of the upstream volume-utilization cell.

    Returns:
        A :class:`ProvenanceCell` whose value is a :class:`BindingConstraint`
        enum string.
    """
    volume_bound = volume_util_pct >= FAIRING_FULL_UTILIZATION_PCT
    if mass_bound and volume_bound:
        val = BindingConstraint.BOTH.value
    elif mass_bound:
        val = BindingConstraint.MASS.value
    elif volume_bound:
        val = BindingConstraint.VOLUME.value
    else:
        val = BindingConstraint.NEITHER.value
    return cell(
        value=val,
        unit="enum",
        formula_name="binding_constraint_from_utilizations",
        uses=[*mass_bound_uses, volume_util_path],
        sources=["research/SOURCE_INDEX.md#NTR-007", "mass-only binding scenario"],
        description="Which envelope is binding (mass / volume / both / neither).",
    )


__all__ = [
    "FAIRING_FULL_UTILIZATION_PCT",
    "VolumeBreakdown",
    "compute_binding_constraint",
    "compute_volume_per_node",
    "compute_volume_per_pkg",
    "compute_volume_utilization",
]
