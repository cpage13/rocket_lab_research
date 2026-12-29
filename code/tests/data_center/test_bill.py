"""Each side pays for each thing it needs once, and no cost is left off its bill.

Fixed inputs: the default run and its ground reference, and the ground's lines as they stood before
2026-12-29, when cooling and power to the racks were each on the bill twice.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from common.meta import ValidationSeverity
from common.provenance import as_float
from data_center.bill import GROUND_NEEDS, ORBIT_NEEDS, Job, not_all_there, not_paid_once
from data_center.config import load_config
from data_center.engine import run_valuation
from data_center.ground import GroundReferenceOutput, build_ground_reference_output
from data_center.ground_config import load_ground_config
from data_center.output import SpaceModelOutput
from data_center.spacecraft_checks import problems

CHECK = "each_thing_paid_for_once"


def _reference(space: SpaceModelOutput, ground_yaml: Path) -> GroundReferenceOutput:
    return build_ground_reference_output(
        space,
        load_ground_config(ground_yaml),
        space_model_path="data_center/models/space/default.json",
        ground_scenario_path=str(ground_yaml),
    )


def _verdict(reference: GroundReferenceOutput) -> tuple[ValidationSeverity, str]:
    found = next(r for r in reference.meta.validation_results if r.validation_id == CHECK)
    return found.severity, found.observed_result


def test_the_bill_as_it_stood_is_refused_for_the_two_things_it_paid_for_twice() -> None:
    old = {
        "gpu_package_acquisition": [Job.GPU_PACKAGES],
        "facility_shell_fitout": [Job.BUILDING, Job.COOLING, Job.RACK_POWER],
        "racked_power_networking": [Job.RACK_POWER, Job.NETWORK],
        "energy": [Job.ELECTRICITY],
        "cooling": [Job.COOLING],
        "operations_maintenance_labor": [Job.UPKEEP],
    }
    assert not_paid_once("the ground", GROUND_NEEDS, old) == [
        "its cooling: the ground pays for it 2 times, in facility_shell_fitout and in cooling",
        "power to the racks: the ground pays for it 2 times, in facility_shell_fitout "
        "and in racked_power_networking",
    ]


def test_a_job_missing_or_on_the_wrong_side_is_refused() -> None:
    lines = {job.name: [job] for job in ORBIT_NEEDS if job is not Job.FLYING}
    assert not_paid_once("orbit", ORBIT_NEEDS, {**lines, "power": [Job.ELECTRICITY]}) == [
        "flying it: orbit pays for it nowhere",
        "electricity: not one of orbit's to pay for",
    ]
    assert not_all_there("orbit", 61.52, 65.22) == [
        "orbit: the lines come to $61.52M, the model spends $65.22M"
    ]


def test_every_job_is_on_a_bill() -> None:
    assert set(GROUND_NEEDS) | set(ORBIT_NEEDS) == set(Job)


def test_the_default_pays_for_everything_once(
    default_output: SpaceModelOutput, scenarios_dir: Path
) -> None:
    """Both sides' lines are all there, against what the space model itself spends."""
    reference = _reference(default_output, scenarios_dir / "ground_default.yaml")
    assert _verdict(reference) == (ValidationSeverity.OK, "0 faults")
    assert as_float(reference.comparison.orbit_to_ground_ratio) == pytest.approx(1.0056, abs=1e-4)


def test_a_ground_the_price_did_not_use_stops_the_file(scenarios_dir: Path) -> None:
    """July's node, priced on July's bill and held against today's: two grounds, so no file."""
    july = run_valuation(load_config(scenarios_dir / "feasibility.yaml"))
    severity, said = _verdict(_reference(july, scenarios_dir / "ground_default.yaml"))
    assert severity is ValidationSeverity.FAIL
    assert "the ground: the lines come to" in said


def test_a_line_worth_nothing_pays_for_nothing(scenarios_dir: Path) -> None:
    """July's own bill adds up, and leaves off what July left off: flying, and the shadow."""
    july = run_valuation(load_config(scenarios_dir / "feasibility.yaml"))
    assert _verdict(_reference(july, scenarios_dir / "feasibility_ground.yaml")) == (
        ValidationSeverity.FAIL,
        "flying it: orbit pays for it nowhere; its hours in shadow: orbit pays for it nowhere",
    )


def test_a_launch_left_out_of_the_year_s_cost_stops_both_files(
    default_output: SpaceModelOutput, scenarios_dir: Path
) -> None:
    """The price is read off the year's cost, so a cost dropped on the way there is a fault."""
    years = {}
    for name, year in default_output.physical.years.items():
        without = (
            as_float(year.cost_annual_per_node_musd) - as_float(year.cost_breakdown.launch) / 5
        )
        share = without / as_float(year.cost_annual_per_node_musd)
        years[name] = year.model_copy(
            update={
                "cost_annual_per_node_musd": year.cost_annual_per_node_musd.model_copy(
                    update={"value": without}
                ),
                "cost_over_ground": year.cost_over_ground.model_copy(
                    update={"value": as_float(year.cost_over_ground) * share}
                ),
            }
        )
    broken = default_output.model_copy(
        update={"physical": default_output.physical.model_copy(update={"years": years})}
    )
    assert "$M a year" in "; ".join(problems(broken, broken.physical.years["2036"]))
    severity, said = _verdict(_reference(broken, scenarios_dir / "ground_default.yaml"))
    assert severity is ValidationSeverity.FAIL
    assert "orbit, at the space model's own ratio" in said


def test_a_ground_cost_typed_over_stops_the_default(scenarios_dir: Path, tmp_path: Path) -> None:
    """July's cooling back in the site: every line still names one job, and the file is refused."""
    ground = (scenarios_dir / "ground_default.yaml").read_text(encoding="utf-8")
    moved = tmp_path / "ground_default.yaml"
    line = "facility_shell_fitout_musd_per_mw: 18.0"
    assert line in ground
    moved.write_text(ground.replace(line, line.replace("18.0", "22.0")), encoding="utf-8")
    config = load_config(scenarios_dir / "default.yaml")
    price = config.price.model_copy(update={"ground": load_ground_config(moved)})
    output = run_valuation(
        config.model_copy(update={"price": price}),
        source_scenario_path="code/scenarios/default.yaml",
    )
    guard = next(
        r
        for r in output.meta.validation_results
        if r.validation_id == "default_inputs_are_the_code_defaults"
    )
    assert guard.severity is ValidationSeverity.FAIL
    assert "facility_shell_fitout_musd_per_mw" in guard.observed_result
