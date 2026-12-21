# Product case

**Maturity.** Built and promoted: the package, its shipped scenario and its
tests stand, and a regeneration test guards its promoted artifact. Checked
against `main` at 5449106, 2026-10-14.

**Health.** By module; the piece's own Health is open, since its other
modules were never assessed:
- `constants.py`: strained: guarded, but its catalog spells other homes'
  numbers and the artifact's layout.
- `monte_carlo.py`: strained: a sound, deterministic core that reads classes
  by tuple position.
- `json_output.py`: strained: correct and guarded; several concerns, each
  field's formula named by hand.
- `config.py`: strained: a strict, sound config beside a second concern, its
  input manifest.
- `engineering.py`, `offers.py`, `checks.py`, `engine.py`: open, never
  assessed.

**Role.** The communications market view, its own model on the engineering
artifact (ADR 012): what the network the Iridium model builds would sell at
the investor's prices held flat, to four classes side by side: the small
terminal, the mounted terminal, minimal-packet IoT and data IoT. It sells no
phone class. It reads only the promoted Iridium artifact, as JSON, its schema
pinned and its SHA-256 recorded; nothing it computes feeds the engineering
model. Each class's customers come from a demand curve anchored on Iridium's
customers and ARPU today, in every drawn market and at the central market
(each market response at the middle of its range). A terminal sells up to its
seats; an IoT class is uncapped, its sales held to IoT's room by the usable
test, and no IoT count is ever set. The candidates hold every price at its
start price, so the pick chooses only each IoT class's usage: the highest
median revenue over the reported years among the candidates usable in at
least the robust floor's share of the drawn markets, or, when none is, the
most usable candidate, warned. The headline is the pick at the central
market; the spreads place it among the drawn markets.

**Serves.** Objective 1 (what the network would sell in years 5 to 10, read
beside the engineering case and never added to it), objective 2 (every input
an input cell with its claim and status, every number under the headline's
years a provenance cell, every published number named by a formula of the
product case's own catalog), objective 3 (the market machinery lives only
here and optimizes one thing) and objective 5 (the four classes side by
side).

**Edges.**
- In: `code/scenarios/product_case.yaml` (the prices, each class's usage path
  and IoT usage scales, the market's draws, seed and three ranges, the
  floors; data IoT's price is twice minimal-packet IoT's, never a setting, and
  a key that sets an IoT count is refused at load); the named constants in
  `constants.py` (the demand curve's anchors, the conventions, the defaults);
  and the Iridium artifact the scenario names (`engineering_artifact_path`),
  read once as bytes, hashed and parsed by `engineering_view_from_bytes`: per
  reported year the living fleet and its annual cost, each terminal's
  whole-fleet people, the phone class's useful beams and IoT's three rooms;
  once, each terminal's beam pool, rate and busy-hour share, the message and
  burst sizes, the airtime and the coverage floor year.
- Out: the product case's artifact (schema `product-case-v1`), written by
  `python -m product_case.json_output` (the promotion page). Its default
  path, `communications/models/product_case/default.json`, is reserved for
  the shipped scenario. In code,
  `run_product_case(config, engineering)` returns a `ProductCaseRun`.
- It imports `common` alone (the shared-core page), never `communications` or
  `data_center`, and none of those three imports it (ADR 012). From `common`
  it imports private names of `common.input_manifest` (`_cell` and
  `_spec_cell` in `json_output.py`, `_field_description` in `config.py`), and
  keeps its own cell builder, since `common.provenance.cell` reads the data
  center's catalog (Open: R4).
- The reader parses the Iridium artifact untyped, then validates the slices
  it reads, so a repeated year or class in valid JSON is not refused: the
  year and class lookups keep the last (`by_year`, `by_class`), the terminal
  pool the first (`_terminal_pool`), so repeated keys change a result by
  their order (R11). It is a projection of the fields this model reads and
  nothing else, in a package nothing may import, so a second model cannot
  reuse it (Q5).

**Modules** (`code/src/product_case/`):

| Module | Owns |
|---|---|
| `constants.py` | the enums (`ProductClass`, `ClassKind`, `UsableTest`, `PickBasis`, `RunState`, `SpreadField`, `SpreadNullReason`, `ProductCaseFormula`), the demand curve's anchors (`DEMAND_ANCHORS`), the conventions, every `*_DEFAULT`, the two schema versions and the formula catalog (`FORMULA_CATALOG`) |
| `config.py` | the frozen `ProductCaseConfig`, `load_product_case_config`, and each input's cell spec (`SCENARIO_SPECS`, `CONSTANT_INPUTS`) |
| `engineering.py` | the one reader of the Iridium artifact (`engineering_view_from_bytes`) and the network it gives each reported year (`EngineeringView`, `build_engineering_view`) |
| `offers.py` | the choice grid (`choice_grid`) and each choice's prices, usage, service and per-device loads before any market (`choice_offers`) |
| `monte_carlo.py` | the markets (`draw_markets`, `central_market`), each choice over the draws and at the central market (`summarize_grid`, `outcome_in_market`), the fronts, the pick and its spreads (`fronts_of`, `pick_of`, `spreads_of`); the one product-case module that imports numpy |
| `checks.py` | believability, the run's warnings and the invariants |
| `engine.py` | the entry, `run_product_case` |
| `json_output.py` | the artifact (`ProductCaseArtifact`, `build_product_case_artifact`) and its command |

**Patterns.** Kept: frozen typed records inside and Pydantic at the
artifact's edge; failures as values; determinism by seed; one evaluation for
the headline and the draws; refusals that name their field; the engineering
model read only through its promoted artifact, its bytes hashed and its
schema pinned. Broken, each in Open: classes as tuple positions (R2); the
source's keys past its mapper (R11); published prose restating numbers owned
elsewhere, and a view that computes (R10); each value's basis kept twice, as
prose (R14); history in docstrings (R20).

**Terms.** product case, engineering case, device class, minimal-packet IoT,
data IoT, margin, provenance cell, the typical market (the code's central
market), usable market, the pick, IoT's room, device capacity, seats (see
`CONTEXT.md`). The method's other words (a candidate, the usable test, a
usage scale, the fronts) are defined in the package docstring, not in the
glossary.

**State.**
- Promoted: the default artifact is the shipped scenario's run on the
  committed Iridium artifact, whose SHA-256 it records.
- The method runs in nine steps, listed in the package docstring; steps 3 to 9
  carry their formulas in symbols and units in `monte_carlo.py`'s module
  docstring, and each formula is a catalog entry the artifact publishes
  (`meta.formulas`).
- What stops the usage: the robust floor, the median's peak, or the top of an
  IoT class's usage list, where the pick then sits on an upper usage edge,
  warned. The stated line on it names this run's pick (`assumptions`).
- IoT's room, which the usable test holds IoT's sales to, rides the phone
  class's useful beams, the beams lit over inhabited cells, so it counts no
  beam over oceans or empty land: a conservative basis, as in the Iridium
  artifact. The beams there are upside the case does not count; its stated
  line on the room says so.
- The artifact's blocks: `metadata` (the Iridium artifact read: its path,
  schema, stamp and SHA-256), `inputs` (every input an input cell: the
  scenario's, the constants' and the values read from the Iridium artifact),
  `network`, `choices` (every choice's summary), `fronts`, `pick`, `headline`
  (the pick at the central market: the market's three responses, then each
  reported year's four classes side by side and its totals, every number
  under `headline.years` a provenance cell but the year), `spreads` (each
  field over the pick's usable draws and over all draws, with the
  headline's rank; the all-draw basis's label,
  `spreads.all_draws_basis.label`), `meta` (the formulas, the validation
  results, the data dictionary, the worked queries and the source statuses)
  and `assumptions` (the stated lines, each built from the run). No total of
  customers is published: people and devices never add.
- The checks: believability per class and year, a warning that never
  refuses; the run's three warnings (an upper usage edge, the fallback, a
  central market unusable for the pick); and the invariants, which refuse
  the run (whole customers, terminals within their seats, revenue, the pick
  at the start prices and on the candidates' front, the headline's usable
  flag, every number finite).
- The same scenario and Iridium artifact give the same bytes on this
  platform (the package docstring says why, and where another platform could
  differ).
- Decided in more than one place, each in Open: the terminal-capped rule, in
  `CLASS_KIND` and again by tuple position (R2); the run's state, a pick or
  none, named `NO_USABLE_CHOICE` in `engine.py` and re-checked while the
  artifact is built (R13); a class outcome as a kind beside optional blocks
  (`ClassOutcome`), and a spread as nullable percentiles beside a reason
  (`BasisSpread`) (R13).

**Size.** At c2d42f2, the last assessment's commit (`code/` unchanged at
7e44514): past the second line, `constants.py`, `monte_carlo.py`,
`json_output.py` and `config.py`; past the first, `checks.py`; the rest
under the first.

**Open.**
- **Boxes to come**, each in `.agent/LATER.md` (local): the phone as its own
  product model (L3); every year FY2031 to FY2036, where the scenario reports
  four (L4); the terminals' upload in IoT's room, which waits on the
  terminal-uplink research (L5).
- **The assessment's findings**, each a reshape, ranked as work items R1 to
  R24 beside the investor's decisions Q1 to Q14 in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - `constants.py`:
    - The formula catalog restates numbers whose homes are elsewhere
      (`FORMULA_CATALOG`: the demand anchors these constants own, and the
      coverage floor, message size and airtime the Iridium artifact owns), and
      no test ties a literal to its home: each text interpolates its homes, or
      a test ties each literal (R10).
    - Each value's basis kept in two homes, which have drifted (the
      constants' docstrings against the cell specs' rationales in
      `config.py`): one typed basis (R14), on Q2.
    - The source's keys in the bottom layer (`TERMINAL_DEVICE_CLASS`,
      `PHONE_DEVICE_CLASS`, read by `offers.py` and `json_output.py`): the
      source's words in `engineering.py` alone (R11).
    - `SpreadField` flattens class and metric, mapped back by hand
      (`_SPREAD_FIELD_CLASS` in `checks.py`): class-and-metric data (R2).
    - The source class as text: `SourceStatus` has no investor-set member, so
      investor-set lives in docstrings: a typed basis (R14), on Q2.
    - The default scenario in three homes (the `*_DEFAULT` constants, the
      default factories in `config.py`, the YAML), tied by one test: one
      default scenario object (R9).
    - An unused logger: the planned cleanup (R24).
  - `monte_carlo.py`:
    - Classes as tuple positions (`_year_arrays`, `_year_outcome`,
      `_field_values`, `_terminal_position`), the terminal-capped rule decided
      in `CLASS_KIND` and again by position: classes keyed by `ProductClass`,
      `ClassKind`'s rule dispatched, before any class is added (R2).
    - The run's shared records (`DrawsFailing` among them) inside the module
      that makes them, read by `checks.py`, `engine.py` and `json_output.py`:
      a records module beneath them (R9).
    - Several concerns in one file: the draws, the evaluation over the draws and
      at the central market, the reductions, the fronts and the pick, the
      spreads: concern modules behind today's functions (R9).
    - One state as several fields (`ClassOutcome`, `BasisSpread`, the none
      `pick_of` returns): a class outcome per kind, a spread that is
      percentiles or a reason, a run result per state (R13).
    - The enum-keyed frozen record written three times (`DrawsFailing`,
      `_Failures`, and `EndPrices` in `offers.py`): one type (R7).
    - Recomputation and joins: the pick evaluated at the central market more
      than once (`central_market`, `spreads_of`): evaluated once (R9).
    - The whole config passed where one block is read: each box takes its
      block (R9).
    - History in docstrings (round numbers, design decision IDs, review
      codes): the planned cleanup (R20).
  - `json_output.py`:
    - Several concerns in one hub (the schema, the input cells, the mapping of
      the run, the stated lines, the command): each apart (R9).
    - Each published field's formula, sources and unit named by hand
      (`_cell_of` calls, `_SOURCES`, units as strings): owned by the catalog
      module (R9); the cell builder, `common`'s (R4).
    - The Iridium artifact's places re-spelled (`_engineering_cells`): the
      reader hands each value over with its typed place (R11).
    - Private names from `common` (`_cell`, `_spec_cell`): public builders
      (R4).
    - The view computes, joins and searches (`_assumptions` computes the run
      rates the constants and the config also state, joins the pick's
      summary, searches the headline's IoT classes): computed once, where the
      anchors live (R10).
    - The run's state and the class kind re-decided while the artifact is
      built: a run result typed per state (R13).
    - A stringly rule: a kind's uses dropped by path prefix
      (`_OTHER_KINDS_USES`), prose told from paths by a space: typed catalog
      paths (R9).
    - Review codes in docstrings: the planned cleanup (R20).
  - `config.py`:
    - Two concerns: the config and an input manifest (`SCENARIO_SPECS`,
      `scenario_inputs`): the manifest its own module (R9).
    - Each value's basis kept twice, drifted from the constants' (as above):
      one typed basis (R14), on Q2.
    - Investor-set only as prose: a typed basis (R14), on Q2.
    - A private import from `common` (`_field_description`) and a workaround
      for `_spec_cell`'s comparison (`ScenarioInput`): public builders (R4).
    - Stringly paths, and the config-to-cells walk (`_leaf`,
      `scenario_inputs`), one of several homes: one walk in `common` (R4).
    - Minor near-copies: the two usage dials' validator
      (`_scales_open_at_one_and_rise`) and the default factories: the planned
      cleanup (R24).

**Tests.** `code/tests/product_case/`. The end-to-end specification is
`test_end_to_end.py`: a synthetic Iridium artifact and a small scenario
through the command to the artifact
(`test_every_choice_reads_in_one_market_and_the_headline_is_the_pick_there`,
`test_the_stated_assumptions_are_the_runs_line_by_line`,
`test_every_number_is_linked_to_its_formula`,
`test_a_central_market_unusable_for_the_pick_is_published_and_warned`,
`test_a_believability_flag_never_refuses`), with `test_json_output.py`
(`test_the_synthetic_case_promotes_and_a_second_promotion_is_byte_identical`,
`test_each_refusal_is_one_error_line_exit_1_and_no_file`). Round 3 of the
scratch exploration is reproduced on its own fixtures (`test_reproduction.py`).
The promoted artifact has `test_committed_artifact.py`: the regeneration
test (`test_the_committed_product_case_equals_a_fresh_promotion`, the only
test that freezes its numbers; it names both SHA-256s when the Iridium
artifact moved) and its worked queries
(`test_the_committed_artifacts_worked_queries_answer_in_their_stated_shape`).
The code defaults equal the shipped scenario
(`test_the_code_defaults_equal_the_shipped_scenario_file`); no IoT count is
ever set (`test_an_iot_count_in_the_scenario_is_refused_naming_the_field`,
`test_iot_customers_move_with_the_draw_and_the_year`); the package stays
apart (`test_the_product_case_imports_common_alone`,
`test_only_the_monte_carlo_imports_numpy`,
`test_comms_src_does_not_import_the_product_case`,
`test_common_modules_do_not_import_the_product_case`). Around them:
`test_config.py`, `test_engineering.py`, `test_offers.py`,
`test_monte_carlo.py`, `test_fronts_and_spreads.py`, `test_checks.py`,
`test_run_product_case.py` and `test_claim_citations.py`. Missed: no test
checks that `data_center`
never imports the product case; no test ties the terminals' prices to the
Iridium scenario's (one price list, the assumptions page).

**If this changes, update here.** A module, a step of the method or the
pick's rule; the artifact's blocks or schema; the command or its refusals;
the Iridium fields it reads or the schema it pins
(`ENGINEERING_SCHEMA_VERSION`).

**Drill down.** The `code/src/product_case/__init__.py` docstring (the nine
steps, what stops the usage, the investor's words, how to run it, where each
number goes, determinism) and each module's; ADRs 010, 011 and 012; the
source-ledger rows `COMM-722` to `COMM-726`; the product-case design,
`.agent/lifecycle/design_product_case_code_10_06.md` (local); round 3 of the
scratch exploration, `.agent/other/run_product_case_scratch_10_06/` (local).
