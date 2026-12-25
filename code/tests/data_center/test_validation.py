"""Tests for the engine-computed validation rules (V1..V10, V12..V18).

Two test families per rule:

1. **Passing case**: the default-scenario engine output trips no rule but V3,
   which warns on its thin first years.
2. **Tripping case**: a copy-mutated space artifact triggers the rule.

Also locks the aggregator contract: :func:`compute_validation` returns
exactly 17 checks in declaration order. (V11, the legacy scalar-R guard, is
retired: the config layer's ``extra="forbid"`` rejects that field at load, so
the rule could never fire.)

Rules must not flip on the service life or the horizon alone: V16 follows
the configured service life, V9 bands the life-independent node total, and
V6 reads the anchor year, so the shipped 3-year and 7-year scenarios and a
14-year horizon pass them.

**Cycle-2 re-pathing (V1-V10).** The cycle-1 V-rules are re-pointed at
the cycle-2 output structure (``physical.years`` / ``business.years`` /
``inputs.config.generations``). V5 (was ``monotonic_compute_share``) and V10 (was
``decisions_populated``) lost their cycle-1 subject when the cycle-2 schema
dropped the ``compute_share`` and ``decisions`` blocks, so they are
re-targeted: V5 to PF/kW monotonicity, V10 to the data-dictionary block.

**Cycle-2 new rules (V12-V17).** Six cross-check rules: V12 operator/R
consistency, V13 provenance formula keys, V14 cadence monotonicity, V15
volume fits horizon, V16 fleet-cliff consistency, V17
radiator-dial-matches-architecture (strategy § 5.1).

The tripping fixtures use Pydantic's ``model_copy(update=...)`` to build a
ProvenanceCell with an out-of-band value and re-key the per-year map,
exactly the kind of bad state the V-rules are designed to catch.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from common.input_manifest import InputCell, InputPath
from common.meta import Severity, ValidationSeverity
from common.provenance import ProvenanceCell, as_int
from data_center.config import (
    RadiatorArchitecture,
    config_from_dict,
    load_config,
)
from data_center.constants import PACKAGE_FIT_TOLERANCE
from data_center.engine import compute_mass_util, compute_n_packages, run_valuation
from data_center.output import PhysicalYear, SpaceModelOutput
from data_center.validation import (
    B2B_R_CENTRAL_FLOOR,
    MASS_UTIL_FIT_SLACK_PCT,
    MASS_UTIL_MAX_PCT,
    MASS_UTIL_MIN_PCT,
    PF_PER_KW_MAX,
    PF_PER_KW_MIN,
    RADIATOR_T_PER_KW_CO_MOUNTED_MIN,
    USD_PER_PKG_MAX,
    build_validation_results,
    check_cadence_monotonicity,
    check_data_dictionary_populated,
    check_every_number_is_finite,
    check_fleet_cliff_consistency,
    check_gpu_count_positive,
    check_launch_cost_non_increasing,
    check_mass_utilization_in_band,
    check_monotonic_pf_per_kw,
    check_no_trillion_dollar_pkg,
    check_node_total_in_band,
    check_operator_r_consistency,
    check_pf_per_kw_in_band,
    check_positive_margin_floor,
    check_provenance_formula_keys,
    check_radiator_dial_arch_consistency,
    check_revenue_above_cost_per_node,
    check_volume_fits_horizon,
    compute_validation,
)

# ---------------------------------------------------------------------------
# Shared fixtures + mutation helper
# ---------------------------------------------------------------------------


# The default window (base year 2026, ten-year horizon) anchors at FY2036.
_DEFAULT_ANCHOR_FY = "2036"

# ``default_output`` (every rule passes on it) is the session's default run,
# shared from ``conftest.py``.


def _mutate_node_total(output: SpaceModelOutput, fy: str, value: float) -> SpaceModelOutput:
    """Return a new output with one year's ``cost_breakdown.node_total`` replaced."""
    py = output.physical.years[fy]
    breakdown = py.cost_breakdown
    new_breakdown = breakdown.model_copy(
        update={"node_total": _set_cell(breakdown.node_total, value)}
    )
    new_years = dict(output.physical.years)
    new_years[fy] = py.model_copy(update={"cost_breakdown": new_breakdown})
    new_physical = output.physical.model_copy(update={"years": new_years})
    return output.model_copy(update={"physical": new_physical})


def _set_cell(cell: ProvenanceCell, value: float | int | str) -> ProvenanceCell:
    """Return a copy of ``cell`` with its ``value`` replaced."""
    return cell.model_copy(update={"value": value})


def _mutate_physical(
    output: SpaceModelOutput, fy: str, field: str, value: float | int | str
) -> SpaceModelOutput:
    """Return a new output with one physical-year cell's value replaced."""
    py = output.physical.years[fy]
    new_py = py.model_copy(update={field: _set_cell(getattr(py, field), value)})
    new_years = dict(output.physical.years)
    new_years[fy] = new_py
    new_physical = output.physical.model_copy(update={"years": new_years})
    return output.model_copy(update={"physical": new_physical})


def _mutate_business(
    output: SpaceModelOutput, fy: str, field: str, value: float | int | str
) -> SpaceModelOutput:
    """Return a new output with one business-year cell's value replaced."""
    by = output.business.years[fy]
    new_by = by.model_copy(update={field: _set_cell(getattr(by, field), value)})
    new_years = dict(output.business.years)
    new_years[fy] = new_by
    new_business = output.business.model_copy(update={"years": new_years})
    return output.model_copy(update={"business": new_business})


def _last_fy(output: SpaceModelOutput) -> str:
    """The latest fiscal year (JSON-string key) of the physical block."""
    return max(output.physical.years, key=int)


def _mutate_gospel(output: SpaceModelOutput, key: str, value: float | int) -> SpaceModelOutput:
    """Return a new output with one ``inputs.config.physical`` cell set or added."""
    path = InputPath(f"inputs.config.physical.{key}")
    if hasattr(output.inputs.config.physical, key):
        current = getattr(output.inputs.config.physical, key)
        assert isinstance(current, InputCell)
        new_cell = current.model_copy(update={"value": value})
        new_physical = output.inputs.config.physical.model_copy(update={key: new_cell})
        new_config = output.inputs.config.model_copy(update={"physical": new_physical})
    else:
        template = output.inputs.config.physical.mass_envelope_t
        new_cell = template.model_copy(update={"path": str(path), "label": key, "value": value})
        new_config = output.inputs.config
    new_index = dict(output.inputs.assumption_index)
    new_index[path] = new_cell
    new_inputs = output.inputs.model_copy(
        update={"config": new_config, "assumption_index": new_index}
    )
    return output.model_copy(update={"inputs": new_inputs})


def _mutate_physical_cell_attr(
    output: SpaceModelOutput, fy: str, field: str, attr: str, value: str
) -> SpaceModelOutput:
    """Return a new output with one physical-year cell's ``attr`` replaced.

    Unlike :func:`_mutate_physical` (which replaces a cell's ``value``),
    this replaces an arbitrary ProvenanceCell attribute (used by the V13
    test to inject a bad ``formula_name``).
    """
    py = output.physical.years[fy]
    cell = getattr(py, field)
    new_cell = cell.model_copy(update={attr: value})
    new_py = py.model_copy(update={field: new_cell})
    new_years = dict(output.physical.years)
    new_years[fy] = new_py
    new_physical = output.physical.model_copy(update={"years": new_years})
    return output.model_copy(update={"physical": new_physical})


# ---------------------------------------------------------------------------
# compute_validation: the aggregator
# ---------------------------------------------------------------------------


def test_compute_validation_returns_exactly_seventeen_checks(
    default_output: SpaceModelOutput,
) -> None:
    """The aggregator emits 17 checks (V1..V10 and V12..V18; V11 retired)."""
    assert len(compute_validation(default_output)) == 17


def test_compute_validation_default_scenario_warns_only_on_its_first_margins(
    default_output: SpaceModelOutput,
) -> None:
    """Every wired rule passes on the default scenario but the margin floor, a warning."""
    failing = [c for c in compute_validation(default_output) if not c.pass_check]
    assert [(c.name, c.severity) for c in failing] == [("positive_margin_floor", Severity.MINOR)]


def test_compute_validation_preserves_declaration_order(
    default_output: SpaceModelOutput,
) -> None:
    """Aggregator output order is the V1..V10, V12..V18 declaration order."""
    checks = compute_validation(default_output)
    expected = [
        "mass_utilization_in_band",
        "no_trillion_dollar_pkg",
        "positive_margin_floor",
        "gpu_count_positive",
        "monotonic_pf_per_kw",
        "pf_per_kw_in_band",
        "launch_cost_non_increasing",
        "revenue_above_cost_per_node",
        "node_total_in_band",
        "data_dictionary_populated",
        "operator_r_consistency",
        "provenance_formula_keys",
        "cadence_monotonicity",
        "volume_fits_horizon",
        "fleet_cliff_consistency",
        "radiator_dial_matches_architecture",
        "every_number_is_finite",
    ]
    assert [c.name for c in checks] == expected


def test_severity_classifications(default_output: SpaceModelOutput) -> None:
    """Each rule's severity matches its tier."""
    by_name = {c.name: c for c in compute_validation(default_output)}
    assert by_name["mass_utilization_in_band"].severity == Severity.CRITICAL
    assert by_name["no_trillion_dollar_pkg"].severity == Severity.CRITICAL
    assert by_name["positive_margin_floor"].severity == Severity.MINOR
    assert by_name["gpu_count_positive"].severity == Severity.CRITICAL
    assert by_name["monotonic_pf_per_kw"].severity == Severity.MAJOR
    assert by_name["pf_per_kw_in_band"].severity == Severity.MAJOR
    assert by_name["launch_cost_non_increasing"].severity == Severity.MINOR
    assert by_name["revenue_above_cost_per_node"].severity == Severity.CRITICAL
    assert by_name["node_total_in_band"].severity == Severity.MAJOR
    assert by_name["data_dictionary_populated"].severity == Severity.MAJOR
    # V12-V17: all MAJOR (cycle-2 consistency / cross-check rules).
    assert by_name["operator_r_consistency"].severity == Severity.MAJOR
    assert by_name["provenance_formula_keys"].severity == Severity.MAJOR
    assert by_name["cadence_monotonicity"].severity == Severity.MAJOR
    assert by_name["volume_fits_horizon"].severity == Severity.MAJOR
    assert by_name["fleet_cliff_consistency"].severity == Severity.MAJOR
    assert by_name["radiator_dial_matches_architecture"].severity == Severity.MAJOR
    assert by_name["every_number_is_finite"].severity == Severity.CRITICAL


# ---------------------------------------------------------------------------
# V1: mass_utilization_in_band
# ---------------------------------------------------------------------------


def test_v1_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default-scenario mass utilisation is tight in every year."""
    check = check_mass_utilization_in_band(default_output)
    assert check.pass_check
    assert check.severity == Severity.CRITICAL


def test_v1_trips_when_mass_util_below_floor(default_output: SpaceModelOutput) -> None:
    """A year with mass_utilization_pct = 50 trips V1."""
    mutated = _mutate_physical(default_output, "2029", "mass_utilization_pct", 50.0)
    assert not check_mass_utilization_in_band(mutated).pass_check


@pytest.mark.parametrize(
    ("node_mass_fixed_t", "pkg_mass_t", "n_expected", "short_fraction"),
    [
        (2.5, 5.0, 2, 0.5),
        (2.5, 10.0, 1, 0.5),
        (2.0, 0.075, 140, 0.9),
        (0.0, 12.0, 1, 0.999),
    ],
    ids=["5t_pkg_half_tol_short", "10t_pkg_half_tol_short", "vr200_exact_class", "zero_fixed_edge"],
)
def test_v1_passes_every_fit_the_packer_accepts(
    default_output: SpaceModelOutput,
    node_mass_fixed_t: float,
    pkg_mass_t: float,
    n_expected: int,
    short_fraction: float,
) -> None:
    """Objective: V1's upper slack covers every fit the packing tolerance accepts.

    The packer keeps a package the budget misses by less than
    ``PACKAGE_FIT_TOLERANCE`` of a package, so the node can overshoot the
    envelope slightly (a 5 t package 5e-10 packages short reads about
    100.00000002%). Expected: at ``short_fraction`` of the tolerance short,
    the packer keeps ``n_expected`` packages and V1 passes the resulting
    utilization; a utilization past the derived slack still fails V1.
    """
    budget_t = n_expected * pkg_mass_t - short_fraction * PACKAGE_FIT_TOLERANCE * pkg_mass_t
    envelope_t = node_mass_fixed_t + budget_t
    n_cell = compute_n_packages(
        budget_t, pkg_mass_t, mass_budget_uses=["a"], mass_per_pkg_uses=["b"]
    )
    assert n_cell.value == n_expected
    node_t = node_mass_fixed_t + n_expected * pkg_mass_t
    util_cell = compute_mass_util(node_t, envelope_t, node_mass_path="a", mass_envelope_path="b")
    util_pct = float(str(util_cell.value))
    assert util_pct > MASS_UTIL_MAX_PCT
    accepted = _mutate_physical(default_output, "2030", "mass_utilization_pct", util_pct)
    assert check_mass_utilization_in_band(accepted).pass_check
    overweight = _mutate_physical(
        default_output,
        "2030",
        "mass_utilization_pct",
        MASS_UTIL_MAX_PCT + 2.0 * MASS_UTIL_FIT_SLACK_PCT,
    )
    assert not check_mass_utilization_in_band(overweight).pass_check


def test_v1_trips_when_mass_util_above_ceiling(default_output: SpaceModelOutput) -> None:
    """A year with mass_utilization_pct = 105 trips V1."""
    mutated = _mutate_physical(default_output, "2026", "mass_utilization_pct", 105.0)
    assert not check_mass_utilization_in_band(mutated).pass_check


def test_v1_band_constants() -> None:
    """V1 band is [85, 100] percent."""
    assert MASS_UTIL_MIN_PCT == 85.0
    assert MASS_UTIL_MAX_PCT == 100.0


# ---------------------------------------------------------------------------
# V2: no_trillion_dollar_pkg
# ---------------------------------------------------------------------------


def test_v2_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Every generation's $/pkg is well under the V2 ceiling."""
    check = check_no_trillion_dollar_pkg(default_output)
    assert check.pass_check
    assert check.severity == Severity.CRITICAL


def test_v2_trips_when_usd_per_pkg_above_ceiling() -> None:
    """A scenario with usd_per_pkg = 10_000_000 trips V2."""
    cfg = config_from_dict(
        {
            "generations": [
                {
                    "name": "MoonPriceGen",
                    "year_available": 2026.0,
                    "usd_per_pkg": 10_000_000,
                    "kw_per_pkg": 2.0,
                    "kg_per_pkg": 18.0,
                    "pf_per_pkg": 15.0,
                    "die_count": 2,
                    "source": {
                        "doc_path": "tests/test_validation.py",
                        "sourcing": "estimate",
                    },
                }
            ]
        }
    )
    check = check_no_trillion_dollar_pkg(run_valuation(cfg))
    assert not check.pass_check
    assert "MoonPriceGen" in check.computed


def test_v2_usd_per_pkg_max_constant() -> None:
    """V2 ceiling is $5M / pkg."""
    assert USD_PER_PKG_MAX == 5_000_000


# ---------------------------------------------------------------------------
# V3: positive_margin_floor
# ---------------------------------------------------------------------------


def test_v3_warns_on_the_defaults_thin_first_years(default_output: SpaceModelOutput) -> None:
    """The default's margin is under the 25% floor on its first ten nodes, and over it after."""
    check = check_positive_margin_floor(default_output)
    assert check.computed == "failed years: ['2027', '2028', '2029']"
    assert check.severity == Severity.MINOR


def test_v3_trips_when_margin_negative(default_output: SpaceModelOutput) -> None:
    """An active year below the margin floor trips V3."""
    mutated = _mutate_business(default_output, "2030", "margin_central_pct", 24.0)
    assert not check_positive_margin_floor(mutated).pass_check


# ---------------------------------------------------------------------------
# V4: gpu_count_positive
# ---------------------------------------------------------------------------


def test_v4_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default scenario fits many packages every year."""
    check = check_gpu_count_positive(default_output)
    assert check.pass_check
    assert check.severity == Severity.CRITICAL


def test_v4_trips_when_no_packages_fit() -> None:
    """An absurd mass envelope floors N to 0 every year and trips V4."""
    cfg = config_from_dict({"gospel": {"mass_envelope_t": 2.55, "node_mass_fixed_t": 2.5}})
    assert not check_gpu_count_positive(run_valuation(cfg)).pass_check


# ---------------------------------------------------------------------------
# V5: monotonic_pf_per_kw (re-targeted from compute_share)
# ---------------------------------------------------------------------------


def test_v5_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """PF/kW is near-monotonic up on the default trajectory."""
    check = check_monotonic_pf_per_kw(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v5_trips_when_pf_per_kw_drops_sharply(default_output: SpaceModelOutput) -> None:
    """A sharp PF/kW drop year-over-year trips V5."""
    # Drop the last year's PF/kW well below the prior year's.
    mutated = _mutate_physical(default_output, _last_fy(default_output), "pf_per_kw", 1.0)
    assert not check_monotonic_pf_per_kw(mutated).pass_check


# ---------------------------------------------------------------------------
# V6: pf_per_kw_in_band
# ---------------------------------------------------------------------------


def test_v6_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default anchor-year (FY2036) PF/kW lies inside [20, 80]."""
    check = check_pf_per_kw_in_band(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR
    assert check.computed.startswith(f"FY{_DEFAULT_ANCHOR_FY} ")


def test_v6_trips_when_anchor_year_pf_per_kw_below_band(
    default_output: SpaceModelOutput,
) -> None:
    """An anchor-year PF/kW = 10 trips V6 (below the 20-floor)."""
    mutated = _mutate_physical(default_output, _DEFAULT_ANCHOR_FY, "pf_per_kw", 10.0)
    assert not check_pf_per_kw_in_band(mutated).pass_check


def test_v6_trips_when_anchor_year_pf_per_kw_above_band(
    default_output: SpaceModelOutput,
) -> None:
    """An anchor-year PF/kW = 200 trips V6 (above the 80-ceiling)."""
    mutated = _mutate_physical(default_output, _DEFAULT_ANCHOR_FY, "pf_per_kw", 200.0)
    assert not check_pf_per_kw_in_band(mutated).pass_check


def test_v6_reads_the_anchor_year_not_the_last_window_year() -> None:
    """Objective: a longer horizon does not move the year V6 judges.

    A 14-year default-dial run reaches FY2040, where default slopes put
    PF/kW far above 80. Expected: V6 still reads FY2036 (the year-10
    anchor) and passes, the verdict of the ten-year default.
    """
    output = run_valuation(config_from_dict({"metadata": {"base_year": 2026, "horizon_years": 14}}))
    last_fy = _last_fy(output)
    assert last_fy == "2040"
    assert float(str(output.physical.years[last_fy].pf_per_kw.value)) > PF_PER_KW_MAX
    check = check_pf_per_kw_in_band(output)
    assert check.pass_check
    assert check.computed.startswith("FY2036 ")


def test_v6_band_constants() -> None:
    """V6 band is [20, 80] PFLOPS/kW."""
    assert PF_PER_KW_MIN == 20.0
    assert PF_PER_KW_MAX == 80.0


# ---------------------------------------------------------------------------
# V7: launch_cost_non_increasing
# ---------------------------------------------------------------------------


def test_v7_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default scenario's launch cost ramps down monotonically."""
    check = check_launch_cost_non_increasing(default_output)
    assert check.pass_check
    assert check.severity == Severity.MINOR


def test_v7_trips_when_launch_cost_jumps_up(default_output: SpaceModelOutput) -> None:
    """A year-on-year jump up in launch cost trips V7."""
    # Drop an early year's launch cost low so the next transition is a jump up.
    mutated = _mutate_business(default_output, "2029", "launch_cost_this_year_musd", 1.0)
    assert not check_launch_cost_non_increasing(mutated).pass_check


# ---------------------------------------------------------------------------
# V8: revenue_above_cost_per_node (re-pathed from per-pkg)
# ---------------------------------------------------------------------------


def test_v8_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default R band > 1 → per-node central revenue > annual cost every year."""
    check = check_revenue_above_cost_per_node(default_output)
    assert check.pass_check
    assert check.severity == Severity.CRITICAL


def test_v8_trips_when_revenue_below_cost(default_output: SpaceModelOutput) -> None:
    """A year whose central revenue falls below its annual cost trips V8."""
    mutated = _mutate_physical(default_output, "2031", "revenue_annual_per_node_musd_central", 0.1)
    assert not check_revenue_above_cost_per_node(mutated).pass_check


# ---------------------------------------------------------------------------
# V9: node_total_in_band (the life-independent per-node total)
# ---------------------------------------------------------------------------


def test_v9_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default-scenario per-node total build + launch cost sits in [40, 200] every year."""
    check = check_node_total_in_band(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v9_trips_when_node_total_too_high(default_output: SpaceModelOutput) -> None:
    """A per-node total of $500M trips V9."""
    mutated = _mutate_node_total(default_output, "2028", 500.0)
    assert not check_node_total_in_band(mutated).pass_check


def test_v9_trips_when_node_total_too_low(default_output: SpaceModelOutput) -> None:
    """A per-node total of $10M trips V9 (below floor)."""
    mutated = _mutate_node_total(default_output, "2028", 10.0)
    assert not check_node_total_in_band(mutated).pass_check


@pytest.mark.parametrize("service_life_years", [1, 3, 7, 20])
def test_v9_verdict_does_not_depend_on_service_life(service_life_years: int) -> None:
    """Objective: the service-life dial alone cannot flip V9.

    The annualized cost moves with the life (1 year multiplies it by five,
    20 years divides it by four) but the node total does not. Expected: V9
    passes at every life from 1 to 20 years on otherwise-default dials.
    """
    cfg = config_from_dict({"fleet": {"service_life_years": service_life_years}})
    assert check_node_total_in_band(run_valuation(cfg)).pass_check


# ---------------------------------------------------------------------------
# V10: data_dictionary_populated (re-targeted from decisions_populated)
# ---------------------------------------------------------------------------


def test_v10_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """The engine populates a substantial data dictionary."""
    check = check_data_dictionary_populated(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v10_trips_when_data_dictionary_empty(default_output: SpaceModelOutput) -> None:
    """An empty data dictionary trips V10."""
    empty_meta = default_output.meta.model_copy(update={"data_dictionary": {}})
    mutated = default_output.model_copy(update={"meta": empty_meta})
    assert not check_data_dictionary_populated(mutated).pass_check


# ---------------------------------------------------------------------------
# V12: operator_r_consistency
# ---------------------------------------------------------------------------


def test_v12_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """The default B2B run starts central R at 1.50, above the 1.40 floor."""
    check = check_operator_r_consistency(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v12_trips_when_b2b_central_r_below_floor() -> None:
    """A B2B scenario whose central R starts below 1.40 trips V12."""
    cfg = config_from_dict(
        {
            "metadata": {"base_year": 2026, "horizon_years": 10},
            "r_band": {
                "central": [
                    {"fy": 2026, "r": 1.25},
                    {"fy": 2036, "r": 1.20},
                ]
            },
        }
    )
    check = check_operator_r_consistency(run_valuation(cfg))
    assert not check.pass_check
    assert "1.25" in check.computed


def test_v12_passes_when_b2b_central_r_exactly_at_floor() -> None:
    """A B2B scenario whose central R starts exactly at 1.40 passes V12."""
    cfg = config_from_dict(
        {
            "metadata": {"base_year": 2026, "horizon_years": 10},
            "r_band": {
                "central": [
                    {"fy": 2026, "r": B2B_R_CENTRAL_FLOOR},
                    {"fy": 2036, "r": 1.40},
                ]
            },
        }
    )
    assert check_operator_r_consistency(run_valuation(cfg)).pass_check


# ---------------------------------------------------------------------------
# V13: provenance_formula_keys
# ---------------------------------------------------------------------------


def test_v13_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Every ProvenanceCell in the default output references a known formula."""
    check = check_provenance_formula_keys(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v13_trips_on_unknown_formula_name(default_output: SpaceModelOutput) -> None:
    """A cell whose formula_name is absent from FORMULAS trips V13."""
    mutated = _mutate_physical_cell_attr(
        default_output, "2030", "kw_per_node", "formula_name", "totally_made_up_formula"
    )
    check = check_provenance_formula_keys(mutated)
    assert not check.pass_check
    assert "totally_made_up_formula" in check.computed


def test_v13_counts_every_cell(default_output: SpaceModelOutput) -> None:
    """V13's computed string reports the number of cells walked."""
    check = check_provenance_formula_keys(default_output)
    # 11 years x (26 physical + 21 business) cells = 517; physical has 20
    # standalone per-node cells and the 6-cell cost_breakdown.
    assert "517 cells" in check.computed


# ---------------------------------------------------------------------------
# V14: cadence_monotonicity
# ---------------------------------------------------------------------------


def test_v14_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default-scenario launches ramp up monotonically within the ceiling."""
    check = check_cadence_monotonicity(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v14_trips_when_launches_dip(default_output: SpaceModelOutput) -> None:
    """A year-over-year dip in launches trips V14."""
    # Force an early year's launches high so the next transition is a drop.
    mutated = _mutate_business(default_output, "2027", "launches", 999.0)
    assert not check_cadence_monotonicity(mutated).pass_check


def test_v14_trips_when_launches_are_fractional(default_output: SpaceModelOutput) -> None:
    """A fractional launch count means a raw cadence rate leaked into output."""
    mutated = _mutate_business(default_output, "2027", "launches", 2.5)
    check = check_cadence_monotonicity(mutated)
    assert not check.pass_check
    assert "fractional" in check.computed


def test_v14_trips_when_nodes_do_not_match_launches(default_output: SpaceModelOutput) -> None:
    """One launch deploys one node in this model; the public counts must match."""
    mutated = _mutate_business(default_output, "2027", "nodes_deployed_this_year", 3)
    check = check_cadence_monotonicity(mutated)
    assert not check.pass_check
    assert "mismatches" in check.computed


def test_v14_trips_when_launches_exceed_ceiling(
    default_output: SpaceModelOutput,
) -> None:
    """A year whose launches exceed the cadence ceiling trips V14."""
    # The last year is the cadence peak; pushing it past the 150 ceiling
    # keeps the series non-decreasing but busts the ceiling clause.
    mutated = _mutate_business(default_output, _last_fy(default_output), "launches", 5000.0)
    assert not check_cadence_monotonicity(mutated).pass_check


def test_a_fractional_launch_count_is_a_v14_failure_not_a_crash(
    default_output: SpaceModelOutput,
) -> None:
    """Objective: V14 alone owns launch-count integrality; nothing else raises on it.

    The trigger: a hand-edited artifact with fractional launch and node counts
    made the strict integer reads in V16 and the model invariants raise
    ``TypeError``, aborting the whole validation. Expected: all 17 rules and
    the invariants still run; V14 fails naming the fractional years, V16
    reports the resulting cliff-sum mismatch, and the anchor-year invariant
    fails on the fractional FY2036 launch count.
    """
    mutated = _mutate_business(default_output, "2027", "launches", 2.5)
    mutated = _mutate_business(mutated, "2036", "launches", 89.5)
    mutated = _mutate_business(mutated, "2033", "nodes_deployed_this_year", 30.5)

    checks = {check.name: check for check in compute_validation(mutated)}
    assert len(checks) == 17
    cadence = checks["cadence_monotonicity"]
    assert not cadence.pass_check
    assert "fractional launches at FY2027=2.50, FY2036=89.50" in cadence.computed
    assert "fractional nodes at FY2033=30.50" in cadence.computed
    assert not checks["fleet_cliff_consistency"].pass_check

    rules = mutated.meta.validation.model_copy(update={"rules": list(checks.values())})
    with_rules = mutated.model_copy(
        update={"meta": mutated.meta.model_copy(update={"validation": rules})}
    )
    results = {result.validation_id: result for result in build_validation_results(with_rules)}
    anchor = results["anchor_year_launches_match_year_10_dial"]
    assert anchor.severity is ValidationSeverity.FAIL
    assert anchor.observed_result == "89.5 launches in FY2036"


# ---------------------------------------------------------------------------
# V15: volume_fits_horizon
# ---------------------------------------------------------------------------


def test_v15_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Every default-scenario year's stowed node fits the fairing (<= 100%)."""
    check = check_volume_fits_horizon(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v15_trips_when_the_fairing_is_overfilled(
    default_output: SpaceModelOutput,
) -> None:
    """A year whose volume utilization exceeds 100% trips V15, whatever its label."""
    mutated = _mutate_physical(default_output, "2031", "volume_utilization_pct", 100.5)
    check = check_volume_fits_horizon(mutated)
    assert not check.pass_check
    assert "2031" in check.computed


def test_v15_reads_utilization_not_the_binding_label(default_output: SpaceModelOutput) -> None:
    """Objective: V15 judges the number, not the inferred label.

    Expected: a year exactly full (100%) passes even if labeled 'both', and
    a 'volume' label on a year that fits does not trip V15 on its own.
    """
    full = _mutate_physical(default_output, "2030", "volume_utilization_pct", 100.0)
    labeled = _mutate_physical(full, "2030", "binding_constraint", "both")
    relabeled = _mutate_physical(labeled, "2031", "binding_constraint", "volume")
    assert check_volume_fits_horizon(relabeled).pass_check


def test_v15_fails_on_the_volume_stress_fixture(scenarios_dir: Path) -> None:
    """Objective: the shipped V15 fixture still trips V15.

    ``volume_stress.yaml`` cuts the usable fairing to 5 m3 (its only
    artificial dial; the mass envelope is the default 12.5 t) against a
    stowed node of well over 5 m3. Expected: every year is labeled ``both``
    and overfills the fairing, and V15 fails naming the overfilled years.
    """
    output = run_valuation(load_config(scenarios_dir / "volume_stress.yaml"))
    assert output.inputs.config.physical.mass_envelope_t.value == 12.5
    years = output.physical.years.values()
    assert {py.binding_constraint.value for py in years} == {"both"}
    assert all(float(str(py.volume_utilization_pct.value)) > 100.0 for py in years)
    check = check_volume_fits_horizon(output)
    assert not check.pass_check
    assert "fairing overfilled" in check.computed


# ---------------------------------------------------------------------------
# V16: fleet_cliff_consistency
# ---------------------------------------------------------------------------


def test_v16_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """Default-scenario living_fleet matches the cohort-cliff sum every year."""
    check = check_fleet_cliff_consistency(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR


def test_v16_trips_when_living_fleet_inconsistent(
    default_output: SpaceModelOutput,
) -> None:
    """A living_fleet value that breaks the cliff arithmetic trips V16."""
    mutated = _mutate_business(default_output, "2032", "living_fleet", 9999)
    check = check_fleet_cliff_consistency(mutated)
    assert not check.pass_check
    assert "2032" in check.computed


@pytest.mark.parametrize(
    ("scenario", "service_life_years"),
    [("conservative.yaml", 3), ("upside_7yr.yaml", 7)],
)
def test_v16_follows_the_configured_service_life(
    scenario: str, service_life_years: int, scenarios_dir: Path
) -> None:
    """Objective: V16's cohort window is the configured service life, not 5 years.

    Expected: the shipped 3-year and 7-year scenarios pass V16 (the engine's
    living fleet is right; before the fix V16 re-derived a 5-year window and
    failed both), and the rule text states the scenario's own window.
    """
    output = run_valuation(load_config(scenarios_dir / scenario))
    assert as_int(output.inputs.config.fleet.service_life_years) == service_life_years
    check = check_fleet_cliff_consistency(output)
    assert check.pass_check, check.computed
    assert f"[Y-{service_life_years - 1}, Y]" in check.what_it_tests


# ---------------------------------------------------------------------------
# V17: radiator_dial_matches_architecture
# ---------------------------------------------------------------------------


def _force_co_mounted(output: SpaceModelOutput) -> SpaceModelOutput:
    """Return a copy with the co-mounted architecture (to exercise V17's floor)."""
    new_md = output.metadata.model_copy(
        update={"radiator_architecture": RadiatorArchitecture.SINGLE_FACE_CO_MOUNTED}
    )
    return output.model_copy(update={"metadata": new_md})


def test_v17_default_scenario_passes(default_output: SpaceModelOutput) -> None:
    """The deployed double-sided default takes V17's not-applicable pass path."""
    check = check_radiator_dial_arch_consistency(default_output)
    assert check.pass_check
    assert check.severity == Severity.MAJOR
    assert "not applicable" in check.computed


def test_v17_trips_when_radiator_dial_below_floor(
    default_output: SpaceModelOutput,
) -> None:
    """A co-mounted run with radiator_t_per_kw_post below 0.010 trips V17."""
    mutated = _force_co_mounted(_mutate_gospel(default_output, "radiator_t_per_kw_post", 0.005))
    check = check_radiator_dial_arch_consistency(mutated)
    assert not check.pass_check
    assert "0.005" in check.computed


def test_v17_passes_at_exact_floor(default_output: SpaceModelOutput) -> None:
    """Co-mounted radiator dials exactly at the 0.010 floor pass V17."""
    at_floor_post = _mutate_gospel(
        default_output, "radiator_t_per_kw_post", RADIATOR_T_PER_KW_CO_MOUNTED_MIN
    )
    at_floor_both = _mutate_gospel(
        at_floor_post, "radiator_t_per_kw_pre", RADIATOR_T_PER_KW_CO_MOUNTED_MIN
    )
    assert check_radiator_dial_arch_consistency(_force_co_mounted(at_floor_both)).pass_check


def test_v17_trips_when_only_the_pre_lift_dial_is_below_floor() -> None:
    """Objective: a co-mounted run that sets only the post dial is caught.

    The engine flies ``radiator_t_per_kw_pre`` before ``tjmax_lift_year``, so
    a co-mounted scenario that sets post = 0.012 but inherits the light
    0.00165 default pre dial packs too many packages in the early years.
    Expected: V17 fails and names the pre dial.
    """
    cfg = config_from_dict(
        {
            "metadata": {
                "base_year": 2026,
                "horizon_years": 10,
                "radiator_architecture": "single_face_co_mounted",
            },
            "gospel": {"radiator_t_per_kw_post": 0.012},
        }
    )
    check = check_radiator_dial_arch_consistency(run_valuation(cfg))
    assert not check.pass_check
    assert "radiator_t_per_kw_pre=0.00165" in check.computed


# ---------------------------------------------------------------------------
# V18: every_number_is_finite
# ---------------------------------------------------------------------------


def test_v18_trips_when_the_price_overflows() -> None:
    """A ground cost too large for the arithmetic is refused, not published as null.

    The original trigger: the fleet was priced at infinity, its margin was not a
    number, and every check passed.
    """
    output = run_valuation(
        config_from_dict({"price": {"ground": {"energy_price_usd_per_mwh": 1e308}}})
    )
    assert not check_every_number_is_finite(output).pass_check


# ---------------------------------------------------------------------------
# Aggregator on a multi-rule trip
# ---------------------------------------------------------------------------


def test_aggregator_surfaces_multiple_concurrent_failures(
    default_output: SpaceModelOutput,
) -> None:
    """Trip V1 and V9 simultaneously: both surface in the aggregated list."""
    once = _mutate_physical(default_output, "2028", "mass_utilization_pct", 10.0)
    twice = _mutate_node_total(once, "2028", 500.0)
    failing = {c.name for c in compute_validation(twice) if not c.pass_check}
    assert "mass_utilization_in_band" in failing
    assert "node_total_in_band" in failing


# ---------------------------------------------------------------------------
# Computed-message readability
# ---------------------------------------------------------------------------


def test_every_check_emits_non_empty_computed_string(
    default_output: SpaceModelOutput,
) -> None:
    """`computed` is a reader-facing string: no rule may leave it blank."""
    blanks = [c.name for c in compute_validation(default_output) if not c.computed.strip()]
    assert not blanks, f"checks with empty 'computed': {blanks}"


def test_every_check_emits_known_severity(default_output: SpaceModelOutput) -> None:
    """Severity is a known string-enum value."""
    for c in compute_validation(default_output):
        assert c.severity in {Severity.CRITICAL, Severity.MAJOR, Severity.MINOR}


def test_physical_year_has_expected_cell_fields() -> None:
    """Sanity: the V-rules read PhysicalYear cell fields that exist."""
    fields = set(PhysicalYear.model_fields.keys())
    for needed in (
        "mass_utilization_pct",
        "gpus_per_node",
        "pf_per_kw",
        "cost_annual_per_node_musd",
        "revenue_annual_per_node_musd_central",
    ):
        assert needed in fields
