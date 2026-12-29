"""Tests for the space artifact's typed Pydantic models in :mod:`data_center.output`.

Three test families:

1. **Schema shape**: ``SpaceModelOutput`` has exactly the five
   top-level keys ``{metadata, inputs, physical, business, meta}`` (D21);
   ``physical.years`` / ``business.years`` carry ProvenanceCell-wrapped
   per-year data; the ``meta`` block carries the four sub-blocks.
2. **Construction + round-trip**: a hand-built minimal
   ``SpaceModelOutput`` serialises via ``model_dump_json`` and re-validates.
3. **Engine integration**: running the default scenario through the
   engine produces a structurally-valid space artifact, stamped with the
   current schema version, and a populated data dictionary.
"""

from __future__ import annotations

import json
from typing import Any

import pytest
from pydantic import BaseModel, ValidationError

from common.meta import (
    DataDictEntry,
    FieldKind,
    Severity,
    SourceStatusSummary,
    ValidationCheck,
    ValidationReport,
)
from common.provenance import ProvenanceCell, as_float, as_int
from data_center.config import (
    ValuationConfig,
)
from data_center.generations import KNOWN_GENS
from data_center.input_manifest import build_input_manifest, revenue_anchors
from data_center.output import (
    SCHEMA_VERSION,
    BusinessBlock,
    BusinessYear,
    CostBreakdownBlock,
    MassBreakdownBlock,
    MetaBlock,
    PhysicalBlock,
    PhysicalYear,
    RunMetadata,
    SpaceModelOutput,
)

# Top-level keys of the space artifact (D21).
TOP_LEVEL_KEYS = {"metadata", "inputs", "physical", "business", "meta"}

# Every per-year cell field on PhysicalYear / BusinessYear.
PHYSICAL_YEAR_FIELDS = set(PhysicalYear.model_fields.keys())
BUSINESS_YEAR_FIELDS = set(BusinessYear.model_fields.keys())


# ---------------------------------------------------------------------------
# Helpers: a hand-built minimal SpaceModelOutput
# ---------------------------------------------------------------------------


def _num_cell(value: float, unit: str = "kW") -> ProvenanceCell:
    """A minimal numeric ProvenanceCell for fixture construction."""
    return ProvenanceCell(
        value=value,
        unit=unit,
        formula="x = y",
        formula_name="kw_per_node_from_n_and_kw_per_pkg",
        uses=["inputs.test"],
        sources=["unit test"],
        description="A test cell.",
    )


def _str_cell(value: str) -> ProvenanceCell:
    """A minimal string ProvenanceCell for fixture construction."""
    return ProvenanceCell(
        value=value,
        unit="-",
        formula="pick",
        formula_name="frontier_generation_from_cadence",
        uses=["inputs.config.generations[].year_available"],
        sources=["unit test"],
        description="A test enum cell.",
    )


def _make_cost_breakdown() -> CostBreakdownBlock:
    """A minimal :class:`CostBreakdownBlock`, every line a ProvenanceCell."""
    return CostBreakdownBlock(
        compute=_num_cell(40.0, "MUSD"),
        bus=_num_cell(8.0, "MUSD"),
        solar=_num_cell(9.0, "MUSD"),
        radiator=_num_cell(9.0, "MUSD"),
        launch=_num_cell(14.0, "MUSD"),
        build_and_launch=_num_cell(80.0, "MUSD"),
        flying=_num_cell(4.0, "MUSD"),
        node_total=_num_cell(84.0, "MUSD"),
    )


def _make_mass_breakdown() -> MassBreakdownBlock:
    """A minimal :class:`MassBreakdownBlock`, every part a ProvenanceCell."""
    return MassBreakdownBlock(
        compute=_num_cell(1.0, "t"),
        bus=_num_cell(2.5, "t"),
        solar=_num_cell(4.8, "t"),
        radiator=_num_cell(4.1, "t"),
    )


def _make_physical_year() -> PhysicalYear:
    """A minimal :class:`PhysicalYear`, every leaf a ProvenanceCell."""
    return PhysicalYear(
        year=2026,
        frontier_generation=_str_cell("B300/GB300"),
        gpus_per_node=_num_cell(120.0, "count"),
        kw_per_node=_num_cell(300.0, "kW"),
        mass_per_node_t=_num_cell(12.4, "t"),
        mass_breakdown=_make_mass_breakdown(),
        solar_area_per_pkg_m2=_num_cell(7.5, "m2"),
        radiator_area_per_pkg_m2=_num_cell(1.2, "m2"),
        power_over_draw_first_day=_num_cell(1.37, "ratio"),
        power_over_draw_last_day=_num_cell(1.0, "ratio"),
        hours_worked_pct=_num_cell(95.7, "percent"),
        volume_per_pkg_m3=_num_cell(0.04, "m3"),
        volume_per_node_m3=_num_cell(5.1, "m3"),
        mass_utilization_pct=_num_cell(99.2, "percent"),
        volume_utilization_pct=_num_cell(6.4, "percent"),
        binding_constraint=_str_cell("mass"),
        pf_per_node=_num_cell(1800.0, "PFLOPS"),
        pf_per_kw=_num_cell(6.0, "PFLOPS/kW"),
        cost_breakdown=_make_cost_breakdown(),
        cost_annual_per_node_musd=_num_cell(13.0, "MUSD"),
        ground_cost_annual_per_node_musd=_num_cell(13.0, "MUSD"),
        cost_over_ground=_num_cell(1.04, "ratio"),
        revenue_annual_per_node_musd_central=_num_cell(19.5, "MUSD"),
        revenue_annual_per_node_musd_low=_num_cell(15.6, "MUSD"),
        revenue_annual_per_node_musd_high=_num_cell(23.4, "MUSD"),
        gross_profit_annual_per_node_musd_central=_num_cell(6.5, "MUSD"),
        gross_profit_annual_per_node_musd_low=_num_cell(2.6, "MUSD"),
        gross_profit_annual_per_node_musd_high=_num_cell(10.4, "MUSD"),
        margin_per_node_pct_central=_num_cell(33.3, "percent"),
        margin_per_node_pct_low=_num_cell(33.3, "percent"),
        margin_per_node_pct_high=_num_cell(41.2, "percent"),
    )


def _make_business_year() -> BusinessYear:
    """A minimal :class:`BusinessYear`, every field a ProvenanceCell."""
    return BusinessYear(
        year=2026,
        launches=_num_cell(14.0, "count"),
        nodes_deployed_this_year=_num_cell(14.0, "count"),
        living_fleet=_num_cell(40.0, "count"),
        kw_deployed_this_year=_num_cell(4200.0, "kW"),
        kw_living_fleet=_num_cell(12000.0, "kW"),
        pf_deployed_this_year=_num_cell(25200.0, "PFLOPS"),
        pf_living_fleet=_num_cell(72000.0, "PFLOPS"),
        launch_cost_this_year_musd=_num_cell(18.0, "MUSD"),
        cost_annual_fleet_musd=_num_cell(520.0, "MUSD"),
        revenue_annual_fleet_musd_central=_num_cell(780.0, "MUSD"),
        revenue_annual_fleet_musd_low=_num_cell(624.0, "MUSD"),
        revenue_annual_fleet_musd_high=_num_cell(936.0, "MUSD"),
        revenue_cumulative_musd_central=_num_cell(2000.0, "MUSD"),
        revenue_cumulative_musd_low=_num_cell(1600.0, "MUSD"),
        revenue_cumulative_musd_high=_num_cell(2400.0, "MUSD"),
        gross_profit_annual_fleet_musd_central=_num_cell(260.0, "MUSD"),
        gross_profit_annual_fleet_musd_low=_num_cell(104.0, "MUSD"),
        gross_profit_annual_fleet_musd_high=_num_cell(416.0, "MUSD"),
        margin_central_pct=_num_cell(33.3, "percent"),
        margin_low_pct=_num_cell(16.7, "percent"),
        margin_high_pct=_num_cell(44.4, "percent"),
    )


def _make_minimal_output() -> SpaceModelOutput:
    """A minimum-valid SpaceModelOutput: one physical + one business year."""
    metadata = RunMetadata(
        schema_version=SCHEMA_VERSION,
        scenario_name="Test scenario",
        base_year=2026,
        horizon_years=10,
        workload_type="inference",  # type: ignore[arg-type]
        operator_model="b2b_dedicated_optical_rf",  # type: ignore[arg-type]
        radiator_architecture="single_face_co_mounted",  # type: ignore[arg-type]
        deployment_philosophy="ground_validated_before_launch",
        generated_at="2026-05-20T12:00:00+00:00",
        model_package="rklb-value",
        model_version=None,
        artifact_role="draft",
        source_scenario_path="unit-test",
    )
    inputs = build_input_manifest(
        config=ValuationConfig(),
        extended_gens=list(KNOWN_GENS),
        source_scenario_path="unit-test",
    )
    physical = PhysicalBlock(years={"2026": _make_physical_year()})
    business = BusinessBlock(years={"2026": _make_business_year()})
    meta = MetaBlock(
        validation=ValidationReport(
            rules=[
                ValidationCheck(
                    name="r_above_one",
                    what_it_tests="Revenue/cost ratio is above the floor.",
                    expected="> 1.0",
                    computed="1.50",
                    pass_check=True,
                    severity=Severity.CRITICAL,
                )
            ]
        ),
        data_dictionary=[
            DataDictEntry(
                path="physical.years[].kw_per_node",
                description="Total node electrical power, kW.",
                unit="kW",
                type="cell",
                source_class=FieldKind.DERIVED,
            )
        ],
        formula_definitions=[],
        validation_results=[],
        generations_dictionary=[],
        query_examples=[],
        source_status_summary=SourceStatusSummary(
            certified=0,
            sourced_estimate=0,
            derived_estimate=0,
            projection=0,
            extrapolation=0,
            scenario=0,
            placeholder=0,
            stale=0,
        ),
        schema_version_notes="unit test",
    )
    return SpaceModelOutput(
        metadata=metadata,
        inputs=inputs,
        physical=physical,
        business=business,
        meta=meta,
    )


# ---------------------------------------------------------------------------
# Schema shape: the five-block structure
# ---------------------------------------------------------------------------


def test_top_level_has_exactly_five_keys() -> None:
    """SpaceModelOutput has exactly {metadata, inputs, physical, business, meta}."""
    assert set(SpaceModelOutput.model_fields.keys()) == TOP_LEVEL_KEYS


def test_top_level_keys_match_in_serialised_json() -> None:
    """The serialised artifact's top-level keys are the five (D21)."""
    out = _make_minimal_output()
    parsed = json.loads(out.model_dump_json())
    assert set(parsed.keys()) == TOP_LEVEL_KEYS


def test_cycle1_summary_and_decisions_blocks_are_gone() -> None:
    """The cycle-1 `summary` / `decisions` / `manifest` / `about` blocks are gone."""
    fields = set(SpaceModelOutput.model_fields.keys())
    for cycle1_only in ("summary", "decisions", "manifest", "about", "years"):
        assert cycle1_only not in fields


def test_physical_year_is_a_year_two_breakdowns_and_cells() -> None:
    """Every per-node field is a ProvenanceCell, but the year and the two parts lists."""
    blocks = {"cost_breakdown": CostBreakdownBlock, "mass_breakdown": MassBreakdownBlock}
    for name, info in PhysicalYear.model_fields.items():
        if name == "year":
            assert info.annotation is int
            continue
        if name in blocks:
            assert info.annotation is blocks[name]
            continue
        assert info.annotation is ProvenanceCell, f"{name} is not a ProvenanceCell"


def test_cost_breakdown_block_carries_every_line_and_both_sums() -> None:
    """The six cost lines, what the node costs up front, and everything over its life."""
    fields = CostBreakdownBlock.model_fields
    lines = {"compute", "bus", "solar", "radiator", "launch", "flying"}
    assert set(fields.keys()) == lines | {"build_and_launch", "node_total"}
    for name, info in fields.items():
        assert info.annotation is ProvenanceCell, f"{name} is not a ProvenanceCell"


def test_business_year_has_twenty_one_cell_fields() -> None:
    """Objective: one field per fleet quantity, with no duplicate aliases.

    Expected: ``year`` plus 21 ProvenanceCell fields; the duplicates
    ``kw_on_orbit`` and ``pf_on_orbit`` (schema v8) are gone
    (``kw_living_fleet`` and ``pf_living_fleet`` carry those values).
    """
    assert len(BUSINESS_YEAR_FIELDS) == 22
    assert {"kw_on_orbit", "pf_on_orbit"}.isdisjoint(BUSINESS_YEAR_FIELDS)
    assert {"kw_living_fleet", "pf_living_fleet"} <= BUSINESS_YEAR_FIELDS
    for name, info in BusinessYear.model_fields.items():
        if name == "year":
            assert info.annotation is int
            continue
        assert info.annotation is ProvenanceCell, f"{name} is not a ProvenanceCell"


def test_revenue_fields_are_band_split_central_low_high() -> None:
    """Revenue / profit fields are explicit central/low/high, no `annual_rev_per_node_musd`."""
    # The cycle-1 misleading field name (D25) does not exist on either block.
    assert "annual_rev_per_node_musd" not in PHYSICAL_YEAR_FIELDS
    for band in ("central", "low", "high"):
        assert f"revenue_annual_per_node_musd_{band}" in PHYSICAL_YEAR_FIELDS
        assert f"gross_profit_annual_per_node_musd_{band}" in PHYSICAL_YEAR_FIELDS
        assert f"revenue_annual_fleet_musd_{band}" in BUSINESS_YEAR_FIELDS
        assert f"margin_{band}_pct" in BUSINESS_YEAR_FIELDS


def test_meta_block_has_four_sub_blocks() -> None:
    """MetaBlock carries validation, dictionary, formulas, queries, and summaries."""
    assert set(MetaBlock.model_fields.keys()) == {
        "validation",
        "data_dictionary",
        "formula_definitions",
        "validation_results",
        "generations_dictionary",
        "query_examples",
        "source_status_summary",
        "schema_version_notes",
    }


def test_run_metadata_carries_schema_version_and_generated_at() -> None:
    """RunMetadata adds schema_version + generated_at to the config enum locks."""
    fields = set(RunMetadata.model_fields.keys())
    assert "schema_version" in fields
    assert "generated_at" in fields
    for enum_lock in ("workload_type", "operator_model", "radiator_architecture"):
        assert enum_lock in fields


# ---------------------------------------------------------------------------
# Construction + round-trip
# ---------------------------------------------------------------------------


def test_minimal_valuation_output_constructs() -> None:
    """A minimum-valid SpaceModelOutput can be built."""
    out = _make_minimal_output()
    assert out.metadata.schema_version == SCHEMA_VERSION
    assert "2026" in out.physical.years
    assert "2026" in out.business.years
    assert len(out.meta.validation.rules) == 1


def test_round_trip_serialises_and_validates() -> None:
    """A SpaceModelOutput round-trips: dump -> load -> validate yields equal."""
    original = _make_minimal_output()
    text = original.model_dump_json(indent=2)
    rebuilt = SpaceModelOutput.model_validate(json.loads(text))
    assert rebuilt == original


def test_frozen_instances_reject_mutation() -> None:
    """Every output model is frozen: mutation raises ValidationError."""
    out = _make_minimal_output()
    with pytest.raises(ValidationError):
        out.metadata.schema_version = "evil"  # type: ignore[misc]


def test_provenance_cell_is_the_per_year_leaf() -> None:
    """Per-year fields are ProvenanceCell instances carrying value + provenance."""
    out = _make_minimal_output()
    cell = out.physical.years["2026"].kw_per_node
    assert isinstance(cell, ProvenanceCell)
    assert cell.value == 300.0
    assert cell.unit == "kW"
    assert cell.formula_name
    assert isinstance(cell.uses, list)
    assert isinstance(cell.sources, list)


def test_schema_introspection_produces_a_json_schema() -> None:
    """SpaceModelOutput.model_json_schema() works and surfaces the five keys."""
    schema = SpaceModelOutput.model_json_schema()
    assert schema["type"] == "object"
    for key in TOP_LEVEL_KEYS:
        assert key in schema["properties"], f"top-level key missing: {key}"


def test_enums_are_string_typed() -> None:
    """FieldKind and Severity are StrEnums: their values are strings."""
    assert FieldKind.INPUT == "input"
    assert Severity.CRITICAL == "critical"
    assert Severity.MINOR == "minor"


# ---------------------------------------------------------------------------
# Engine integration
# ---------------------------------------------------------------------------


def test_engine_produces_the_five_block_structure(default_output: SpaceModelOutput) -> None:
    """The engine's run_valuation emits the five-block space artifact."""
    out = default_output
    parsed = json.loads(out.model_dump_json())
    assert set(parsed.keys()) == TOP_LEVEL_KEYS


def test_engine_emits_eleven_physical_and_business_years(default_output: SpaceModelOutput) -> None:
    """The default scenario (horizon 10) emits 11 physical + 11 business years."""
    out = default_output
    assert len(out.physical.years) == 11
    assert len(out.business.years) == 11
    assert "2026" in out.physical.years
    assert "2036" in out.physical.years
    assert "2026" in out.business.years
    assert "2036" in out.business.years


def test_engine_stamps_the_current_schema_version(default_output: SpaceModelOutput) -> None:
    """Objective: the artifact records the schema it follows.

    Expected: ``metadata.schema_version`` is :data:`SCHEMA_VERSION`, pinned
    here to ``v12`` so a schema bump is always a deliberate test change.
    """
    out = default_output
    assert out.metadata.schema_version == SCHEMA_VERSION == "v12"
    assert out.metadata.base_year == 2026
    assert out.metadata.horizon_years == 10


def test_engine_per_year_cells_carry_values_and_provenance(
    default_output: SpaceModelOutput,
) -> None:
    """Every physical-year leaf is a ProvenanceCell with a value + formula_name."""
    out = default_output
    py = out.physical.years["2030"]
    for name in PHYSICAL_YEAR_FIELDS:
        field = getattr(py, name)
        if name == "year":
            assert isinstance(field, int)
            continue
        blocks = (CostBreakdownBlock, MassBreakdownBlock)
        cells = list(vars(field).values()) if isinstance(field, blocks) else [field]
        for cell in cells:
            assert isinstance(cell, ProvenanceCell), f"{name} is not a ProvenanceCell"
            assert cell.value is not None, f"{name} has a None value"
            assert cell.formula_name, f"{name} has no formula_name"


def test_engine_business_year_cells_carry_values(default_output: SpaceModelOutput) -> None:
    """Every business-year leaf is a ProvenanceCell with a value."""
    out = default_output
    by = out.business.years["2032"]
    for name in BUSINESS_YEAR_FIELDS:
        cell = getattr(by, name)
        if name == "year":
            assert isinstance(cell, int)
            continue
        assert isinstance(cell, ProvenanceCell), f"{name} is not a ProvenanceCell"
        assert cell.value is not None, f"{name} has a None value"


def test_engine_emits_populated_data_dictionary(default_output: SpaceModelOutput) -> None:
    """run_valuation populates meta.data_dictionary with described entries."""
    out = default_output
    dd = out.meta.data_dictionary
    assert len(dd) > 30
    for entry in dd:
        assert entry.path
        assert entry.description.strip(), f"empty description for {entry.path}"
        assert entry.type, f"empty type for {entry.path}"
        assert entry.source_class, f"empty source_class for {entry.path}"


def test_data_dictionary_source_class_follows_the_block(default_output: SpaceModelOutput) -> None:
    """Objective: one provenance-class vocabulary, the FieldKind enum.

    Expected: every entry's ``source_class`` is a :class:`FieldKind` set by the
    field's top-level block: ``input`` under ``inputs``, ``constant`` under
    ``metadata``, ``derived`` everywhere else (and published lowercase).
    """
    expected = {"inputs": FieldKind.INPUT, "metadata": FieldKind.CONSTANT}
    for entry in default_output.meta.data_dictionary:
        head = entry.path.split(".", 1)[0].removesuffix("[]")
        assert entry.source_class is expected.get(head, FieldKind.DERIVED), entry.path
    dumped = {
        entry["source_class"] for entry in default_output.model_dump()["meta"]["data_dictionary"]
    }
    assert dumped == {"input", "constant", "derived"}


def test_data_dictionary_describes_per_year_cells_as_leaves(
    default_output: SpaceModelOutput,
) -> None:
    """The data dictionary treats a ProvenanceCell as a leaf (one entry per field)."""
    out = default_output
    dd = {entry.path: entry for entry in out.meta.data_dictionary}
    # The cell field gets one entry typed `cell`; its machinery is not walked.
    assert dd["physical.years[].kw_per_node"].type == "cell"
    assert "physical.years[].kw_per_node.formula_name" not in dd
    assert dd["business.years[].living_fleet"].type == "cell"


def _dictionary_path_nodes(doc: Any, path: str) -> list[Any]:
    """Resolve a data-dictionary path against the serialised artifact.

    A ``name[]`` segment fans out over the container's items (list items or
    dict values), so a per-year path returns that field in every year.
    """
    nodes: list[Any] = [doc]
    for segment in path.split("."):
        fan_out = segment.endswith("[]")
        key = segment[:-2] if fan_out else segment
        next_nodes: list[Any] = []
        for node in nodes:
            if not isinstance(node, dict) or key not in node:
                continue
            child = node[key]
            if fan_out:
                next_nodes.extend(child.values() if isinstance(child, dict) else child)
            else:
                next_nodes.append(child)
        nodes = next_nodes
    return nodes


def test_every_data_dictionary_cell_unit_is_the_cells_own_unit(
    default_output: SpaceModelOutput,
) -> None:
    """Objective: the dictionary's units come from the cells, not name suffixes.

    The original trigger: 15 money fields read unit "-" and
    ``mounting_overhead_pct`` read "percent" for a 0-1 fraction. Expected:
    for every cell entry, the unit equals the one unit every cell at that
    path declares (a null unit reads "-"); a path whose cells differ (the
    flat assumption index) says so; the fleet revenue unit is MUSD and the
    mounting overhead unit is its cell's "fraction".
    """
    from common.meta import PER_CELL_UNIT

    out = default_output
    doc = json.loads(out.model_dump_json())
    checked = 0
    for entry in out.meta.data_dictionary:
        if entry.type != "cell":
            continue
        cells = _dictionary_path_nodes(doc, entry.path)
        assert cells, f"{entry.path}: no cell found in the artifact"
        units = {"-" if cell["unit"] is None else cell["unit"] for cell in cells}
        expected = units.pop() if len(units) == 1 else PER_CELL_UNIT
        assert entry.unit == expected, f"{entry.path}: dictionary {entry.unit!r} vs {expected!r}"
        checked += 1
    assert checked == len([e for e in out.meta.data_dictionary if e.type == "cell"]) > 50
    units_by_path = {e.path: e.unit for e in out.meta.data_dictionary}
    assert units_by_path["business.years[].revenue_annual_fleet_musd_central"] == "MUSD"
    assert units_by_path["inputs.config.volume.mounting_overhead_pct"] == (
        out.inputs.config.volume.mounting_overhead_pct.unit
    )
    assert units_by_path["inputs.config.volume.mounting_overhead_pct"] == "fraction"


def test_engine_inputs_block_carries_every_dial_block(default_output: SpaceModelOutput) -> None:
    """Objective: the typed input tree carries every dial block the run consumed.

    Expected: the physical and slope cells, the cadence, fleet, volume, and
    launch-cost cells, at least two anchors per R band (their years read back
    through :func:`revenue_anchors`), and every listed generation.
    """
    tree = default_output.inputs.config
    assert "inputs.config.physical.mass_envelope_t" in default_output.inputs.assumption_index
    assert as_float(tree.generation_slopes.pf_growth_per_gen) > 0
    assert as_int(tree.cadence.cadence_ceiling) > 0
    assert as_int(tree.fleet.service_life_years) > 0
    assert as_float(tree.volume.stowed_pitch_mm) > 0
    assert as_float(tree.launch.low_cadence_cost_musd) > 0
    central = revenue_anchors(tree.revenue.central)
    assert len(central) >= 2
    assert [anchor.fy for anchor in central] == sorted(anchor.fy for anchor in central)
    assert len(tree.generations) >= 5


def test_engine_generations_dictionary_summarises_each_generation(
    default_output: SpaceModelOutput,
) -> None:
    """meta.generations_dictionary has one compact summary per generation."""
    out = default_output
    gd = out.meta.generations_dictionary
    assert len(gd) == len(out.inputs.config.generations)
    first = gd[0]
    assert first.name
    assert first.die_count >= 1
    assert first.kw_per_pkg > 0
    assert first.source_doc_path.startswith("research/")


def test_engine_validation_report_has_seventeen_rules(default_output: SpaceModelOutput) -> None:
    """meta.validation.rules carries the 17 wired checks (V1..V10, V12..V18)."""
    out = default_output
    rules = out.meta.validation.rules
    assert len(rules) == 17
    assert all(isinstance(r, ValidationCheck) for r in rules)


def test_engine_output_roundtrips_via_model_validate(default_output: SpaceModelOutput) -> None:
    """The engine's space artifact round-trips through JSON."""
    out = default_output
    rebuilt = SpaceModelOutput.model_validate(json.loads(out.model_dump_json()))
    assert rebuilt == out


# ---------------------------------------------------------------------------
# Schema introspection: every leaf field has a description
# ---------------------------------------------------------------------------


def _walk_fields(model_cls: type[BaseModel]) -> list[tuple[str, str | None]]:
    """Return (path, description) pairs for every leaf field in a model tree.

    A ProvenanceCell is treated as a leaf: it is the model's output field.
    """
    out: list[tuple[str, str | None]] = []

    def walk(cls: type[BaseModel], prefix: str) -> None:
        for name, info in cls.model_fields.items():
            path = f"{prefix}.{name}" if prefix else name
            ann = info.annotation
            if isinstance(ann, type) and issubclass(ann, ProvenanceCell):
                out.append((path, info.description))
                continue
            if isinstance(ann, type) and issubclass(ann, BaseModel):
                walk(ann, path)
                continue
            out.append((path, info.description))

    walk(model_cls, "")
    return out


def test_every_leaf_field_has_a_description() -> None:
    """Every leaf Field on SpaceModelOutput carries a non-empty description."""
    leaves = _walk_fields(SpaceModelOutput)
    assert len(leaves) > 30
    missing = [path for path, desc in leaves if not desc or not desc.strip()]
    assert not missing, f"fields missing description: {missing}"
