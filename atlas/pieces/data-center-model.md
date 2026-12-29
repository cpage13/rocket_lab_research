# Data-center model

**Maturity.** Stable: two recorded ten-year runs lock the base case (the
default) and the feasibility case, each with its own GPU table, its own
satellite and its own ground bill. Checked against the working tree of
2026-12-29.

**Health.** By module; the piece's own Health is open, since its other
modules were never assessed:
- `engine.py`: strained: locked by the recorded runs; its provenance is
  plumbed by hand.
- `ground.py`: strained: typed boxes on one spine, but a whole model's layers
  in one file.
- `validation.py`: strained: pure typed rules, written as near-copies; two
  verdict types published.
- `config.py`, `generations.py`, `fleet.py`, `volume.py`, `price.py`,
  `ground_config.py`, `input_manifest.py`, `output.py`, `json_output.py`,
  `query_examples.py`, `text_report.py`, `cli.py`, `constants.py`,
  `spacecraft.py`, `spacecraft_checks.py`, `bill.py`, `page_figures.py`: open,
  never assessed.

**Role.** Models a Neutron-launched orbital AI-inference data center, year
by year. Each fiscal year it picks the frontier GPU package generation, sizes
one satellite around each kilowatt of it (a panel that feeds it to its last
day, a radiator that sheds all of that), fits as many packages as the Neutron
mass envelope allows, costs the node (compute, bus, solar, radiator, launch at
the year's cadence, and flying it), spreads that over its service life, sells
it at the revenue multiple R times whichever costs more, the ground for the
same work or the node itself, and rolls the year's cohort into the living
fleet. The ground reference model prices an
equivalent ground cohort for the anchor year's deployed cohort over its
service life and reports the orbit-to-ground ratio.

**Serves.** Objective 1 (the all-in question for the data center, at the
full modeled cadence) and objective 2 (provenance cells on the outputs, an
assumption-index entry for every input).

**Edges.**
- In: `code/scenarios/default.yaml` (blocks `metadata`, `cadence`, `fleet`,
  `spacecraft`, `volume`, `r_band`, `price`, `launch_cost`, `gospel`, `slopes`,
  optional `generations`) and `code/scenarios/ground_default.yaml`, the ground's one
  home, which the price (`price.ground` names the file) and the ground
  reference both read (the assumptions page); the defaults in `constants.py`,
  each with a source class; the cadence spine, cohort cliff, cell and
  meta-block types and the data-dictionary walker from `code/src/common/`.
- Out: the space artifact (`SpaceModelOutput`, defined in `output.py`) and
  the ground artifact (`GroundReferenceOutput`, in `ground.py`), published
  by promotion; a text report and a one-line `--brief` headline.
- From `common` it also imports private names of `common.input_manifest`,
  its cell builders `_cell` and `_spec_cell` among them (`input_manifest.py`,
  `ground.py`), and takes each year's launch cost as the cadence spine's
  cell (`compute_launch_cost_musd`), which `engine.py` unwraps and
  `engine.py` and `fleet.py` restate with other sources (Open: R4, R5).

**Modules** (`code/src/data_center/`; the per-node formulas are in the
`engine.py` module docstring). The deep modules are the config boundary,
the engine, the input manifest, the output contract and the ground
reference: callers never recreate their internal logic.

| Module | Owns |
|---|---|
| `config.py` | the typed scenario boundary (`ValuationConfig`, `PriceBasis`, `DataCenterLaunchCostDials`, `load_config`, `anchor_year`) |
| `engine.py` | the run: `run_valuation`, the per-node math, the cadence year |
| `generations.py` | the GPU roadmap: `KNOWN_GENS`, extrapolation, `frontier_at` |
| `fleet.py` | cohorts, R interpolation, the living-fleet rollup |
| `spacecraft.py` | the one satellite: its settings (`SpacecraftConfig`), the panel's and the radiator's size, and every weight, cost and hour read off them (`Spacecraft`) |
| `spacecraft_checks.py` | is a published node one machine, worked back from its own numbers (`problems`) |
| `bill.py` | who pays for what: each side's jobs, each paid for once (`Job`, `not_paid_once`) |
| `price.py` | the year's price of a node: the ground's yearly cost of it, the node's cost over that, and the revenue, profit and margin at each R |
| `volume.py` | stowed volume, both wings folded, against the fairing (reported; mass alone sets the package count) |
| `input_manifest.py` | the input tree, the `*_SPECS` claim tables, the flat `inputs.assumption_index` |
| `output.py` | the artifact schema and its `SCHEMA_VERSION` |
| `json_output.py` | artifact assembly, its data dictionary built by the shared walker in `code/src/common/meta.py` |
| `validation.py` | `meta.validation_results`: the V-rules, the model invariants and, for the default only, three default guards: the anchor-year capacity band (a fixed range, so a moved default can fail it), the central R, sold on the higher cost, and the service life (each compared with its code default, so it moves with the default, though its check ID spells the value) |
| `query_examples.py` | the worked `jq` examples, addressed to the anchor year |
| `ground_config.py` | the ground's settings (`GroundReferenceConfig`), their claim table `GROUND_INPUT_SPECS`, and the one home of the ground's sums (`ground_cost_lines`) |
| `ground.py` | the ground reference: anchor, input manifest, cost lines, comparison |
| `page_figures.py` | the home of every figure on the data center's pages (`data_center/page_figures.tsv`), and the command that writes them again after a promotion |
| `text_report.py`, `cli.py`, `constants.py` | the human report, the `rklb-value` command, the defaults (to change one, the assumptions page's checklist) |

**Patterns.** Kept: frozen typed records inside and Pydantic at the
artifacts' edge; stages that add to a frozen record (`model_copy`); one
cadence spine and cohort cliff from `common`; promotion gated by every check,
through the shared rollback writer. Broken, each in Open: the launch price's
provenance restated (R5); generic jobs copied (R7); an investor-set value's
basis kept as prose (R14); provenance plumbed by hand (R15); the clock read in
the core (R18); every `ValueError` an expected failure (R19); history and
local document codes in docstrings and published text (R20).

**Terms.** space model, ground reference model, node, deployed-year cohort
versus living fleet, revenue multiple (R), feasibility case, margin (see
`CONTEXT.md`).

**State.**
- The price's basis (`price.basis`) says what R multiplies. The base case
  takes the higher of two yearly costs, the ground's for the hours the node
  works and the node's own. A node dearer than the ground keeps exactly a third,
  whatever it costs; a cheaper one keeps more. The feasibility case takes its own
  cost, so R sets its margin, and it names its own GPU table (`generations:` in
  the scenario) and its own ground bill (`price.ground`). The low, central and
  high R bands are trajectories with year anchors, linear between them; the
  default's low is its central, since nothing sells under it.
- There is one count: building, launching and flying a node, and its hours in
  Earth's shadow, are in every cost, price and margin (`RLDC-ORBIT-FLYING`,
  `RLDC-ORBIT-SHADOW`). The feasibility case sets both to zero, as July had them.
- A weight or a cost a kilowatt travels with the area it was set on
  (`solar_set_at_m2_per_kw`, `radiator_set_at_m2_per_kw`), so it follows the size
  the node flies. The load both sides run at has one home, the ground file's
  `utilization`.
- The default flies the deployed double-sided radiator
  (`metadata.radiator_architecture: deployed_double_sided`). The co-mounted
  posture (12 kg a kilowatt) survives as an older, heavier setting in the older
  sensitivities and the volume fixture (the assumptions page).
- The mass envelope is a block-upgrade scenario value
  (`gospel.mass_envelope_t`, claim `RLDC-PAYLOAD-SSO-UPGRADE`, supported by
  `NTR-007`).
- The headline values live in the artifact; the promotion page's headline
  reads name the queries.
- States decided in more than one place, each in Open: a check's effect at the
  gate (R4); the R band, a string and a positional tuple (R15); a missing
  anchor year, a failed rule or an exception (R17).

**Invariants.** On the map: the ground anchor (ADR 003), whole counts,
deployed-year versus living capacity, code defaults equal to the default
scenario, and the price rule, each with its guard.

**Size.** Past the second line, `engine.py`, `ground.py` and
`validation.py`; past the first, `input_manifest.py` and `config.py`; the
rest under the first.

**Open.**
- The `gross_profit_*` rename is a charter goal (approved, not executed);
  the word conflict is in `CONTEXT.md`; how far the rename reaches is Q7
  (below).
- The mass envelope sits above Neutron's published SSO curve by more than
  the block-upgrade band the research assumes, per the Flatellite
  experiment's research B, confirmed by its validation D
  (`.agent/other/flatellite_dimensions_09_29/RESEARCH_TRACKER.md` (local));
  the investor has not yet taken it up as a data-center item.
- The load-bearing uncertainties: launch cost, the payload upgrade, what solar
  and the radiator weigh and cost, how fast silicon fades and how hot the
  radiator runs, the GPU generation extrapolation. Ground refinements (the site,
  the network, energy, operations, utilization, package cost) would move the
  comparison and, where the ground is the dearer side, the revenue.
- The ground-to-orbit link architecture is undecided
  (`data_center/CURRENT_STATE.md`).
- Low-priority follow-ups from the 09-24 review: per-field citations for the
  GPU generation inputs (only a price or a weight can name its own claim, as
  Rubin's and Rubin Ultra's do); the version history in the emitted schema note
  (`code/src/data_center/json_output.py`); an absurd release-cadence input.
- **What new code here needs first**, by what it changes. The work items (R)
  and the investor's decisions (Q) are the assessment's, in full in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - The launch price's values: no reshape: the dial's homes on the
    assumptions page and, when its claim ID changes, the sources this package
    restates (R5).
  - The launch price's shape: its box in `common` first (the shared-core
    page), whose cell this package then cites (R5). When launch splits into
    lines, R15 before it: the lines run through `engine.py`, the artifact's
    schema and `ground.py`'s comparison.
  - The `gross_profit_*` rename: R15, with R18; its reach is Q7.
  - A comparison with another reference: the ratio and label kernel in
    `common` first (R7), never a third copy.
- **The assessment's findings**, by work item, each a reshape; a module past
  the second line takes new code only after its own. R5, R15 and R18 land
  only with a launch price of another shape or the rename:
  - **R5, the launch price's provenance restated:** `compute_cadence_year`
    takes the spine's cell, `compute_fleet_trajectory` unwraps it, and
    `compute_fleet_year` and `compute_cost_per_node_breakdown` rebuild it
    with other sources: the price box's one cell cited, if a Stage 2 study
    changes the price's shape.
  - **R15, `engine.py` plumbs provenance by hand:**
    - Cell producers take values and their paths as parallel arguments
      (`compute_cost_per_node_breakdown`), and each year's field paths are
      written as strings: producers that take their upstream cells and derive
      their uses, keeping each cost cell's first path, which readers read.
    - The R band is three of everything, a `band` string and a positional
      tuple (`r_at_year`), but for the price's triple (`BandCells`): that
      triple everywhere; its published half on Q7.
    - Near-copy types and values held twice (`CostBreakdown` beside
      `CostBreakdownBlock`; `YearComputation`): one breakdown type, each value
      held once.
    - Defensive zeros for states the config refuses at load
      (`compute_n_packages`, `compute_mass_util`,
      `compute_cost_annual_per_node`): a typed refusal naming the year.
    - `run_valuation` defers its `json_output` import for a cycle that does
      not exist: hoisted.
  - **R18, the clock read in the core:** `run_valuation` stamps the current
    time, which the ground artifact copies, so no re-run reads back the same
    bytes: the command supplies the time.
  - **R16, `ground.py` holds a whole model's layers:**
    - The input manifest, schema models, metadata, the anchor, the cost
      lines, the orbital mirror, the comparison, cell factories, checks and
      queries in one file: modules by contract, the boxes it already has.
    - Its inputs are listed in several homes in `ground_config.py` (the
      `DEFAULT_*` constants, `GroundReferenceConfig`,
      `GroundAssumptionInputTree`, `GROUND_INPUT_SPECS`) and again in YAML:
      one input table.
    - Facts are computed or published twice (the anchor's kW, then checked
      against the space artifact within `ANCHOR_KW_RELATIVE_TOLERANCE`; the
      orbital-scope warning, in several places; `uses` against
      `source_paths`): one home each, the published duplicates on Q7.
    - Each stage reaches back into the space artifact (`_build_anchor`,
      `_ground_components`, `_build_orbital_reference_result`,
      `_anchor_validation_results`): the anchor carries what later stages
      need.
    - Component keys are strings, looked up by literal
      (`_component_deltas`): an enum per component set.
    - One role enum serves two artifact kinds (`ArtifactRole`, refused at run
      time in `_build_ground_metadata`): a role type per kind.
    - The conclusion label raises in the middle of assembly
      (`_conclusion_label`): a typed state.
    - A flag never varies and a field never fills (`CostComponent.included`,
      `GroundCostResult.warnings`): dropped, on Q7.
  - **R17, `validation.py`'s rules are near-copies:**
    - They have three shapes (a per-year band, a consecutive-pair trend, a
      single predicate): rules as data over three evaluators.
    - One list holds three kinds of check (`_RULES`): rules that judge the
      output, rules on inputs the config should refuse at load, and rules
      that fire only on a code defect: the last two out of the published
      list, on Q7.
    - No type holds the assembly order (`build_output` builds the dictionary
      before the rules and the rules before the results, every intermediate a
      `SpaceModelOutput`): typed stage results.
    - Rule V6 turns a missing anchor year into a failed check, while
      `_model_invariant_results` and `_default_guard_results` would raise a
      `KeyError`: a failed result in each.
    - A generic walker sits in a rules module (`collect_provenance_cells`,
      which `text_report.py` imports): beside the artifact type or in
      `common.provenance`.
    - Default-guard IDs spell the values they guard
      (`default_revenue_multiple_is_1_5x`): renamed, on Q7.
  - **With the reshape of the module each sits in:**
    - R4, `common`'s private cell builders (Edges), and two verdict types for
      one concept, both published (`ValidationCheck` and `ValidationResult`,
      through `_rule_result`), a check's effect at the gate decided there, in
      `ground.py` and in `cli.py`: `common`'s public builders, and one verdict
      helper in `common.meta`; merging the types is Q3.
    - R7, generic jobs to one home in `common`: a cell's status set by
      `model_copy` (`_provenance_cell`); the comparison kernel (`_safe_ratio`,
      `_conclusion_label`), copied into
      `code/src/communications/ground.py`; dedupes and unit constants; and
      year paths built by hand where `business_year_path` exists.
    - R19, every `ValueError` an expected failure at the command (the
      shared-core page).
    - R21, names: two for one block (`gospel` in the config and scenarios,
      `physical` in the artifact), `gpus_per_node` holding packages, "gross",
      and "investor-selected" in the owner notes: internal names with the
      reshape, published ones on Q7.
  - **The planned cleanup, last:**
    - R14, on Q2 and before any docstring is trimmed: which inputs the
      investor set is docstring prose, since `SourceStatus` has no
      investor-set member: a typed basis.
    - R20, history and local documents in docstrings and published text (the
      cycle plans, decision IDs, "cycle-1 engine formula", a plan's part in
      the rule texts, the schema version notes, free-text sources): plain
      reasons, the published decision IDs on Q6.
    - R22, tests that pin one number in several places, or assert at two
      layers which rules pass on the default.
    - R24, an unused logger in `validation.py`.

**Tests.** `code/tests/data_center/`. The end-to-end specification is
`test_parity.py`: `run_valuation` on `default.yaml` and `feasibility.yaml`
against their recorded ten years, re-recorded only on purpose, with the
reason; the ground's is `test_the_ground_comparison_reproduces_the_record`,
both cases' ratios (`test_ground_reference.py`, which also ties the price to
the ground reference). Around them: the engine, fleet, generations, volume,
config, constants, cadence, naming, validation, output, query-example,
text-report, run-window, command and promotion suites,
`test_input_manifest.py` and `test_provenance_uses.py`,
`test_spacecraft.py` (one machine to 2040, a hand calculation beside the
engine, each planted fault refused), `test_bill.py`, `test_pages.py` (every
figure on the data center's pages is what its home says), and
`test_committed_meta.py` (what it holds the committed files to: the promotion
page). Missed: the committed ground reference's values (the promotion page).

**If this changes, update here.** A module added or split; a dial block; the
artifact's top-level shape; the anchor rule; the price rule.

**Drill down.** `data_center/README.md`, `data_center/CURRENT_STATE.md`,
the `code/src/data_center/__init__.py`, `engine.py` and `price.py` docstrings,
`code/README.md` (the space and ground JSON contracts),
`docs/adr/003-ground-reference-anchored-to-deployed-year-cohort.md`.
