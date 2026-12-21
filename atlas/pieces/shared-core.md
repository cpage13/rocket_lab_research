# Shared core

**Maturity.** Stable. Checked against `main` at 5449106, 2026-10-14.

**Health.** Open: no module of `common` has been assessed. The assessed
modules' findings that reach it are under Open.

**Role.** The code the models import (`code/src/common/`: the data center,
the communications model and the product case), one implementation per
helper:

| Module | Owns |
|---|---|
| `cadence.py` | the cadence spine: the logistic whole-fleet launch ramp, the cadence-indexed launch cost, their dial blocks (`CadenceDials`, `LaunchCostDials`) and defaults, `WholeNumber` (a whole-number field that refuses a YAML boolean or a quoted number at load: the cadence's whole-number dials, and the communications metadata's and satellite block's) and `round_half_up` |
| `cohort.py` | the service-life cohort cliff (`LivedCohort`, `cohort_is_alive_at`, `living_cohorts`) |
| `provenance.py` | `ProvenanceCell`, the data center's `FORMULAS` catalog, the `cell` factory bound to that catalog, the strict readers `as_float` and `as_int` |
| `input_manifest.py` | the input-cell vocabulary (`InputCell`, `SourceStatus`, `AssumptionRole`) and the default-versus-override rule |
| `meta.py` | the meta-block types: validation checks and results, data dictionary, query examples, formula definitions; the data-dictionary walker `build_data_dictionary` and its unit constants, shared by the artifacts that meet ADR 002 |
| `file_io.py` | the file boundary: `load_yaml_mapping`, `render_artifact_json`, `artifact_write` and its `PendingWrite`, `write_files_with_rollback`, `locate_source_checkout` and its `SourceCheckout`, whose `anchored` method anchors a relative path at the repository root (the rule the two communications commands anchor the curve, the grid and their outputs by, and the product case's command its Iridium artifact and its output; a scenario path resolves against the working directory), `ModelFileError` |
| `cli.py` | the command conventions: product on stdout, status on stderr, exit status 1 for an expected failure and 2 for a usage error, followed by all four promotion commands |

**Serves.** Keeps both applications on one spine (the same launch ramp,
rounding and publishing rules), so they compare like for like; supports
objective 2 through the provenance cells and source statuses.

**Edges.**
- In: dial values from each model's config (the cadence and launch-cost
  blocks are fields of the data-center and communications configs).
- Out: `data_center` uses every module. `communications` uses the cadence
  spine, the cohort cliff, the file boundary and the command conventions
  (its saturation and Iridium commands both write through the one writer),
  `SourceStatus` and the strict readers, not the provenance cells or the
  meta types (its artifacts are plain). `product_case` uses `round_half_up`,
  the file boundary and the command conventions (its command writes through
  the one writer), the input-cell vocabulary and its cell builders (private
  names of `input_manifest`, as the data center's are: Open), the meta
  types with the data-dictionary walker (`build_data_dictionary`,
  `QueryAppliesTo.PRODUCT_CASE`, `FormulaDefinition`) and `ProvenanceCell`;
  not the cohort cliff, nor the data center's `FORMULAS` catalog and `cell`
  factory (it keeps its own catalog).
- numpy enters no `common` module: outside `communications.saturation` only
  the product case's Monte Carlo, `product_case.monte_carlo`, imports it
  (ADR 010 as ADR 012 widens it; the communications and product-case pages).
  No numpy guard reaches `common.meta` (the map, Open, cross-cutting).
- `common` imports no model package; callers import by submodule path
  (`from common.provenance import ...`), and the package `__init__`
  re-exports nothing.

**Terms.** cadence spine, deployed-year cohort versus living fleet (the
cohort cliff), provenance cell, source status (see `CONTEXT.md`).

**State.** The launch ramp is fitted through the year-5 and year-10 anchors
under a ceiling. The anchors are scenario values (`NTR-010`), not Rocket Lab
guidance; launch cost is the cadence-indexed internal estimate (`NTR-009`).
The ceiling is a parameter of the ten-year window, not a cap on the system
(the charter's rule on caps): a longer horizon must re-set it.

**Size.** Every module under the line check's first line, at c2d42f2
(`code/` unchanged at 7e44514).

**Open.**
- A low-priority follow-up from the 09-24 review: the `FORMULAS`
  catalog still names the living-fleet formulas
  `kw_on_orbit_from_living_fleet` and `pf_on_orbit_from_living_fleet`, though
  schema v8 dropped the `kw_on_orbit` and `pf_on_orbit` fields for
  `kw_living_fleet` and `pf_living_fleet`
  (`.agent/lifecycle/review_fixes_session_state_09_24.md` (local)).
- Not assessed: its own Health, contracts and states wait for its first
  assessment, which the report's order of work puts before the reshapes
  below land here. The assessed modules' findings that reach it, each ranked
  as a work item or held on one of the investor's decisions in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - Its working contract is private: the cell builders and their kin in
    `input_manifest.py` (`_cell`, `_spec_cell`, `_field_description` among
    them) sit outside its `__all__`, yet the data center and the product case
    import them; the config-to-input-cell walk is written in several homes
    outside it: the builders published, one walk beside the override rule it
    serves (R4).
  - `provenance.py` holds the data center's catalog (`FORMULAS`) and binds
    `cell` to it, so the product case keeps its own cell builder and its own
    catalog type: a builder that takes its catalog, the data center's
    catalog moving to `data_center` (R4).
  - `meta.py` publishes two verdict types for one concept (`ValidationCheck`,
    `ValidationResult`), and a check's effect at the gate is decided in
    several places: one verdict helper, its effect at the gate as data (R4);
    merging the two types is Q3.
  - The launch price has no box: `compute_launch_cost_musd` returns a cell
    whose uses are the four launch-cost dials alone, which the data center
    rebuilds with other sources and communications drops to a number: a
    launch-price box beneath both engines, if a Stage 2 study changes the
    price's shape, its cell carrying everything the published cells state
    today (R5).
  - Generic jobs copied across packages, whose one home would be here: a
    walker for non-finite values, the one-line reader of a validation error
    (`describe_failure` and its copies), a JSON reader that refuses repeated
    keys, the destination pre-flight (`file_io`'s refusals restated in the
    saturation command), the reserved default path, the comparison kernel;
    then margin, units and rounding (`round_half_up` beside two other
    conventions), each published convention kept as a parameter (R7).
  - The command convention treats every `ValueError` as an expected failure,
    with no error base for a package's expected ones (R19).
  - Its import guard (`test_no_venture_imports.py`) finds files by a
    non-recursive glob and names the packages by hand (R6; the map, Open,
    cross-cutting).

**Tests.** `code/tests/common/`: `test_cadence_move.py` (both configs hold
these very classes, and the shared blocks refuse a YAML boolean or a quoted
number in both models), `test_cohort.py`, `test_file_io.py` (the loader,
the writer and its rollback, the anchoring), `test_input_manifest_move.py`,
`test_meta_move.py`, `test_provenance_move.py`, and
`test_no_venture_imports.py` (the import guard). The data-dictionary walker
is tested end to end through the data center's `test_output.py` (each cell
entry's unit is its cells' own), `test_ground_reference.py` (the ground
dictionary) and `test_committed_meta.py` (both committed dictionaries equal a
fresh build's), and through the product case's `test_end_to_end.py` (every
validation result's related paths are data-dictionary paths). End to end,
the data center's and the Iridium model's frozen baselines exercise the
spine, and the product case's end-to-end tests exercise the cells, the
walker and the file boundary. Missed: nothing specific to this piece; the
suite-wide gaps are on the map.

**If this changes, update here.** A shared default (a cadence default
moves both applications; a launch-cost default moves every run that does
not override it, and the Iridium scenario overrides it: follow the
assumptions page's checklists); a module added; the command convention.

**Drill down.** The `code/src/common/__init__.py` docstring and each
module's docstring; `code/README.md` (output streams and exit codes).
