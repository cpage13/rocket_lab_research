"""Provenance infrastructure: ProvenanceCell + FORMULAS lookup + cell() factory.

The data-center model wraps every leaf numeric value of its yearly output (the
space artifact's ``physical.years`` and ``business.years``, but each year's
``year`` index) in a :class:`ProvenanceCell`, carrying value + unit + formula +
formula_name + uses + sources + description; the ground reference builds its
cells with the same factory. The product case wraps every numeric leaf under its
headline's years (``headline.years``, but each year's ``year`` index; the
headline's market, its three responses, stays plain) in a :class:`ProvenanceCell`
from its own catalog, built in its artifact module, since :func:`cell` reads the
data center's. The communications artifacts (the Iridium artifact and the saturation
curve) carry plain numbers, and the communications code reads only
:func:`as_float` and :func:`as_int` from here. A cell's
``formula_name`` resolves through the formula catalog of the artifact that
publishes it. :data:`FORMULAS` is the data center's catalog, which
:func:`cell` reads: :func:`cell` refuses a name the catalog lacks, and V13
checks that every name a space-artifact cell uses exists there.

The :func:`cell` factory hides ProvenanceCell-construction noise: a caller
passes a ``formula_name`` and the factory resolves the human-readable
``formula`` text from :data:`FORMULAS`. Engine / cadence / fleet / volume
code reads like bare-value math at the call site while still emitting a
fully provenance-annotated cell.

:func:`as_float` and :func:`as_int` are the one way to read a number back out
of a cell (a :class:`ProvenanceCell` or an input cell): strict, so a flag, a
string, a missing value, or a fractional count raises instead of turning into
a silent number.

The output contract relies on two durable rules: every emitted formula name
must resolve through the catalog of the artifact that publishes it (the data
center's is :data:`FORMULAS`, below), and every public numeric cell should
carry enough provenance for a reader to trace formula, inputs, sources, and
description without private lifecycle notes.
"""

from __future__ import annotations

import logging
from typing import Final

from pydantic import BaseModel, ConfigDict, Field

from common.input_manifest import InputCell, SourceStatus

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Semantic type aliases (CLAUDE.md "semantic-typed dict keys" / strategy 3.5)
# ---------------------------------------------------------------------------
#
# PEP 695 ``type`` statements (ruff UP040, project target py314). The
# strategy's section-0.10 snippet predates the py314 ruff config; the
# ``type`` keyword is the codebase-consistent form.

type FieldPath = str
"""A JSON path string, e.g. ``physical.years."2036".kw_per_node``."""

type YearString = str
"""A JSON-string year, e.g. ``"2036"``."""

type FiscalYear = int
"""A calendar fiscal year as an integer, e.g. ``2036``."""

type FormulaName = str
"""A formula's key in the catalog of the artifact that publishes the cell, e.g.
``kw_per_node_from_n_and_kw_per_pkg`` (a key of :data:`FORMULAS`, the data
center's catalog)."""


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------


class FormulaSpec(BaseModel):
    """One entry in the :data:`FORMULAS` lookup table.

    Attributes:
        formula: Human-readable formula (e.g. ``revenue = R x cost``).
        description: One-sentence plain-language meaning of the formula.
    """

    model_config = ConfigDict(frozen=True)
    formula: str
    description: str


class ProvenanceCell(BaseModel):
    """A typed wrapper for a published numeric value (the data center's and the product case's).

    Carries the value alongside its provenance: the unit, the formula that
    produced it (both human-readable text and the stable ``formula_name``
    key), the upstream cells/dials it consumed (``uses``), and the research
    citations or local provenance labels backing it (``sources``). Hard
    numbers should prefer `research/SOURCE_INDEX.md` claim IDs or durable
    research document paths.

    Attributes:
        value: The leaf value. ``float`` / ``int`` for numerics, ``str`` for
            enum-valued cells, ``bool`` for flags, ``None`` for not-yet-computed.
        unit: The unit string (e.g. ``kW``, ``MUSD``, ``PFLOPS/kW``).
        formula: Human-readable formula text, resolved from the formula catalog
            of the artifact that publishes the cell (for a data-center cell,
            :data:`FORMULAS`, which :func:`cell` reads).
        formula_name: The stable formula key; it resolves through the formula
            catalog of the artifact that publishes the cell (for a data-center
            cell, :data:`FORMULAS`).
        uses: JSON paths of the upstream cells / dials this value derives from.
        sources: Provenance citations or local derivation labels.
        source_status: Source classification for the computed output cell.
        description: One-sentence plain-language meaning of this cell.
        notes: Optional caveat for the computed output cell.
    """

    model_config = ConfigDict(frozen=True)
    value: float | int | str | bool | None
    unit: str
    formula: str
    formula_name: FormulaName
    uses: list[FieldPath]
    sources: list[str]
    source_status: SourceStatus = Field(default=SourceStatus.DERIVED_ESTIMATE)
    description: str
    notes: str | None = None


# ---------------------------------------------------------------------------
# FORMULAS: the data center's formula catalog (plan section 0.8)
# ---------------------------------------------------------------------------
#
# The data center's catalog: every formula_name a data-center cell references
# must have an entry here. cell() refuses a name missing from this table, and
# V13 (Phase 5) checks the space artifact's cells: any cell whose formula_name
# is missing fails the validation rule. Another artifact's cells resolve
# through that artifact's own catalog. Sub-agents adding a new data-center
# formula must add it here too.


FORMULAS: Final[dict[FormulaName, FormulaSpec]] = {
    "n_packages_from_mass_envelope": FormulaSpec(
        formula=(
            "floor((mass_envelope_t - node_mass_fixed_t) / mass_per_pkg_t "
            "+ PACKAGE_FIT_TOLERANCE); mass_per_pkg_t = kg_per_pkg / 1000 "
            "+ solar_area_per_pkg x solar_kg_per_kw / solar_set_at_m2_per_kw / 1000 "
            "+ radiator_area_per_pkg x radiator_kg_per_kw / radiator_set_at_m2_per_kw / 1000"
        ),
        description=(
            "Packages per node, mass-bound under D6; the fit tolerance keeps an "
            "exact fit's last package despite float rounding."
        ),
    ),
    "kw_per_node_from_n_and_kw_per_pkg": FormulaSpec(
        formula="N x kw_per_pkg",
        description="Total node electrical power.",
    ),
    "mass_per_node_from_n_and_mass_per_pkg": FormulaSpec(
        formula=(
            "N x mass_per_pkg_t + node_mass_fixed_t (mass_per_pkg_t as in "
            "n_packages_from_mass_envelope)"
        ),
        description="Total node mass including bus.",
    ),
    "mass_utilization": FormulaSpec(
        formula="mass_per_node_t / mass_envelope_t x 100",
        description="Percent of the mass envelope used.",
    ),
    "solar_area_per_pkg_from_last_day_draw": FormulaSpec(
        formula=(
            "kw_per_pkg x utilization x pue x 1000 "
            "/ (solar_w_per_m2 x (1 - solar_fade_per_year x service_life_years))"
        ),
        description="Solar panel per package that still meets the draw on its last day.",
    ),
    "radiator_area_per_pkg_from_heat": FormulaSpec(
        formula=(
            "kw_per_pkg x utilization x pue x 1000 / (2 x 0.90 x 5.670e-8 "
            "x (radiator_surface_c + 273.15)^4 - 250)"
        ),
        description=(
            "Radiator per package that sheds, from both faces, all the panel feeds in: emissivity "
            "0.90, less 250 W a square meter taken in from the Sun and Earth, a project estimate."
        ),
    ),
    "power_over_draw_from_panel_and_fade": FormulaSpec(
        formula=(
            "solar_area_per_pkg x solar_w_per_m2 x (1 - solar_fade_per_year x age) "
            "/ (kw_per_pkg x utilization x pue x 1000)"
        ),
        description="What the panel gives over what the node draws, at one age.",
    ),
    "hours_worked_from_shadow": FormulaSpec(
        formula="(1 - shadow_fraction) x 100",
        description="Share of the ground's hours a node works.",
    ),
    "volume_per_pkg_stowed": FormulaSpec(
        formula=(
            "solar_area_m2_per_pkg x stowed_pitch_mm / 1000 "
            "+ radiator_area_m2_per_pkg x radiator_pitch_mm / 1000"
        ),
        description="Folded volume per package: each wing's area x how thick it folds.",
    ),
    "volume_per_node_from_n_and_vol_per_pkg": FormulaSpec(
        formula="N x volume_per_pkg x (1 + mounting_overhead) + node_volume_fixed_m3",
        description="Total node stowed volume.",
    ),
    "volume_utilization": FormulaSpec(
        formula="volume_per_node_m3 / neutron_fairing_usable_volume_m3 x 100",
        description="Percent of the Neutron fairing volume used.",
    ),
    "binding_constraint_from_utilizations": FormulaSpec(
        formula=(
            "mass binds if (mass_envelope_t - mass_per_node_t) < mass_per_pkg_t; "
            "volume binds if volume_utilization_pct >= 100; "
            "BOTH if both, MASS or VOLUME if one, NEITHER if none"
        ),
        description="Which envelope (mass / volume / both / neither) is binding.",
    ),
    "pf_per_node_from_n_and_pf_per_pkg": FormulaSpec(
        formula="N x pf_per_pkg",
        description="Total node compute in PFLOPS.",
    ),
    "pf_per_kw_from_node_pf_and_kw": FormulaSpec(
        formula="pf_per_node / kw_per_node",
        description="Compute density in PFLOPS/kW.",
    ),
    "cost_annual_per_node_from_breakdown": FormulaSpec(
        formula="node_total / service_life_years",
        description="Everything a node costs, a year of its service life (D1).",
    ),
    "ground_cost_annual_per_node": FormulaSpec(
        formula=(
            "(compute x gpu_package_cost_multiplier "
            "+ MW x (facility_shell_fitout + network)) "
            "/ service_life_years "
            "+ MW x (operations_maintenance + energy a year at pue, utilization and price)"
        ),
        description="What the ground pays a year for the same GPUs and power.",
    ),
    "cost_over_ground_for_the_same_work": FormulaSpec(
        formula="cost_annual_per_node / (ground_cost_annual_per_node x (1 - shadow_fraction))",
        description="A node's cost over the ground's for the hours the node works.",
    ),
    "revenue_annual_per_node_from_higher_cost_and_r": FormulaSpec(
        formula=(
            "max(ground_cost_annual_per_node x (1 - shadow_fraction), cost_annual_per_node) "
            "x R(year, band)"
        ),
        description="Annual revenue per node, priced on whichever costs more, the ground or it.",
    ),
    "revenue_annual_per_node_from_cost_and_r": FormulaSpec(
        formula="cost_annual_per_node x R(year, band)",
        description="Annual gross revenue per node (owner-operator R-band scenario).",
    ),
    "gross_profit_annual_per_node_from_rev_and_cost": FormulaSpec(
        formula="revenue_annual - cost_annual",
        description="Annual profit per node, after all its costs.",
    ),
    "margin_pct_from_rev_and_cost": FormulaSpec(
        formula="(revenue - cost) / revenue x 100",
        description="Margin after all costs, percent of the price.",
    ),
    "launches_per_year_from_logistic": FormulaSpec(
        formula=(
            "round(cadence_ceiling / (1 + exp(-k(t - t0)))) ; k and t0 from year-5/year-10 anchors"
        ),
        description="Integer launch ramp fit to scenario anchors.",
    ),
    "launch_cost_musd_from_cadence_log_linear": FormulaSpec(
        formula=(
            "log-linear interp between (low_launches, low_cost) and "
            "(high_launches, high_cost), flat-clamped"
        ),
        description="Cadence-indexed launch cost (SOURCE_INDEX NTR-009).",
    ),
    "nodes_deployed_this_year_from_launches": FormulaSpec(
        formula="integer launches x 1   # D8 GPU = package; 1 node per launch",
        description="Nodes deployed this year (1 node per Neutron flight).",
    ),
    "living_fleet_from_cohort_cliff": FormulaSpec(
        formula="sum(cohorts[Y-(service_life_years-1)..Y].nodes_deployed)",
        description="Living fleet under the service_life_years hard cliff (D1).",
    ),
    "kw_on_orbit_from_living_fleet": FormulaSpec(
        formula="sum(cohort.nodes x cohort.kw_per_node) for living cohorts",
        description="Total kW on orbit (living fleet).",
    ),
    "pf_on_orbit_from_living_fleet": FormulaSpec(
        formula="sum(cohort.nodes x cohort.pf_per_node) for living cohorts",
        description="Total PFLOPS on orbit (living fleet).",
    ),
    "kw_deployed_this_year_from_nodes": FormulaSpec(
        formula="nodes_deployed_this_year x kw_per_node",
        description="New deployed-year cohort power.",
    ),
    "pf_deployed_this_year_from_nodes": FormulaSpec(
        formula="nodes_deployed_this_year x pf_per_node",
        description="New deployed-year cohort compute.",
    ),
    "revenue_annual_fleet_from_cohorts": FormulaSpec(
        formula="sum(cohort.nodes x cohort.revenue_per_node_at_band) for living",
        description="Fleet annual revenue (cohort-vintaged).",
    ),
    "revenue_cumulative_fleet_from_annuals": FormulaSpec(
        formula=(
            "revenue_cumulative(Y - 1) + revenue_annual(Y); revenue_cumulative(base_year - 1) = 0"
        ),
        description="Cumulative fleet revenue base_year through Y.",
    ),
    "cost_annual_fleet_from_cohorts": FormulaSpec(
        formula="sum(cohort.nodes x cohort.cost_per_node) for living",
        description="Fleet annual cost (cohort-vintaged).",
    ),
    "gross_profit_annual_fleet_from_rev_and_cost": FormulaSpec(
        formula="revenue - cost at fleet level",
        description="Fleet annual profit, after all its costs.",
    ),
    # ---- Per-node cost and mass lines the engine emits as individual cells.
    # These extend plan section 0.8, added when first used, as the data
    # center's catalog requires.
    "compute_cost_from_n_and_usd_per_pkg": FormulaSpec(
        formula="N x usd_per_pkg / 1_000_000",
        description="Per-node compute build cost (all packages), $M.",
    ),
    "bus_cost_from_growth_and_flatten": FormulaSpec(
        formula="bus_base_musd x (1 + bus_growth_pre) ** min(year_idx, bus_flatten_after_yr)",
        description="Per-node bus build cost: declines then flattens (D12), $M.",
    ),
    "solar_cost_from_kw_and_area": FormulaSpec(
        formula=(
            "kw_per_node x solar_m2_per_kw x solar_usd_per_kw / solar_set_at_m2_per_kw / 1_000_000"
        ),
        description="Per-node solar-array build cost, $M.",
    ),
    "radiator_cost_from_kw_and_area": FormulaSpec(
        formula=(
            "kw_per_node x radiator_m2_per_kw x radiator_usd_per_kw "
            "/ radiator_set_at_m2_per_kw / 1_000_000"
        ),
        description="Per-node radiator build cost, $M.",
    ),
    "flying_cost_from_kw_and_life": FormulaSpec(
        formula="kw_per_node / 1000 x flying_musd_per_mw_year x service_life_years",
        description="Flying one node for its service life, $M.",
    ),
    "build_and_launch_cost_from_breakdown": FormulaSpec(
        formula="compute + bus + solar + radiator + launch",
        description="What one node costs up front, $M.",
    ),
    "node_total_cost_from_breakdown": FormulaSpec(
        formula="build_and_launch + flying",
        description="Everything one node costs over its service life, $M.",
    ),
    "compute_mass_from_n_and_kg_per_pkg": FormulaSpec(
        formula="N x kg_per_pkg / 1000",
        description="Per-node GPU package mass, t.",
    ),
    "bus_mass_from_dial": FormulaSpec(
        formula="node_mass_fixed_t",
        description="Per-node bus mass, t.",
    ),
    "solar_mass_from_kw_and_area": FormulaSpec(
        formula="kw_per_node x solar_m2_per_kw x solar_kg_per_kw / solar_set_at_m2_per_kw / 1000",
        description="Per-node solar panel mass, t.",
    ),
    "radiator_mass_from_kw_and_area": FormulaSpec(
        formula=(
            "kw_per_node x radiator_m2_per_kw x radiator_kg_per_kw "
            "/ radiator_set_at_m2_per_kw / 1000"
        ),
        description="Per-node radiator mass, t.",
    ),
    # ---- Output-assembly formula names (cycle-2 Phase 4A). Added when
    # first used by the PhysicalYear cells, as the data center's catalog
    # requires (plan section 0.8).
    "frontier_generation_from_cadence": FormulaSpec(
        formula="latest generation with year_available <= FY (18-month cadence rule)",
        description="The frontier GPU generation selected for a model year (D7).",
    ),
    # ---- Ground reference model formulas (Phase 3). These support the
    # ground reference artifact and keep the terrestrial comparison traceable
    # through the same ProvenanceCell contract as the space model.
    "ground_anchor_gpu_packages_from_nodes_and_packages": FormulaSpec(
        formula="nodes_deployed_this_year x gpus_per_node",
        description="GPU packages in the deployed-year anchor cohort.",
    ),
    "ground_gpu_acquisition_from_space_package_cost": FormulaSpec(
        formula="anchor_gpu_packages x space_package_cost x ground_cost_multiplier",
        description="Ground GPU/package acquisition cost for the anchor cohort.",
    ),
    "ground_facility_cost_from_mw": FormulaSpec(
        formula="anchor_mw x facility_shell_fitout_musd_per_mw",
        description="Ground site cost: the building, its cooling, and power to the racks.",
    ),
    "ground_network_cost_from_mw": FormulaSpec(
        formula="anchor_mw x network_musd_per_mw",
        description="Ground network cost.",
    ),
    "ground_energy_cost_from_kw_pue_utilization": FormulaSpec(
        formula=(
            "anchor_kw x PUE x utilization x hours_per_year x service_life_years / 1000 "
            "x usd_per_mwh / 1_000_000"
        ),
        description="Ground electricity cost over the comparison period.",
    ),
    "ground_operations_cost_from_mw_year": FormulaSpec(
        formula="anchor_mw x operations_maintenance_musd_per_mw_year x service_life_years",
        description="Ground operations, maintenance, and labor over the comparison period.",
    ),
    "orbital_component_cost_from_space_node_component": FormulaSpec(
        formula="space_per_node_component_cost x anchor_nodes",
        description="Orbital component cost mirrored from the space model.",
    ),
    "orbital_total_cost_from_space_node_total": FormulaSpec(
        formula="sum(orbital cohort component costs)",
        description="Everything the orbital cohort costs over its service life.",
    ),
    "orbital_lost_hours_from_shadow": FormulaSpec(
        formula="sum(the other orbital components) x (1 / (1 - shadow_fraction) - 1)",
        description="What it takes to make up the hours a node is in Earth's shadow.",
    ),
    "total_cost_from_components": FormulaSpec(
        formula="sum(component_costs)",
        description="Total cost from included component costs.",
    ),
    "annualized_cost_from_total_and_period": FormulaSpec(
        formula="total_cost / anchor.service_life_years (the comparison period)",
        description="Annualized cost over the comparison period.",
    ),
    "cost_per_unit_from_total": FormulaSpec(
        formula="total_cost / denominator",
        description="Cost per package, MW, or other comparison unit.",
    ),
    "absolute_delta_from_totals": FormulaSpec(
        formula="ground_cost - orbital_cost",
        description="Absolute cost delta between ground and orbital references.",
    ),
    "ratio_from_totals": FormulaSpec(
        formula="numerator / denominator",
        description="Ratio between two cost values.",
    ),
    "explicit_zero_cost_for_excluded_component": FormulaSpec(
        formula="0 by explicit scope treatment",
        description="Explicit zero cost for a component that does not apply in this scope.",
    ),
}


# ---------------------------------------------------------------------------
# cell() factory
# ---------------------------------------------------------------------------


def cell(
    *,
    value: float | int | str | bool | None,
    unit: str,
    formula_name: FormulaName,
    uses: list[FieldPath],
    sources: list[str],
    description: str,
) -> ProvenanceCell:
    """Build a :class:`ProvenanceCell` from the data center's catalog, FORMULAS.

    The factory is the single construction point for the cells whose formula
    resolves through :data:`FORMULAS`, the data center's catalog: every
    data-center cell and every cell the cadence spine returns. It looks up the
    human-readable ``formula`` string from :data:`FORMULAS` using
    ``formula_name`` so call sites never duplicate formula text. A cell of an
    artifact with a catalog of its own resolves its ``formula_name`` there.

    Args:
        value: The leaf value (numeric / enum string / flag / ``None``).
        unit: The unit string (e.g. ``kW``, ``MUSD``).
        formula_name: The stable formula key; it must exist in
            :data:`FORMULAS`, the data center's catalog.
        uses: JSON paths of upstream cells / dials this value derives from.
        sources: Provenance citations backing the value.
        description: One-sentence plain-language meaning of this cell.

    Returns:
        A frozen :class:`ProvenanceCell` with ``formula`` resolved from the
        FORMULAS table.

    Raises:
        KeyError: If ``formula_name`` is not present in :data:`FORMULAS`.
    """
    if formula_name not in FORMULAS:
        raise KeyError(
            f"formula_name {formula_name!r} not in FORMULAS table; add it to FORMULAS before using."
        )
    spec = FORMULAS[formula_name]
    return ProvenanceCell(
        value=value,
        unit=unit,
        formula=spec.formula,
        formula_name=formula_name,
        uses=uses,
        sources=sources,
        description=description,
    )


# ---------------------------------------------------------------------------
# Reading a number back out of a cell: the one strict unwrap API
# ---------------------------------------------------------------------------


def _cell_label(source: ProvenanceCell | InputCell) -> str:
    """Name a cell in an unwrap error: an input by its path, a computed cell by its formula."""
    if isinstance(source, InputCell):
        return f"input {source.path}"
    return f"cell {source.formula_name!r} ({source.description})"


def as_float(source: ProvenanceCell | InputCell) -> float:
    """Return a cell's numeric value as a ``float``.

    An ``int`` or ``float`` value converts; anything else raises: a ``bool``
    (a flag is not a number), a string or list, and ``None`` (a cell with no
    value has nothing to read).

    Args:
        source: A :class:`ProvenanceCell` or an input cell.

    Returns:
        The value as a ``float``.

    Raises:
        TypeError: If the value is not a real number.
    """
    value = source.value
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{_cell_label(source)} is not numeric: {value!r}")
    return float(value)


def as_int(source: ProvenanceCell | InputCell) -> int:
    """Return a cell's integral value (a count, a year index, a whole-number dial).

    Only an ``int`` value converts. A ``float`` raises even when it is whole,
    so a fractional quantity can never be truncated into a count, and a
    ``bool`` raises too.

    Args:
        source: A :class:`ProvenanceCell` or an input cell.

    Returns:
        The value as an ``int``.

    Raises:
        TypeError: If the value is not an integer.
    """
    value = source.value
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{_cell_label(source)} is not an integer: {value!r}")
    return value


__all__ = [
    "FORMULAS",
    "FieldPath",
    "FiscalYear",
    "FormulaName",
    "FormulaSpec",
    "ProvenanceCell",
    "YearString",
    "as_float",
    "as_int",
    "cell",
]
