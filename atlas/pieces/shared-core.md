# Shared core

**Maturity.** Stable. Checked against `main` at 7e44514, 2026-12-21; its
launch-cost lines against the working tree at 6f36490, 2026-12-24.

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
guidance. The ceiling is a parameter of the ten-year window, not a cap on the
system (the charter's rule on caps): a longer horizon must re-set it. Launch
cost is the cadence-indexed internal estimate (`NTR-009`), with the data
center's own cost at 100 a year (its launch block, `DataCenterLaunchCostDials`,
changes that one default: `RLDC-LAUNCH-COST-2036`) and a flat one in the
Iridium scenario.

**Size.** Every module under the line check's first line.

**Open.**
- A low-priority follow-up from the 09-24 review: the `FORMULAS` catalog names
  the formulas of `kw_living_fleet` and `pf_living_fleet` by an older word,
  `kw_on_orbit_from_living_fleet` and `pf_on_orbit_from_living_fleet`
  (`.agent/lifecycle/review_fixes_session_state_09_24.md` (local)).
- **Not assessed.** Its own Health, contracts and states wait for its first
  assessment, the first step of the assessment's order of work, because the
  reshapes below land here before any other.
- **What new code needs first.** The work items (R) and the investor's
  decisions (Q) are the assessment's, in full in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - A new model package builds on R4 and R7's items here (the product-case
    page, Open, says what it copies without them).
  - A launch price with new values (a Stage 2 study's, say): no box: the data
    center's dials and the scenarios that repeat them (the assumptions page,
    Data center, step 2). The Iridium scenario overrides the two costs, its
    flat price held until the investor moves it (Q10).
  - A launch price of another shape (learning with the stages built, a
    stage's reuse, the launch in lines): R5's box, after R4; then each
    engine reads it: communications through its loop's launch allowance (R1,
    on Q10), the data center by citing its cell (R15 first when the launch
    splits into lines).
- **The assessed modules' findings that land here**, each a reshape:
  - R4, its working contract is private: the cell builders and their kin in
    `input_manifest.py` (`_cell`, `_spec_cell`, `_field_description` among
    them) sit outside its `__all__`, yet the data center, the product case and
    tests import them, and the config-to-input-cell walk is written in several
    homes outside it: the builders published, one walk beside the override
    rule it serves.
  - R4, one model's catalog: `provenance.py` holds the data center's
    `FORMULAS` and binds `cell` to it, so the product case keeps its own cell
    builder and catalog type: a builder that takes its catalog, the data
    center's moving to `data_center`.
  - R4, two verdict types for one concept: `meta.py` publishes
    `ValidationCheck` and `ValidationResult`, and a check's effect at the gate
    is decided in several places outside it: one verdict helper, that effect
    as data; merging the two types is Q3.
  - R5, the launch price has no box: `compute_launch_cost_musd` takes one
    year's launches (a price that learns needs the ramp's history) and returns
    a cell whose uses are the four launch-cost dials alone, which the data
    center rebuilds with other sources and communications drops to a bare
    number: if a study changes the price's shape, one launch-price box beneath
    both engines, its cell carrying everything the published cells state today
    (the year's launches among its uses, the data center's claim).
  - R7, generic jobs copied across packages, their one home here: a walker
    for non-finite values, the one-line reader of a validation error
    (`describe_failure` and its copies), a JSON reader that refuses repeated
    keys, the destination pre-flight (`file_io`'s refusals restated in the
    saturation command), the reserved default path (the two communications
    commands have none) and the comparison kernel; then, with each model's
    reshape, margin, units and rounding (`round_half_up` beside two other
    conventions), each published convention kept as a parameter.
  - R19, the four commands treat every `ValueError` as an expected failure, so
    a code defect prints as one `ERROR` line: an error base per package, the
    convention catching the expected types alone.

**Tests.** `code/tests/common/`: `test_cadence_move.py` (both configs hold
these classes, the data center's launch block a subclass with its own cost at
100 a year, every other default equal, and the shared blocks refuse a YAML
boolean or a quoted number in both models), `test_cohort.py`, `test_file_io.py` (the loader, the writer and its
rollback, the anchoring), `test_input_manifest_move.py`, `test_meta_move.py`
and `test_provenance_move.py`; that `common` imports no other package under
`code/src/` is `code/tests/test_package_boundaries.py`'s to hold. The
data-dictionary walker is tested end to end through the data center's
`test_output.py` (each cell entry's unit is its cells' own),
`test_ground_reference.py` (the ground dictionary) and `test_committed_meta.py`
(both committed dictionaries equal a fresh build's), and through the product
case's `test_end_to_end.py` (every validation result's related paths are
data-dictionary paths). End to end, the data center's and the Iridium model's
frozen baselines exercise the spine, and the product case's end-to-end tests
the cells, the walker and the file boundary. Missed: nothing specific to this
piece; the suite-wide gaps are on the map.

**If this changes, update here.** A shared default (a cadence default moves
both applications; a launch-cost default moves every run that does not
override it: follow the assumptions page's checklists); a module added; the
command convention.

**Drill down.** The `code/src/common/__init__.py` docstring and each
module's docstring; `code/README.md` (output streams and exit codes).
