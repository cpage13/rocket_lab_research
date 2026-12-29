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
    # The GPU table of 2026-12-25, on one satellite whose panel lasts its five years (2026-12-29).
    "default": (
        RecordedNode(243, "B300/GB300", 498.15, 12.4984, 3645.0),
        RecordedNode(283, "Rubin VR200", 735.8, 12.4656, 9622.0),
        RecordedNode(186, "Rubin Ultra", 775.62, 12.4977, 9672.0),
        RecordedNode(143, "Feynman", 786.5, 12.4647, 14300.0),
        RecordedNode(143, "Feynman", 786.5, 12.4647, 14300.0),
        RecordedNode(121, "Gen+1(extrap)", 798.6, 12.4668, 19662.5),
        RecordedNode(102, "Gen+2(extrap)", 807.84, 12.445, 26934.375),
        RecordedNode(102, "Gen+2(extrap)", 807.84, 12.445, 26934.375),
        RecordedNode(86, "Gen+3(extrap)", 817.344, 12.4378, 36902.7344),
        RecordedNode(72, "Gen+4(extrap)", 821.1456, 12.3722, 50204.8828),
        RecordedNode(72, "Gen+4(extrap)", 821.1456, 12.3722, 50204.8828),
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
    # Everything counted, sold at 1.50 times whichever costs more, the ground (each
    # thing on its bill once) or the node (2026-12-29).
    "default": (
        RecordedMoney(10.89978, 16.34967, 0, 0.0),
        RecordedMoney(13.99088, 20.98632, 2, 41.9726),
        RecordedMoney(14.59928, 21.89892, 5, 107.6694),
        RecordedMoney(14.31273, 21.46909, 10, 215.0149),
        RecordedMoney(13.71561, 20.57342, 19, 400.1756),
        RecordedMoney(13.65026, 20.47539, 33, 686.8311),
        RecordedMoney(13.60706, 20.41059, 53, 1093.8913),
        RecordedMoney(13.16999, 19.75498, 85, 1719.6189),
        RecordedMoney(13.21943, 19.82915, 131, 2623.5601),
        RecordedMoney(13.27975, 19.91963, 192, 3832.7733),
        RecordedMoney(13.04318, 19.56477, 268, 5306.9471),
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
