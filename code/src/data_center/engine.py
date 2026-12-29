"""The GPU-first valuation engine: YAML config in, the typed space artifact out.

This module is the deterministic computation. Given a
:class:`data_center.config.ValuationConfig`, it picks a frontier generation
for each fiscal year, applies the GPU-first formulas to derive per-year
per-node economics, rolls the living fleet up by cohort, and returns the
typed space artifact, a :class:`data_center.output.SpaceModelOutput`.

The GPU-first per-node formulas (the heart of the model):

    mass_per_pkg = kg/1000 + kW × (solar_t_per_kW + radiator_t_per_kW)
            N    = floor((mass_envelope − node_mass_fixed) / mass_per_pkg + ε)
       node_kW   = N × kW/pkg
   compute_cost  = N × $/pkg
    node_total   = compute + bus + solar + radiator + launch_cost(cadence) + flying
  cost_annual    = node_total / service_life
   price base    = the higher of the ground's cost for the node's hours and cost_annual (price)
   revenue_R     = price base × R(launch_year, band)

The panel's and the radiator's weight, cost and room all come from one satellite
(:class:`data_center.spacecraft.Spacecraft`), which sizes each part once. Launch
cost is cadence-indexed (SOURCE_INDEX NTR-009): a log-linear curve over the
launches-per-year the logistic cadence ramp produces. Bus cost compounds at
`bus_growth_pre` through `bus_flatten_after_yr`, then holds flat (D12).

(ε is :data:`~data_center.constants.PACKAGE_FIT_TOLERANCE`, so an exact fit
keeps its last package despite float rounding.) Mass binds when the leftover budget after N
packages is smaller than one more package; the volume model reports whether
the fairing binds too.

Each year's cadence (launches and the cadence-indexed launch cost) is
computed once, in :func:`compute_year`, and carried on the
:class:`YearComputation` for the fleet rollup.

The fleet rollup vintages each calendar year's launches into a
:class:`data_center.fleet.Cohort` and sums the living set (the
``fleet.service_life_years`` hard cliff, D1). Revenue is an R band (low /
central / high, D18), so every revenue / gross-profit / margin figure
surfaces as a three-way split.

The space artifact has five top-level keys (``metadata`` / ``inputs`` /
``physical`` / ``business`` / ``meta``, the cycle-2 layout); every leaf
numeric is a :class:`common.provenance.ProvenanceCell`. The artifact's
assembly (metadata + inputs + meta + the final ``SpaceModelOutput``) is
delegated to :func:`data_center.json_output.build_output`.

References:
    plan_05_20_cycle2.md § 5: Phase 4A (v8 output + JSON emit).
    strategy_05_20_cycle2.md § 3: the v8 schema.
    tests/test_parity.py: the frozen-trajectory parity test.
"""

from __future__ import annotations

import logging
import math
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Final

from common.cadence import compute_launch_cost_musd, compute_launches_per_year
from common.provenance import FieldPath, ProvenanceCell, YearString, as_float, as_int, cell

from .config import GospelInputs, ValuationConfig
from .constants import (
    GENERATION_EXTENSION_LOOKAHEAD_YEARS,
    KG_PER_T,
    PACKAGE_FIT_TOLERANCE,
    PERCENT_PER_FRACTION,
    USD_PER_MUSD,
)
from .fleet import (
    Cohort,
    business_year_path,
    compute_fleet_year,
    physical_year_path,
)
from .generations import (
    GenerationSpec,
    extend_generations,
    frontier_at,
)
from .input_manifest import RELEASE_CADENCE_PATH, GenerationField, generation_field_uses
from .output import (
    ArtifactRole,
    BusinessYear,
    CostBreakdownBlock,
    MassBreakdownBlock,
    PhysicalYear,
    SpaceModelOutput,
)
from .price import compute_price_year
from .spacecraft import (
    RADIATOR_AREA_USES,
    RADIATOR_COST_USES,
    RADIATOR_MASS_USES,
    SOLAR_AREA_USES,
    SOLAR_COST_USES,
    SOLAR_MASS_USES,
    SPACECRAFT_PATH,
    Spacecraft,
)
from .volume import (
    VolumeBreakdown,
    compute_binding_constraint,
    compute_volume_per_node,
    compute_volume_per_pkg,
    compute_volume_utilization,
)

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Per-year helpers
# ---------------------------------------------------------------------------


GEN_YEAR_AVAILABLE_PATH: Final[FieldPath] = "inputs.config.generations[].year_available"
"""Public list-form path of the generations' availability years (the frontier rule reads
every entry, so one ``[]`` path cites them all)."""


def _unique(paths: list[FieldPath]) -> list[FieldPath]:
    """Drop repeated paths from a ``uses`` list, keeping first-seen order."""
    return list(dict.fromkeys(paths))


def bus_cost_for_year(year_idx: int, gospel: GospelInputs) -> float:
    """Bus cost in a given model year ($M).

    Compounds at `bus_growth_pre` (typically a gentle decline) through
    `bus_flatten_after_yr`, then holds flat at that level (D12).

    Args:
        year_idx: Zero-based model year index.
        gospel: The locked gospel anchors (provides the bus dials).

    Returns:
        The per-node bus cost for the year, $M.
    """
    pre_years = min(year_idx, gospel.bus_flatten_after_yr)
    return gospel.bus_base_musd * (1.0 + gospel.bus_growth_pre) ** pre_years


# ---------------------------------------------------------------------------
# Per-year cell-producing functions (cycle-2 provenance, plan § 0.9)
# ---------------------------------------------------------------------------
#
# Each function below produces one leaf value of the per-node trajectory as
# a `ProvenanceCell`: value + unit + formula + uses + sources + description.


@dataclass(frozen=True)
class PackageMass:
    """One package's effective flown mass and the inputs it is built from.

    Not an output field: :func:`compute_year` sizes the node with the mass,
    and the cells that consume it (``gpus_per_node`` and ``mass_per_node_t``)
    cite its ``uses`` as their own.

    Attributes:
        mass_t: Per-package effective mass (generation mass plus apportioned
            solar and radiator), tonnes.
        uses: JSON paths of the inputs the mass is built from.
    """

    mass_t: float
    uses: list[FieldPath]


def compute_mass_per_pkg(
    gen_pkg_mass_t: float,
    kw_per_pkg: float,
    craft: Spacecraft,
    *,
    gen_mass_uses: list[FieldPath],
    kw_per_pkg_uses: list[FieldPath],
) -> PackageMass:
    """Per-package effective mass including apportioned solar + radiator.

    ``gen_pkg_mass_t + kw_per_pkg x (solar_t_per_kw + radiator_t_per_kw)``.
    Not an output cell: the formula text is carried by the cells that consume
    the mass (``n_packages_from_mass_envelope`` and
    ``mass_per_node_from_n_and_mass_per_pkg``), and its inputs by their ``uses``.

    Args:
        gen_pkg_mass_t: The generation's per-package mass, tonnes.
        kw_per_pkg: The generation's per-package electrical power, kW.
        craft: The satellite, for its panel's and radiator's weight a kilowatt.
        gen_mass_uses: JSON paths behind the generation's package mass
            (:func:`data_center.input_manifest.generation_field_uses`, plus
            the year's frontier-generation cell).
        kw_per_pkg_uses: JSON paths behind the generation's package power.

    Returns:
        The :class:`PackageMass`: the per-package mass in tonnes and the
        de-duplicated input paths behind it.
    """
    return PackageMass(
        mass_t=gen_pkg_mass_t + kw_per_pkg * (craft.solar_t_per_kw + craft.radiator_t_per_kw),
        uses=_unique([*gen_mass_uses, *kw_per_pkg_uses, *SOLAR_MASS_USES, *RADIATOR_MASS_USES]),
    )


def compute_n_packages(
    mass_budget_t: float,
    mass_per_pkg_t: float,
    *,
    mass_budget_uses: list[FieldPath],
    mass_per_pkg_uses: list[FieldPath],
) -> ProvenanceCell:
    """Packages per node: the mass-bound floor (D6).

    Floors ``mass_budget_t / mass_per_pkg_t`` after adding
    :data:`~data_center.constants.PACKAGE_FIT_TOLERANCE`, so an exact fit is
    not lost to float rounding (a fit short by less than that fraction of a
    package also keeps its last package).

    Args:
        mass_budget_t: Mass available for packages (envelope - fixed), tonnes.
        mass_per_pkg_t: Per-package effective mass, tonnes.
        mass_budget_uses: JSON paths of the dials the mass budget is built
            from (the envelope and the fixed node mass).
        mass_per_pkg_uses: JSON paths of the inputs the per-package mass is
            built from (:func:`compute_mass_per_pkg`'s ``uses``).

    Returns:
        A :class:`ProvenanceCell` carrying the integer package count.
    """
    value = (
        math.floor(mass_budget_t / mass_per_pkg_t + PACKAGE_FIT_TOLERANCE)
        if mass_per_pkg_t > 0
        else 0
    )
    return cell(
        value=value,
        unit="count",
        formula_name="n_packages_from_mass_envelope",
        uses=[*mass_budget_uses, *mass_per_pkg_uses],
        sources=["cycle-1 engine formula", "research/SOURCE_INDEX.md#NTR-007"],
        description="Packages per node, mass-bound floor of the mass budget.",
    )


def compute_kw_per_node(
    n_packages: int,
    kw_per_pkg: float,
    *,
    n_packages_path: FieldPath,
    kw_per_pkg_uses: list[FieldPath],
) -> ProvenanceCell:
    """Total node electrical power: N x kW/pkg (derived, not capped, D3).

    Args:
        n_packages: Packages per node.
        kw_per_pkg: The generation's per-package electrical power, kW.
        n_packages_path: JSON path of the upstream package-count cell.
        kw_per_pkg_uses: JSON paths behind the generation's package power.

    Returns:
        A :class:`ProvenanceCell` carrying the node power in kW.
    """
    return cell(
        value=n_packages * kw_per_pkg,
        unit="kW",
        formula_name="kw_per_node_from_n_and_kw_per_pkg",
        uses=[n_packages_path, *kw_per_pkg_uses],
        sources=["cycle-1 engine formula", "research/SOURCE_INDEX.md#THR-011"],
        description="Total node electrical power, N packages x kW per package.",
    )


def compute_mass_per_node(
    n_packages: int,
    mass_per_pkg_t: float,
    node_mass_fixed_t: float,
    *,
    n_packages_path: FieldPath,
    mass_per_pkg_uses: list[FieldPath],
    node_mass_fixed_path: FieldPath,
) -> ProvenanceCell:
    """Total node mass: N x mass_per_pkg + the fixed bus mass.

    Args:
        n_packages: Packages per node.
        mass_per_pkg_t: Per-package effective mass, tonnes.
        node_mass_fixed_t: Fixed per-node (bus) mass, tonnes.
        n_packages_path: JSON path of the upstream package-count cell.
        mass_per_pkg_uses: JSON paths of the inputs the per-package mass is
            built from (:func:`compute_mass_per_pkg`'s ``uses``).
        node_mass_fixed_path: JSON path of the node-fixed-mass dial.

    Returns:
        A :class:`ProvenanceCell` carrying the total node mass in tonnes.
    """
    return cell(
        value=node_mass_fixed_t + n_packages * mass_per_pkg_t,
        unit="t",
        formula_name="mass_per_node_from_n_and_mass_per_pkg",
        uses=[n_packages_path, *mass_per_pkg_uses, node_mass_fixed_path],
        sources=["cycle-1 engine formula"],
        description="Total node mass, N x per-package mass plus the fixed bus mass.",
    )


def compute_mass_util(
    node_mass_t: float,
    mass_envelope_t: float,
    *,
    node_mass_path: FieldPath,
    mass_envelope_path: FieldPath,
) -> ProvenanceCell:
    """Mass utilisation: node mass as a percent of the mass envelope.

    The cell carries a **percent** (0-100); cycle-1 carried a 0-1
    fraction. The conversion lives here so every consumer sees one
    convention.

    Args:
        node_mass_t: Total node mass, tonnes.
        mass_envelope_t: Neutron mass envelope to SSO, tonnes.
        node_mass_path: JSON path of the upstream node-mass cell.
        mass_envelope_path: JSON path of the mass-envelope dial.

    Returns:
        A :class:`ProvenanceCell` carrying the mass utilisation in percent;
        ``0.0`` if the envelope is not positive.
    """
    value = (node_mass_t / mass_envelope_t * 100.0) if mass_envelope_t > 0 else 0.0
    return cell(
        value=value,
        unit="percent",
        formula_name="mass_utilization",
        uses=[node_mass_path, mass_envelope_path],
        sources=["cycle-1 engine formula"],
        description="Percent of the Neutron mass envelope used by one node.",
    )


def compute_pf_per_node(
    n_packages: int,
    pf_per_pkg: float,
    *,
    n_packages_path: FieldPath,
    pf_per_pkg_uses: list[FieldPath],
) -> ProvenanceCell:
    """Total node compute: N x PFLOPS/pkg.

    Args:
        n_packages: Packages per node.
        pf_per_pkg: The generation's dense-FP4 PFLOPS per package.
        n_packages_path: JSON path of the upstream package-count cell.
        pf_per_pkg_uses: JSON paths behind the generation's package PFLOPS.

    Returns:
        A :class:`ProvenanceCell` carrying the node compute in PFLOPS.
    """
    return cell(
        value=n_packages * pf_per_pkg,
        unit="PFLOPS",
        formula_name="pf_per_node_from_n_and_pf_per_pkg",
        uses=[n_packages_path, *pf_per_pkg_uses],
        sources=["cycle-1 engine formula"],
        description="Total node compute, N packages x PFLOPS per package.",
    )


def compute_pf_per_kw(
    pf_node: float,
    node_kw: float,
    *,
    pf_node_path: FieldPath,
    node_kw_path: FieldPath,
) -> ProvenanceCell:
    """Compute density: PFLOPS per node kW.

    Args:
        pf_node: Total node compute, PFLOPS.
        node_kw: Total node electrical power, kW.
        pf_node_path: JSON path of the upstream node-PFLOPS cell.
        node_kw_path: JSON path of the upstream node-kW cell.

    Returns:
        A :class:`ProvenanceCell` carrying the compute density in PFLOPS/kW;
        ``0.0`` if node power is not positive.
    """
    value = (pf_node / node_kw) if node_kw > 0 else 0.0
    return cell(
        value=value,
        unit="PFLOPS/kW",
        formula_name="pf_per_kw_from_node_pf_and_kw",
        uses=[pf_node_path, node_kw_path],
        sources=["cycle-1 engine formula"],
        description="Compute density, node PFLOPS per node kW.",
    )


@dataclass(frozen=True)
class CostBreakdown:
    """The per-node cost lines, each a :class:`ProvenanceCell`.

    Attributes:
        compute: Compute (all packages) build cost.
        bus: Bus build cost.
        solar: Solar-array build cost.
        radiator: Radiator build cost.
        launch: Launch cost (cadence-indexed).
        flying: Flying the node for its service life.
    """

    compute: ProvenanceCell
    bus: ProvenanceCell
    solar: ProvenanceCell
    radiator: ProvenanceCell
    launch: ProvenanceCell
    flying: ProvenanceCell


def compute_cost_per_node_breakdown(
    n_packages: int,
    usd_per_pkg: int,
    kw_per_node: float,
    craft: Spacecraft,
    bus_musd: float,
    launch_musd: float,
    *,
    n_packages_path: FieldPath,
    usd_per_pkg_uses: list[FieldPath],
    kw_per_node_path: FieldPath,
    launch_cost_path: FieldPath,
) -> CostBreakdown:
    """The six per-node cost lines as provenance cells.

    Each dial-set line cites first the SOURCE_INDEX claim of the cost dial
    that sets it (a claim about that cost, never a mass or power claim), then
    any supporting cost evidence. The compute line cites no claim: no ledger
    row describes the node compute cost, and its package prices are the
    generation inputs, which carry their own citations.

    Args:
        n_packages: Packages per node.
        usd_per_pkg: The generation's per-package price, $.
        kw_per_node: Total node power, kW (solar, radiator and flying scale off it).
        craft: The satellite, for its panel's and radiator's cost and its flying.
        bus_musd: Bus build cost this year, $M (from ``bus_cost_for_year``).
        launch_musd: Launch cost this year, $M (cadence-indexed).
        n_packages_path: JSON path of the upstream package-count cell.
        usd_per_pkg_uses: JSON paths behind the generation's package price.
        kw_per_node_path: JSON path of the upstream node-kW cell.
        launch_cost_path: JSON path of the upstream cadence launch-cost cell.

    Returns:
        A :class:`CostBreakdown` of six provenance cells, all in $M.
    """
    compute_musd = n_packages * usd_per_pkg / USD_PER_MUSD
    return CostBreakdown(
        compute=cell(
            value=compute_musd,
            unit="MUSD",
            formula_name="compute_cost_from_n_and_usd_per_pkg",
            uses=[n_packages_path, *usd_per_pkg_uses],
            sources=["cycle-1 engine formula"],
            description="Per-node compute build cost (all packages).",
        ),
        bus=cell(
            value=bus_musd,
            unit="MUSD",
            formula_name="bus_cost_from_growth_and_flatten",
            uses=[
                "inputs.config.physical.bus_base_musd",
                "inputs.config.physical.bus_growth_pre",
                "inputs.config.physical.bus_flatten_after_yr",
            ],
            sources=["research/SOURCE_INDEX.md#RLDC-BUS-COST", "cycle-1 cost dial"],
            description="Per-node bus build cost (declines then flattens).",
        ),
        solar=cell(
            value=craft.solar_musd_per_kw * kw_per_node,
            unit="MUSD",
            formula_name="solar_cost_from_kw_and_area",
            uses=[kw_per_node_path, *SOLAR_COST_USES],
            sources=[
                "research/SOURCE_INDEX.md#RLDC-SOLAR-RADIATOR-COST",
                "research/SOURCE_INDEX.md#THR-013",
            ],
            description="Per-node solar-array build cost.",
        ),
        radiator=cell(
            value=craft.radiator_musd_per_kw * kw_per_node,
            unit="MUSD",
            formula_name="radiator_cost_from_kw_and_area",
            uses=[kw_per_node_path, *RADIATOR_COST_USES],
            sources=[
                "research/SOURCE_INDEX.md#RLDC-SOLAR-RADIATOR-COST",
                "research/SOURCE_INDEX.md#THR-016",
            ],
            description="Per-node radiator build cost.",
        ),
        launch=cell(
            value=launch_musd,
            unit="MUSD",
            formula_name="launch_cost_musd_from_cadence_log_linear",
            uses=[launch_cost_path],
            sources=[
                "research/SOURCE_INDEX.md#RLDC-LAUNCH-COST-2036",
                "research/SOURCE_INDEX.md#NTR-009",
            ],
            description="Per-node launch cost (cadence-indexed log-linear curve).",
        ),
        flying=cell(
            value=craft.flying_musd(kw_per_node),
            unit="MUSD",
            formula_name="flying_cost_from_kw_and_life",
            uses=[
                kw_per_node_path,
                f"{SPACECRAFT_PATH}.flying_musd_per_mw_year",
                "inputs.config.fleet.service_life_years",
            ],
            sources=["research/SOURCE_INDEX.md#RLDC-ORBIT-FLYING"],
            description="Flying one node for its whole service life.",
        ),
    )


def compute_build_and_launch_cost(
    breakdown: CostBreakdown,
    *,
    cost_breakdown_path: FieldPath,
) -> ProvenanceCell:
    """What one node costs before it earns anything: every line but flying.

    Args:
        breakdown: The year's :class:`CostBreakdown`.
        cost_breakdown_path: JSON path of this year's ``cost_breakdown``
            sub-object, under which the lines summed are addressed.
    """
    total = (
        as_float(breakdown.compute)
        + as_float(breakdown.bus)
        + as_float(breakdown.solar)
        + as_float(breakdown.radiator)
        + as_float(breakdown.launch)
    )
    return cell(
        value=total,
        unit="MUSD",
        formula_name="build_and_launch_cost_from_breakdown",
        uses=[
            f"{cost_breakdown_path}.compute",
            f"{cost_breakdown_path}.bus",
            f"{cost_breakdown_path}.solar",
            f"{cost_breakdown_path}.radiator",
            f"{cost_breakdown_path}.launch",
        ],
        sources=["cycle-1 engine formula"],
        description="What one node costs up front: its GPU packages, satellite and launch.",
    )


def compute_node_total_cost(
    build_and_launch_musd: float,
    flying_musd: float,
    *,
    cost_breakdown_path: FieldPath,
) -> ProvenanceCell:
    """Everything one node costs over its service life: built, launched and flown.

    Args:
        build_and_launch_musd: What the node costs up front, $M.
        flying_musd: Flying it for its service life, $M.
        cost_breakdown_path: JSON path of this year's ``cost_breakdown``.
    """
    return cell(
        value=build_and_launch_musd + flying_musd,
        unit="MUSD",
        formula_name="node_total_cost_from_breakdown",
        uses=[f"{cost_breakdown_path}.build_and_launch", f"{cost_breakdown_path}.flying"],
        sources=["cycle-1 engine formula"],
        description="Everything one node costs over its service life: built, launched and flown.",
    )


def compute_cost_annual_per_node(
    node_total_musd: float,
    service_life_years: int,
    *,
    node_total_path: FieldPath,
    service_life_path: FieldPath,
) -> ProvenanceCell:
    """Annualized per-node cost: total node cost spread over the service life.

    Args:
        node_total_musd: Everything one node costs over its service life, $M.
        service_life_years: Node operating life in years (D1 cliff).
        node_total_path: JSON path of the upstream node-total cell.
        service_life_path: JSON path of the service-life dial.

    Returns:
        A :class:`ProvenanceCell` carrying the annualized cost per node,
        $M/yr; ``0.0`` if the service life is not positive.
    """
    value = node_total_musd / service_life_years if service_life_years > 0 else 0.0
    return cell(
        value=value,
        unit="MUSD",
        formula_name="cost_annual_per_node_from_breakdown",
        uses=[node_total_path, service_life_path],
        sources=["cycle-1 engine formula", "research/SOURCE_INDEX.md#THR-008"],
        description="Annualized cost per node over the service life.",
    )


# ---------------------------------------------------------------------------
# Cycle-2 cadence wiring
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CadenceYear:
    """One model year's cadence outputs: launches and per-launch cost.

    Attributes:
        launches: Launches in this model year (logistic ramp), a cell.
        launch_cost_musd: Per-launch cost at this year's cadence, a cell.
    """

    launches: ProvenanceCell
    launch_cost_musd: ProvenanceCell


def compute_cadence_year(year_idx: int, config: ValuationConfig) -> CadenceYear:
    """Compute one model year's launches and cadence-indexed launch cost.

    Reads the launch-cadence dials from ``config.cadence`` and the
    launch-cost dials from ``config.launch_cost``; the launch cost is
    priced at the launches-per-year the cadence ramp produces.

    Args:
        year_idx: Zero-based model year index.
        config: The valuation config (provides ``cadence`` + ``launch_cost``).

    Returns:
        A :class:`CadenceYear` of two provenance cells.
    """
    cad = config.cadence
    lc = config.launch_cost
    launches_cell = compute_launches_per_year(
        year_idx,
        cadence_ceiling=cad.cadence_ceiling,
        launches_at_year_5=cad.launches_at_year_5,
        launches_at_year_10=cad.launches_at_year_10,
        first_launch_year=cad.first_launch_year,
    )
    launches = as_float(launches_cell)
    launch_cost_cell = compute_launch_cost_musd(
        launches,
        low_cadence_cost_musd=lc.low_cadence_cost_musd,
        high_cadence_cost_musd=lc.high_cadence_cost_musd,
        low_cadence_launches=lc.low_cadence_launches,
        high_cadence_launches=lc.high_cadence_launches,
    )
    return CadenceYear(launches=launches_cell, launch_cost_musd=launch_cost_cell)


# ---------------------------------------------------------------------------
# Cycle-2 volume wiring
# ---------------------------------------------------------------------------


def compute_volume_year(
    n_packages: int,
    mass_bound: bool,
    kw_per_pkg: float,
    config: ValuationConfig,
    craft: Spacecraft,
    *,
    fy_path: FieldPath,
    kw_per_pkg_uses: list[FieldPath],
) -> VolumeBreakdown:
    """Compute one year's stowed-volume breakdown and binding constraint.

    Chains the volume-model cell producers: the two wings' areas per package,
    their folded volume, total node volume, fairing utilization, and the
    mass-vs-volume binding constraint. Reads the areas from the satellite, the
    folds from ``config.volume`` and the fixed node volume from
    ``config.gospel.node_volume_fixed_m3``.

    Args:
        n_packages: Packages per node this year (the mass-bound N).
        mass_bound: Whether the mass envelope binds this year (the leftover
            mass budget after N packages is below one package), decided by
            :func:`compute_year` where N is computed.
        kw_per_pkg: The frontier generation's per-package kW this year.
        config: The valuation config (provides the ``volume`` dial block and
            the fixed node volume).
        craft: The satellite, for its two areas.
        fy_path: JSON path of this fiscal year's physical block, e.g.
            ``physical.years."2036"``, used to build the cell-to-cell
            ``uses`` back-pointers so they resolve to real cells.
        kw_per_pkg_uses: JSON paths behind the frontier generation's
            package power (its input cell, its derivation when extrapolated,
            and the year's frontier-generation cell).

    Returns:
        A :class:`VolumeBreakdown` of provenance cells.
    """
    vol = config.volume
    solar_area_cell = cell(
        value=kw_per_pkg * craft.solar_m2_per_kw,
        unit="m2",
        formula_name="solar_area_per_pkg_from_last_day_draw",
        uses=[*kw_per_pkg_uses, *SOLAR_AREA_USES],
        sources=["research/SOURCE_INDEX.md#RLDC-SOLAR-PANEL-SIZE"],
        description="Solar panel one package needs to have its power on its last day in service.",
    )
    radiator_area_cell = cell(
        value=kw_per_pkg * craft.radiator_m2_per_kw,
        unit="m2",
        formula_name="radiator_area_per_pkg_from_heat",
        uses=[*kw_per_pkg_uses, *RADIATOR_AREA_USES],
        sources=["research/SOURCE_INDEX.md#RLDC-RADIATOR-SIZE"],
        description="Radiator one package needs to shed everything its panel feeds in.",
    )
    volume_per_pkg_cell = compute_volume_per_pkg(
        as_float(solar_area_cell),
        vol.stowed_pitch_mm,
        as_float(radiator_area_cell),
        vol.radiator_pitch_mm,
        uses=[
            f"{fy_path}.solar_area_per_pkg_m2",
            "inputs.config.volume.stowed_pitch_mm",
            f"{fy_path}.radiator_area_per_pkg_m2",
            "inputs.config.volume.radiator_pitch_mm",
        ],
    )
    volume_per_node_cell = compute_volume_per_node(
        n_packages,
        as_float(volume_per_pkg_cell),
        vol.mounting_overhead_pct,
        config.gospel.node_volume_fixed_m3,
        n_path=f"{fy_path}.gpus_per_node",
        vol_per_pkg_path=f"{fy_path}.volume_per_pkg_m3",
        mounting_path="inputs.config.volume.mounting_overhead_pct",
        node_volume_fixed_path="inputs.config.physical.node_volume_fixed_m3",
    )
    volume_util_cell = compute_volume_utilization(
        as_float(volume_per_node_cell),
        vol.neutron_fairing_usable_volume_m3,
        node_volume_path=f"{fy_path}.volume_per_node_m3",
        fairing_volume_path="inputs.config.volume.neutron_fairing_usable_volume_m3",
    )
    binding_cell = compute_binding_constraint(
        mass_bound,
        as_float(volume_util_cell),
        mass_bound_uses=[
            f"{fy_path}.gpus_per_node",
            f"{fy_path}.mass_per_node_t",
            "inputs.config.physical.mass_envelope_t",
        ],
        volume_util_path=f"{fy_path}.volume_utilization_pct",
    )
    return VolumeBreakdown(
        solar_area_per_pkg_m2=solar_area_cell,
        radiator_area_per_pkg_m2=radiator_area_cell,
        volume_per_pkg_m3=volume_per_pkg_cell,
        volume_per_node_m3=volume_per_node_cell,
        volume_utilization_pct=volume_util_cell,
        binding_constraint=binding_cell,
    )


def compute_mass_breakdown(
    n_packages: int,
    gen_pkg_mass_t: float,
    kw_per_node: float,
    bus_t: float,
    craft: Spacecraft,
    *,
    fy_path: FieldPath,
    gen_mass_uses: list[FieldPath],
) -> MassBreakdownBlock:
    """What each part of one node weighs, tonnes.

    Args:
        n_packages: Packages per node.
        gen_pkg_mass_t: The generation's per-package mass, tonnes.
        kw_per_node: Total node power, kW.
        bus_t: The bus's fixed mass, tonnes.
        craft: The satellite, for its panel's and radiator's weight a kilowatt.
        fy_path: JSON path of this fiscal year's physical block.
        gen_mass_uses: JSON paths behind the generation's package mass.
    """
    kw_path = f"{fy_path}.kw_per_node"
    return MassBreakdownBlock(
        compute=cell(
            value=n_packages * gen_pkg_mass_t,
            unit="t",
            formula_name="compute_mass_from_n_and_kg_per_pkg",
            uses=[f"{fy_path}.gpus_per_node", *gen_mass_uses],
            sources=["cycle-1 engine formula"],
            description="What one node's GPU packages weigh.",
        ),
        bus=cell(
            value=bus_t,
            unit="t",
            formula_name="bus_mass_from_dial",
            uses=["inputs.config.physical.node_mass_fixed_t"],
            sources=["research/SOURCE_INDEX.md#THR-011"],
            description="What one node's bus weighs.",
        ),
        solar=cell(
            value=kw_per_node * craft.solar_t_per_kw,
            unit="t",
            formula_name="solar_mass_from_kw_and_area",
            uses=[kw_path, *SOLAR_MASS_USES],
            sources=["research/SOURCE_INDEX.md#RLDC-SOLAR-RADIATOR-MASS"],
            description="What one node's solar panel weighs.",
        ),
        radiator=cell(
            value=kw_per_node * craft.radiator_t_per_kw,
            unit="t",
            formula_name="radiator_mass_from_kw_and_area",
            uses=[kw_path, *RADIATOR_MASS_USES],
            sources=["research/SOURCE_INDEX.md#RLDC-SOLAR-RADIATOR-MASS"],
            description="What one node's radiator weighs.",
        ),
    )


# ---------------------------------------------------------------------------
# Per-year computation: the GPU-first formulas in one place
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class YearComputation:
    """One fiscal year's GPU-first per-node computation (engine-internal).

    The engine's per-year intermediate: the frontier generation chosen for
    the year, the year's cadence, plus the per-node :class:`PhysicalYear` of
    provenance cells. This is not an output model: it is consumed by the
    fleet rollup and by the output assembly.

    Attributes:
        year_idx: Zero-based model year index.
        fy: Calendar fiscal year (``base_year + year_idx``).
        frontier: The frontier :class:`GenerationSpec` for the year.
        cadence: The year's launches and per-launch cost, computed once here
            and reused by the fleet rollup (the two consumers cannot
            disagree).
        physical: The per-node :class:`PhysicalYear` of provenance cells.
        n_packages: Packages per node (the mass-bound N), unwrapped.
        node_kw: Total node electrical power, kW, unwrapped.
        node_total_musd: Everything one node costs over its life, $M, unwrapped.
        cost_annual_musd: Annualized per-node cost, $M/yr, unwrapped.
    """

    year_idx: int
    fy: int
    frontier: GenerationSpec
    cadence: CadenceYear
    physical: PhysicalYear
    n_packages: int
    node_kw: float
    node_total_musd: float
    cost_annual_musd: float


def compute_year(
    year_idx: int,
    config: ValuationConfig,
    extended_gens: list[GenerationSpec],
) -> YearComputation:
    """Compute one fiscal year's GPU-first per-node economics.

    Implements the GPU-first formulas (see module docstring) against the
    frontier generation for the year, then assembles the per-node
    :class:`PhysicalYear` of provenance cells.

    Args:
        year_idx: Zero-based model year (0 = ``metadata.base_year``).
        config: The valuation config.
        extended_gens: The full generation list extended to cover the
            horizon's fiscal year (built once in :func:`run_valuation`).

    Returns:
        A :class:`YearComputation` for the year.
    """
    gospel = config.gospel
    fy_calendar = config.metadata.base_year + year_idx
    front: GenerationSpec = frontier_at(float(fy_calendar), extended_gens)
    fy_path = physical_year_path(fy_calendar)

    # Provenance of the frontier generation's specs: the frontier choice (the
    # year's frontier_generation cell), the chosen generation's own input
    # cell, and, when it is extrapolated, the slope or cadence and the latest
    # listed value it is derived from.
    listed_count = len(config.listed_generations())
    front_index = extended_gens.index(front)
    frontier_path = f"{fy_path}.frontier_generation"

    def spec_uses(field: GenerationField) -> list[FieldPath]:
        """Cite the frontier choice and the chosen generation's field."""
        return [frontier_path, *generation_field_uses(front_index, field, listed_count)]

    # The per-package mass is not an output field; its inputs ride on the
    # cells that consume it.
    craft = config.build_spacecraft()
    package_mass = compute_mass_per_pkg(
        front.kg_per_pkg / KG_PER_T,
        front.kw_per_pkg,
        craft,
        gen_mass_uses=spec_uses(GenerationField.KG_PER_PKG),
        kw_per_pkg_uses=spec_uses(GenerationField.KW_PER_PKG),
    )
    mass_per_pkg_t = package_mass.mass_t
    mass_budget_t = gospel.mass_envelope_t - gospel.node_mass_fixed_t
    n_cell = compute_n_packages(
        mass_budget_t,
        mass_per_pkg_t,
        mass_budget_uses=[
            "inputs.config.physical.mass_envelope_t",
            "inputs.config.physical.node_mass_fixed_t",
        ],
        mass_per_pkg_uses=package_mass.uses,
    )
    n = as_int(n_cell)
    # Mass binds when the budget left after N packages cannot take one more.
    mass_bound = (mass_budget_t - n * mass_per_pkg_t) < mass_per_pkg_t

    # The physical state: N, derived node power, derived mass, PFLOPS.
    kw_cell = compute_kw_per_node(
        n,
        front.kw_per_pkg,
        n_packages_path=f"{fy_path}.gpus_per_node",
        kw_per_pkg_uses=spec_uses(GenerationField.KW_PER_PKG),
    )
    node_kw = as_float(kw_cell)
    node_mass_cell = compute_mass_per_node(
        n,
        mass_per_pkg_t,
        gospel.node_mass_fixed_t,
        n_packages_path=f"{fy_path}.gpus_per_node",
        mass_per_pkg_uses=package_mass.uses,
        node_mass_fixed_path="inputs.config.physical.node_mass_fixed_t",
    )
    node_mass_t = as_float(node_mass_cell)
    mass_util_cell = compute_mass_util(
        node_mass_t,
        gospel.mass_envelope_t,
        node_mass_path=f"{fy_path}.mass_per_node_t",
        mass_envelope_path="inputs.config.physical.mass_envelope_t",
    )
    pf_node_cell = compute_pf_per_node(
        n,
        front.pf_per_pkg,
        n_packages_path=f"{fy_path}.gpus_per_node",
        pf_per_pkg_uses=spec_uses(GenerationField.PF_PER_PKG),
    )
    node_pf = as_float(pf_node_cell)
    pf_per_kw_cell = compute_pf_per_kw(
        node_pf,
        node_kw,
        pf_node_path=f"{fy_path}.pf_per_node",
        node_kw_path=f"{fy_path}.kw_per_node",
    )

    # The volume model (transparency: does not gate N, D6).
    volume = compute_volume_year(
        n,
        mass_bound,
        front.kw_per_pkg,
        config,
        craft,
        fy_path=fy_path,
        kw_per_pkg_uses=spec_uses(GenerationField.KW_PER_PKG),
    )

    # The cost decomposition: six lines + the up-front sum + total + annualized.
    cadence_year = compute_cadence_year(year_idx, config)
    launch_musd = as_float(cadence_year.launch_cost_musd)
    breakdown = compute_cost_per_node_breakdown(
        n,
        front.usd_per_pkg,
        node_kw,
        craft,
        bus_cost_for_year(year_idx, gospel),
        launch_musd,
        n_packages_path=f"{fy_path}.gpus_per_node",
        usd_per_pkg_uses=spec_uses(GenerationField.USD_PER_PKG),
        kw_per_node_path=f"{fy_path}.kw_per_node",
        launch_cost_path=f"{business_year_path(fy_calendar)}.launch_cost_this_year_musd",
    )
    build_and_launch_cell = compute_build_and_launch_cost(
        breakdown, cost_breakdown_path=f"{fy_path}.cost_breakdown"
    )
    node_total_cell = compute_node_total_cost(
        as_float(build_and_launch_cell),
        as_float(breakdown.flying),
        cost_breakdown_path=f"{fy_path}.cost_breakdown",
    )
    node_total_musd = as_float(node_total_cell)
    service_life = config.fleet.service_life_years
    cost_annual_cell = compute_cost_annual_per_node(
        node_total_musd,
        service_life,
        node_total_path=f"{fy_path}.cost_breakdown.node_total",
        service_life_path="inputs.config.fleet.service_life_years",
    )
    cost_annual_musd = as_float(cost_annual_cell)

    price = compute_price_year(
        config,
        fy=fy_calendar,
        year_path=fy_path,
        kw=node_kw,
        compute_cost_musd=as_float(breakdown.compute),
        cost_annual_musd=cost_annual_musd,
        hours_worked=craft.hours_worked,
    )

    # The frontier rule reads every generation's availability year; the
    # extrapolated ones are dated on the release cadence, so the cadence
    # decides which generations exist past the latest listed one.
    frontier_cell = cell(
        value=front.name,
        unit="-",
        formula_name="frontier_generation_from_cadence",
        uses=[GEN_YEAR_AVAILABLE_PATH, RELEASE_CADENCE_PATH],
        sources=["research/SOURCE_INDEX.md#GPU-001", "research/SOURCE_INDEX.md#GPU-012"],
        description=(
            f"Frontier generation for FY{fy_calendar} "
            f"(latest with year_available <= {fy_calendar})."
        ),
    )

    cost_breakdown = CostBreakdownBlock(
        compute=breakdown.compute,
        bus=breakdown.bus,
        solar=breakdown.solar,
        radiator=breakdown.radiator,
        launch=breakdown.launch,
        build_and_launch=build_and_launch_cell,
        flying=breakdown.flying,
        node_total=node_total_cell,
    )

    def power_over_draw(age_years: int, when: str) -> ProvenanceCell:
        """What the panel gives over what the node draws, at one age."""
        return cell(
            value=craft.power_over_draw(age_years),
            unit="ratio",
            formula_name="power_over_draw_from_panel_and_fade",
            uses=[f"{fy_path}.solar_area_per_pkg_m2", *SOLAR_AREA_USES],
            sources=["research/SOURCE_INDEX.md#RLDC-SOLAR-PANEL-SIZE"],
            description=f"What the panel gives over what the node draws, {when}.",
        )

    physical = PhysicalYear(
        year=fy_calendar,
        frontier_generation=frontier_cell,
        gpus_per_node=n_cell,
        kw_per_node=kw_cell,
        mass_per_node_t=node_mass_cell,
        mass_breakdown=compute_mass_breakdown(
            n,
            front.kg_per_pkg / KG_PER_T,
            node_kw,
            gospel.node_mass_fixed_t,
            craft,
            fy_path=fy_path,
            gen_mass_uses=spec_uses(GenerationField.KG_PER_PKG),
        ),
        solar_area_per_pkg_m2=volume.solar_area_per_pkg_m2,
        radiator_area_per_pkg_m2=volume.radiator_area_per_pkg_m2,
        power_over_draw_first_day=power_over_draw(0, "new"),
        power_over_draw_last_day=power_over_draw(service_life, "on its last day in service"),
        hours_worked_pct=cell(
            value=craft.hours_worked * PERCENT_PER_FRACTION,
            unit="percent",
            formula_name="hours_worked_from_shadow",
            uses=[f"{SPACECRAFT_PATH}.shadow_fraction"],
            sources=["research/SOURCE_INDEX.md#RLDC-ORBIT-SHADOW"],
            description="The share of the ground's hours one node works: all but Earth's shadow.",
        ),
        volume_per_pkg_m3=volume.volume_per_pkg_m3,
        volume_per_node_m3=volume.volume_per_node_m3,
        mass_utilization_pct=mass_util_cell,
        volume_utilization_pct=volume.volume_utilization_pct,
        binding_constraint=volume.binding_constraint,
        pf_per_node=pf_node_cell,
        pf_per_kw=pf_per_kw_cell,
        cost_breakdown=cost_breakdown,
        cost_annual_per_node_musd=cost_annual_cell,
        ground_cost_annual_per_node_musd=price.ground_cost_annual,
        cost_over_ground=price.cost_over_ground,
        revenue_annual_per_node_musd_central=price.revenue.central,
        revenue_annual_per_node_musd_low=price.revenue.low,
        revenue_annual_per_node_musd_high=price.revenue.high,
        gross_profit_annual_per_node_musd_central=price.profit.central,
        gross_profit_annual_per_node_musd_low=price.profit.low,
        gross_profit_annual_per_node_musd_high=price.profit.high,
        margin_per_node_pct_central=price.margin.central,
        margin_per_node_pct_low=price.margin.low,
        margin_per_node_pct_high=price.margin.high,
    )

    return YearComputation(
        year_idx=year_idx,
        fy=fy_calendar,
        frontier=front,
        cadence=cadence_year,
        physical=physical,
        n_packages=n,
        node_kw=node_kw,
        node_total_musd=node_total_musd,
        cost_annual_musd=cost_annual_musd,
    )


# ---------------------------------------------------------------------------
# Cycle-2 fleet wiring
# ---------------------------------------------------------------------------


def _year_to_cohort(year: YearComputation, nodes_deployed: int) -> Cohort:
    """Build a deployment-year :class:`Cohort` from one per-node year.

    The cohort keeps its launch year's cost and price for life: both are read
    from the year's published cells.

    Args:
        year: The deployment year's :class:`YearComputation`.
        nodes_deployed: Node count for this cohort (1 node per launch, D8).

    Returns:
        A frozen :class:`Cohort` for the year.
    """
    physical = year.physical
    return Cohort(
        launch_year=year.fy,
        nodes_deployed=nodes_deployed,
        frontier_generation=year.frontier.name,
        kw_per_node=year.node_kw,
        pf_per_node=as_float(physical.pf_per_node),
        cost_annual_per_node_musd=year.cost_annual_musd,
        rev_per_node_musd_central=as_float(physical.revenue_annual_per_node_musd_central),
        rev_per_node_musd_low=as_float(physical.revenue_annual_per_node_musd_low),
        rev_per_node_musd_high=as_float(physical.revenue_annual_per_node_musd_high),
    )


def compute_fleet_trajectory(
    config: ValuationConfig,
    years: list[YearComputation],
) -> list[BusinessYear]:
    """Build the per-year fleet rollup parallel to the per-node trajectory.

    For each model year: reads the year's cadence (launches + launch cost,
    computed once in :func:`compute_year`), turns the year's per-node
    economics into a deployment-year :class:`Cohort`
    (node count = launches, D8 1 node per launch), and rolls the living
    cohort set up via :func:`data_center.fleet.compute_fleet_year`,
    threading the running cumulative revenue across all three R bands.

    The cadence ramp emits integer launch counts. A cohort's
    ``nodes_deployed`` is therefore a true count, not a fractional rate.

    Args:
        config: The valuation config.
        years: The per-node :class:`YearComputation` trajectory.

    Returns:
        One :class:`data_center.output.BusinessYear` per element of ``years``.
    """
    cohorts: list[Cohort] = []
    fleet_years: list[BusinessYear] = []
    cumul_central = 0.0
    cumul_low = 0.0
    cumul_high = 0.0
    prior_year: int | None = None
    for year in years:
        launches = as_int(year.cadence.launches)
        launch_cost = as_float(year.cadence.launch_cost_musd)
        nodes_deployed = launches
        cohorts.append(_year_to_cohort(year, nodes_deployed))
        fleet_year = compute_fleet_year(
            year.fy,
            cohorts,
            launches,
            launch_cost,
            cumul_central,
            cumul_low,
            cumul_high,
            service_life_years=config.fleet.service_life_years,
            prior_year=prior_year,
        )
        prior_year = year.fy
        fleet_years.append(fleet_year)
        cumul_central = as_float(fleet_year.revenue_cumulative_musd_central)
        cumul_low = as_float(fleet_year.revenue_cumulative_musd_low)
        cumul_high = as_float(fleet_year.revenue_cumulative_musd_high)
    return fleet_years


# ---------------------------------------------------------------------------
# The top-level entry point
# ---------------------------------------------------------------------------


def run_valuation(
    config: ValuationConfig,
    *,
    source_scenario_path: str = "unrecorded",
    artifact_role: ArtifactRole = ArtifactRole.DRAFT,
) -> SpaceModelOutput:
    """Run the GPU-first valuation model end-to-end and return the space artifact.

    Resolves the frontier-generation list (using ``config.generations`` if
    provided, else extending ``KNOWN_GENS`` with ``config.slopes``),
    computes one :class:`YearComputation` per fiscal year from year 0 to
    ``metadata.horizon_years``, rolls the living fleet up by cohort, and
    delegates the ``SpaceModelOutput`` assembly to
    :func:`data_center.json_output.build_output`.

    Args:
        config: The validated :class:`ValuationConfig`.
        source_scenario_path: Repository-relative source scenario path.
        artifact_role: Artifact role to stamp in output metadata.

    Returns:
        The frozen space artifact, a :class:`SpaceModelOutput`.
    """
    # Local import: json_output imports engine types, so the import is
    # deferred to call time to keep the module-load order acyclic.
    from .json_output import build_output

    horizon_years = config.metadata.horizon_years

    # Generation list: the listed roadmap (the scenario's list or the bundled
    # KNOWN_GENS) extended to cover the horizon's fiscal year plus the
    # lookahead.
    base_gens = config.listed_generations()
    target_yr = float(
        config.metadata.base_year + horizon_years + GENERATION_EXTENSION_LOOKAHEAD_YEARS
    )
    extended_gens = extend_generations(
        base_gens, config.slopes, config.gospel.release_cadence_yr, target_yr
    )
    logger.debug(
        "running %r (%s): FY%d plus %d years, %d listed and %d extrapolated generations",
        config.scenario_name,
        source_scenario_path,
        config.metadata.base_year,
        horizon_years,
        len(base_gens),
        len(extended_gens) - len(base_gens),
    )

    years = [compute_year(i, config, extended_gens) for i in range(horizon_years + 1)]
    fleet_years = compute_fleet_trajectory(config, years)

    physical_by_year: dict[YearString, PhysicalYear] = {str(y.fy): y.physical for y in years}
    business_by_year: dict[YearString, BusinessYear] = {
        str(y.fy): by for y, by in zip(years, fleet_years, strict=True)
    }

    return build_output(
        config=config,
        extended_gens=extended_gens,
        physical_by_year=physical_by_year,
        business_by_year=business_by_year,
        generated_at=datetime.now(UTC).isoformat(),
        source_scenario_path=source_scenario_path,
        artifact_role=artifact_role,
    )


__all__ = [
    "CadenceYear",
    "CostBreakdown",
    "PackageMass",
    "YearComputation",
    "bus_cost_for_year",
    "compute_build_and_launch_cost",
    "compute_cadence_year",
    "compute_cost_annual_per_node",
    "compute_cost_per_node_breakdown",
    "compute_fleet_trajectory",
    "compute_kw_per_node",
    "compute_mass_breakdown",
    "compute_mass_per_node",
    "compute_mass_per_pkg",
    "compute_mass_util",
    "compute_n_packages",
    "compute_node_total_cost",
    "compute_pf_per_kw",
    "compute_pf_per_node",
    "compute_volume_year",
    "compute_year",
    "run_valuation",
]
