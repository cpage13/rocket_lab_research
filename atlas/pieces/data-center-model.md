# Data-center model

**Maturity.** Stable: a frozen golden trajectory locks the default run.
Checked against `main` at 5449106, 2026-10-14.

**Health.** By module; the piece's own Health is open, since its other
modules were never assessed:
- `engine.py`: strained: locked by its golden trajectory; its provenance is
  plumbed by hand.
- `ground.py`: strained: typed boxes on one spine, but a whole model's layers
  in one file.
- `validation.py`: strained: pure typed rules, written as near-copies; two
  verdict types published.
- `config.py`, `generations.py`, `fleet.py`, `volume.py`, `input_manifest.py`,
  `output.py`, `json_output.py`, `query_examples.py`, `text_report.py`,
  `cli.py`, `constants.py`: open, never assessed.

**Role.** Models a Neutron-launched orbital AI-inference data center, year
by year. Each fiscal year it picks the frontier GPU package generation, fits
as many packages as the Neutron mass envelope allows, prices the node
(compute, bus, solar, radiator, launch at the year's cadence), spreads the
node's full cost over its service life, prices revenue as that annual cost
times the revenue multiple R, and rolls the year's cohort into the living
fleet. The ground reference model prices an equivalent ground cohort for the
anchor year's deployed cohort over its service life and reports the
orbit-to-ground ratio.

**Serves.** Objective 1 (the all-in question for the data center, at the
full modeled cadence) and objective 2 (provenance cells on the outputs, an
assumption-index entry for every input).

**Edges.**
- In: `code/scenarios/default.yaml` (blocks `metadata`, `cadence`, `fleet`,
  `volume`, `r_band`, `launch_cost`, `gospel`, `slopes`, optional
  `generations`) and `code/scenarios/ground_default.yaml` (the assumptions
  page); the defaults in `constants.py`, each with a source class; the
  cadence spine, cohort cliff, cell and meta-block types and the
  data-dictionary walker from `code/src/common/`.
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
| `config.py` | the typed scenario boundary (`ValuationConfig`, `load_config`, `anchor_year`) |
| `engine.py` | the run: `run_valuation`, the per-node math, the cadence year |
| `generations.py` | the GPU roadmap: `KNOWN_GENS`, extrapolation, `frontier_at` |
| `fleet.py` | cohorts, R interpolation, the living-fleet rollup |
| `volume.py` | stowed volume against the fairing (reported; mass alone sets the package count) |
| `input_manifest.py` | the input tree, the `*_SPECS` claim tables, the flat `inputs.assumption_index` |
| `output.py` | the artifact schema and its `SCHEMA_VERSION` |
| `json_output.py` | artifact assembly, its data dictionary built by the shared walker in `code/src/common/meta.py` |
| `validation.py` | `meta.validation_results`: the V-rules, the model invariants and, for the default only, three default guards: the anchor-year capacity band (a fixed range, so a moved default can fail it), and the central R and the service life (each compared with its code default, so it moves with the default, though its check ID spells the value) |
| `query_examples.py` | the worked `jq` examples, addressed to the anchor year |
| `ground.py` | the ground reference: anchor, inputs and their claim table `GROUND_INPUT_SPECS`, costs, comparison |
| `text_report.py`, `cli.py`, `constants.py` | the human report, the `rklb-value` command, the defaults (to change one, the assumptions page's checklist) |

**Patterns.** Kept: frozen typed records inside and Pydantic at the
artifacts' edge; stages that add to a frozen record (`model_copy`); one
cadence spine and cohort cliff from `common`; promotion gated by every check,
through the shared rollback writer. Broken, each in Open: provenance plumbed
by hand (R15); the launch cost's provenance restated (R5); the clock read in
the core (R18); generic jobs done privately (R7); history and local document
codes in docstrings and published text (R20).

**Terms.** space model, ground reference model, node, deployed-year cohort
versus living fleet, revenue multiple (R), margin (see `CONTEXT.md`).

**State.**
- Revenue is coupled to cost: R sets the margin in every year (read
  `margin_central_pct` in the artifact); the low, central and high R bands
  are trajectories with year anchors, linear between them.
- The default flies the deployed double-sided radiator
  (`metadata.radiator_architecture: deployed_double_sided`). The co-mounted
  posture (0.012 to 0.013 t/kW) survives as the labeled conservative
  exception in the public documents and as live dials in the older
  sensitivities and the volume fixture (the assumptions page).
- The mass envelope is a block-upgrade scenario value
  (`gospel.mass_envelope_t`, claim `RLDC-PAYLOAD-SSO-UPGRADE`, supported by
  `NTR-007`).
- The headline values live in the artifact; the promotion page's headline
  reads name the queries.
- Decided in more than one place, each in Open: the year's launch-cost cell
  (R5); the R band, as a string and a positional tuple (R15); a check's
  effect at the gate, in `validation.py`, `ground.py` and `cli.py` (R4); a
  missing anchor year, a failed rule in one place and an exception in another
  (R17).

**Invariants.** On the map: the ground anchor (ADR 003), whole counts,
deployed-year versus living capacity, code defaults equal to the default
scenario, and revenue coupled to cost, each with its guard.

**Size.** At c2d42f2, the last assessment's commit (`code/` unchanged at
7e44514): past the second line, `engine.py`, `ground.py` and
`validation.py`; past the first, `input_manifest.py`; the rest under the
first.

**Open.**
- The `gross_profit_*` rename is a charter goal (approved, not executed);
  the word conflict is in `CONTEXT.md`; how far the rename reaches is Q7
  (below).
- No test ties the ground's `DEFAULT_*` constants in `ground.py` to
  `code/scenarios/ground_default.yaml`, and none checks that the default
  ground artifact publishes no scenario override; the space side has both
  (`test_code_defaults_equal_the_default_scenario_file`,
  `test_default_scenario_publishes_no_override_and_no_calendar_labels`). A
  ground value changed in one home only publishes as an override, its claim
  dropped. For the facility fit-out and the energy price, the status counts
  `test_ground_reference_contract_is_complete` asserts then fail; for the
  other six inputs nothing catches it (the ground invariant is re-recorded
  with each deliberate change, and a change to the code constant alone does
  not move it). Adding the guard is work item R16's default (below).
- Undecided: a radiator floor for the deployed architecture in rule V17
  (decision D7 in `.agent/lifecycle/review_fixes_session_state_09_24.md` (local)).
- The mass envelope sits above Neutron's published SSO curve by more than
  the block-upgrade band the research assumes, per the Flatellite
  experiment's research B, confirmed by its validation D
  (`.agent/other/flatellite_dimensions_09_29/RESEARCH_TRACKER.md` (local));
  the investor has not yet taken it up as a data-center item.
- The load-bearing uncertainties: launch cost, the payload upgrade, solar and
  radiator cost, the GPU generation extrapolation. Ground refinements
  (facility, energy, cooling, operations, utilization, package cost) may
  still move the ground reference.
- The ground-to-orbit link architecture is undecided
  (`data_center/CURRENT_STATE.md`).
- Low-priority follow-ups from the 09-24 review: per-field citations for the
  GPU generation inputs; the emitted "Since v8" schema note
  (`code/src/data_center/json_output.py`); an absurd release-cadence input.
- **The assessment's findings**, each a reshape, ranked as work items R1 to
  R24 beside the investor's decisions Q1 to Q14 in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - `engine.py`:
    - Provenance plumbed by hand: cell producers take values and their paths
      as parallel arguments (`compute_cost_per_node_breakdown`), and each
      year's field paths are written as strings: producers that take their
      upstream cells and derive their uses, keeping each cost cell's first
      path, which readers read (R15).
    - The R band is three of everything: a `band` string, near-identical
      calls per band and a positional tuple (`r_at_year`): a band triple
      (R15); its published half on Q7.
    - The launch cost's provenance restated: `compute_cadence_year` takes the
      spine's cell, `compute_fleet_trajectory` unwraps it, and
      `compute_fleet_year` and `compute_cost_per_node_breakdown` rebuild it
      with other sources: a launch-price box in `common` whose cell the engine
      cites, if a Stage 2 study changes the price's shape (R5).
    - One revenue computed twice (`compute_revenue_annual_per_node`,
      `_year_to_cohort`): computed once (R15).
    - The clock read in the core: `run_valuation` stamps the current time,
      which the ground artifact copies, so no re-run reads back the same
      bytes: the command supplies the time (R18).
    - A stated import cycle that does not exist: `run_valuation` defers its
      `json_output` import: hoisted (R15).
    - Defensive zeros for states the config refuses at load
      (`compute_n_packages`, `compute_mass_util`,
      `compute_cost_annual_per_node`): a typed refusal naming the year (R15).
    - History and local documents in docstrings and published sources (the
      cycle plans, decision IDs, "cycle-1 engine formula"): the planned
      cleanup (R20); the published decision IDs on Q6.
    - Two names for one block (`gospel` in the config and scenario, `physical`
      in the artifact), `gpus_per_node` holding packages, and "gross":
      internal names with the reshape, published ones on Q7 (R21).
    - Near-copy types and values held twice (`CostBreakdown` beside
      `CostBreakdownBlock`; `YearComputation`): one breakdown type, each value
      held once (R15).
  - `ground.py`:
    - A whole model's layers in one module: config and defaults, the claim
      table, the input manifest, schema models, metadata, the anchor, the
      costs, the orbital mirror, the comparison, cell factories, checks and
      queries: modules by contract, the boxes it already has (R16).
    - Facts computed or published twice: the anchor's kW recomputed, then
      checked against the space artifact within a tolerance
      (`ANCHOR_KW_RELATIVE_TOLERANCE`); the orbital-scope warning published in
      several places; `uses` against `source_paths`: one home each (R16); the
      published duplicates on Q7.
    - Its inputs listed in several homes (the `DEFAULT_*` constants,
      `GroundReferenceConfig`, `GroundAssumptionInputTree`,
      `GROUND_INPUT_SPECS`, `_default_ground_config`) and again in YAML: one
      input table (R16), with the defaults guard above.
    - Component keys as strings, looked up by literal (`_component_deltas`):
      an enum per component set (R16).
    - A flag that never varies and a field that never fills
      (`CostComponent.included`, `GroundCostResult.warnings`): dropped, on Q7
      (R16).
    - Generic jobs done privately: a cell's status set by `model_copy`
      (`_provenance_cell`), a ratio helper copied into
      `code/src/communications/ground.py` (`_safe_ratio`), dedupes and unit
      constants by hand: one home each in `common` (R7), its cell builders
      public (R4).
    - Each stage reaches back into the space artifact (`_build_anchor`,
      `_ground_components`, `_build_orbital_reference_result`,
      `_anchor_validation_results`): the anchor carries what later stages
      need (R16).
    - One role enum for two artifact kinds (`ArtifactRole`, refused at run
      time in `_build_ground_metadata`): a role type per kind (R16).
    - History, an avoided word and free-text sources in published text (the
      schema version notes, "investor-selected" in the owner note): the
      planned cleanup (R20); the published wording on Q7 (R21).
    - The conclusion label raises in the middle of assembly
      (`_conclusion_label`): a typed state (R16).
  - `validation.py`:
    - One list holds three kinds of check (`_RULES`): rules that judge the
      output, rules on inputs the config should refuse at load, and rules
      that fire only on a code defect: rules moved out of the published list
      on Q7 (R17).
    - Near-copy rules of three shapes (a per-year band, a consecutive-pair
      trend, a single predicate): rules as data over three evaluators (R17).
    - Two verdict types for one concept, both published (`ValidationCheck` and
      `ValidationResult`, through `_rule_result`): one verdict helper in
      `common.meta` (R4); merging the types is Q3.
    - A generic walker in a rules module (`collect_provenance_cells`, which
      `text_report.py` imports): beside the artifact type or in
      `common.provenance` (R17).
    - Default-guard IDs that spell the values they guard
      (`default_revenue_multiple_is_1_5x`): renamed on Q7 (R17).
    - Process IDs published in the artifact (decision IDs and a plan's part
      in the rule texts): plain reasons, on Q6 (R20).
    - The assembly order no type holds (`build_output` builds the dictionary
      before the rules and the rules before the results, every intermediate a
      `SpaceModelOutput`): typed stage results (R17).
    - Failure handling differs between rules: rule V6 turns a missing anchor
      year into a failed check, while `_model_invariant_results` and
      `_default_guard_results` would raise a `KeyError`: a missing year a
      failed result (R17).
    - Small one-home slips: year paths built by hand where
      `business_year_path` exists, and an unused logger (R7).

**Tests.** `code/tests/data_center/`. The end-to-end specification is
`test_parity.py`: `run_valuation` on `default.yaml` against a recorded
golden trajectory, re-recorded only on purpose by editing its reference
values, with the reason; the ground's is
`test_default_ground_reproduces_the_recorded_invariant`
(`test_ground_reference.py`). Around them: the engine, fleet, generations,
volume, config, constants, cadence, naming, validation, output,
query-example, text-report, run-window, command and promotion suites,
`test_input_manifest.py` and `test_provenance_uses.py`, and
`test_committed_meta.py` (both committed artifacts' data dictionaries and
the space artifact's formula definitions equal a fresh build's). Missed:
the ground defaults' guard (Open), the committed artifacts beyond those
blocks (the promotion page) and the conclusion's numbers (the conclusions
page).

**If this changes, update here.** A module added or split; a dial block;
the artifact's top-level shape; the anchor rule.

**Drill down.** `data_center/README.md`, `data_center/CURRENT_STATE.md`,
the `code/src/data_center/__init__.py` and `engine.py` docstrings,
`code/README.md` (the space and ground JSON contracts),
`docs/adr/003-ground-reference-anchored-to-deployed-year-cohort.md`.
