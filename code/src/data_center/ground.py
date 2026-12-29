"""Typed ground reference model for the public data-center comparison.

The ground reference model compares one terrestrial data-center cohort
against the space model's deployed-year cohort at the run's anchor year
(ADR-003): :func:`data_center.config.anchor_year` of the space run's window,
FY2036 for the default. The comparison period is the anchor cohort's service
life (``anchor.service_life_years``, five years for the default), derived
from the space run rather than set by a separate dial, so the ground energy
and operations lines always cover the life the orbital cohort is built for.

It is a small deep module: callers provide a typed :class:`SpaceModelOutput`,
a typed ground-assumption config, and the repository paths of the space
artifact and the ground scenario actually used; this module owns the anchor
selection, input manifest, validation, and output contract. The sums are
:func:`data_center.ground_config.ground_cost_lines`, which the price reads too.

Provenance: every ``uses`` entry resolves. A path without a prefix resolves
inside the ground artifact (``anchor.*``, ``inputs.config.*``,
``ground.component_costs[i].cost``); a path prefixed ``space:``
(:data:`SPACE_PATH_PREFIX`) resolves inside the space artifact named by
``anchor.space_model_path``. The anchor's numeric fields are plain values, so
a cell that reads one cites both ``anchor.<quantity>`` and the space cells the
quantity is taken from (:func:`_anchor_uses`): a space dial that moves the
anchor cohort reaches every ground cost built on it.

A space run whose anchor-year cohort is empty (it deploys no GPU package that
year) has nothing to compare: the builder refuses it with a ``ValueError``
before computing any cost.
"""

from __future__ import annotations

import logging
import math
from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from typing import Final

from pydantic import BaseModel, ConfigDict, Field

from common.input_manifest import (
    InputCell,
    InputPath,
    SourceStatus,
    _field_description,
    _spec_cell,
)
from common.meta import (
    COUNT_UNIT,
    DataDictEntry,
    QueryAppliesTo,
    QueryExample,
    SourceStatusSummary,
    ValidationResult,
    ValidationSeverity,
    build_data_dictionary,
    summarize_source_statuses,
)
from common.provenance import FieldPath, ProvenanceCell, as_float, as_int, cell
from data_center.bill import GROUND_NEEDS, ORBIT_NEEDS, Job, not_all_there, not_paid_once
from data_center.config import anchor_year
from data_center.constants import KW_PER_MW, PERCENT_PER_FRACTION
from data_center.ground_config import (
    GROUND_COST_RESEARCH_PATH,
    GROUND_ENERGY_PRICE_CLAIM_ID,
    GROUND_FACILITY_FITOUT_CLAIM_ID,
    GROUND_GPU_PACKAGE_COST_BOUNDARY_CLAIM_ID,
    GROUND_INPUT_SPECS,
    GROUND_NETWORK_CLAIM_ID,
    GROUND_OPERATIONS_MAINTENANCE_CLAIM_ID,
    GROUND_PUE_CLAIM_ID,
    GROUND_UTILIZATION_CLAIM_ID,
    ZERO_COST,
    GroundAssumptionInputTree,
    GroundReferenceConfig,
    ground_cost_lines,
)
from data_center.input_manifest import ScenarioIdentity, collect_input_cells
from data_center.output import (
    YEAR_UNIT,
    YEARS_UNIT,
    ArtifactRole,
    PhysicalYear,
    RunMetadata,
    SpaceModelOutput,
)

logger = logging.getLogger(__name__)

GROUND_SCHEMA_VERSION: Final[str] = "ground-v4"
"""Public schema version for the ground reference artifact. ``ground-v4``
(2026-12-29) pays for each thing once: the site has its cooling and the power to
its racks in it, so the ``cooling`` line is gone and ``network`` replaces
``racked_power_networking``. Orbit's side gains ``flying`` and ``lost_hours``, so
``orbital_reference.total_service_life_cost`` replaces
``total_build_and_launch_cost``. Every line names what it pays for
(``pays_for``). ``ground-v3``
(2026-12-25) charges racked power and networking by the megawatt:
``inputs.config.racked_power_network_musd_per_mw`` replaces
``racked_power_network_musd_per_gpu_package``. ``ground-v2``
(2026-09-23) renames the fields that hold costs over the comparison period,
which is the anchor cohort's service life (not a fixed five years):
``ground.total_service_life_cost``, ``ground.cost_per_gpu_package_service_life``,
``ground.cost_per_mw_service_life``,
``orbital_reference.cost_per_gpu_package_service_life``,
``orbital_reference.cost_per_mw_service_life``,
``comparison.ground_total_service_life_cost``, and
``comparison.orbital_total_service_life_cost`` (each ``*_five_year*`` in
``ground-v1``); removes ``orbital_reference.five_year_cost_view``, which held
the cohort's build and launch cost a second time; and publishes the data
dictionary's ``source_class`` in lowercase."""

DEFAULT_GROUND_SCENARIO_PATH: Final[str] = "code/scenarios/ground_default.yaml"
"""Repository-relative location of the default ground assumptions."""

SPACE_PATH_PREFIX: Final[str] = "space:"
"""Prefix marking a ``uses`` path that resolves in the space artifact.

The ground reference cites space-model cells (the anchor cohort's per-node
cost lines, node counts, and power); those paths live in the space artifact
named by ``anchor.space_model_path``, not in the ground artifact, so they
carry this explicit cross-artifact prefix. Unprefixed paths resolve in the
ground artifact itself."""

SPACE_SERVICE_LIFE_PATH: Final[FieldPath] = "inputs.config.fleet.service_life_years"
"""Space-artifact path of the service life that sets the comparison period."""

ANCHOR_BASIS: Final[str] = "deployed_this_year"
"""Ground comparison basis; deliberately not the living fleet."""

ANCHOR_NOTE: Final[str] = "Annual deployment cohort, not living fleet market share."
"""Plain-language warning attached to the anchor."""

GROUND_COST_BASIS_CLAIM_ID: Final[str] = "RLDC-GROUND-COST-BASIS"
"""SOURCE_INDEX claim covering the overall ground-cost basis."""

ANCHOR_KW_RELATIVE_TOLERANCE: Final[float] = 1e-9
"""Relative tolerance for the anchor check's kW comparison. The anchor kW
(nodes x kW per node) and the space model's deployed-year kW cell are the
same product computed in two places, so they may differ only by float
rounding, far below a billionth of the value."""

GROUND_MATERIALLY_CHEAPER_RATIO: Final[float] = 0.5
"""Ground/orbit ratio below which ground is materially cheaper."""

ORBITAL_MATERIALLY_CHEAPER_RATIO: Final[float] = 2.0
"""Ground/orbit ratio above which orbital is materially cheaper."""


class GroundConclusionLabel(StrEnum):
    """Plain-language conclusion labels for the comparison block."""

    SAME_ORDER = "same_order_of_magnitude"
    GROUND_CHEAPER = "ground_materially_cheaper"
    ORBITAL_CHEAPER = "orbital_materially_cheaper"


class AnchorQuantity(StrEnum):
    """A numeric quantity of the ground anchor, taken from the space output."""

    NODES = "nodes"
    GPU_PACKAGES = "gpu_packages"
    KW = "kw"
    SERVICE_LIFE_YEARS = "service_life_years"


class GroundInputManifest(BaseModel):
    """Complete typed input manifest for the ground reference artifact."""

    model_config = ConfigDict(frozen=True)

    scenario: ScenarioIdentity = Field(..., description="Ground scenario identity metadata.")
    config: GroundAssumptionInputTree = Field(..., description="Ground assumption cells.")
    assumption_index: dict[InputPath, InputCell] = Field(
        ..., description="Flat path-indexed lookup for all ground input cells."
    )


class GroundComparisonAnchor(BaseModel):
    """The deployed-year cohort selected from the space model."""

    model_config = ConfigDict(frozen=True)

    space_model_path: str = Field(
        ...,
        description=(
            "Repository path of the space artifact this reference was built from; "
            "'uses' entries prefixed 'space:' resolve in it."
        ),
    )
    year: int = Field(..., description="Anchor year.", json_schema_extra={"unit": YEAR_UNIT})
    basis: str = Field(..., description="Anchor basis.")
    nodes: int = Field(
        ...,
        description="Nodes deployed in the anchor year.",
        json_schema_extra={"unit": COUNT_UNIT},
    )
    gpu_packages: int = Field(
        ...,
        description="GPU packages in the anchor cohort.",
        json_schema_extra={"unit": COUNT_UNIT},
    )
    kw: float = Field(
        ..., description="Anchor cohort IT load, kW.", json_schema_extra={"unit": "kW"}
    )
    service_life_years: int = Field(
        ...,
        description=(
            "Space model service life of the anchor cohort; the ground comparison period."
        ),
        json_schema_extra={"unit": YEARS_UNIT},
    )
    note: str = Field(..., description="Plain-language anchor note.")
    source_paths: list[str] = Field(
        ...,
        description=(
            "Space-model cells the anchor quantities are taken from, prefixed "
            "'space:' (they resolve in the space artifact at space_model_path)."
        ),
    )


class CostComponent(BaseModel):
    """One cost line in a ground or orbital reference result."""

    model_config = ConfigDict(frozen=True)

    name: str = Field(..., description="Stable component key.")
    label: str = Field(..., description="Human-readable component label.")
    cost: ProvenanceCell = Field(
        ..., description="Cost of this component over the comparison period."
    )
    included: bool = Field(..., description="Whether this component is included in totals.")
    pays_for: list[Job] = Field(..., description="What this line pays for. No two lines share one.")
    source_paths: list[str] = Field(..., description="Source JSON paths or input cells.")
    notes: str | None = Field(default=None, description="Component caveat or treatment note.")


class GroundCostResult(BaseModel):
    """Ground-side cost result for the selected deployed-year cohort."""

    model_config = ConfigDict(frozen=True)

    component_costs: list[CostComponent] = Field(..., description="Ground cost components.")
    total_service_life_cost: ProvenanceCell = Field(
        ...,
        description=(
            "Total ground cost over the comparison period (the anchor cohort's "
            "service life; five years for the default)."
        ),
    )
    annualized_cost: ProvenanceCell = Field(..., description="Annualized ground cost.")
    cost_per_gpu_package_service_life: ProvenanceCell = Field(
        ..., description="Ground cost per GPU package over the comparison period."
    )
    cost_per_mw_service_life: ProvenanceCell = Field(
        ..., description="Ground cost per MW over the comparison period."
    )
    included_components: list[str] = Field(..., description="Explicitly included components.")
    excluded_components: list[str] = Field(..., description="Explicitly excluded components.")
    warnings: list[ValidationResult] = Field(..., description="Ground-side warnings.")


class OrbitalReferenceResult(BaseModel):
    """What the same deployed-year cohort costs in orbit, everything in."""

    model_config = ConfigDict(frozen=True)

    component_costs: list[CostComponent] = Field(..., description="Orbital cost components.")
    total_service_life_cost: ProvenanceCell = Field(
        ...,
        description=(
            "Total orbital cost over the comparison period: built, launched, flown, and "
            "the hours in shadow made up."
        ),
    )
    cost_per_gpu_package_service_life: ProvenanceCell = Field(
        ..., description="Orbital cost per GPU package over the comparison period."
    )
    cost_per_mw_service_life: ProvenanceCell = Field(
        ..., description="Orbital cost per MW over the comparison period."
    )
    kw: ProvenanceCell = Field(..., description="Anchor cohort kW.")
    gpu_packages: ProvenanceCell = Field(..., description="Anchor cohort GPU packages.")
    explicit_exclusions: list[str] = Field(..., description="Orbital exclusions.")
    warnings: list[ValidationResult] = Field(..., description="Orbital-reference warnings.")


class ComponentDelta(BaseModel):
    """One grouped component comparison between ground and orbital costs."""

    model_config = ConfigDict(frozen=True)

    name: str = Field(..., description="Stable component-delta key.")
    ground_cost: ProvenanceCell = Field(..., description="Ground cost for this group.")
    orbital_reference_cost: ProvenanceCell = Field(
        ..., description="Orbital reference cost for this group."
    )
    absolute_delta: ProvenanceCell = Field(
        ..., description="Ground minus orbital cost for this group."
    )
    ground_to_orbit_ratio: ProvenanceCell = Field(
        ..., description="Ground cost divided by orbital cost for this group."
    )
    notes: str = Field(..., description="How this grouping should be interpreted.")


class GroundSpaceComparison(BaseModel):
    """Direct comparison between ground and orbital costs over the comparison period."""

    model_config = ConfigDict(frozen=True)

    ground_total_service_life_cost: ProvenanceCell = Field(
        ..., description="Ground total cost over the comparison period."
    )
    orbital_total_service_life_cost: ProvenanceCell = Field(
        ..., description="Orbital total reference cost over the comparison period."
    )
    absolute_delta: ProvenanceCell = Field(..., description="Ground minus orbital total.")
    ground_to_orbit_ratio: ProvenanceCell = Field(..., description="Ground/orbit total ratio.")
    orbit_to_ground_ratio: ProvenanceCell = Field(..., description="Orbit/ground total ratio.")
    cost_per_gpu_package_delta: ProvenanceCell = Field(
        ..., description="Ground minus orbital cost per GPU package."
    )
    cost_per_mw_delta: ProvenanceCell = Field(..., description="Ground minus orbital cost per MW.")
    component_deltas: list[ComponentDelta] = Field(
        ..., description="Grouped component-level deltas."
    )
    conclusion_label: GroundConclusionLabel = Field(
        ..., description="Plain-language conclusion label."
    )
    warnings: list[ValidationResult] = Field(..., description="Comparison warnings.")


class GroundOutputMetadata(BaseModel):
    """Metadata that helps cold readers query and validate the ground output."""

    model_config = ConfigDict(frozen=True)

    data_dictionary: list[DataDictEntry] = Field(
        ...,
        description=(
            "One entry per emitted leaf field, generated from this artifact by "
            "the shared data-dictionary builder."
        ),
    )
    validation_results: list[ValidationResult] = Field(
        ..., description="Public pass/warn/fail validation entries."
    )
    query_examples: list[QueryExample] = Field(
        ..., description="Worked jq queries for the ground reference output."
    )
    source_status_summary: SourceStatusSummary = Field(
        ..., description="Count of ground input assumptions by source-status value."
    )
    schema_version_notes: str = Field(..., description="Human-readable schema notes.")


class GroundReferenceOutput(BaseModel):
    """Complete typed ground reference artifact."""

    model_config = ConfigDict(frozen=True)

    metadata: RunMetadata = Field(..., description="Run identity for the ground artifact.")
    anchor: GroundComparisonAnchor = Field(..., description="Anchor-year deployed cohort.")
    inputs: GroundInputManifest = Field(..., description="Ground assumption manifest.")
    ground: GroundCostResult = Field(..., description="Ground cost result.")
    orbital_reference: OrbitalReferenceResult = Field(
        ..., description="Comparable orbital reference result."
    )
    comparison: GroundSpaceComparison = Field(..., description="Ground/orbit comparison.")
    meta: GroundOutputMetadata = Field(..., description="Cold-reader metadata.")


def build_ground_reference_output(
    space_output: SpaceModelOutput,
    ground_config: GroundReferenceConfig,
    *,
    space_model_path: str,
    ground_scenario_path: str,
) -> GroundReferenceOutput:
    """Build the complete ground reference output for one space-model run.

    Args:
        space_output: Typed space model output that supplies the anchor-year
            deployed cohort (:func:`data_center.config.anchor_year` of its
            window) and, through its service life, the comparison period.
        ground_config: Validated ground-reference assumptions.
        space_model_path: Repository path of the space artifact
            ``space_output`` is (or will be) written to; recorded as
            ``anchor.space_model_path`` so ``space:`` uses resolve.
        ground_scenario_path: Repository path of the ground scenario YAML
            ``ground_config`` was loaded from; recorded in the metadata and
            the input manifest, and compared with the default ground
            scenario path to decide ``inputs.scenario.is_default``.

    Returns:
        A frozen :class:`GroundReferenceOutput` ready for JSON serialization.

    Raises:
        ValueError: If the space run's anchor-year cohort is empty (it
            deploys no GPU package in the anchor year), checked before any
            cost is computed; or if the space output already carries a ground
            artifact role.
    """
    inputs = _build_ground_input_manifest(
        ground_config=ground_config,
        source_scenario_path=ground_scenario_path,
    )
    anchor = _build_anchor(space_output, space_model_path)
    ground = _build_ground_cost_result(anchor, space_output, ground_config)
    orbital_reference = _build_orbital_reference_result(anchor, space_output)
    comparison_warnings = [
        *_comparison_scope_warnings(),
        *orbital_reference.warnings,
    ]
    comparison = _build_comparison(
        ground=ground,
        orbital_reference=orbital_reference,
        warnings=comparison_warnings,
    )
    validation_results = [
        *_anchor_validation_results(anchor, space_output),
        _bill_validation_result(anchor, space_output, ground, orbital_reference),
        *orbital_reference.warnings,
        *_comparison_scope_warnings(),
    ]
    metadata = _build_ground_metadata(space_output.metadata, ground_config, ground_scenario_path)
    meta = GroundOutputMetadata(
        data_dictionary=[],
        validation_results=validation_results,
        query_examples=_ground_query_examples(),
        source_status_summary=summarize_source_statuses(
            input_cell.source_status for input_cell in inputs.assumption_index.values()
        ),
        schema_version_notes=(
            f"{GROUND_SCHEMA_VERSION} reference output anchored to the {anchor.year} deployed-year "
            "space-model cohort over its service life; ground assumptions are "
            "source-status tagged through the research wiki source ledger. A 'uses' "
            f"entry prefixed '{SPACE_PATH_PREFIX}' resolves in the space artifact at "
            "anchor.space_model_path; every other entry resolves in this artifact. "
            "New in ground-v4: each thing is paid for once, and each line's pays_for says "
            "what it covers. The site has its cooling and the power to its racks in it, so "
            "the ground's separate cooling line is gone and its network stands alone; "
            "orbit's side now carries flying the cohort and its hours in Earth's shadow."
        ),
    )
    output = GroundReferenceOutput(
        metadata=metadata,
        anchor=anchor,
        inputs=inputs,
        ground=ground,
        orbital_reference=orbital_reference,
        comparison=comparison,
        meta=meta,
    )
    return output.model_copy(
        update={"meta": meta.model_copy(update={"data_dictionary": build_data_dictionary(output)})}
    )


GROUND_ROLE_FOR_SPACE_ROLE: Final[dict[ArtifactRole, ArtifactRole]] = {
    ArtifactRole.DRAFT: ArtifactRole.DRAFT,
    ArtifactRole.PROMOTED_DEFAULT: ArtifactRole.PROMOTED_GROUND_DEFAULT,
    ArtifactRole.PROMOTED_NAMED: ArtifactRole.PROMOTED_GROUND_NAMED,
}
"""The ground artifact's role for each space artifact role it can be built from."""


def _build_ground_metadata(
    space_metadata: RunMetadata,
    ground_config: GroundReferenceConfig,
    ground_scenario_path: str,
) -> RunMetadata:
    """Build metadata for the ground artifact from the space run metadata.

    Args:
        space_metadata: The space artifact's metadata.
        ground_config: The ground assumptions (supplies the scenario name).
        ground_scenario_path: The ground scenario YAML actually loaded.

    Returns:
        The ground artifact's metadata.

    Raises:
        ValueError: If the space artifact already carries a ground role.
    """
    ground_role = GROUND_ROLE_FOR_SPACE_ROLE.get(space_metadata.artifact_role)
    if ground_role is None:
        raise ValueError(
            "a ground reference is built from a space artifact; got artifact_role="
            f"{space_metadata.artifact_role.value}"
        )
    return space_metadata.model_copy(
        update={
            "schema_version": GROUND_SCHEMA_VERSION,
            "scenario_name": ground_config.scenario_name,
            "artifact_role": ground_role,
            "source_scenario_path": ground_scenario_path,
        }
    )


def _build_ground_input_manifest(
    *,
    ground_config: GroundReferenceConfig,
    source_scenario_path: str,
) -> GroundInputManifest:
    """Build the ground-reference input manifest from a typed config.

    Uses the shared input-cell builders, so a ground input carries the same
    reference vocabulary as a space input, and a value that differs from the
    default ground config is published as a scenario override without the
    default's claim, research note, or rationale.
    """
    default = GroundReferenceConfig()
    cells = {
        key: _spec_cell(
            f"inputs.config.{key}",
            getattr(ground_config, key),
            getattr(default, key),
            _field_description(GroundReferenceConfig, key),
            spec,
            source_scenario_path,
        )
        for key, spec in GROUND_INPUT_SPECS.items()
    }
    input_tree = GroundAssumptionInputTree(**cells)
    assumption_index = {InputPath(c.path): c for c in collect_input_cells(input_tree)}
    is_default = source_scenario_path == DEFAULT_GROUND_SCENARIO_PATH
    scenario = ScenarioIdentity(
        name=ground_config.scenario_name,
        description=(
            "Canonical default ground reference scenario for the promoted space model."
            if is_default
            else "User-supplied ground reference scenario."
        ),
        path=source_scenario_path,
        is_default=is_default,
        owner_note=(
            "Investor-selected ground reference assumptions traced to the research wiki."
            if is_default
            else None
        ),
    )
    return GroundInputManifest(
        scenario=scenario,
        config=input_tree,
        assumption_index=assumption_index,
    )


def _space_path(path: FieldPath) -> FieldPath:
    """Prefix a space-artifact path so a ground ``uses`` entry names its artifact."""
    return f"{SPACE_PATH_PREFIX}{path}"


def _anchor_space_sources(year: int) -> dict[AnchorQuantity, list[FieldPath]]:
    """Return the space cells (``space:``-prefixed) each anchor quantity is taken from.

    Nodes are the anchor year's deployed nodes; GPU packages and kW are those
    nodes times the year's per-node packages and power; the service life is
    the space run's dial.

    Args:
        year: The anchor year.

    Returns:
        The source paths per anchor quantity.
    """
    key = str(year)
    nodes = _space_path(f'business.years."{key}".nodes_deployed_this_year')
    return {
        AnchorQuantity.NODES: [nodes],
        AnchorQuantity.GPU_PACKAGES: [nodes, _space_path(f'physical.years."{key}".gpus_per_node')],
        AnchorQuantity.KW: [nodes, _space_path(f'physical.years."{key}".kw_per_node')],
        AnchorQuantity.SERVICE_LIFE_YEARS: [_space_path(SPACE_SERVICE_LIFE_PATH)],
    }


def _anchor_uses(anchor: GroundComparisonAnchor, quantity: AnchorQuantity) -> list[FieldPath]:
    """Cite one anchor quantity and the space cells it is taken from.

    The anchor's numeric fields are plain values, so a ground cell that reads
    one also cites its space sources; a space dial that moves the anchor
    cohort then reaches every ground cost built on it.
    """
    return [f"anchor.{quantity.value}", *_anchor_space_sources(anchor.year)[quantity]]


def _build_anchor(space_output: SpaceModelOutput, space_model_path: str) -> GroundComparisonAnchor:
    """Select the anchor-year deployed cohort from the typed space output.

    The anchor year is :func:`data_center.config.anchor_year` of the space
    run's window (the year-10 cadence anchor, or the final window year for a
    shorter horizon; FY2036 for the default), so it always exists in the
    space output. Per ADR-003 the anchor is the deployed-year cohort, never
    the living fleet. Its service life is the comparison period.

    Raises:
        ValueError: If the cohort is empty (no GPU package or no power
            deployed in the anchor year): every ground and orbital cost is
            also priced per package and per MW, which an empty cohort cannot
            be. Raised before any cost is computed.
    """
    year = anchor_year(space_output.metadata.base_year, space_output.metadata.horizon_years)
    key = str(year)
    business_year = space_output.business.years[key]
    physical_year = space_output.physical.years[key]
    nodes = as_int(business_year.nodes_deployed_this_year)
    gpu_packages = nodes * as_int(physical_year.gpus_per_node)
    kw = nodes * as_float(physical_year.kw_per_node)
    if gpu_packages <= 0 or kw <= 0:
        raise ValueError(
            f"the space run's anchor-year cohort (FY{year}) is empty: {nodes} nodes, "
            f"{gpu_packages} GPU packages, {kw:g} kW deployed; the ground reference "
            "prices that deployed-year cohort per GPU package and per MW, so it needs "
            "at least one deployed node carrying packages"
        )
    service_life_years = as_int(space_output.inputs.config.fleet.service_life_years)
    return GroundComparisonAnchor(
        space_model_path=space_model_path,
        year=year,
        basis=ANCHOR_BASIS,
        nodes=nodes,
        gpu_packages=gpu_packages,
        kw=kw,
        service_life_years=service_life_years,
        note=ANCHOR_NOTE,
        source_paths=list(
            dict.fromkeys(path for paths in _anchor_space_sources(year).values() for path in paths)
        ),
    )


def _build_ground_cost_result(
    anchor: GroundComparisonAnchor,
    space_output: SpaceModelOutput,
    ground_config: GroundReferenceConfig,
) -> GroundCostResult:
    """Compute the ground cost of the anchor cohort over its service life."""
    component_costs = _ground_components(anchor, space_output, ground_config)
    included = [
        (index, component) for index, component in enumerate(component_costs) if component.included
    ]
    total = _total_cell(
        value=sum(as_float(component.cost) for _, component in included),
        uses=[f"ground.component_costs[{index}].cost" for index, _ in included],
        description="Total ground cost for the anchor cohort over the comparison period.",
    )
    period = float(anchor.service_life_years)
    annualized = _provenance_cell(
        value=_safe_ratio(as_float(total), period),
        unit="MUSD/year",
        formula_name="annualized_cost_from_total_and_period",
        uses=[
            "ground.total_service_life_cost",
            *_anchor_uses(anchor, AnchorQuantity.SERVICE_LIFE_YEARS),
        ],
        sources=[GROUND_COST_BASIS_CLAIM_ID],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description="Ground total annualized over the comparison period.",
    )
    gpu_packages = float(anchor.gpu_packages)
    anchor_mw = float(anchor.kw) / KW_PER_MW
    return GroundCostResult(
        component_costs=component_costs,
        total_service_life_cost=total,
        annualized_cost=annualized,
        cost_per_gpu_package_service_life=_cost_per_unit_cell(
            value=_safe_ratio(as_float(total), gpu_packages),
            unit="MUSD/package",
            uses=[
                "ground.total_service_life_cost",
                *_anchor_uses(anchor, AnchorQuantity.GPU_PACKAGES),
            ],
            description="Ground cost per GPU package over the comparison period.",
        ),
        cost_per_mw_service_life=_cost_per_unit_cell(
            value=_safe_ratio(as_float(total), anchor_mw),
            unit="MUSD/MW",
            uses=["ground.total_service_life_cost", *_anchor_uses(anchor, AnchorQuantity.KW)],
            description="Ground cost per MW over the comparison period.",
        ),
        included_components=[
            "GPU/package acquisition",
            "site: building, cooling, and power to the racks",
            "network",
            "energy over the comparison period with PUE and utilization",
            "operations, maintenance, and labor",
        ],
        excluded_components=[
            "land acquisition",
            "financing costs",
            "taxes",
            "water costs",
            "depreciation accounting",
        ],
        warnings=[],
    )


def _ground_components(
    anchor: GroundComparisonAnchor,
    space_output: SpaceModelOutput,
    ground_config: GroundReferenceConfig,
) -> list[CostComponent]:
    """Build all included ground cost components."""
    key = str(anchor.year)
    lines = ground_cost_lines(
        ground_config,
        compute_cost_musd=float(anchor.nodes)
        * as_float(space_output.physical.years[key].cost_breakdown.compute),
        kw=float(anchor.kw),
        service_life_years=float(anchor.service_life_years),
    )
    return [
        _component(
            name="gpu_package_acquisition",
            label="GPU/package acquisition",
            cost=_provenance_cell(
                value=lines.gpu_packages,
                unit="MUSD",
                formula_name="ground_gpu_acquisition_from_space_package_cost",
                uses=[
                    *_anchor_uses(anchor, AnchorQuantity.GPU_PACKAGES),
                    _space_path(f'physical.years."{key}".cost_breakdown.compute'),
                    _space_path(f'physical.years."{key}".gpus_per_node'),
                    "inputs.config.gpu_package_cost_multiplier",
                ],
                sources=[GROUND_GPU_PACKAGE_COST_BOUNDARY_CLAIM_ID],
                source_status=SourceStatus.DERIVED_ESTIMATE,
                description="Ground acquisition cost for the same GPU package count.",
            ),
            source_paths=[
                "anchor.gpu_packages",
                _space_path(f'physical.years."{key}".cost_breakdown.compute'),
                "inputs.config.gpu_package_cost_multiplier",
            ],
            pays_for=[Job.GPU_PACKAGES],
            notes="Uses the space model's same-generation package cost basis.",
        ),
        _component(
            name="facility_shell_fitout",
            label="Site: building, cooling, and power to the racks",
            cost=_provenance_cell(
                value=lines.facility,
                unit="MUSD",
                formula_name="ground_facility_cost_from_mw",
                uses=[
                    *_anchor_uses(anchor, AnchorQuantity.KW),
                    "inputs.config.facility_shell_fitout_musd_per_mw",
                ],
                sources=[GROUND_FACILITY_FITOUT_CLAIM_ID, GROUND_COST_RESEARCH_PATH],
                source_status=SourceStatus.DERIVED_ESTIMATE,
                description="The ground's building, with its cooling and the power to its racks.",
            ),
            source_paths=["anchor.kw", "inputs.config.facility_shell_fitout_musd_per_mw"],
            pays_for=[Job.BUILDING, Job.COOLING, Job.RACK_POWER],
            notes="Source-linked site allocation; not a site-specific construction estimate.",
        ),
        _component(
            name="network",
            label="Network",
            cost=_provenance_cell(
                value=lines.network,
                unit="MUSD",
                formula_name="ground_network_cost_from_mw",
                uses=[
                    *_anchor_uses(anchor, AnchorQuantity.KW),
                    "inputs.config.network_musd_per_mw",
                ],
                sources=[GROUND_NETWORK_CLAIM_ID],
                source_status=SourceStatus.DERIVED_ESTIMATE,
                description="The ground's network.",
            ),
            source_paths=["anchor.kw", "inputs.config.network_musd_per_mw"],
            pays_for=[Job.NETWORK],
            notes="A whole campus's network, by the megawatt.",
        ),
        _component(
            name="energy",
            label="Energy over the comparison period",
            cost=_provenance_cell(
                value=lines.energy,
                unit="MUSD",
                formula_name="ground_energy_cost_from_kw_pue_utilization",
                uses=[
                    *_anchor_uses(anchor, AnchorQuantity.KW),
                    "inputs.config.energy_price_usd_per_mwh",
                    "inputs.config.pue",
                    "inputs.config.utilization",
                    *_anchor_uses(anchor, AnchorQuantity.SERVICE_LIFE_YEARS),
                ],
                sources=[
                    GROUND_ENERGY_PRICE_CLAIM_ID,
                    GROUND_PUE_CLAIM_ID,
                    GROUND_UTILIZATION_CLAIM_ID,
                    GROUND_COST_RESEARCH_PATH,
                ],
                source_status=SourceStatus.DERIVED_ESTIMATE,
                description=(
                    "Electricity cost over the comparison period using PUE and utilization."
                ),
            ),
            source_paths=[
                "anchor.kw",
                "inputs.config.energy_price_usd_per_mwh",
                "inputs.config.pue",
                "inputs.config.utilization",
            ],
            pays_for=[Job.ELECTRICITY],
            notes="Energy cost is order-of-magnitude and excludes site-specific tariffs.",
        ),
        _component(
            name="operations_maintenance_labor",
            label="Operations, maintenance, and labor",
            cost=_provenance_cell(
                value=lines.operations,
                unit="MUSD",
                formula_name="ground_operations_cost_from_mw_year",
                uses=[
                    *_anchor_uses(anchor, AnchorQuantity.KW),
                    "inputs.config.operations_maintenance_musd_per_mw_year",
                    *_anchor_uses(anchor, AnchorQuantity.SERVICE_LIFE_YEARS),
                ],
                sources=[GROUND_OPERATIONS_MAINTENANCE_CLAIM_ID],
                source_status=SourceStatus.DERIVED_ESTIMATE,
                description=(
                    "Operations, maintenance, and labor allocation over the comparison period."
                ),
            ),
            source_paths=[
                "anchor.kw",
                "inputs.config.operations_maintenance_musd_per_mw_year",
            ],
            pays_for=[Job.UPKEEP],
            notes="Labor, and repairing failed GPUs, are in this line.",
        ),
    ]


def _build_orbital_reference_result(
    anchor: GroundComparisonAnchor,
    space_output: SpaceModelOutput,
) -> OrbitalReferenceResult:
    """Mirror the space model's anchor-year cost lines and make up its hours in shadow."""
    key = str(anchor.year)
    physical_year = space_output.physical.years[key]
    breakdown = physical_year.cost_breakdown
    component_costs = [
        _orbital_component(
            "compute", "Compute hardware", breakdown.compute, anchor, Job.GPU_PACKAGES
        ),
        _orbital_component("bus", "Bus/platform", breakdown.bus, anchor, Job.SATELLITE_BODY),
        _orbital_component("solar", "Solar/power", breakdown.solar, anchor, Job.SOLAR),
        _orbital_component(
            "radiator", "Radiator/thermal", breakdown.radiator, anchor, Job.RADIATOR
        ),
        _orbital_component("launch", "Launch allocation", breakdown.launch, anchor, Job.LAUNCH),
        _orbital_component("flying", "Flying the cohort", breakdown.flying, anchor, Job.FLYING),
    ]
    component_costs.append(_lost_hours(component_costs, physical_year, key))
    total = _provenance_cell(
        value=sum(as_float(component.cost) for component in component_costs),
        unit="MUSD",
        formula_name="orbital_total_cost_from_space_node_total",
        uses=[
            f"orbital_reference.component_costs[{index}].cost"
            for index in range(len(component_costs))
        ],
        sources=["space model cost_breakdown"],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description="Everything the anchor cohort costs in orbit over the comparison period.",
    )
    anchor_mw = float(anchor.kw) / KW_PER_MW
    warnings = _orbital_scope_warnings()
    return OrbitalReferenceResult(
        component_costs=component_costs,
        total_service_life_cost=total,
        cost_per_gpu_package_service_life=_cost_per_unit_cell(
            value=_safe_ratio(as_float(total), float(anchor.gpu_packages)),
            unit="MUSD/package",
            uses=[
                "orbital_reference.total_service_life_cost",
                *_anchor_uses(anchor, AnchorQuantity.GPU_PACKAGES),
            ],
            description="Orbital reference cost per GPU package over the comparison period.",
        ),
        cost_per_mw_service_life=_cost_per_unit_cell(
            value=_safe_ratio(as_float(total), anchor_mw),
            unit="MUSD/MW",
            uses=[
                "orbital_reference.total_service_life_cost",
                *_anchor_uses(anchor, AnchorQuantity.KW),
            ],
            description="Orbital reference cost per MW over the comparison period.",
        ),
        kw=_provenance_cell(
            value=anchor.kw,
            unit="kW",
            formula_name="kw_deployed_this_year_from_nodes",
            uses=[
                _space_path(f'business.years."{key}".nodes_deployed_this_year'),
                _space_path(f'physical.years."{key}".kw_per_node'),
            ],
            sources=["space model deployed-year cohort"],
            source_status=SourceStatus.DERIVED_ESTIMATE,
            description="Anchor cohort deployed kW.",
        ),
        gpu_packages=_provenance_cell(
            value=anchor.gpu_packages,
            unit="count",
            formula_name="ground_anchor_gpu_packages_from_nodes_and_packages",
            uses=[
                _space_path(f'business.years."{key}".nodes_deployed_this_year'),
                _space_path(f'physical.years."{key}".gpus_per_node'),
            ],
            sources=["space model deployed-year cohort"],
            source_status=SourceStatus.DERIVED_ESTIMATE,
            description="Anchor cohort GPU packages.",
        ),
        explicit_exclusions=[
            "insurance",
            "lost launches",
            "GPU packages that fail in orbit",
            "what the ground gets for its old GPU packages",
            "financing costs",
            "taxes",
        ],
        warnings=warnings,
    )


def _build_comparison(
    *,
    ground: GroundCostResult,
    orbital_reference: OrbitalReferenceResult,
    warnings: list[ValidationResult],
) -> GroundSpaceComparison:
    """Build total and component-level ground/orbit deltas."""
    ground_total = as_float(ground.total_service_life_cost)
    orbital_total = as_float(orbital_reference.total_service_life_cost)
    ground_per_package = as_float(ground.cost_per_gpu_package_service_life)
    orbital_per_package = as_float(orbital_reference.cost_per_gpu_package_service_life)
    ground_per_mw = as_float(ground.cost_per_mw_service_life)
    orbital_per_mw = as_float(orbital_reference.cost_per_mw_service_life)
    ratio = _safe_ratio(ground_total, orbital_total)
    return GroundSpaceComparison(
        ground_total_service_life_cost=ground.total_service_life_cost,
        orbital_total_service_life_cost=orbital_reference.total_service_life_cost,
        absolute_delta=_delta_cell(
            value=ground_total - orbital_total,
            uses=[
                "ground.total_service_life_cost",
                "orbital_reference.total_service_life_cost",
            ],
            description="Ground total minus orbital reference total over the comparison period.",
        ),
        ground_to_orbit_ratio=_ratio_cell(
            value=ratio,
            uses=[
                "ground.total_service_life_cost",
                "orbital_reference.total_service_life_cost",
            ],
            description="Ground total divided by orbital reference total.",
        ),
        orbit_to_ground_ratio=_ratio_cell(
            value=_safe_ratio(orbital_total, ground_total),
            uses=[
                "orbital_reference.total_service_life_cost",
                "ground.total_service_life_cost",
            ],
            description="Orbital reference total divided by ground total.",
        ),
        cost_per_gpu_package_delta=_delta_cell(
            value=ground_per_package - orbital_per_package,
            uses=[
                "ground.cost_per_gpu_package_service_life",
                "orbital_reference.cost_per_gpu_package_service_life",
            ],
            description="Ground minus orbital cost per GPU package.",
        ),
        cost_per_mw_delta=_delta_cell(
            value=ground_per_mw - orbital_per_mw,
            uses=["ground.cost_per_mw_service_life", "orbital_reference.cost_per_mw_service_life"],
            description="Ground minus orbital cost per MW.",
        ),
        component_deltas=_component_deltas(ground, orbital_reference),
        conclusion_label=_conclusion_label(ratio),
        warnings=warnings,
    )


def _component(
    *,
    name: str,
    label: str,
    cost: ProvenanceCell,
    source_paths: list[str],
    pays_for: list[Job],
    notes: str,
) -> CostComponent:
    """Build one included cost component."""
    return CostComponent(
        name=name,
        label=label,
        cost=cost,
        included=True,
        source_paths=source_paths,
        pays_for=pays_for,
        notes=notes,
    )


def _lost_hours(
    components: list[CostComponent], physical_year: PhysicalYear, year_key: str
) -> CostComponent:
    """What it takes to make up the hours the cohort is in Earth's shadow.

    The ground works every hour. A cohort that works a share of them needs that
    much more of everything to do the same work.
    """
    hours_path = _space_path(f'physical.years."{year_key}".hours_worked_pct')
    share = as_float(physical_year.hours_worked_pct) / PERCENT_PER_FRACTION
    return _component(
        name="lost_hours",
        label="Hours in Earth's shadow, made up",
        cost=_provenance_cell(
            value=sum(as_float(component.cost) for component in components) * (1.0 / share - 1.0),
            unit="MUSD",
            formula_name="orbital_lost_hours_from_shadow",
            uses=[
                *(
                    f"orbital_reference.component_costs[{index}].cost"
                    for index in range(len(components))
                ),
                hours_path,
            ],
            sources=["RLDC-ORBIT-SHADOW"],
            source_status=SourceStatus.DERIVED_ESTIMATE,
            description="What it takes to make up the anchor cohort's hours in Earth's shadow.",
        ),
        source_paths=[hours_path],
        pays_for=[Job.LOST_HOURS],
        notes="So both sides are priced for the same work.",
    )


def _orbital_component(
    name: str,
    label: str,
    per_node_cost: ProvenanceCell,
    anchor: GroundComparisonAnchor,
    pays_for: Job,
) -> CostComponent:
    """Build one orbital reference component from a per-node space cell.

    The component is the anchor year's per-node space cell times the anchor
    cohort's nodes, and cites both.
    """
    anchor_key = str(anchor.year)
    return CostComponent(
        name=name,
        label=label,
        cost=_provenance_cell(
            value=as_float(per_node_cost) * float(anchor.nodes),
            unit="MUSD",
            formula_name="orbital_component_cost_from_space_node_component",
            uses=[
                _space_path(f'physical.years."{anchor_key}".cost_breakdown.{name}'),
                *_anchor_uses(anchor, AnchorQuantity.NODES),
            ],
            sources=per_node_cost.sources,
            source_status=per_node_cost.source_status,
            description=f"Anchor-cohort orbital {label.lower()} cost.",
        ),
        included=True,
        source_paths=[_space_path(f'physical.years."{anchor_key}".cost_breakdown.{name}')],
        pays_for=[pays_for],
        notes="Mirrors the promoted space model's per-node component.",
    )


@dataclass(frozen=True)
class _CitedCell:
    """A cost cell together with its path in the ground artifact."""

    path: FieldPath
    cell: ProvenanceCell


def _component_deltas(
    ground: GroundCostResult, orbital_reference: OrbitalReferenceResult
) -> list[ComponentDelta]:
    """Build grouped component deltas that keep unlike line items legible.

    A grouped subtotal cites the component cells it sums by their paths in
    this artifact; a delta or ratio cites its own group's two cost cells.
    """
    ground_cells = {
        component.name: _CitedCell(f"ground.component_costs[{index}].cost", component.cost)
        for index, component in enumerate(ground.component_costs)
    }
    orbital_cells = {
        component.name: _CitedCell(
            f"orbital_reference.component_costs[{index}].cost", component.cost
        )
        for index, component in enumerate(orbital_reference.component_costs)
    }
    groups: list[tuple[str, ProvenanceCell, ProvenanceCell, str]] = [
        (
            "compute",
            ground_cells["gpu_package_acquisition"].cell,
            orbital_cells["compute"].cell,
            "Compares like-for-like GPU/package acquisition.",
        ),
        (
            "platform_vs_facility",
            _sum_group_cell(
                name="ground site plus network",
                costs=[ground_cells["facility_shell_fitout"], ground_cells["network"]],
            ),
            orbital_cells["bus"].cell,
            "Compares the ground's site and network against the orbital bus.",
        ),
        (
            "power_thermal_operations",
            _sum_group_cell(
                name="ground energy plus operations",
                costs=[ground_cells["energy"], ground_cells["operations_maintenance_labor"]],
            ),
            _sum_group_cell(
                name="orbital solar plus radiator plus flying",
                costs=[orbital_cells["solar"], orbital_cells["radiator"], orbital_cells["flying"]],
            ),
            "Compares the ground's electricity and upkeep against solar, radiator and flying.",
        ),
        (
            "launch",
            _provenance_cell(
                value=ZERO_COST,
                unit="MUSD",
                formula_name="explicit_zero_cost_for_excluded_component",
                uses=[],
                sources=["ground reference explicit non-applicability"],
                source_status=SourceStatus.SCENARIO,
                description="Ground launch cost is not applicable.",
            ),
            orbital_cells["launch"].cell,
            "Launch is an orbital-only cost line.",
        ),
        (
            "lost_hours",
            _provenance_cell(
                value=ZERO_COST,
                unit="MUSD",
                formula_name="explicit_zero_cost_for_excluded_component",
                uses=[],
                sources=["ground reference explicit non-applicability"],
                source_status=SourceStatus.SCENARIO,
                description="The ground has no hours in shadow.",
            ),
            orbital_cells["lost_hours"].cell,
            "Earth's shadow is an orbital-only loss.",
        ),
    ]
    return [
        _component_delta(
            index=index,
            name=name,
            ground_cost=ground_cost,
            orbital_cost=orbital_cost,
            notes=notes,
        )
        for index, (name, ground_cost, orbital_cost, notes) in enumerate(groups)
    ]


def _component_delta(
    *,
    index: int,
    name: str,
    ground_cost: ProvenanceCell,
    orbital_cost: ProvenanceCell,
    notes: str,
) -> ComponentDelta:
    """Build one component delta, published at ``comparison.component_deltas[index]``."""
    ground_value = as_float(ground_cost)
    orbital_value = as_float(orbital_cost)
    delta_path = f"comparison.component_deltas[{index}]"
    pair_uses = [f"{delta_path}.ground_cost", f"{delta_path}.orbital_reference_cost"]
    return ComponentDelta(
        name=name,
        ground_cost=ground_cost,
        orbital_reference_cost=orbital_cost,
        absolute_delta=_delta_cell(
            value=ground_value - orbital_value,
            uses=pair_uses,
            description=f"Ground minus orbital cost for {name}.",
        ),
        ground_to_orbit_ratio=_ratio_cell(
            value=_safe_ratio(ground_value, orbital_value),
            uses=pair_uses,
            description=f"Ground/orbital ratio for {name}.",
        ),
        notes=notes,
    )


def _sum_group_cell(name: str, costs: list[_CitedCell]) -> ProvenanceCell:
    """Build a provenance cell for a grouped component subtotal.

    Args:
        name: Plain-language name of the group.
        costs: The component cells summed, each with its path.

    Returns:
        The subtotal cell, citing each summed component by path.
    """
    return _provenance_cell(
        value=sum(as_float(cost.cell) for cost in costs),
        unit="MUSD",
        formula_name="total_cost_from_components",
        uses=[cost.path for cost in costs],
        sources=["ground reference grouped component subtotal"],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description=f"Grouped cost subtotal for {name}.",
    )


def _total_cell(value: float, uses: list[str], description: str) -> ProvenanceCell:
    """Build a total-cost provenance cell."""
    return _provenance_cell(
        value=value,
        unit="MUSD",
        formula_name="total_cost_from_components",
        uses=uses,
        sources=[GROUND_COST_BASIS_CLAIM_ID],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description=description,
    )


def _cost_per_unit_cell(
    *, value: float | None, unit: str, uses: list[str], description: str
) -> ProvenanceCell:
    """Build a cost-per-unit provenance cell."""
    return _provenance_cell(
        value=value,
        unit=unit,
        formula_name="cost_per_unit_from_total",
        uses=uses,
        sources=[GROUND_COST_BASIS_CLAIM_ID],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description=description,
    )


def _delta_cell(value: float, uses: list[str], description: str) -> ProvenanceCell:
    """Build a delta provenance cell."""
    return _provenance_cell(
        value=value,
        unit="MUSD",
        formula_name="absolute_delta_from_totals",
        uses=uses,
        sources=["ground reference comparison arithmetic"],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description=description,
    )


def _ratio_cell(value: float | None, uses: list[str], description: str) -> ProvenanceCell:
    """Build a ratio provenance cell."""
    return _provenance_cell(
        value=value,
        unit="ratio",
        formula_name="ratio_from_totals",
        uses=uses,
        sources=["ground reference comparison arithmetic"],
        source_status=SourceStatus.DERIVED_ESTIMATE,
        description=description,
    )


def _provenance_cell(
    *,
    value: float | int | str | bool | None,
    unit: str,
    formula_name: str,
    uses: list[FieldPath],
    sources: list[str],
    source_status: SourceStatus,
    description: str,
    notes: str | None = None,
) -> ProvenanceCell:
    """Build a provenance cell with source status and notes (repeated uses dropped)."""
    built = cell(
        value=value,
        unit=unit,
        formula_name=formula_name,
        uses=list(dict.fromkeys(uses)),
        sources=sources,
        description=description,
    )
    return built.model_copy(update={"source_status": source_status, "notes": notes})


def _orbital_scope_warnings() -> list[ValidationResult]:
    """Emit warnings for the orbital reference scope."""
    return [
        ValidationResult(
            validation_id="orbital_reference_scope_stated",
            severity=ValidationSeverity.WARN,
            what_tested="Orbital reference scope.",
            expected_condition="The orbital reference states what is excluded.",
            observed_result=(
                "Building, launching and flying the cohort and its hours in shadow are in; "
                "insurance, lost launches and GPU packages that fail in orbit are not."
            ),
            related_json_paths=["orbital_reference.explicit_exclusions"],
            remediation_hint="Read the exclusions before using this as a full TCO.",
        )
    ]


def _comparison_scope_warnings() -> list[ValidationResult]:
    """Emit warnings for order-of-magnitude comparison scope."""
    return [
        ValidationResult(
            validation_id="ground_reference_order_of_magnitude_only",
            severity=ValidationSeverity.WARN,
            what_tested="Ground comparison interpretation.",
            expected_condition="The output avoids DCF or precise parity claims.",
            observed_result="Ground reference is an order-of-magnitude cost screen.",
            related_json_paths=["comparison.conclusion_label"],
            remediation_hint=(
                "Use sourced site-specific inputs before making precise parity claims."
            ),
        )
    ]


def _anchor_validation_results(
    anchor: GroundComparisonAnchor, space_output: SpaceModelOutput
) -> list[ValidationResult]:
    """Check the anchor against the space output it was taken from.

    The expected year is the space run's own anchor year
    (:func:`data_center.config.anchor_year` of its window); the expected
    cohort is that year's deployed-year cells in the space output: the
    node count, the deployed kW (an independent cell, so a disagreement in
    the node-power product shows), the GPU packages (nodes x packages per
    node), and the service life that sets the comparison period.

    Args:
        anchor: The ground artifact's anchor.
        space_output: The space output the ground reference was built from.

    Returns:
        One result, ``pass`` when every anchor field matches the space
        output, else ``fail`` naming the observed values.
    """
    md = space_output.metadata
    expected_year = anchor_year(md.base_year, md.horizon_years)
    key = str(expected_year)
    business_year = space_output.business.years[key]
    physical_year = space_output.physical.years[key]
    space_nodes = as_int(business_year.nodes_deployed_this_year)
    space_packages = space_nodes * as_int(physical_year.gpus_per_node)
    space_kw = as_float(business_year.kw_deployed_this_year)
    space_life = as_int(space_output.inputs.config.fleet.service_life_years)
    passed = (
        anchor.year == expected_year
        and anchor.basis == ANCHOR_BASIS
        and anchor.nodes == space_nodes
        and anchor.gpu_packages == space_packages
        and math.isclose(anchor.kw, space_kw, rel_tol=ANCHOR_KW_RELATIVE_TOLERANCE)
        and anchor.service_life_years == space_life
    )
    observed = (
        f"year={anchor.year}; basis={anchor.basis}; nodes={anchor.nodes} "
        f"(space {space_nodes}); gpu_packages={anchor.gpu_packages} "
        f"(space {space_packages}); kw={anchor.kw:g} (space {space_kw:g}); "
        f"service_life_years={anchor.service_life_years} (space {space_life})."
    )
    return [
        ValidationResult(
            validation_id=f"ground_anchor_{expected_year}_deployed_year",
            severity=ValidationSeverity.OK if passed else ValidationSeverity.FAIL,
            what_tested=("The ground anchor is the space run's anchor-year deployed-year cohort."),
            expected_condition=(
                f"year={expected_year}, basis={ANCHOR_BASIS}, and nodes, GPU packages, "
                "kW, and service life equal the space output's anchor-year cohort."
            ),
            observed_result=observed,
            related_json_paths=["anchor.year", "anchor.basis", *anchor.source_paths],
            remediation_hint=(
                None if passed else "Rebuild the ground reference from the space output it cites."
            ),
        )
    ]


def _what_is_paid_for(lines: Sequence[CostComponent]) -> dict[str, Sequence[Job]]:
    """The jobs each line with a cost pays for."""
    return {line.name: line.pays_for for line in lines if as_float(line.cost) > 0.0}


def _bill_validation_result(
    anchor: GroundComparisonAnchor,
    space_output: SpaceModelOutput,
    ground: GroundCostResult,
    orbital_reference: OrbitalReferenceResult,
) -> ValidationResult:
    """Check that each side pays for each thing once, and that no cost is left off.

    A line worth nothing pays for nothing. The lines are held against the space
    model's own numbers: the ground's against the cost its price multiplies,
    orbit's against what a node costs, and one over the other against its ratio.
    """
    year = space_output.physical.years[str(anchor.year)]
    nodes, life = float(anchor.nodes), float(anchor.service_life_years)
    ground_spends = as_float(year.ground_cost_annual_per_node_musd) * life * nodes
    share = as_float(year.hours_worked_pct) / PERCENT_PER_FRACTION
    orbit_spends = as_float(year.cost_breakdown.node_total) * nodes / share
    ground_total = as_float(ground.total_service_life_cost)
    orbit_total = as_float(orbital_reference.total_service_life_cost)
    found = [
        *not_paid_once("the ground", GROUND_NEEDS, _what_is_paid_for(ground.component_costs)),
        *not_paid_once("orbit", ORBIT_NEEDS, _what_is_paid_for(orbital_reference.component_costs)),
        *not_all_there("the ground", ground_total, ground_spends),
        *not_all_there("orbit", orbit_total, orbit_spends),
        *not_all_there(
            "orbit, at the space model's own ratio",
            orbit_total,
            as_float(year.cost_over_ground) * ground_total,
        ),
    ]
    return ValidationResult(
        validation_id="each_thing_paid_for_once",
        severity=ValidationSeverity.FAIL if found else ValidationSeverity.OK,
        what_tested="Each side pays for each thing it needs once, and no cost is left off.",
        expected_condition="0 faults on either bill",
        observed_result="; ".join(found) if found else "0 faults",
        related_json_paths=["ground.component_costs", "orbital_reference.component_costs"],
        remediation_hint="Give each job one line, on the side that needs it." if found else None,
    )


def _conclusion_label(ratio: float | None) -> GroundConclusionLabel:
    """Choose a plain conclusion label for the comparison result."""
    if ratio is None:
        raise ValueError("ground/orbital ratio must be computable to label the comparison")
    if ratio < GROUND_MATERIALLY_CHEAPER_RATIO:
        return GroundConclusionLabel.GROUND_CHEAPER
    if ratio > ORBITAL_MATERIALLY_CHEAPER_RATIO:
        return GroundConclusionLabel.ORBITAL_CHEAPER
    return GroundConclusionLabel.SAME_ORDER


def _ground_query_examples() -> list[QueryExample]:
    """Return ground-specific jq examples for cold readers."""
    return [
        QueryExample(
            name="ground_anchor",
            question_answered="What cohort does the ground reference compare against?",
            jq_expression=".anchor",
            expected_shape="object with year, basis, nodes, gpu_packages, kw",
            important_paths=["anchor"],
            applies_to=QueryAppliesTo.GROUND,
        ),
        QueryExample(
            name="ground_assumptions",
            question_answered="What ground assumptions feed the comparison?",
            jq_expression=(
                ".inputs.assumption_index | to_entries[] | "
                "{path: .key, value: .value.value, status: .value.source_status}"
            ),
            expected_shape="stream of assumption path/value/status objects",
            important_paths=["inputs.assumption_index"],
            applies_to=QueryAppliesTo.GROUND,
        ),
        QueryExample(
            name="ground_cost_summary",
            question_answered=(
                "What are the total ground and orbital costs over the comparison period?"
            ),
            jq_expression="{ground: .ground.total_service_life_cost, orbital: "
            ".orbital_reference.total_service_life_cost}",
            expected_shape="object with two ProvenanceCell values",
            important_paths=[
                "ground.total_service_life_cost",
                "orbital_reference.total_service_life_cost",
            ],
            applies_to=QueryAppliesTo.GROUND,
        ),
        QueryExample(
            name="ground_space_ratio",
            question_answered="What is the ground/orbit comparison ratio?",
            jq_expression=".comparison.ground_to_orbit_ratio",
            expected_shape="ProvenanceCell ratio",
            important_paths=["comparison.ground_to_orbit_ratio"],
            applies_to=QueryAppliesTo.GROUND,
        ),
    ]


def _safe_ratio(numerator: float, denominator: float) -> float | None:
    """Return ``numerator / denominator`` or ``None`` when denominator is zero."""
    if denominator == ZERO_COST:
        logger.warning("ground reference ratio requested with zero denominator")
        return None
    return numerator / denominator


__all__ = [
    "DEFAULT_GROUND_SCENARIO_PATH",
    "GroundReferenceOutput",
    "build_ground_reference_output",
]
