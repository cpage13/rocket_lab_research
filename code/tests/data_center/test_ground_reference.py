"""Tests for the typed ground reference model and promoted JSON contract."""

from __future__ import annotations

import json
import logging
from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from common.file_io import render_artifact_json
from common.provenance import as_float
from data_center import cli
from data_center.config import ValuationConfig, config_from_dict, load_config
from data_center.constants import ANCHOR_MODEL_YEAR
from data_center.engine import run_valuation
from data_center.ground import (
    DEFAULT_GROUND_SCENARIO_PATH,
    GroundReferenceOutput,
    build_ground_reference_output,
)
from data_center.ground_config import (
    HOURS_PER_YEAR,
    GroundReferenceConfig,
    ground_config_from_dict,
    load_ground_config,
)
from data_center.output import ArtifactRole, SpaceModelOutput

# The default window (base year 2026, ten-year horizon) anchors at FY2036.
ANCHOR_YEAR = 2036
ANCHOR_YEAR_KEY = str(ANCHOR_YEAR)
SPACE_MODEL_PATH = "data_center/models/space/default.json"

# The 2036 cohort's recorded five-year totals, the ground's and orbit's, $M, and
# orbit over the ground.
RECORDED_COMPARISON: dict[str, tuple[float, float, float]] = {
    "default": (6100.400723903999, 6134.438785145649, 1.0055796434992006),
    "feasibility": (6558.841654991999, 8396.644819805533, 1.2802023987596596),
}
REQUIRED_GROUND_INPUTS = {
    "inputs.config.gpu_package_cost_multiplier",
    "inputs.config.facility_shell_fitout_musd_per_mw",
    "inputs.config.network_musd_per_mw",
    "inputs.config.energy_price_usd_per_mwh",
    "inputs.config.pue",
    "inputs.config.utilization",
    "inputs.config.operations_maintenance_musd_per_mw_year",
}


@pytest.fixture(scope="module")
def default_ground_config(scenarios_dir: Path) -> GroundReferenceConfig:
    """The default ground assumptions, ``scenarios/ground_default.yaml``."""
    return load_ground_config(scenarios_dir / "ground_default.yaml")


@pytest.fixture(scope="module")
def default_space_output(scenarios_dir: Path) -> SpaceModelOutput:
    """Run the default space model once for ground-reference tests."""
    return run_valuation(
        load_config(scenarios_dir / "default.yaml"),
        source_scenario_path="code/scenarios/default.yaml",
        artifact_role="promoted_default",
    )


@pytest.fixture(scope="module")
def default_ground_output(
    default_space_output: SpaceModelOutput, default_ground_config: GroundReferenceConfig
) -> GroundReferenceOutput:
    """Build the default ground reference output once for the module."""
    return build_ground_reference_output(
        default_space_output,
        default_ground_config,
        space_model_path=SPACE_MODEL_PATH,
        ground_scenario_path=DEFAULT_GROUND_SCENARIO_PATH,
    )


def test_ground_anchor_matches_2036_deployed_year_cohort(
    default_space_output: SpaceModelOutput,
    default_ground_output: GroundReferenceOutput,
) -> None:
    """The ground anchor is exactly the 2036 deployed-year cohort, not fleet stock."""
    business_year = default_space_output.business.years[ANCHOR_YEAR_KEY]
    physical_year = default_space_output.physical.years[ANCHOR_YEAR_KEY]
    anchor = default_ground_output.anchor

    assert anchor.year == ANCHOR_YEAR
    assert anchor.basis == "deployed_this_year"
    assert anchor.nodes == business_year.nodes_deployed_this_year.value
    assert anchor.gpu_packages == (
        business_year.nodes_deployed_this_year.value * physical_year.gpus_per_node.value
    )
    assert anchor.kw == (
        business_year.nodes_deployed_this_year.value * physical_year.kw_per_node.value
    )
    assert anchor.service_life_years == (
        default_space_output.inputs.config.fleet.service_life_years.value
    )
    assert "kw_living_fleet" not in anchor.source_paths
    assert "living_fleet" not in anchor.source_paths


def test_ground_reference_contract_is_complete(
    default_ground_output: GroundReferenceOutput,
) -> None:
    """The ground artifact carries inputs, components, costs, warnings, and queries."""
    dumped = json.loads(render_artifact_json(default_ground_output))
    rebuilt = GroundReferenceOutput.model_validate(dumped)

    assert set(dumped) == {
        "metadata",
        "anchor",
        "inputs",
        "ground",
        "orbital_reference",
        "comparison",
        "meta",
    }
    assert set(rebuilt.inputs.assumption_index) == REQUIRED_GROUND_INPUTS
    assert rebuilt.ground.total_service_life_cost.value is not None
    assert rebuilt.orbital_reference.total_service_life_cost.value is not None
    assert rebuilt.comparison.ground_to_orbit_ratio.value is not None
    assert rebuilt.ground.included_components
    assert rebuilt.ground.excluded_components
    assert "land acquisition" in rebuilt.ground.excluded_components
    assert "financing costs" in rebuilt.ground.excluded_components
    assert "taxes" in rebuilt.ground.excluded_components
    assert "water costs" in rebuilt.ground.excluded_components
    assert "depreciation accounting" in rebuilt.ground.excluded_components
    assert rebuilt.meta.source_status_summary.placeholder == 0
    assert rebuilt.meta.source_status_summary.sourced_estimate == 3
    assert rebuilt.meta.source_status_summary.scenario == 4
    assert "source_status_summary" not in dumped["ground"]
    assert not rebuilt.ground.warnings
    assert rebuilt.comparison.conclusion_label == "same_order_of_magnitude"
    assert any(query.applies_to == "ground" for query in rebuilt.meta.query_examples)


def test_promote_writes_ground_reference_json(tmp_path: Path) -> None:
    """Default promotion writes a round-trippable ground reference artifact."""
    models_dir = tmp_path / "models"

    exit_code = cli.main(["--promote"], models_dir=models_dir)

    assert exit_code == 0
    ground_path = models_dir / "ground" / "default.json"
    assert ground_path.is_file()
    rebuilt = GroundReferenceOutput.model_validate(json.loads(ground_path.read_text()))
    assert rebuilt.anchor.year == ANCHOR_YEAR
    assert rebuilt.anchor.basis == "deployed_this_year"
    assert rebuilt.comparison.ground_to_orbit_ratio.value is not None


@pytest.mark.parametrize("pue", [0.5, 0.99])
def test_ground_pue_below_one_fails_at_load(pue: float) -> None:
    """Objective: a PUE below 1 (facility power below the IT load) is rejected.

    Expected: ``ground_config_from_dict`` raises a ValidationError naming pue.
    """
    with pytest.raises(ValidationError, match="pue"):
        ground_config_from_dict({"pue": pue})


@pytest.mark.parametrize("written", [True, "85", float("inf")])
def test_a_ground_cost_is_a_plain_finite_number(written: object) -> None:
    """Objective: a boolean, a quoted number or an infinity never prices the ground.

    The original trigger: ``energy_price_usd_per_mwh: true`` loaded as $1.
    Expected: each is refused at load, naming the field; the integer 85 loads.
    """
    with pytest.raises(ValidationError, match="energy_price_usd_per_mwh"):
        ground_config_from_dict({"energy_price_usd_per_mwh": written})
    assert ground_config_from_dict({"energy_price_usd_per_mwh": 85}) == GroundReferenceConfig()


def test_ground_utilization_above_one_fails_at_load() -> None:
    """Objective: average IT utilization above 1 is rejected by its own bound.

    Expected: ``ground_config_from_dict`` raises a ValidationError naming
    utilization; exactly 1.0 (always at full load) is accepted.
    """
    with pytest.raises(ValidationError, match="utilization"):
        ground_config_from_dict({"utilization": 1.01})
    assert ground_config_from_dict({"utilization": 1.0}).utilization == 1.0


def _ground_for(
    space: SpaceModelOutput, ground_config: GroundReferenceConfig
) -> GroundReferenceOutput:
    """Build the default-assumption ground reference for one space output."""
    return build_ground_reference_output(
        space,
        ground_config,
        space_model_path=SPACE_MODEL_PATH,
        ground_scenario_path=DEFAULT_GROUND_SCENARIO_PATH,
    )


@pytest.mark.parametrize("scenario", sorted(RECORDED_COMPARISON))
def test_the_ground_comparison_reproduces_the_record(scenario: str, scenarios_dir: Path) -> None:
    """The default reads 1.01 times the ground, the feasibility case 1.28, each on its own bill."""
    ground_total, orbital_total, orbit_to_ground = RECORDED_COMPARISON[scenario]
    config = load_config(scenarios_dir / f"{scenario}.yaml")
    space = run_valuation(config)
    reference = _ground_for(space, config.price.ground)
    comparison = reference.comparison
    assert comparison.ground_total_service_life_cost.value == pytest.approx(ground_total, rel=1e-12)
    assert comparison.orbital_total_service_life_cost.value == pytest.approx(
        orbital_total, rel=1e-12
    )
    assert comparison.orbit_to_ground_ratio.value == pytest.approx(orbit_to_ground, rel=1e-12)
    # The two files say one ratio: the price's and the comparison's.
    assert as_float(space.physical.years[ANCHOR_YEAR_KEY].cost_over_ground) == pytest.approx(
        orbit_to_ground, rel=1e-12
    )
    assert reference.anchor.service_life_years == 5
    assert comparison.conclusion_label == "same_order_of_magnitude"


@pytest.mark.parametrize("scenario", ["default", "upside_7yr"])
def test_a_scenario_sells_at_its_multiple_of_whichever_costs_more(
    scenario: str,
    scenarios_dir: Path,
    default_ground_config: GroundReferenceConfig,
) -> None:
    """One ground on both sides, over the run's own life (five years, and seven).

    Every year's price is 1.5 times the higher of the ground's cost for the hours
    the node works and the node's own, and the anchor year's ground cost is the
    ground reference's own total for that life.
    """
    config = load_config(scenarios_dir / f"{scenario}.yaml")
    space = run_valuation(config)
    hours = 1.0 - config.spacecraft.shadow_fraction
    for year in space.physical.years.values():
        same_work = as_float(year.ground_cost_annual_per_node_musd) * hours
        own = as_float(year.cost_annual_per_node_musd)
        assert as_float(year.revenue_annual_per_node_musd_central) == pytest.approx(
            1.5 * max(same_work, own)
        )
    reference = _ground_for(space, default_ground_config)
    anchor = reference.anchor
    node = space.physical.years[ANCHOR_YEAR_KEY]
    assert (
        as_float(node.ground_cost_annual_per_node_musd) * anchor.nodes * anchor.service_life_years
    ) == pytest.approx(as_float(reference.ground.total_service_life_cost))


def test_a_scenario_reads_the_grounds_costs_from_the_file_it_names(tmp_path: Path) -> None:
    """``price.ground`` is a path beside the scenario: dearer ground power raises the price.

    Ten times the default's price of electricity, so the ground costs more than the node.
    """
    (tmp_path / "dear_power.yaml").write_text("energy_price_usd_per_mwh: 850.0\n")
    scenario = tmp_path / "scenario.yaml"
    scenario.write_text("price: {basis: higher_cost, ground: dear_power.yaml}\n")
    dear = run_valuation(load_config(scenario)).physical.years[ANCHOR_YEAR_KEY]
    base = run_valuation(ValuationConfig()).physical.years[ANCHOR_YEAR_KEY]
    assert as_float(dear.revenue_annual_per_node_musd_central) > as_float(
        base.revenue_annual_per_node_musd_central
    )
    assert dear.cost_annual_per_node_musd.value == base.cost_annual_per_node_musd.value


@pytest.mark.parametrize("service_life_years", [3, 7])
def test_comparison_period_follows_the_anchor_service_life(
    service_life_years: int, default_ground_config: GroundReferenceConfig
) -> None:
    """Objective: the ground window is the anchor cohort's service life.

    With default dials and a 3- or 7-year service life, the ground energy
    and operations lines cover that many years (no separate period dial).
    Expected: ``anchor.service_life_years`` equals the configured life, the
    energy line equals kW x PUE x utilization x hours x life x price, the
    O&M line equals MW x rate x life, and both cite
    ``anchor.service_life_years``.
    """
    space = run_valuation(config_from_dict({"fleet": {"service_life_years": service_life_years}}))
    ground = _ground_for(space, default_ground_config)
    assert ground.anchor.service_life_years == service_life_years
    cfg = default_ground_config
    costs = {c.name: c.cost for c in ground.ground.component_costs}
    expected_energy = (
        ground.anchor.kw
        * cfg.pue
        * cfg.utilization
        * HOURS_PER_YEAR
        * service_life_years
        / 1_000.0
        * cfg.energy_price_usd_per_mwh
        / 1_000_000.0
    )
    assert costs["energy"].value == pytest.approx(expected_energy, rel=1e-12)
    assert costs["operations_maintenance_labor"].value == pytest.approx(
        ground.anchor.kw
        / 1_000.0
        * cfg.operations_maintenance_musd_per_mw_year
        * service_life_years,
        rel=1e-12,
    )
    assert "anchor.service_life_years" in costs["energy"].uses
    assert "anchor.service_life_years" in costs["operations_maintenance_labor"].uses


def test_an_empty_anchor_cohort_is_refused_before_any_cost(
    default_ground_config: GroundReferenceConfig, caplog: pytest.LogCaptureFixture
) -> None:
    """Objective: a space run that deploys nothing in its anchor year has no ground reference.

    The original trigger: with the first launch after the anchor year, the
    FY2036 cohort held zero nodes, the per-package and per-MW cost cells came
    out None, and reading them raised a TypeError traceback through
    ``rklb-value --promote``. Expected: ``build_ground_reference_output``
    raises ``ValueError`` naming the empty FY2036 cohort, before any cost is
    computed (so no zero-denominator warning is logged).
    """
    no_launch_in_window = {"cadence": {"first_launch_year": ANCHOR_MODEL_YEAR + 1}}
    space = run_valuation(config_from_dict(no_launch_in_window))
    with pytest.raises(ValueError, match=r"anchor-year cohort \(FY2036\) is empty: 0 nodes"):
        _ground_for(space, default_ground_config)
    assert not [r for r in caplog.records if r.levelno >= logging.WARNING]


def test_ground_comparison_period_dial_is_gone() -> None:
    """Objective: the redundant comparison-period dial no longer exists.

    Expected: a ground YAML that still sets it fails at load (typos and
    retired dials fail loudly).
    """
    with pytest.raises(ValidationError, match="comparison_period_years"):
        ground_config_from_dict({"comparison_period_years": 5})


def test_ground_metadata_reflects_the_scenario_actually_loaded(
    tmp_path: Path, scenarios_dir: Path
) -> None:
    """Objective: a non-default ground YAML is recorded as itself.

    A copy of the default ground assumptions with PUE 1.4, loaded from a
    scratch path. Expected: metadata and ``inputs.scenario`` carry that
    path, the scenario is not the default, the changed PUE cell is a
    scenario override citing only the scenario YAML, and an unchanged cell
    keeps its default claim.
    """
    data = yaml.safe_load((scenarios_dir / "ground_default.yaml").read_text(encoding="utf-8"))
    data["pue"] = 1.4
    path = tmp_path / "ground_pue.yaml"
    path.write_text(yaml.safe_dump(data), encoding="utf-8")
    space = run_valuation(load_config(scenarios_dir / "default.yaml"))
    ground = build_ground_reference_output(
        space,
        load_ground_config(path),
        space_model_path="scratch/space.json",
        ground_scenario_path="scratch/ground_pue.yaml",
    )
    assert ground.metadata.source_scenario_path == "scratch/ground_pue.yaml"
    assert ground.anchor.space_model_path == "scratch/space.json"
    assert ground.inputs.scenario.path == "scratch/ground_pue.yaml"
    assert ground.inputs.scenario.is_default is False
    pue = ground.inputs.config.pue
    assert pue.assumption_role == "scenario_override"
    assert [ref.ref for ref in pue.source_refs] == ["scratch/ground_pue.yaml"]
    energy_price = ground.inputs.config.energy_price_usd_per_mwh
    assert energy_price.assumption_role == "default"
    assert energy_price.source_refs[0].claim_id == "RLDC-GROUND-ENERGY-PRICE-85-MWH"


@pytest.mark.parametrize(
    ("space_role", "ground_role"),
    [
        (ArtifactRole.DRAFT, ArtifactRole.DRAFT),
        (ArtifactRole.PROMOTED_DEFAULT, ArtifactRole.PROMOTED_GROUND_DEFAULT),
        (ArtifactRole.PROMOTED_NAMED, ArtifactRole.PROMOTED_GROUND_NAMED),
    ],
)
def test_ground_artifact_role_follows_the_space_role(
    space_role: ArtifactRole,
    ground_role: ArtifactRole,
    scenarios_dir: Path,
    default_ground_config: GroundReferenceConfig,
) -> None:
    """Objective: one role vocabulary maps a space role to its ground role.

    Expected: a draft space run yields a draft ground reference (never a
    promoted label), and each promoted space role its promoted ground role.
    """
    space = run_valuation(load_config(scenarios_dir / "default.yaml"), artifact_role=space_role)
    assert _ground_for(space, default_ground_config).metadata.artifact_role is ground_role


def test_anchor_check_compares_against_the_space_output(
    default_space_output: SpaceModelOutput, default_ground_config: GroundReferenceConfig
) -> None:
    """Objective: the anchor check is a real comparison, not a constant pass.

    Expected: the default passes; a space output whose anchor-year deployed
    kW cell disagrees with nodes x kW per node fails the check.
    """
    ground = _ground_for(default_space_output, default_ground_config)
    assert ground.meta.validation_results[0].severity == "pass"
    year = default_space_output.business.years[ANCHOR_YEAR_KEY]
    tampered_year = year.model_copy(
        update={
            "kw_deployed_this_year": year.kw_deployed_this_year.model_copy(update={"value": 1.0})
        }
    )
    tampered = default_space_output.model_copy(
        update={
            "business": default_space_output.business.model_copy(
                update={
                    "years": {
                        **default_space_output.business.years,
                        ANCHOR_YEAR_KEY: tampered_year,
                    }
                }
            )
        }
    )
    result = _ground_for(tampered, default_ground_config).meta.validation_results[0]
    assert result.validation_id == f"ground_anchor_{ANCHOR_YEAR}_deployed_year"
    assert result.severity == "fail"


def test_ground_data_dictionary_is_generated_from_the_artifact(
    default_ground_output: GroundReferenceOutput,
) -> None:
    """Objective: the shared builder generates the ground data dictionary.

    Expected: one entry per ground leaf (far more than the old five
    hand-written entries), numeric anchor fields typed as numbers (not the
    old int|float "string"), and cell units equal to the cells' own units.
    """
    entries = {e.path: e for e in default_ground_output.meta.data_dictionary}
    assert len(entries) > 100
    assert entries["anchor.nodes"].type == "integer"
    assert entries["anchor.kw"].type == "number"
    assert entries["anchor.service_life_years"].unit == "years"
    assert entries["ground.total_service_life_cost"].unit == (
        default_ground_output.ground.total_service_life_cost.unit
    )
    assert entries["comparison.ground_to_orbit_ratio"].unit == "ratio"
    assert entries["inputs.config.utilization"].unit == "fraction"
