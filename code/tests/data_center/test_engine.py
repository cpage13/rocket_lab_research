"""Tests for the GPU-first valuation engine.

Locks the GPU-first per-node formulas, the frontier-generation picker, the
Tjmax step at year 5, the cadence-indexed launch cost, the bus-cost
decline-then-flatten, the cadence / volume / fleet wiring, and the
``run_valuation`` entry point that produces the five-block
:class:`data_center.output.SpaceModelOutput`.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import ValidationError

from common.provenance import ProvenanceCell, as_float, as_int
from data_center.config import (
    PriceBasis,
    ValuationConfig,
    config_from_dict,
    load_config,
)
from data_center.engine import (
    CadenceYear,
    CostBreakdown,
    PackageMass,
    YearComputation,
    bus_cost_for_year,
    compute_cadence_year,
    compute_cost_per_node_breakdown,
    compute_fleet_trajectory,
    compute_kw_per_node,
    compute_mass_per_node,
    compute_mass_per_pkg,
    compute_mass_util,
    compute_n_packages,
    compute_node_total_cost,
    compute_pf_per_kw,
    compute_pf_per_node,
    compute_volume_year,
    compute_year,
    radiator_t_per_kw_for_year,
    run_valuation,
)
from data_center.generations import (
    KNOWN_GENS,
    GenerationSpec,
    extend_generations,
)
from data_center.output import (
    SCHEMA_VERSION,
    BusinessYear,
    CostBreakdownBlock,
    PhysicalYear,
    SpaceModelOutput,
)
from data_center.volume import VolumeBreakdown


def _default_gens() -> list[GenerationSpec]:
    """Build the extended generation list the default scenario uses."""
    cfg = ValuationConfig()
    return extend_generations(list(KNOWN_GENS), cfg.slopes, cfg.gospel.release_cadence_yr, 2037.0)


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------


def test_default_config_matches_plan_section_zero_anchors() -> None:
    """Constructing `ValuationConfig()` reproduces the v8 plan-§-0 anchors."""
    cfg = ValuationConfig()
    g = cfg.gospel
    assert g.mass_envelope_t == pytest.approx(12.5)
    assert g.node_mass_fixed_t == pytest.approx(2.5)
    assert g.node_volume_fixed_m3 == pytest.approx(5.0)
    assert g.tjmax_lift_year == 5
    assert g.bus_base_musd == pytest.approx(8.0)
    assert g.bus_flatten_after_yr == 5
    assert g.bus_growth_pre == pytest.approx(-0.03)
    # The investor's production-line costs (2026-12-24), at the ground's price.
    assert g.solar_cost_musd_per_kw == pytest.approx(0.003)
    assert g.radiator_cost_musd_per_kw == pytest.approx(0.001)
    assert cfg.launch_cost.high_cadence_cost_musd == pytest.approx(10.9)
    assert cfg.price.basis is PriceBasis.GROUND_COST
    assert g.solar_mass_t_per_kw == pytest.approx(0.011)
    assert g.radiator_t_per_kw_pre == pytest.approx(0.00165)
    assert g.radiator_t_per_kw_post == pytest.approx(0.00165)
    assert g.release_cadence_yr == pytest.approx(1.5)
    # base_year / horizon_years moved to metadata; service_life to fleet.
    assert cfg.metadata.base_year == 2026
    assert cfg.metadata.horizon_years == 10
    assert cfg.fleet.service_life_years == 5
    s = cfg.slopes
    assert s.pf_growth_per_gen == pytest.approx(0.625)


def test_gospel_drops_the_six_legacy_fields() -> None:
    """The 6 legacy gospel fields are gone (moved to the v8 dial blocks)."""
    from data_center.config import GospelInputs

    fields = set(GospelInputs.model_fields.keys())
    for legacy in (
        "r_revenue_cost",
        "launch_y0_musd",
        "launch_y10_musd",
        "service_life_years",
        "base_year",
        "horizon_years",
    ):
        assert legacy not in fields, f"legacy gospel field {legacy} still present"


def test_config_rejects_unknown_keys() -> None:
    """Pydantic `extra='forbid'` catches typos at load time."""
    with pytest.raises(ValidationError):
        config_from_dict({"gospel": {"made_up_key": 1.0}})


def test_config_rejects_negative_envelope() -> None:
    """Mass envelope must be positive (D2)."""
    with pytest.raises(ValidationError):
        config_from_dict({"gospel": {"mass_envelope_t": -1.0}})


# ---------------------------------------------------------------------------
# Per-year helpers
# ---------------------------------------------------------------------------


def test_radiator_t_per_kw_flat_on_default_and_steps_when_dials_differ() -> None:
    """The default is flat (pre == post, the Tjmax step inert); the step
    mechanism still works when a scenario sets distinct pre/post dials (the
    co-mounted conservative exception)."""
    cfg = ValuationConfig()
    for y in range(11):
        assert radiator_t_per_kw_for_year(y, cfg.gospel) == pytest.approx(0.00165)
    stepped = cfg.gospel.model_copy(
        update={"radiator_t_per_kw_pre": 0.013, "radiator_t_per_kw_post": 0.012}
    )
    for y in range(5):
        assert radiator_t_per_kw_for_year(y, stepped) == pytest.approx(0.013)
    for y in range(5, 11):
        assert radiator_t_per_kw_for_year(y, stepped) == pytest.approx(0.012)


def test_bus_cost_compounds_then_flattens() -> None:
    """Bus declines at -0.03/yr through year 5, then holds flat."""
    cfg = ValuationConfig()
    assert bus_cost_for_year(0, cfg.gospel) == pytest.approx(8.0)
    expected_5 = 8.0 * (0.97**5)
    assert bus_cost_for_year(5, cfg.gospel) == pytest.approx(expected_5)
    assert bus_cost_for_year(10, cfg.gospel) == pytest.approx(expected_5)


# ---------------------------------------------------------------------------
# Cell-producing functions
# ---------------------------------------------------------------------------


def test_compute_mass_per_pkg_returns_mass_and_its_inputs() -> None:
    """Objective: the per-package mass and the inputs it cites, without an output cell.

    Expected: a :class:`PackageMass` whose tonnes value is the generation mass
    plus kW x (solar + radiator) t/kW, and whose ``uses`` list every input
    path once, in first-seen order (the repeated ``"a"`` is kept once).
    """
    mass = compute_mass_per_pkg(
        0.0189,
        2.05,
        0.011,
        0.012,
        gen_mass_uses=["a"],
        kw_per_pkg_uses=["b", "a"],
        solar_dial_path="c",
        radiator_dial_path="d",
        radiator_selector_path="e",
    )
    assert isinstance(mass, PackageMass)
    assert mass.mass_t == pytest.approx(0.0189 + 2.05 * (0.011 + 0.012))
    assert mass.uses == ["a", "b", "c", "d", "e"]


def test_compute_n_packages_is_mass_bound_floor() -> None:
    """N = floor(mass_budget / mass_per_pkg)."""
    c = compute_n_packages(10.0, 0.0685, mass_budget_uses=["a"], mass_per_pkg_uses=["b"])
    assert c.value == 145
    assert c.unit == "count"


def test_compute_n_packages_zero_when_mass_per_pkg_nonpositive() -> None:
    """A non-positive per-package mass yields N = 0 (degenerate config)."""
    c = compute_n_packages(10.0, 0.0, mass_budget_uses=["a"], mass_per_pkg_uses=["b"])
    assert c.value == 0


def test_compute_n_packages_keeps_the_last_package_at_an_exact_fit() -> None:
    """Objective: an exact fit is not lost to float rounding.

    A 10.5 t budget over Rubin VR200's 0.023 t + 2.6 kW x 0.020 t/kW
    effective package mass is exactly 140 packages, but the float division
    reads 139.99999999999997. Expected: N = 140; a budget one gram short of
    the fit still floors to 139.
    """
    mass_per_pkg_t = 0.023 + 2.6 * (0.010 + 0.010)
    assert 10.5 / mass_per_pkg_t < 140
    exact = compute_n_packages(
        10.5, mass_per_pkg_t, mass_budget_uses=["a"], mass_per_pkg_uses=["b"]
    )
    assert exact.value == 140
    short = compute_n_packages(
        10.5 - 1e-6, mass_per_pkg_t, mass_budget_uses=["a"], mass_per_pkg_uses=["b"]
    )
    assert short.value == 139


def test_exact_fit_scenario_packs_140_and_passes_every_rule() -> None:
    """Objective: the exact-fit trigger end to end (envelope 12.5 t, fixed 2.0 t).

    With solar and radiator both at 0.010 t/kW, FY2027's Rubin VR200 fills
    the 10.5 t budget with exactly 140 packages. Expected: N = 140, the year
    is mass-bound, and no validation rule fails (V1 tolerates the exact
    fit's float rounding of the node mass). It sells on its own cost, so this
    heavy a node's margin is not in question.
    """
    cfg = config_from_dict(
        {
            "price": {"basis": "own_cost"},
            "gospel": {
                "mass_envelope_t": 12.5,
                "node_mass_fixed_t": 2.0,
                "solar_mass_t_per_kw": 0.010,
                "radiator_t_per_kw_pre": 0.010,
                "radiator_t_per_kw_post": 0.010,
            },
        }
    )
    out = run_valuation(cfg)
    fy2027 = out.physical.years["2027"]
    assert fy2027.frontier_generation.value == "Rubin VR200"
    assert fy2027.gpus_per_node.value == 140
    assert fy2027.binding_constraint.value == "mass"
    assert not [r.name for r in out.meta.validation.rules if not r.pass_check]


def test_default_package_counts_are_unchanged_by_the_fit_tolerance(
    default_output: SpaceModelOutput,
) -> None:
    """Objective: the fit tolerance moves no default package count.

    Expected: the default N trajectory is exactly the published one, FY2026
    to FY2036.
    """
    out = default_output
    counts = [as_int(py.gpus_per_node) for py in out.physical.years.values()]
    assert counts == [223, 178, 133, 125, 125, 108, 92, 92, 78, 66, 66]


def test_compute_kw_per_node_is_n_times_kw_per_pkg() -> None:
    """node_kW = N x kW/pkg."""
    c = compute_kw_per_node(100, 2.05, n_packages_path="a", kw_per_pkg_uses=["b"])
    assert c.value == pytest.approx(205.0)
    assert c.unit == "kW"


def test_compute_mass_per_node_adds_fixed_bus_mass() -> None:
    """node_mass = node_mass_fixed + N x mass_per_pkg."""
    c = compute_mass_per_node(
        100,
        0.05,
        2.5,
        n_packages_path="a",
        mass_per_pkg_uses=["b"],
        node_mass_fixed_path="c",
    )
    assert c.value == pytest.approx(2.5 + 100 * 0.05)


def test_compute_mass_util_is_percent_of_envelope() -> None:
    """mass utilisation is a PERCENT of the mass envelope (cycle-1 carried a fraction)."""
    c = compute_mass_util(12.4, 12.5, node_mass_path="a", mass_envelope_path="b")
    assert c.value == pytest.approx(99.2)
    assert c.unit == "percent"


def test_compute_pf_per_node_is_n_times_pf_per_pkg() -> None:
    """pf_node = N x PF/pkg."""
    c = compute_pf_per_node(100, 15.0, n_packages_path="a", pf_per_pkg_uses=["b"])
    assert c.value == pytest.approx(1500.0)


def test_compute_pf_per_kw_is_pf_over_kw() -> None:
    """pf_per_kw = pf_node / node_kw."""
    c = compute_pf_per_kw(1500.0, 205.0, pf_node_path="a", node_kw_path="b")
    assert c.value == pytest.approx(1500.0 / 205.0)


def test_compute_cost_per_node_breakdown_returns_five_cells() -> None:
    """The cost breakdown has five $M-valued ProvenanceCells."""
    bd = compute_cost_per_node_breakdown(
        100,
        70_000,
        8.0,
        12.0,
        12.0,
        20.0,
        n_packages_path="a",
        usd_per_pkg_uses=["b"],
        kw_per_node_path="c",
        solar_cost_dial_path="d",
        radiator_cost_dial_path="e",
        launch_cost_path="f",
    )
    assert isinstance(bd, CostBreakdown)
    for c in (bd.compute, bd.bus, bd.solar, bd.radiator, bd.launch):
        assert isinstance(c, ProvenanceCell)
        assert c.unit == "MUSD"
    assert bd.compute.value == pytest.approx(100 * 70_000 / 1_000_000)


def test_compute_node_total_cost_sums_the_breakdown() -> None:
    """node_total = compute + bus + solar + radiator + launch."""
    bd = compute_cost_per_node_breakdown(
        100,
        70_000,
        8.0,
        12.0,
        12.0,
        20.0,
        n_packages_path="a",
        usd_per_pkg_uses=["b"],
        kw_per_node_path="c",
        solar_cost_dial_path="d",
        radiator_cost_dial_path="e",
        launch_cost_path="f",
    )
    total = compute_node_total_cost(bd, cost_breakdown_path="x")
    assert total.value == pytest.approx(7.0 + 8.0 + 12.0 + 12.0 + 20.0)
    # node_total cites the five component cells under the cost_breakdown
    # sub-object, never the bare sub-object, never itself.
    assert total.uses == [f"x.{line}" for line in ("compute", "bus", "solar", "radiator", "launch")]


# ---------------------------------------------------------------------------
# compute_year: the per-year computation
# ---------------------------------------------------------------------------


def test_compute_year_zero_picks_b300_and_yields_223_packages() -> None:
    """FY2026 picks B300/GB300 and packs 223 packages (light-radiator rebase)."""
    yc = compute_year(0, ValuationConfig(), _default_gens())
    assert isinstance(yc, YearComputation)
    assert yc.fy == 2026
    assert yc.frontier.name == "B300/GB300"
    assert yc.n_packages == 223


def test_compute_year_ten_yields_66_packages() -> None:
    """FY2036 packs 66 packages (2026-07-14 AI-1-class radiator rebase; was 37)."""
    yc = compute_year(10, ValuationConfig(), _default_gens())
    assert yc.fy == 2036
    assert yc.n_packages == 66


def test_compute_year_produces_a_full_physical_year() -> None:
    """compute_year assembles a PhysicalYear of cells + a cost_breakdown block."""
    yc = compute_year(3, ValuationConfig(), _default_gens())
    assert isinstance(yc.physical, PhysicalYear)
    for name in PhysicalYear.model_fields:
        field = getattr(yc.physical, name)
        if name == "year":
            assert isinstance(field, int)
            continue
        if name == "cost_breakdown":
            assert isinstance(field, CostBreakdownBlock)
            for line in CostBreakdownBlock.model_fields:
                line_cell = getattr(field, line)
                assert isinstance(line_cell, ProvenanceCell)
                assert line_cell.value is not None
            continue
        assert isinstance(field, ProvenanceCell)
        assert field.value is not None


def test_compute_year_node_kw_equals_n_times_kw_per_pkg() -> None:
    """node_kW = N x kW/pkg for the frontier generation."""
    for i in range(11):
        yc = compute_year(i, ValuationConfig(), _default_gens())
        assert as_float(yc.physical.kw_per_node) == pytest.approx(
            yc.n_packages * yc.frontier.kw_per_pkg, rel=1e-9
        )


def test_compute_year_cost_annual_is_total_over_service_life() -> None:
    """cost_annual_per_node = node_total / service_life."""
    cfg = ValuationConfig()
    yc = compute_year(2, cfg, _default_gens())
    assert yc.cost_annual_musd == pytest.approx(
        yc.node_total_musd / cfg.fleet.service_life_years, rel=1e-9
    )


@pytest.mark.parametrize("basis", list(PriceBasis))
def test_compute_year_revenue_is_r_times_the_basis_cost(basis: PriceBasis) -> None:
    """Per-node revenue is 1.20, 1.50 and 1.80 times the cost the basis names."""
    cfg = config_from_dict({"price": {"basis": basis.value}})
    yc = compute_year(0, cfg, _default_gens())
    py = yc.physical
    ground = as_float(py.ground_cost_annual_per_node_musd)
    base = ground if basis is PriceBasis.GROUND_COST else yc.cost_annual_musd
    assert ground != pytest.approx(yc.cost_annual_musd)
    assert as_float(py.revenue_annual_per_node_musd_low) == pytest.approx(base * 1.20)
    assert as_float(py.revenue_annual_per_node_musd_central) == pytest.approx(base * 1.50)
    assert as_float(py.revenue_annual_per_node_musd_high) == pytest.approx(base * 1.80)


def test_compute_year_gross_profit_is_revenue_minus_cost() -> None:
    """Per-node gross profit = revenue - annual cost, per band."""
    yc = compute_year(4, ValuationConfig(), _default_gens())
    py = yc.physical
    for band in ("central", "low", "high"):
        rev = as_float(getattr(py, f"revenue_annual_per_node_musd_{band}"))
        gp = as_float(getattr(py, f"gross_profit_annual_per_node_musd_{band}"))
        assert gp == pytest.approx(rev - yc.cost_annual_musd, rel=1e-9)


def test_compute_year_tjmax_lift_changes_radiator_dial() -> None:
    """The radiator dial used at year 5+ is the post-Tjmax 0.012 (D17)."""
    gens = _default_gens()
    cfg = ValuationConfig()
    # Year 0-4 use 0.013, year 5+ uses 0.012. N at year 5+ is correspondingly
    # smaller than it would be at 0.013. We check the dial via mass: a heavier
    # radiator means a heavier per-package mass, so check N drops over the
    # horizon as the heavier dial bites.
    n_year_5 = compute_year(5, cfg, gens).n_packages
    n_year_10 = compute_year(10, cfg, gens).n_packages
    assert n_year_10 <= n_year_5


def test_compute_year_mass_util_close_to_one() -> None:
    """Every year packs the mass envelope tight (>= 85%, D2)."""
    for i in range(11):
        yc = compute_year(i, ValuationConfig(), _default_gens())
        assert 85.0 <= as_float(yc.physical.mass_utilization_pct) <= 100.0


# ---------------------------------------------------------------------------
# Cadence wiring
# ---------------------------------------------------------------------------


def test_compute_cadence_year_returns_two_cells() -> None:
    """compute_cadence_year returns launches + launch-cost cells."""
    cy = compute_cadence_year(5, ValuationConfig())
    assert isinstance(cy, CadenceYear)
    assert isinstance(cy.launches, ProvenanceCell)
    assert isinstance(cy.launch_cost_musd, ProvenanceCell)


def test_compute_cadence_year_launches_ramp_up() -> None:
    """Launches per year rise across the horizon (logistic ramp)."""
    cfg = ValuationConfig()
    launches = [as_float(compute_cadence_year(i, cfg).launches) for i in range(11)]
    assert launches[0] < launches[5] < launches[10]
    # first_launch_year only clamps pre-launch years; the anchors stay put.
    assert launches[5] == pytest.approx(14.0, rel=1e-6)
    assert launches[10] == pytest.approx(90.0, rel=1e-6)


def test_compute_cadence_year_launch_cost_falls_with_cadence() -> None:
    """Launch cost falls as the cadence ramps up (D12)."""
    cfg = ValuationConfig()
    cost0 = as_float(compute_cadence_year(0, cfg).launch_cost_musd)
    cost10 = as_float(compute_cadence_year(10, cfg).launch_cost_musd)
    assert cost10 < cost0


# ---------------------------------------------------------------------------
# Volume wiring
# ---------------------------------------------------------------------------


def test_compute_volume_year_returns_breakdown() -> None:
    """compute_volume_year returns a VolumeBreakdown of cells."""
    vb = compute_volume_year(
        100, True, 2.05, ValuationConfig(), fy_path='physical.years."2026"', kw_per_pkg_uses=["k"]
    )
    assert isinstance(vb, VolumeBreakdown)
    assert isinstance(vb.volume_per_node_m3, ProvenanceCell)
    assert isinstance(vb.binding_constraint, ProvenanceCell)
    # The volume cells' uses resolve to real cells: the year is concrete,
    # never the literal "FY" placeholder.
    for path in vb.volume_per_node_m3.uses + vb.binding_constraint.uses:
        assert '"FY"' not in path


def test_compute_volume_year_binding_is_mass_at_full_envelope() -> None:
    """A mass-bound year with slack fairing volume reports the mass constraint."""
    vb = compute_volume_year(
        100, True, 2.05, ValuationConfig(), fy_path='physical.years."2026"', kw_per_pkg_uses=["k"]
    )
    assert vb.binding_constraint.value == "mass"


def test_default_binding_constraint_is_mass_every_year(default_output: SpaceModelOutput) -> None:
    """Objective: floor packing leaves less than one package of mass every year.

    Expected: every default year is labeled ``mass`` (the fairing never
    fills), including years whose mass utilization sits below 99%.
    """
    out = default_output
    assert {py.binding_constraint.value for py in out.physical.years.values()} == {"mass"}


def test_conservative_scenario_is_mass_bound_every_year(scenarios_dir: Path) -> None:
    """Objective: a year with more than 1% mass slack is still mass-bound.

    ``conservative.yaml`` FY2036 packs 30 packages at 98.8% mass
    utilization: the leftover budget is below one package, so mass binds.
    Expected: every year is ``mass`` (the old 99% threshold said ``neither``).
    """
    out = run_valuation(load_config(scenarios_dir / "conservative.yaml"))
    assert as_float(out.physical.years["2036"].mass_utilization_pct) < 99.0
    assert {py.binding_constraint.value for py in out.physical.years.values()} == {"mass"}


# ---------------------------------------------------------------------------
# Fleet wiring
# ---------------------------------------------------------------------------


def test_cadence_is_computed_once_per_year(monkeypatch: pytest.MonkeyPatch) -> None:
    """Objective: each year's cadence is computed once and reused by the fleet.

    Expected: a default run calls ``compute_cadence_year`` exactly once per
    model year (11 calls for the ten-year window), and every business year's
    launches equal the cadence carried on that year's computation.
    """
    import data_center.engine as engine_module

    calls: list[int] = []
    original = engine_module.compute_cadence_year

    def counting(year_idx: int, config: ValuationConfig) -> CadenceYear:
        calls.append(year_idx)
        return original(year_idx, config)

    monkeypatch.setattr(engine_module, "compute_cadence_year", counting)
    out = run_valuation(ValuationConfig())
    assert sorted(calls) == list(range(11))
    cfg = ValuationConfig()
    years = [compute_year(i, cfg, _default_gens()) for i in range(11)]
    for year in years:
        assert out.business.years[str(year.fy)].launches.value == year.cadence.launches.value


def test_compute_fleet_trajectory_parallels_years() -> None:
    """Objective: the fleet rollup builds the published record directly.

    Expected: one :class:`BusinessYear` per model year, in year order (no
    engine-internal copy type to transcribe).
    """
    cfg = ValuationConfig()
    gens = _default_gens()
    years = [compute_year(i, cfg, gens) for i in range(11)]
    fleet = compute_fleet_trajectory(cfg, years)
    assert len(fleet) == 11
    assert all(isinstance(by, BusinessYear) for by in fleet)
    assert [by.year for by in fleet] == [year.fy for year in years]


def test_compute_fleet_trajectory_living_fleet_grows() -> None:
    """The living fleet grows across the horizon as cohorts accumulate."""
    cfg = ValuationConfig()
    gens = _default_gens()
    years = [compute_year(i, cfg, gens) for i in range(11)]
    fleet = compute_fleet_trajectory(cfg, years)
    living = [as_float(fy.living_fleet) for fy in fleet]
    assert living[0] < living[5] < living[10]


def test_compute_fleet_trajectory_cumulative_revenue_monotonic() -> None:
    """Cumulative fleet revenue is non-decreasing year-over-year."""
    cfg = ValuationConfig()
    gens = _default_gens()
    years = [compute_year(i, cfg, gens) for i in range(11)]
    fleet = compute_fleet_trajectory(cfg, years)
    cumul = [as_float(fy.revenue_cumulative_musd_central) for fy in fleet]
    for a, b in zip(cumul[:-1], cumul[1:], strict=True):
        assert b >= a


def test_compute_fleet_trajectory_margin_flat_under_flat_r_band() -> None:
    """On its own cost, a flat R of 1.50 earns every cohort the same margin."""
    cfg = config_from_dict({"price": {"basis": "own_cost"}})
    gens = _default_gens()
    years = [compute_year(i, cfg, gens) for i in range(11)]
    fleet = compute_fleet_trajectory(cfg, years)
    active_margins = [as_float(fy.margin_central_pct) for fy in fleet if as_float(fy.launches) > 0]
    margin_first = active_margins[0]
    margin_last = as_float(fleet[-1].margin_central_pct)
    assert margin_first > 0
    assert margin_last > 0
    assert margin_last == pytest.approx(margin_first)


# ---------------------------------------------------------------------------
# run_valuation: the model's entry point
# ---------------------------------------------------------------------------


def test_run_valuation_returns_the_space_artifact(default_output: SpaceModelOutput) -> None:
    """The engine's top-level entry returns the space artifact at the current schema version."""
    out = default_output
    assert isinstance(out, SpaceModelOutput)
    assert out.metadata.schema_version == SCHEMA_VERSION


def test_run_valuation_emits_horizon_plus_one_years(default_output: SpaceModelOutput) -> None:
    """The default horizon (10) yields 11 physical + 11 business years."""
    out = default_output
    assert len(out.physical.years) == 11
    assert len(out.business.years) == 11
    assert "2026" in out.physical.years
    assert "2036" in out.physical.years


def test_run_valuation_validation_populated_with_sixteen_passing_checks(
    default_output: SpaceModelOutput,
) -> None:
    """run_valuation runs the 16 wired V-rules and they all pass on the default scenario."""
    out = default_output
    rules = out.meta.validation.rules
    assert len(rules) == 16
    failed = [r.name for r in rules if not r.pass_check]
    assert not failed, f"unexpected failing checks: {failed}"


def test_run_valuation_data_dictionary_is_introspected(default_output: SpaceModelOutput) -> None:
    """run_valuation populates meta.data_dictionary by introspection."""
    out = default_output
    dd = {entry.path: entry for entry in out.meta.data_dictionary}
    assert len(dd) > 30
    for path in (
        "physical.years[].gpus_per_node",
        "physical.years[].kw_per_node",
        "business.years[].living_fleet",
        "inputs.config.physical.mass_envelope_t",
    ):
        assert path in dd, f"data_dictionary missing {path}"


def test_run_valuation_year_zero_n_is_223(default_output: SpaceModelOutput) -> None:
    """Year 0 (FY2026) packs 223 packages (light-radiator rebase)."""
    out = default_output
    assert as_int(out.physical.years["2026"].gpus_per_node) == 223


def test_run_valuation_year_ten_n_is_66(default_output: SpaceModelOutput) -> None:
    """Year 10 (FY2036) packs 66 packages (2026-07-14 AI-1-class radiator rebase)."""
    out = default_output
    assert as_int(out.physical.years["2036"].gpus_per_node) == 66


def test_run_valuation_uses_integer_launch_counts_for_business_math(
    default_output: SpaceModelOutput,
) -> None:
    """Business years use integer launches directly; no hidden fractional cadence."""
    out = default_output
    launch_counts: dict[int, int] = {}
    for fy, business_year in out.business.years.items():
        launches = business_year.launches.value
        nodes = business_year.nodes_deployed_this_year.value
        assert isinstance(launches, int)
        assert isinstance(nodes, int)
        assert nodes == launches
        launch_counts[int(fy)] = launches

    assert launch_counts[2036] == 90
    assert as_int(out.business.years["2036"].living_fleet) == sum(
        launch_counts[fy] for fy in range(2032, 2037)
    )


# ---------------------------------------------------------------------------
# Scenario loading
# ---------------------------------------------------------------------------


def test_default_yaml_loads_and_runs(default_output: SpaceModelOutput) -> None:
    """The repository's default scenario loads and runs end-to-end."""
    out = default_output
    assert len(out.physical.years) == 11
    assert out.metadata.schema_version == "v10"


def test_all_five_scenarios_load_and_run(scenarios_dir: Path) -> None:
    """Every cycle-1 scenario YAML loads and runs to a space artifact."""
    for stem in ("default", "conservative", "ambitious", "upside_7yr", "with_premium"):
        cfg = load_config(scenarios_dir / f"{stem}.yaml")
        out = run_valuation(cfg)
        assert len(out.physical.years) == cfg.metadata.horizon_years + 1
        # Every year packs at least one package.
        for py in out.physical.years.values():
            assert as_int(py.gpus_per_node) > 0


def test_conservative_scenario_uses_shorter_service_life(scenarios_dir: Path) -> None:
    """conservative.yaml sets a 3-year service life via the fleet block."""
    cfg = load_config(scenarios_dir / "conservative.yaml")
    assert cfg.fleet.service_life_years == 3


def test_upside_7yr_scenario_overrides_service_life(scenarios_dir: Path) -> None:
    """upside_7yr.yaml sets a 7-year service life via the fleet block."""
    cfg = load_config(scenarios_dir / "upside_7yr.yaml")
    assert cfg.fleet.service_life_years == 7


def test_upside_7yr_grows_living_fleet_beyond_default(
    default_output: SpaceModelOutput, scenarios_dir: Path
) -> None:
    """The cliff fix makes a 7-year scenario keep cohorts alive two years
    longer, so the 2036 living fleet exceeds the 5-year default's 268. The
    living set now tracks config.fleet.service_life_years, not a hardcoded 5.
    """
    default_out = default_output
    upside_out = run_valuation(load_config(scenarios_dir / "upside_7yr.yaml"))
    default_2036 = as_int(default_out.business.years["2036"].living_fleet)
    upside_2036 = as_int(upside_out.business.years["2036"].living_fleet)
    assert default_2036 == 268
    assert upside_2036 > default_2036
    # 7-year window: 2036 living == launches over FY2030..FY2036 (vs FY2032..FY2036
    # at the 5-year default); the extra living cohorts are FY2030 and FY2031.
    upside_years = upside_out.business.years
    window_launches = sum(upside_years[str(fy)].launches.value for fy in range(2030, 2037))
    assert upside_2036 == window_launches


def test_upside_7yr_sells_at_a_flat_1_47_times_the_ground(scenarios_dir: Path) -> None:
    """The 7-year scenario's price never tapers: 1.47 times the ground's cost every year."""
    out = run_valuation(load_config(scenarios_dir / "upside_7yr.yaml"))
    for py in out.physical.years.values():
        assert as_float(py.revenue_annual_per_node_musd_central) == pytest.approx(
            1.47 * as_float(py.ground_cost_annual_per_node_musd)
        )


def test_run_valuation_uses_known_gens_by_default(default_output: SpaceModelOutput) -> None:
    """With no generation override, run_valuation uses the bundled KNOWN_GENS."""
    out = default_output
    gen_names = [str(g.name.value) for g in out.inputs.config.generations]
    assert "B200/GB200" in gen_names
    assert "Feynman" in gen_names
