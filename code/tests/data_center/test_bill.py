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
    assert _verdict(_reference(july, scenarios_dir / "feasibility_ground.yaml"))[1] == "0 faults"
