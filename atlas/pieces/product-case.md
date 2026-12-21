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
- The reader refuses no repeated entry: when the Iridium artifact lists a
  year or a class twice, the year and class lookups keep the last (`by_year`,
  `by_class`) and the terminal pool the first (`_terminal_pool`), so a result
  turns on their order (Open: R11). It holds only the fields this model reads,
  in a package no other imports, so a second model on the artifact brings its
  own reader until the investor settles one shared contract (Q5).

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
schema pinned. Broken, each in Open: classes as tuple positions (R2); generic
jobs copied (R7); published prose restating numbers owned elsewhere, and a
view that computes (R10); the source's keys past its mapper (R11); one state
as several fields (R13); each value's basis kept twice, as prose (R14); every
`ValueError` an expected failure (R19); history in docstrings (R20).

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
- States decided in more than one place, each in Open: the terminal-capped
  rule (R2); the run's state, a class outcome and a spread (R13).

**Size.** At c2d42f2, the last assessment's commit (`code/` unchanged at
7e44514): past the second line, `constants.py`, `monte_carlo.py`,
`json_output.py` and `config.py`; past the first, `checks.py`; the rest
under the first.

**Open.**
- **Boxes to come**, each in `.agent/LATER.md` (local): the phone as its own
  product model (L3); every year FY2031 to FY2036, where the scenario reports
  four (L4); the terminals' upload in IoT's room, which waits on the
  terminal-uplink research (L5).
- **What new code needs first**, by what it is. The work items (R) and the
  investor's decisions (Q) are the assessment's, in full in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - Another model on the Iridium artifact (the backup phone as its own
    product, L3; what positioning receivers pay): a new package beside this
    one, on `common` alone, that touches no assessed module:
    - R6 first, or its own import and numpy guards in its first change (the
      map, Open, cross-cutting).
    - Then R4 and R7's items in `common` (the shared-core page), or it
      writes one more copy each of the cell builder, the config-to-cells
      walk, the finite walker, the error reader and the reserved-path rule.
    - Its own reader of the artifact, with a test against the writer and
      repeated entries refused (Edges, Q5).
    - numpy only on Q1; draws in pure Python do not wait for it.
  - The backup phone's package, besides: what sets its billed units, the
    investor's (Q13). A fixed wholesale rate on a count set outside the
    model, which the assessment recommends, needs no draws; a price that
    demand answers does. Every seat sold at a flat price is no package but a
    class of the communications model (its page).
  - A product class sold here, or any service that takes IoT's room beside the
    two IoT classes (`_year_arrays` sums the room for exactly those): R2, then
    the parts of R9 it touches.
- **The assessment's findings**, by work item in the order they land here,
  each a reshape; a module past the second line takes new code only after
  its own:
  - **R9, each module holds several concerns,** `constants.py` first, since
    every module imports it:
    - `constants.py`: the formula catalog, most of the file, spells the
      artifact's layout from the bottom layer (`_HEADLINE_CLASS`,
      `_SPREAD_FIELD`): its own module beside the artifact's schema. The
      default scenario stands in three homes (the `*_DEFAULT` constants, the
      default factories in `config.py`, the YAML), tied by one test: one
      default scenario object.
    - `monte_carlo.py`: the draws, the evaluation over them and at the
      central market, the reductions, the fronts and the pick, and the
      spreads in one file: concern modules behind today's functions. The
      run's shared records (`DrawsFailing` among them) sit inside it, read by
      `checks.py`, `engine.py` and `json_output.py`: a records module beneath
      them. The whole config is passed where one block is read: each box
      takes its block. The pick is evaluated at the central market more than
      once (`summarize_grid`, `outcome_in_market`, `spreads_of`): once.
    - `json_output.py`: the schema, the input cells, the mapping of the run,
      the stated lines and the command in one hub: each apart. Each published
      field's formula, sources and unit are named by hand (`_cell_of` calls,
      `_SOURCES`, units as strings), a kind's uses are dropped by path prefix
      (`_OTHER_KINDS_USES`), and prose is told from paths by a space: the
      catalog's module owns them, its paths typed.
    - `config.py`: an input manifest beside the config (`SCENARIO_SPECS`,
      `scenario_inputs`): its own module.
  - **R11, with `constants.py`, the source's words past its reader:** the
    device-class keys in the bottom layer (`TERMINAL_DEVICE_CLASS`,
    `PHONE_DEVICE_CLASS`, read by `offers.py` and `json_output.py`), the
    Iridium artifact's places spelled again (`_engineering_cells`), repeated
    entries (Edges): `engineering.py` alone knows the source, hands each
    value over with its typed place and refuses a repeated year or class.
  - **R2, before any class is added, classes as tuple positions**
    (`_year_arrays`, `_year_outcome`, `_field_values`, `_terminal_position`):
    the terminal-capped rule stands in `CLASS_KIND` and again by position,
    and `SpreadField` flattens class and metric, mapped back by hand
    (`_SPREAD_FIELD_CLASS` in `checks.py`): classes keyed by `ProductClass`,
    `ClassKind`'s rule dispatched, the spreads as class-and-metric data.
  - **R13, one state as several fields** (`ClassOutcome`, a kind beside
    optional blocks; `BasisSpread`, nullable percentiles beside a reason; the
    none `pick_of` returns), the run's state and the class kind decided again
    while the artifact is built (`json_output.py`): a class outcome per kind,
    a spread that is percentiles or a reason, a run result per state.
  - **With the reshape of the module each sits in:**
    - R4, `common`'s private names (Edges), a workaround for `_spec_cell`'s
      comparison (`ScenarioInput`), and string paths with a config-to-cells
      walk of its own (`_leaf`, `scenario_inputs`): `common`'s public
      builders and its one walk.
    - R7, generic jobs to one home in `common`: the enum-keyed frozen record
      written three times (`DrawsFailing`, `_Failures`, `EndPrices` in
      `offers.py`), the finite walker in `checks.py`, `_first_error` in
      `engineering.py` and `_refuse_reserved_default`.
    - R10, numbers restated away from their homes, no test tying one to its
      home: in `FORMULA_CATALOG`, the demand anchors these constants own and
      the message and burst sizes and airtime the Iridium artifact owns; and
      IoT's run rates, typed in `constants.py` and `config.py` and computed
      in `_assumptions`, a view that also joins the pick's summary and
      searches the headline's classes: each text interpolates its homes, or
      a test ties each literal, and a number is computed once, where the
      anchors live.
    - R19, every `ValueError` an expected failure at the command (the
      shared-core page).
  - **The planned cleanup, last:**
    - R14, on Q2 and before any docstring is trimmed: each value's basis is
      kept in two homes that have drifted (the constants' docstrings, the
      rationales in `config.py`), its source class only as text, since
      `SourceStatus` has no investor-set member: one typed basis.
    - R20, history in docstrings (round numbers, design decision IDs, review
      codes), in `monte_carlo.py` and `json_output.py`.
    - R22, tests that reach a private (`_basis_spread`) or repeat an
      end-to-end check.
    - R24, an unused logger in `constants.py`, one validator written twice
      over the two usage dials (`_scales_open_at_one_and_rise`), and the
      near-copy default factories.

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
