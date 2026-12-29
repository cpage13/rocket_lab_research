"""One node is one machine: one solar panel, one radiator, and no GPU package ever short of power.

The default scenario, run to 2040, against a second calculation by hand; and each fault that would
make a node two machines, planted in the published numbers and caught.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import pytest

from common.meta import Severity
from common.provenance import ProvenanceCell, as_float, as_int
from data_center.config import ValuationConfig, config_from_dict
from data_center.engine import run_valuation
from data_center.output import PhysicalYear, SpaceModelOutput
from data_center.spacecraft import Spacecraft, SpacecraftConfig
from data_center.spacecraft_checks import problems
from data_center.validation import check_one_satellite

THIRD = 100.0 / 3.0
"""What a node keeps at 1.5 times its own cost, percent."""


@dataclass(frozen=True)
class Facts:
    """What is set about the 2036 satellite."""

    fade: float = 0.054
    w_per_m2: float = 250.0
    load: float = 0.85
    surface_c: float = 70.0
    bus_t: float = 2.5
    shadow: float = 0.0432
    flying: float = 0.9


@dataclass(frozen=True)
class Outcome:
    """What a 2036 launch comes to."""

    gpu_packages: float
    solar_t: float
    solar_musd: float
    room_m3: float
    over_ground: float
    margin_pct: float


def by_hand(f: Facts) -> Outcome:
    """The 2036 launch without the engine: Feynman, four generations on."""
    kg, kw, musd = 10.0 * 1.075**4, 5.5 * 1.2**4, 0.225 * 1.25**4
    launch = 25.0 + (10.9 - 25.0) * math.log(90 / 5) / math.log(100 / 5)
    bus = 8.0 * 0.97**5
    solar_m2 = f.load * 1.068 / (f.w_per_m2 / 1000 * (1 - 5 * f.fade))
    sheds_kw = (2 * 0.90 * 5.670374419e-8 * (f.surface_c + 273.15) ** 4 - 250.0) / 1000
    radiator_m2 = f.load * 1.068 / sheds_kw
    around_kg = solar_m2 * 5.0 / 4.25 + radiator_m2 * 5.0 / 0.77917
    n = math.floor((12_500 - 1_000 * f.bus_t) / (kg + kw * around_kg))
    mw = n * kw / 1_000
    solar_musd = mw * solar_m2 * 3.0 / 4.25
    built = n * musd + launch + bus + solar_musd + mw * radiator_m2 * 1.0 / 0.77917
    own = built / 5 + f.flying * mw
    power = 1.25 * f.load * 8_760 * 85 / 1e6
    ground = (n * musd / 5 + mw * ((18.0 + 4.925) / 5 + 1.5 + power)) * (1 - f.shadow)
    return Outcome(
        gpu_packages=n,
        solar_t=mw * solar_m2 * 5.0 / 4.25,
        solar_musd=solar_musd,
        room_m3=mw * 1.3 * (solar_m2 * 6.0 + radiator_m2 * 25.0) + 5.0,
        over_ground=own / ground,
        margin_pct=100 * (1 - own / (1.5 * max(own, ground))),
    )


def by_the_model(f: Facts, year: str = "2036") -> Outcome:
    """The same launch from the engine."""
    config = config_from_dict(
        {
            "spacecraft": {
                "solar_fade_per_year": f.fade,
                "solar_w_per_m2": f.w_per_m2,
                "radiator_surface_c": f.surface_c,
                "shadow_fraction": f.shadow,
                "flying_musd_per_mw_year": f.flying,
            },
            "gospel": {"node_mass_fixed_t": f.bus_t},
            "price": {"ground": {"utilization": f.load}},
        }
    )
    node = run_valuation(config).physical.years[year]
    return Outcome(
        gpu_packages=as_int(node.gpus_per_node),
        solar_t=as_float(node.mass_breakdown.solar),
        solar_musd=as_float(node.cost_breakdown.solar),
        room_m3=as_float(node.volume_per_node_m3),
        over_ground=as_float(node.cost_over_ground),
        margin_pct=as_float(node.margin_per_node_pct_central),
    )


def same(a: Outcome, b: Outcome) -> bool:
    """Whether two calculations of one launch agree to a part in ten thousand."""
    return all(
        math.isclose(getattr(a, k), getattr(b, k), rel_tol=1e-4)
        for k in Outcome.__dataclass_fields__
    )


@pytest.fixture(scope="module")
def to_2040() -> SpaceModelOutput:
    """The default, run on to 2040."""
    base = ValuationConfig()
    return run_valuation(
        base.model_copy(update={"metadata": base.metadata.model_copy(update={"horizon_years": 14})})
    )


def test_every_launch_year_is_one_machine_that_keeps_a_third_or_more(
    to_2040: SpaceModelOutput,
) -> None:
    """Dearer than the ground, a node keeps exactly a third; cheaper, more. Never less."""
    check = check_one_satellite(to_2040)
    assert (check.pass_check, check.severity) == (True, Severity.CRITICAL)
    dearer = cheaper = 0
    for node in to_2040.physical.years.values():
        over, kept = as_float(node.cost_over_ground), as_float(node.margin_per_node_pct_central)
        if over >= 1.0:
            assert kept == pytest.approx(THIRD)
            dearer += 1
        else:
            assert kept > THIRD
            cheaper += 1
    assert dearer and cheaper


def test_the_engine_and_the_hand_calculation_agree() -> None:
    """72 GPU packages, 1.006 times the ground, a third kept."""
    engine, hand = by_the_model(Facts()), by_hand(Facts())
    assert same(engine, hand), (engine, hand)
    assert engine.gpu_packages == 72
    assert engine.over_ground == pytest.approx(1.0056, abs=1e-4)


SIZES = {"gpu_packages", "solar_t", "solar_musd", "room_m3", "over_ground"}


@pytest.mark.parametrize(
    ("moved", "moves"),
    [
        (Facts(fade=0.07), SIZES),
        (Facts(fade=0.03), SIZES),
        (Facts(w_per_m2=220.0), SIZES),
        (Facts(load=0.70), SIZES),
        (Facts(surface_c=55.0), SIZES),
        (Facts(bus_t=3.5), SIZES),
        (Facts(shadow=0.10), {"over_ground"}),
        (Facts(flying=1.5), {"over_ground"}),
    ],
)
def test_moving_one_fact_moves_everything_that_hangs_on_it(moved: Facts, moves: set[str]) -> None:
    """Weight, cost, room and price follow the one size. The margin moves only under the ground."""
    before, after = by_the_model(Facts()), by_the_model(moved)
    margin = {"margin_pct"} if after.over_ground < 1.0 else set()
    changed = {
        k
        for k in Outcome.__dataclass_fields__
        if not math.isclose(getattr(before, k), getattr(after, k), rel_tol=1e-9)
    }
    assert changed == moves | margin
    assert same(after, by_hand(moved)), (after, by_hand(moved))


def test_the_investors_values_stay_on_the_wings_they_were_set_on() -> None:
    """5 kg and $3,000 were set on AI-1's 4.25 m2: a panel 17% bigger weighs and costs 17% more."""
    craft = ValuationConfig().build_spacecraft()
    bigger = craft.solar_m2_per_kw / 4.25
    assert bigger == pytest.approx(1.1704, abs=1e-4)
    assert craft.solar_t_per_kw == pytest.approx(0.005 * bigger)
    assert craft.solar_musd_per_kw == pytest.approx(0.003 * bigger)


def test_the_radiator_is_ai_1s_own_by_the_heat_it_sheds() -> None:
    """110 m2 for 120 kW of compute, reached from 70 C and nothing else."""
    craft = ValuationConfig().build_spacecraft()
    assert craft.radiator_m2_per_kw / craft.utilization == pytest.approx(110.0 / 120.0, rel=2e-4)


def test_a_panel_that_dies_in_service_cannot_be_described() -> None:
    with pytest.raises(ValueError, match="dead before its 5 years in service are up"):
        Spacecraft(SpacecraftConfig(solar_fade_per_year=0.25), 0.85, 5)


def _scaled(cell: ProvenanceCell, factor: float) -> ProvenanceCell:
    return cell.model_copy(update={"value": as_float(cell) * factor})


def _planted(node: PhysicalYear, fault: str) -> PhysicalYear:
    """The node with one fault put into its published numbers."""
    mass, cost = node.mass_breakdown, node.cost_breakdown
    light = mass.model_copy(update={"solar": _scaled(mass.solar, 0.85)})
    lighter_t = as_float(node.mass_per_node_t) - 0.15 * as_float(mass.solar)
    faults: dict[str, dict[str, object]] = {
        "short of power on its last day": {
            "power_over_draw_last_day": _scaled(node.power_over_draw_last_day, 0.80)
        },
        "a panel lighter than the one paid for": {"mass_breakdown": light},
        "the same light panel, hidden in the node's own weight": {
            "mass_breakdown": light,
            "mass_per_node_t": _scaled(
                node.mass_per_node_t, lighter_t / as_float(node.mass_per_node_t)
            ),
        },
        "a panel cheaper than the one weighed": {
            "cost_breakdown": cost.model_copy(update={"solar": _scaled(cost.solar, 0.85)})
        },
        "a radiator that sheds half the heat it weighs for": {
            "radiator_area_per_pkg_m2": _scaled(node.radiator_area_per_pkg_m2, 0.5)
        },
        "one radiator, too small for its heat": {
            "radiator_area_per_pkg_m2": _scaled(node.radiator_area_per_pkg_m2, 1 / 1.068),
            "mass_breakdown": mass.model_copy(
                update={"radiator": _scaled(mass.radiator, 1 / 1.068)}
            ),
            "cost_breakdown": cost.model_copy(
                update={"radiator": _scaled(cost.radiator, 1 / 1.068)}
            ),
        },
        "a radiator left out of the rocket": {
            "volume_per_node_m3": _scaled(node.volume_per_node_m3, 0.64)
        },
        "hours it does not work": {"hours_worked_pct": _scaled(node.hours_worked_pct, 1.03)},
        "a cost no line shows": {
            "cost_breakdown": cost.model_copy(update={"node_total": _scaled(cost.node_total, 1.02)})
        },
        "a year's cost without the launch": {
            "cost_annual_per_node_musd": _scaled(node.cost_annual_per_node_musd, 0.825)
        },
    }
    return node.model_copy(update=faults[fault])


@pytest.mark.parametrize(
    ("fault", "said"),
    [
        ("short of power on its last day", "on its last day the panel gives 80%"),
        ("a panel lighter than the one paid for", "more than one panel"),
        ("the same light panel, hidden in the node's own weight", "more than one panel"),
        ("a panel cheaper than the one weighed", "more than one panel"),
        ("a radiator that sheds half the heat it weighs for", "more than one radiator"),
        ("one radiator, too small for its heat", "shedding the heat 0.78"),
        ("a radiator left out of the rocket", "the wings and bus fold to 57.7 m3"),
        ("hours it does not work", "this satellite works 95.7%"),
        ("a cost no line shows", "the parts come to 65.216 $M"),
        ("a year's cost without the launch", "the parts come to 13.043 $M a year"),
    ],
)
def test_each_planted_fault_is_caught_and_stops_the_file(
    fault: str, said: str, default_output: SpaceModelOutput
) -> None:
    """Every fault is named, and the check it trips is one a promotion refuses."""
    node = _planted(default_output.physical.years["2036"], fault)
    assert any(said in found for found in problems(default_output, node)), problems(
        default_output, node
    )
    years = {**default_output.physical.years, "2036": node}
    broken = default_output.model_copy(
        update={"physical": default_output.physical.model_copy(update={"years": years})}
    )
    check = check_one_satellite(broken)
    assert not check.pass_check
    assert check.severity is Severity.CRITICAL
    assert "FY2036" in check.computed
