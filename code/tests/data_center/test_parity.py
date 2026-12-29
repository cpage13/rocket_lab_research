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


RECORDED_NODES: dict[str, tuple[RecordedNode, ...]] = {
    # The GPU table of 2026-12-25, with solar and the radiator at 5 kg a kilowatt each (2026-12-29).
    "default": (
        RecordedNode(253, "B300/GB300", 518.65, 12.4682, 3795.0),
        RecordedNode(303, "Rubin VR200", 787.8, 12.499, 10302.0),
        RecordedNode(199, "Rubin Ultra", 829.83, 12.4898, 10348.0),
        RecordedNode(153, "Feynman", 841.5, 12.445, 15300.0),
        RecordedNode(153, "Feynman", 841.5, 12.445, 15300.0),
        RecordedNode(130, "Gen+1(extrap)", 858.0, 12.4775, 21125.0),
        RecordedNode(110, "Gen+2(extrap)", 871.2, 12.4832, 29046.875),
        RecordedNode(110, "Gen+2(extrap)", 871.2, 12.4832, 29046.875),
        RecordedNode(93, "Gen+3(extrap)", 883.872, 12.4941, 39906.4453),
        RecordedNode(78, "Gen+4(extrap)", 889.5744, 12.4374, 54388.623),
        RecordedNode(78, "Gen+4(extrap)", 889.5744, 12.4374, 54388.623),
    ),
    # The table the bear case was recorded on (feasibility_generations.yaml).
    "feasibility": (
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
    ),
}

RECORDED_MONEY: dict[str, tuple[RecordedMoney, ...]] = {
    # Production-line costs, sold at 1.50 times the ground's cost (2026-12-24), on
    # the GPU table and the ground's racks by the megawatt of 2026-12-25, and the
    # weights of 2026-12-29.
    "default": (
        RecordedMoney(10.55692, 11.61004, 0, 0.0),
        RecordedMoney(13.72704, 19.38204, 2, 38.7641),
        RecordedMoney(14.3333, 20.82114, 5, 101.2275),
        RecordedMoney(14.01848, 20.54433, 10, 203.9491),
        RecordedMoney(13.42136, 20.54433, 19, 388.848),
        RecordedMoney(13.40365, 21.3859, 33, 688.2507),
        RecordedMoney(13.41061, 22.17896, 53, 1137.4239),
        RecordedMoney(12.97354, 22.17896, 85, 1851.2242),
        RecordedMoney(13.06872, 22.99198, 131, 2921.0937),
        RecordedMoney(13.1707, 23.65448, 192, 4392.0082),
        RecordedMoney(12.93413, 23.65448, 268, 6221.5085),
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


def test_every_years_node_matches_the_record(scenario: str, output: SpaceModelOutput) -> None:
    """The GPU packages, their generation, power, mass and compute, 2026 to 2036."""
    for fy, recorded in zip(RECORDED_YEARS, RECORDED_NODES[scenario], strict=True):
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
