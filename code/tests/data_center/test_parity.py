"""End to end: the engine reproduces two recorded ten-year runs, year by year.

``scenarios/default.yaml`` and ``scenarios/feasibility.yaml``, the bear case,
were recorded from the engine. A value that moves means the model changed:
re-record it with its reason, or fix the engine.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pytest

from common.provenance import as_float, as_int
from data_center.config import ValuationConfig, load_config
from data_center.engine import run_valuation
from data_center.output import SpaceModelOutput

TOLERANCE: float = 1e-5
"""Relative tolerance: the records are rounded to four or five decimals."""

RECORDED_YEARS: tuple[str, ...] = tuple(str(fy) for fy in range(2026, 2037))


@dataclass(frozen=True)
class RecordedNode:
    """One year's recorded node."""

    gpu_packages: int
    frontier: str
    kw: float
    mass_t: float
    pf: float


@dataclass(frozen=True)
class RecordedMoney:
    """One year's recorded cost and central price a node, and the fleet's revenue, $M a year."""

    cost_per_node: float
    revenue_per_node: float
    living_fleet: int
    fleet_revenue: float


# The hardware is the same in both runs.
RECORDED_NODES: tuple[RecordedNode, ...] = (
    RecordedNode(223, "B300/GB300", 457.150, 12.4976, 3345.0),
    RecordedNode(178, "Rubin VR200", 462.800, 12.4484, 6052.0),
    RecordedNode(133, "Rubin Ultra", 554.610, 12.4418, 6916.0),
    RecordedNode(125, "Feynman", 687.500, 12.4469, 12500.0),
    RecordedNode(125, "Feynman", 687.500, 12.4469, 12500.0),
    RecordedNode(108, "Gen+1(extrap)", 712.800, 12.4889, 17550.0),
    RecordedNode(92, "Gen+2(extrap)", 728.640, 12.4625, 24293.75),
    RecordedNode(92, "Gen+2(extrap)", 728.640, 12.4625, 24293.75),
    RecordedNode(78, "Gen+3(extrap)", 741.312, 12.4462, 33469.9219),
    RecordedNode(66, "Gen+4(extrap)", 752.7168, 12.4549, 46021.1426),
    RecordedNode(66, "Gen+4(extrap)", 752.7168, 12.4549, 46021.1426),
)

RECORDED_MONEY: dict[str, tuple[RecordedMoney, ...]] = {
    # Production-line costs, sold at 1.50 times the ground's cost (2026-12-24).
    "default": (
        RecordedMoney(10.08772, 14.62328, 0, 0.0),
        RecordedMoney(9.41424, 12.65499, 2, 25.3100),
        RecordedMoney(11.73713, 15.94046, 5, 73.1313),
        RecordedMoney(12.63528, 18.33774, 10, 164.8200),
        RecordedMoney(12.03816, 18.33774, 19, 329.8596),
        RecordedMoney(12.29299, 19.22316, 33, 598.9839),
        RecordedMoney(12.55879, 20.01605, 53, 1014.0270),
        RecordedMoney(12.12173, 20.01605, 85, 1666.7672),
        RecordedMoney(12.49234, 20.87954, 131, 2639.9348),
        RecordedMoney(12.97451, 21.86271, 192, 4005.2851),
        RecordedMoney(12.73794, 21.86271, 268, 5703.8050),
    ),
    # Solar and radiator at $20,000 a kilowatt, sold at 1.50 times its own cost.
    "feasibility": (
        RecordedMoney(13.37920, 20.06880, 0, 0.0),
        RecordedMoney(12.74640, 19.11960, 2, 38.2392),
        RecordedMoney(15.73032, 23.59548, 5, 109.0256),
        RecordedMoney(17.58528, 26.37792, 10, 240.9152),
        RecordedMoney(17.09019, 25.63529, 19, 471.6328),
        RecordedMoney(17.60388, 26.40581, 33, 841.3142),
        RecordedMoney(18.06218, 27.09327, 53, 1399.1269),
        RecordedMoney(17.70570, 26.55856, 85, 2257.8899),
        RecordedMoney(18.23291, 27.34936, 131, 3520.8177),
        RecordedMoney(18.85216, 28.27824, 192, 5269.5769),
        RecordedMoney(18.65921, 27.98882, 268, 7418.8890),
    ),
}


@pytest.fixture(scope="module", params=sorted(RECORDED_MONEY))
def scenario(request: pytest.FixtureRequest) -> str:
    """Each recorded scenario's file stem."""
    stem: str = request.param
    return stem


@pytest.fixture(scope="module")
def output(scenario: str, scenarios_dir: Path) -> SpaceModelOutput:
    """The recorded scenario, run today."""
    return run_valuation(load_config(scenarios_dir / f"{scenario}.yaml"))


def test_code_defaults_equal_the_default_scenario_file(scenarios_dir: Path) -> None:
    """``ValuationConfig()``, the base of the suite's variants, is ``scenarios/default.yaml``."""
    from_file = load_config(scenarios_dir / "default.yaml").model_dump()
    from_code = ValuationConfig().model_dump()
    assert from_file.pop("scenario_name") != from_code.pop("scenario_name")
    assert from_file == from_code


def test_every_years_node_matches_the_record(output: SpaceModelOutput) -> None:
    """The GPU packages, their generation, power, mass and compute, 2026 to 2036."""
    for fy, recorded in zip(RECORDED_YEARS, RECORDED_NODES, strict=True):
        node = output.physical.years[fy]
        assert as_int(node.gpus_per_node) == recorded.gpu_packages, fy
        assert node.frontier_generation.value == recorded.frontier, fy
        assert as_float(node.kw_per_node) == pytest.approx(recorded.kw, rel=TOLERANCE), fy
        assert as_float(node.mass_per_node_t) == pytest.approx(recorded.mass_t, rel=TOLERANCE), fy
        assert as_float(node.pf_per_node) == pytest.approx(recorded.pf, rel=TOLERANCE), fy


def test_every_years_money_matches_the_record(scenario: str, output: SpaceModelOutput) -> None:
    """A node's yearly cost and central price, the living fleet and its revenue, 2026 to 2036."""
    for fy, recorded in zip(RECORDED_YEARS, RECORDED_MONEY[scenario], strict=True):
        node, fleet = output.physical.years[fy], output.business.years[fy]
        assert as_float(node.cost_annual_per_node_musd) == pytest.approx(
            recorded.cost_per_node, rel=TOLERANCE
        ), fy
        assert as_float(node.revenue_annual_per_node_musd_central) == pytest.approx(
            recorded.revenue_per_node, rel=TOLERANCE
        ), fy
        assert as_int(fleet.living_fleet) == recorded.living_fleet, fy
        assert as_float(fleet.revenue_annual_fleet_musd_central) == pytest.approx(
            recorded.fleet_revenue, rel=TOLERANCE
        ), fy
