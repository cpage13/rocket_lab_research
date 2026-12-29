"""Tests for the text report (cycle-2 Phase 6, T85).

``data_center.text_report.render_text`` walks a typed
:class:`data_center.output.SpaceModelOutput` and emits the human-readable
fixed-width report. After cycle-2 Phase 6 (T80-T84) that report has
eight sections in a fixed order: the metadata header, the
provenance-summary banner, the per-generation reference table, the
per-year system-metrics table (now carrying volume-util), the per-year
per-node economics table, the per-year fleet rollup (now carrying the
full revenue + margin band), the R-band revenue-trajectory block, and
the validation block.

These tests guard that layout:

1. every section header is present, in order;
2. the renderer is total: no exception, no ``KeyError``, no empty
   section, on the real default-scenario output;
3. the cycle-2 content lands: the provenance banner cites
   formulas, the physical table shows volume-util, the fleet table
   shows the revenue band, the R-band block shows all three
   trajectories;
4. ``render_headline`` produces the one-line ``--brief`` view.

The report is rendered from the session's default run (``default_output``
in ``conftest.py``), the real engine's output, so the tests exercise the
renderer against a genuine space artifact rather than a hand-built stub.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from data_center.config import load_config
from data_center.engine import run_valuation
from data_center.output import SpaceModelOutput
from data_center.text_report import render_headline, render_text

# The eight section headers, in render order (T80 section ordering).
_SECTION_HEADERS: tuple[str, ...] = (
    "ROCKET LAB ORBITAL DATA-CENTER VENTURE",
    "PROVENANCE SUMMARY",
    "PER-GENERATION REFERENCE TABLE",
    "PER-YEAR SYSTEM METRICS",
    "PER-YEAR PER-NODE ECONOMICS",
    "PER-YEAR FLEET ROLLUP",
    "R-BAND REVENUE TRAJECTORY",
    "VALIDATION CHECKS",
)


@pytest.fixture(scope="module")
def default_report(default_output: SpaceModelOutput) -> str:
    """Render the default-scenario text report once for the module."""
    return render_text(default_output)


# ---------------------------------------------------------------------------
# Section presence + ordering
# ---------------------------------------------------------------------------


def test_render_text_returns_a_nonempty_string(default_report: str) -> None:
    """render_text produces a non-trivial multi-line report."""
    assert isinstance(default_report, str)
    assert len(default_report.splitlines()) > 50


def test_all_eight_sections_present(default_report: str) -> None:
    """Every one of the eight section headers appears in the report."""
    for header in _SECTION_HEADERS:
        assert header in default_report, f"missing section: {header}"


def test_sections_appear_in_render_order(default_report: str) -> None:
    """The eight sections appear in the fixed order (T80)."""
    positions = [default_report.index(h) for h in _SECTION_HEADERS]
    assert positions == sorted(positions)


def test_provenance_summary_precedes_generation_table(default_report: str) -> None:
    """The provenance banner is a top-of-report banner (before the gen table)."""
    assert default_report.index("PROVENANCE SUMMARY") < default_report.index(
        "PER-GENERATION REFERENCE TABLE"
    )


# ---------------------------------------------------------------------------
# Renderer is total: no exception, no empty section
# ---------------------------------------------------------------------------


def test_render_text_raises_no_exception(default_output: SpaceModelOutput) -> None:
    """render_text is total: it does not raise on a real space artifact."""
    render_text(default_output)


def test_a_non_numeric_cell_raises_instead_of_printing_zero(
    default_output: SpaceModelOutput,
) -> None:
    """Objective: the report never prints a made-up number for a bad cell.

    The report used to read cells through a lenient unwrap that printed 0.0
    for a string or null value. Expected: with FY2030's ``kw_per_node`` set to
    a string, ``render_text`` raises ``TypeError`` naming the cell's formula.
    """
    year = default_output.physical.years["2030"]
    bad = year.model_copy(
        update={"kw_per_node": year.kw_per_node.model_copy(update={"value": "n/a"})}
    )
    years = {**default_output.physical.years, "2030": bad}
    broken = default_output.model_copy(
        update={"physical": default_output.physical.model_copy(update={"years": years})}
    )
    with pytest.raises(TypeError, match="kw_per_node_from_n_and_kw_per_pkg"):
        render_text(broken)


def test_no_section_is_empty(default_report: str) -> None:
    """No section header is immediately followed by another (every section has body)."""
    headers_only = set(_SECTION_HEADERS)
    lines = default_report.splitlines()
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped in headers_only:
            # Find the next non-blank, non-rule line within the next 6 lines.
            body = [
                ln.strip() for ln in lines[i + 1 : i + 8] if ln.strip() and set(ln.strip()) != {"="}
            ]
            assert body, f"section {stripped!r} has no body"


# ---------------------------------------------------------------------------
# Provenance summary banner (T83)
# ---------------------------------------------------------------------------


def test_provenance_summary_states_cell_count(default_report: str) -> None:
    """The provenance banner reports a positive ProvenanceCell count."""
    banner = default_report.split("PROVENANCE SUMMARY", 1)[1]
    assert "ProvenanceCell" in banner
    assert "cells" in banner


def test_provenance_summary_cites_key_formulas(default_report: str) -> None:
    """The provenance banner cites the load-bearing formula names."""
    banner = default_report.split("PROVENANCE SUMMARY", 1)[1].split("PER-GENERATION", 1)[0]
    assert "n_packages_from_mass_envelope" in banner
    assert "revenue_annual_per_node_from_higher_cost_and_r" in banner


# ---------------------------------------------------------------------------
# Per-year physical table (T82): volume-util column
# ---------------------------------------------------------------------------


def test_physical_table_has_volume_utilization_column(default_report: str) -> None:
    """The per-year system-metrics table carries the volume-util column (T82)."""
    metrics = default_report.split("PER-YEAR SYSTEM METRICS", 1)[1].split("PER-YEAR PER-NODE", 1)[0]
    assert "vol_u%" in metrics
    assert "node_m3" in metrics
    assert "mass_u%" in metrics


def test_physical_table_renders_every_year(
    default_report: str, default_output: SpaceModelOutput
) -> None:
    """The physical table renders one row per fiscal year."""
    metrics = default_report.split("PER-YEAR SYSTEM METRICS", 1)[1].split("PER-YEAR PER-NODE", 1)[0]
    for fy in default_output.physical.years:
        assert fy in metrics


# ---------------------------------------------------------------------------
# Per-year fleet rollup (T81): revenue + margin band
# ---------------------------------------------------------------------------


def test_fleet_table_shows_full_revenue_band(default_report: str) -> None:
    """The fleet rollup table carries the low / central / high revenue band (T81)."""
    fleet = default_report.split("PER-YEAR FLEET ROLLUP", 1)[1].split("R-BAND REVENUE", 1)[0]
    assert "rev_low" in fleet
    assert "rev_ctr" in fleet
    assert "rev_high" in fleet


def test_fleet_table_shows_margin_band_and_nodes(default_report: str) -> None:
    """The fleet rollup table carries the margin band and the nodes column (T81)."""
    fleet = default_report.split("PER-YEAR FLEET ROLLUP", 1)[1].split("R-BAND REVENUE", 1)[0]
    assert "mgn l/c/h" in fleet
    assert "nodes" in fleet
    assert "living" in fleet


# ---------------------------------------------------------------------------
# R-band block (T84)
# ---------------------------------------------------------------------------


def test_rband_block_shows_three_trajectories(default_report: str) -> None:
    """The R-band block names all three trajectories (low / central / high)."""
    rband = default_report.split("R-BAND REVENUE TRAJECTORY", 1)[1].split("VALIDATION CHECKS", 1)[0]
    assert "low" in rband
    assert "central" in rband
    assert "high" in rband


def test_rband_block_shows_input_anchors(default_report: str) -> None:
    """The R-band block surfaces the input R anchors."""
    rband = default_report.split("R-BAND REVENUE TRAJECTORY", 1)[1].split("VALIDATION CHECKS", 1)[0]
    assert "R anchors" in rband
    # The default central band starts at R = 1.50 in FY2026.
    assert "FY2026:1.50" in rband


def test_rband_block_shows_cumulative_revenue(default_report: str) -> None:
    """The R-band block closes with the cumulative revenue band."""
    rband = default_report.split("R-BAND REVENUE TRAJECTORY", 1)[1].split("VALIDATION CHECKS", 1)[0]
    assert "Cumulative fleet revenue" in rband


# ---------------------------------------------------------------------------
# Validation block
# ---------------------------------------------------------------------------


def test_validation_block_renders_every_validation_result(
    default_report: str, default_output: SpaceModelOutput
) -> None:
    """Objective: the report shows the one public verdict list.

    Expected: every ``meta.validation_results`` entry (the 17 V-rules plus
    the model invariants) appears by id, so the report cannot drop a check
    the JSON publishes.
    """
    validation = default_report.split("VALIDATION CHECKS", 1)[1]
    results = default_output.meta.validation_results
    assert len(results) > len(default_output.meta.validation.rules)
    for result in results:
        assert result.validation_id in validation


def test_validation_block_marks_passing_rules(default_report: str) -> None:
    """All checks pass on the default scenario, so the block shows PASS marks."""
    validation = default_report.split("VALIDATION CHECKS", 1)[1]
    assert "PASS" in validation
    assert "FAIL" not in validation


def test_validation_block_agrees_with_the_json_on_a_non_default_scenario(
    scenarios_dir: Path,
) -> None:
    """Objective: one verdict source for the report and the JSON (ambitious).

    The ambitious scenario differs from the default by design. Expected: the
    report's summary line counts exactly the passing entries of
    ``meta.validation_results``, it shows every non-passing id the JSON
    shows, and no default-pinned check appears at all.
    """
    out = run_valuation(load_config(scenarios_dir / "ambitious.yaml"))
    report = render_text(out).split("VALIDATION CHECKS", 1)[1]
    results = out.meta.validation_results
    passing = [r for r in results if r.severity == "pass"]
    assert f"{len(passing)} of {len(results)} checks pass." in report
    for result in results:
        if result.severity != "pass":
            assert f"[{result.severity.value.upper():>4}] {result.validation_id}" in report
    assert "default_" not in report


def test_provenance_banner_counts_match_v13(
    default_report: str, default_output: SpaceModelOutput
) -> None:
    """Objective: the banner and V13 count cells with the same walker.

    Expected: the banner's cell count and distinct-formula count are the
    ones V13 (``provenance_formula_keys``) reports, nested cost-breakdown
    cells included.
    """
    v13 = next(
        r for r in default_output.meta.validation.rules if r.name == "provenance_formula_keys"
    )
    match = re.search(r"all (\d+) cells reference one of (\d+) formula names", v13.computed)
    assert match is not None
    cells, formulas = match.groups()
    banner = default_report.split("PROVENANCE SUMMARY", 1)[1].split("PER-GENERATION", 1)[0]
    assert f"This run produced {cells} cells" in banner
    assert f"across {formulas} distinct formulas" in banner


# ---------------------------------------------------------------------------
# Headline (--brief)
# ---------------------------------------------------------------------------


def test_render_headline_is_one_line(default_output: SpaceModelOutput) -> None:
    """render_headline produces a single-line GPU-first headline."""
    headline = render_headline(default_output)
    assert isinstance(headline, str)
    assert "\n" not in headline
    assert "GPU-first" in headline


def test_render_headline_reports_fleet_revenue(default_output: SpaceModelOutput) -> None:
    """The headline reports the horizon-year fleet revenue and margin."""
    headline = render_headline(default_output)
    assert "fleet annual revenue" in headline
    assert "margin" in headline
    assert "gross" not in headline
