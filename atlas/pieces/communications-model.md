# Communications model

**Maturity.** Built and stable for the Iridium model: a frozen suite, a
regenerated artifact that matches the committed one, and a committed
saturation curve its drift tests rebuild. The High-Bandwidth Cellular Pure
Play family is on hold. IoT is published as capacity (ADR 011, `iridium-v7`);
the product case (ADR 012) is built as its own model on this model's
artifact and promoted (the product-case page). Checked against `main`
at 5449106, 2026-10-14.

**Health.** By module; the piece's own Health is open, since its other
modules were never assessed:
- `saturation.py`: unsound: sound, proven arithmetic, but a new class, tier
  or geometry reader needs its redesign first.
- `saturation_curve.py`: strained: a clean typed boundary that holds several
  concerns and restates the computation's rules.
- `engine.py`: strained: a proven loop whose contract is the whole config,
  launch pricing inside.
- `iridium.py`: strained: proven, but many boxes in one file, a view in the
  core.
- `constants.py`: strained: one home for the values, but a hub of keys,
  concerns and published prose.
- `config.py`, `ground.py`, `json_output.py`: open, never assessed.

**Role.** Models a Neutron-launched communications constellation as model
families on one shared fleet-and-cost loop: each family hands the loop its
deployment rule (how many satellites a year adds, and how many of them
replace retiring cohorts) and builds its own record beside the shared one.
The Iridium model, the published family in the MSS lane, flies every comms
launch the cadence share allows, with no target and no cap; reads the people
of the small terminal, the mounted terminal and the phone class (its three
people classes) from the promoted saturation curve (the useful co-channel
beams a shell keeps lit over the places people live, computed once at the
25 m^2 reference panel with the band in full-time use) times the downlink
share and the panel factor, over each class's busy-hour load per person;
and sells every seat of each of the three at its flat price, side by side in
one run. Each class's column is the whole fleet sold to that class alone,
with its own margin against the year's whole-fleet annualized cost, so the
columns are never summed (ADR 006; the map's invariants). Beside the
cadence it reports each class's saturation number where its rows reach one,
its spectrum bound, never a cap. The saturation module computes the curve;
the cellular family runs the treadmill.

**Serves.** Objective 1 (the all-in question for communications) and
objective 2 (`COMM-*` claims behind the defaults; the artifact states its
assumptions).

**Edges.**
- In: `code/scenarios/iridium.yaml` (overrides of shared dials: the all-in
  `comms_cadence.share_of_fleet`, a flat launch cost,
  `satellite.satellites_per_launch` and a flat satellite build cost; and the
  `iridium` block: the held spectrum, the panel `aperture_m2`, the label,
  the `saturation` block with the downlink share and the curve's path, and
  the `arpu` block with the three monthly prices); the named constants in
  `constants.py` (each class's usage and spectral efficiency, the shell, each
  IoT class's reference usage and the IoT room's constants); the promoted
  curve, read and identity-checked; the
  cadence spine and cohort cliff from `code/src/common/`, never
  `data_center`.
- The curve's own inputs: the held spectrum, the named constants
  `SaturationInputs` reads (the assumptions page's Iridium checklist names
  them) and the shipped population grid
  `communications/data/ghs_pop_e2030_0p25deg.npz` (ADR 009). Its published
  texts (the method and stated limits among them) are code too, so an edit
  to one calls for re-promoting the curve (the same checklist, step 3).
- Out: `communications/models/iridium/saturation_curve.json`, written by
  `python -m communications.saturation` (a heavy run, the charter's Project
  rules), and `communications/models/iridium/default.json`, written by
  `python -m communications.json_output` (the promotion page). In code,
  `run_iridium_model(config, curve)` returns an `IridiumRun` (the shared
  fleet record and the Iridium record); the cellular entry,
  `run_comms_model(config)`, returns a `CellularRun` and has no command-line
  caller. All plain numbers, no provenance cells. The product case reads the
  Iridium artifact (its bytes, hashed) and never feeds this model (ADR 012).
- Inside, imports run from the constants to the config, then the loop, the
  ground comparison and the curve's contract, then the Iridium family, then
  the two commands; the curve's producer imports the family that reads the
  curve (`saturation.py` narrows its scenario through
  `communications.iridium.iridium_dials_of`), and the curve's contract takes
  that family's dials (`saturation_inputs_for` on `IridiumDials`) (Open: R1).

**Modules** (`code/src/communications/`):

| Module | Owns |
|---|---|
| `config.py` | the frozen `CommsConfig` and its blocks (the Iridium ones: `IridiumDials`, `SaturationDials`, `IridiumArpuDials`), cross-field validators, `load_comms_config` |
| `constants.py` | every default and named constant, one section per family (to change one, the assumptions page's checklist) |
| `engine.py` | the shared fleet-and-cost loop (`run_fleet_loop`, `DeploymentRule`, `FleetTrajectory`), `margin_pct`, and the cellular family (`run_comms_model`, the treadmill) |
| `iridium.py` | the Iridium family: `iridium_dials_of`, `full_cadence_rule`, `run_iridium_model`, its record, the readings, IoT's room and each IoT class's capacity (`iot_room`), the marginal intervals and the stated assumptions (`_assumptions`) |
| `saturation.py` | the saturation curve's computation and its command; the one communications module that imports numpy, the product case's Monte Carlo the other (ADR 010 as ADR 012 widens it) |
| `saturation_curve.py` | the curve's contract: `SaturationInputs`, `SaturationCurve`, `load_saturation_curve`, the identity check `check_curve_matches`, and the readings at any fleet |
| `ground.py` | the cellular family's two-regime ground comparison (no production caller yet) |
| `json_output.py` | the Iridium artifact and its promotion command |

**Adding a family.** A family module whose deployment rule runs on the
shared loop and whose record sits beside the shared one (the map's flow for
a new application or family adds the thesis first);
`communications/design.md` gives the steps. A market view is a separate
model on the engineering artifact (ADR 012).

**Patterns.** Kept: frozen typed records inside and Pydantic at the
commands' edge; families on one shared loop, each by its deployment rule;
every promotion through the shared rollback writer; the curve read back
through a strict loader and the identity check; determinism by seed; class
order by `DeviceClass`. Broken, each in Open: generic jobs copied (R7);
published texts restating numbers owned elsewhere (R10); the claim trail as
docstring prose (R14); states decided in more than one module (R1, R3,
R13); the clock and the machine read in the computation (R18); every
`ValueError` an expected failure (R19); history and local document codes in
docstrings (R20).

**Terms.** the Iridium model, High-Bandwidth Cellular Pure Play model, the
three lanes, device class, frequency versus bandwidth, coverage floor,
saturation, saturation number, saturation curve, useful beams, maximum use,
ocean factor, panel factor, downlink share, readings, marginal interval,
minimal-packet IoT, data IoT, treadmill, full sell-through, all-in
deployment, equality tripwire, engineering case, product case (see
`CONTEXT.md`).

**State.**
- The published artifact carries the three people classes side by side
  (the small terminal, the mounted terminal, the phone class), each column
  the whole fleet sold to that class alone (Role): each class's price,
  usage and physics, its markers from the curve and the limit that binds at
  the horizon's end; each IoT class's engineering usage (`iot_classes`); per
  year the shared fleet and cost beside each class's useful beams, people,
  revenue and own margin, and IoT's room with each IoT class's capacity;
  then the readings at four fleets (the coverage floor, the retired cap kept
  for comparison, the horizon-end reach and the steady state), each with
  IoT's room, each class's marginal intervals and the stated assumptions.
  The headline reads are on the promotion page.
- The fleet is the cadence's: every comms launch the share allows times the
  satellites per launch, under the cohort cliff. The coverage floor gates
  every sale: nothing is sold in a year whose living fleet is below it. On
  the Iridium path it is 375 satellites, `IRIDIUM_COVERAGE_FLOOR_SATELLITES`,
  a named constant beside the shell: the investor's polar shell of
  2026-12-13, 450 km at 86.4 degrees, Iridium NEXT's inclination
  (`COMM-635`), for the service Rocket Lab says it will keep across all
  latitudes (`COMM-730`), a Walker Star by the coverage study's own rule.
  Its basis is the polar column of `COMM-727`, simulated for a 90 degree
  Star over the band within 55 degrees of latitude, the polar caps covered
  at least as densely (an inference, not simulated): an engineering
  decision, its bounds on the ledger's coverage-floor row. The 340 default
  is the on-hold cellular family's, and the shared loop measures every run's
  `FleetYear.coverage_fraction` against it, a field no module reads (Open:
  R1).
- People are the curve's capacity at the year's living fleet, times the
  downlink share and the panel factor, over each class's busy-hour load;
  beams over ocean and empty land carry no one. Each class's usage and
  spectral efficiency are named constants, not settings, and the curve is
  computed at them (the assumptions page's Iridium checklist).
- IoT is capacity (ADR 011): for every year and every reading the artifact
  publishes IoT's room on the phone class's useful beams in the uplink's
  share of the frame, and each IoT class's device capacity alone at its
  engineering usage (the least of the payload, access and tone views at
  their conservative ends, with the view that binds), null below the
  coverage floor; never a count sold, a price or revenue, and the two
  capacities never add. Government is left out of revenue.
- One beam's data pool caps one person's rate; beam reuse multiplies the
  people served, not that rate.
- Operations cost is an explicit zero, stated in the artifact.
- The cellular family is the config default (no `iridium` block), with no
  scenario file or artifact; the equality tripwire runs it beside the
  Iridium family.
- Each class's usage is a named constant the curve is computed at, so a
  seat's service is the same in every year while each added satellite
  reaches fewer people and the fleet's cost a seat rises. The investor ruled
  (2026-10-12) that the conclusions state this plainly beside each class's
  revenue rising every year, and that the product case (ADR 012) carries
  the service that improves (its usage paths rise year by year).
  `communications/how_it_works.md` states both: its section "Fleet Costs And
  Engineering Economics" and the product case's tables in "How The Product
  Case Models Demand".
- Decided in more than one module, each in Open: the family (the config's
  validator, `run_comms_model`, `iridium_dials_of`: R1); a curve's kind
  (flags in `saturation.py`, again in `check_curve_complete`: R3); a null
  marker, not reached or not measurable (R13); below the floor, a year's
  people zero while a reading's are carried (R8).

**Size.** At c2d42f2, the last assessment's commit (`code/` unchanged at
7e44514): past the second line, `saturation.py`, `saturation_curve.py`,
`iridium.py`, `engine.py` and `constants.py`; past the first,
`json_output.py` and `config.py`; `ground.py` under the first.

**Open.**
- Whether the small and mounted terminals' upload carries every seat is an
  open local research wiki, `.agent/other/wiki_terminal_uplink/` (local).
- The phone class needs the band in standard phone chipsets (the stated
  ecosystem assumption, published in the artifact).
- A researched operations line in place of the zero is a documented
  extension.
- The High-Bandwidth Cellular family is on hold, not concluded: keep it and
  its tripwire.
- The cellular record's field names say "gross margin" for a full-cost
  margin (`arpu_gross_margin_pct`, `cost_plus_gross_margin_pct`), outside
  the data-center rename.
- The artifacts' shortfall against ADR 002: the map, Open.
- **The assessment's findings**, each a reshape unless marked, ranked as
  work items R1 to R24 beside the investor's decisions Q1 to Q14 in
  `.agent/lifecycle/preanalysis_large_modules_12_21.md` (local):
  - `saturation.py` (its findings under R3 are its redesign):
    - Several concerns in one module: the grid's boundary
      (`load_population_grid`), the demand cells, the shell and beam geometry
      with the pair search, the phone allocation, the directional rules, the
      interference trim, process supervision, the curve's assembly, the
      published texts and the command: each concern a module with its own
      contract, the arithmetic moved unchanged (R3).
    - A curve's kind is flags, decided in two modules (`_CurveKey`, a
      `_CurvePlan`'s point beside its key, the branches of
      `compute_saturation` and `_class_plan`; again in
      `check_curve_complete`): one typed curve spec beneath both (R3).
    - The tests reach private names past the module's declared seams (the
      shared `conftest.py` builds the Iridium tests' curves through
      `_markers`): the seams move into the boxes' contracts (R3).
    - The markers' rule is pure Python behind numpy (`_markers`,
      `_elasticity`), so the loader checks only necessary conditions
      (`_check_markers_on_rows`): the rule beneath both modules, the loader
      re-deriving it (R3).
    - The command narrows its scenario through the family that reads the
      curve (`iridium_dials_of`): the curve's inputs from a family-neutral way
      in (R1).
    - Process supervision, a memory-tiered process pool, is a private job of
      the domain module (`_run_sweep`, `_run_pool`, `_worker_count`), reading
      the machine where it decides: a generic sweep scheduler, its budget and
      CPU count passed in (R3).
    - A heavy run that cannot resume: `_run_sweep` holds every result in
      memory and the checks run after the whole sweep: a per-task record
      written at the edge (R3).
    - The published texts are built inside the computation (`_method`,
      `_stated_limits`, `_curve_limits`, `_unplaced_marker_limits`): texts that
      read facts already decided (R3).
    - A null marker with two meanings, not reached or not measurable
      (`elasticity_under_0p25_fleet`, `fleet_at_90pct_of_maximum_use`),
      re-decided for the texts: a typed marker state, a change to the curve's
      schema (R13), on Q11.
    - The clock and the process's memory read in the core and stored in the
      curve (`compute_saturation`, `run_measurement`): the command measures
      around a pure computation, the measurement still published (R18).
    - A second home for the writer's refusals (`_check_destination`,
      `_own_mode`, held equal to `common.file_io`'s by a test): one pre-flight
      in `common` (R7).
    - Domain checks in the spine, input checked after the boundary
      (`compute_saturation` refuses what `SweepInputs` accepts): the checks
      into the contract (R3).
    - Docstrings past the standard, citing rules (D1 to D6 among them)
      defined only in local documents: a public home for the rules, then the
      planned cleanup (R20).
    - Every `ValueError` an expected failure at the command (`main`): an error
      base per package (R19).
    - The curve's identity covers its inputs, not its rules (the thresholds
      and `_WALKER_STAR_FROM_INCLINATION_DEG` sit outside `SaturationInputs`):
      when curves are added, the rules' version named in the curve, or the
      drift tests stated as the only guard (R3).
    - Test-only serving rules (the main-satellite and any-share arms of
      `_ServingRule`): their removal, on Q8 (R23).
    - A band point's shell and beam disagree (`_band_limits` scales the beam,
      `_band_plan` passes the central shell), latent: one shell a point in the
      geometry box (R3).
    - A frozen record mutated in place (`_Remaining`, drawn down by
      `_fill_band`): a mutable accumulator local to the fill (R3).
    - The grid's credit in two homes (`PopulationGrid` beside
      `_GRID_CITATIONS`): the planned cleanup (R24).
  - `saturation_curve.py`:
    - Several concerns: the contract's types, the defaults assembled from the
      constants, the file boundary (`load_saturation_curve`,
      `check_curve_complete`, `check_curve_matches`) and the readings, a stage
      of the Iridium model (`people_at`): three boxes, contract, boundary and
      readings (R3).
    - The contract binds the curve to whole enums, each class's usage inside
      (`SaturationInputs` takes one entry per `DeviceClass` and `BandName`;
      the readings take the load from the curve's parameters): a new class or
      tier edits both modules (R2).
    - The computation's rules restated (`check_curve_complete`,
      `_check_markers_on_rows`, `_check_rows_bounded`): the rules beneath both
      modules (R3).
    - A class's description over parallel maps (`CLASS_USAGE` and
      `CLASS_SE_CENTRAL` with two maps here, assembled by
      `_default_class_inputs`; `ClassInputs` repeating `ClassUsage`): one class
      profile (R2).
    - Generic jobs held privately (`_validation_summary`, held equal to
      `describe_failure` by a test; the strict reader
      `_object_refusing_repeated_keys`): one home each in `common` (R7).
    - The contract knows the Iridium family's config (`saturation_inputs_for`
      takes `IridiumDials`): a family-neutral way in (R1).
    - The shell geometry split across the two modules (`walker_shape` here;
      the pattern rule and the positions in `saturation.py`): one
      shell-geometry box, taking its observer points as input (R3).
    - Inputs it accepts that the computation refuses (`SweepInputs`): both
      checks into its validator (R3).
    - Near-copy curve types (`ClassCurve`, `BandCurve`, one validator twice):
      one curve type with a typed key, a change to the curve's schema (R3), on
      Q11.
    - Docstrings past the standard: the planned cleanup (R20).
    - Test-only public readings (`useful_beams_at`, `capacity_gbps_at`):
      their removal, their edge tests moved onto `people_at`, on Q8 (R23).
  - `engine.py`:
    - The loop's contract is the whole config, launch pricing inside:
      `run_fleet_loop` takes a `CommsConfig` and reads its blocks, the
      cellular coverage block among them, and `_comms_launches_for_year`
      prices each launch through `compute_launch_cost_musd`, keeping a bare
      number: a typed fleet spec and a per-year launch allowance (each year's
      fleet launches, the family's own and the price) passed in (R1).
    - The loop and the on-hold cellular family in one module (`cellular_rule`,
      `run_comms_model`, the treadmill), the family with no production
      caller: the family its own module, its tripwire kept (R1).
    - A cellular field on the shared record (`FleetYear.coverage_fraction`,
      State): off the shared record (R1).
    - The build-and-hold rule homed as cellular (`cellular_rule`), the
      replacement split written again in `full_cadence_rule`; a target is a
      count of satellites rounded up to whole launches
      (`_is_whole_launches`), the loop inferring launches by division: one
      generic rule that keeps planes, the payload limit, satellites and
      flights apart, and one split (R1).
    - One cohort held in three structures (the loop's lists, `_CohortBuild`,
      `FleetCohortCost`): one cohort type with its locked cost (R1).
    - Margin, rounding and units with several conventions (`margin_pct`
      against `_cellular_margin_pct`; `round_half_up` beside
      `_comms_launch_count`'s tolerance and the builtin rounding;
      `MUSD_TO_USD`): one home each, every published convention kept as a
      parameter (R7).
    - An input checked twice: `run_fleet_loop` re-checks
      `satellites_per_launch`, which the config bounds at load, and takes it
      beside the config that holds it: typed once (R1).
    - A limit logged, not carried (`build_cellular_record` warns when a served
      override exceeds capacity): a typed state, with the cellular family
      (R1).
    - Vocabulary: "gross" in the cellular record (above), "subscribers", and
      `comms_launches_flown_this_year` on the shared record for any fleet's
      launches: names with the reshape (R21).
  - `iridium.py`:
    - Many boxes in one module: the IoT box out first, then one reading
      concept, the stated assumptions to the view side, and the near-copy
      merge or a records module with them, since the first two moves alone
      leave it past the second line (R8).
    - The stated assumptions are a view inside the core (`_assumptions`
      composes the published paragraphs and alone reads many of the
      constants the module imports): to the view side (R8); its literals,
      R10.
    - The device class is not one concept (`_class_price` matches over three
      price fields; the class sentences in `_assumptions` by hand): one
      profile (R2).
    - Near-copy year and reading records (`_years`, `_reading`), "people"
      meaning two things: below the floor a year's people are zero while a
      reading's are carried: one reading-at-a-fleet concept, people carried
      and people sold as two fields (R8).
    - IoT capacity, a self-contained box housed in the family (`iot_room`,
      `_iot_class_capacity`, `_binding_view`, `_iot_class_records`), its
      capacity fields all None below the floor: its own module, first, since
      sharing beside IoT extends it (R8).
    - A generic guard written twice (`_first_non_finite`, and the same walk
      in `code/src/product_case/checks.py`): one walker in `common` (R7).
    - Family selection redone at each entry: `iridium_dials_of` re-validates
      the whole config on purpose, a guarantee
      `test_every_iridium_path_refuses_a_setting_a_model_copy_slipped_past_the_validators`
      holds: a config per family, selected once at load, the guarantee kept
      (R1).
    - Configuration reached for, not passed in (constants read as module
      globals; the floor both passed and read): passed in with the class
      profile (R2).
    - Categories and one-of states held loosely (`ClassRecord`'s
      `saturation_number` beside `saturation_not_reached_by`, the
      `ReadingRecord` label a string, maps for keys known at design time):
      typed states (R8).
    - Two routes for constants into the artifact (`IridiumRecord` copies
      some; `communications.json_output` reads others directly): one route
      (R11).
  - `constants.py`:
    - Several concerns under banners alone (the domain keys, two usage
      concepts, two other modules' state enums, the run window, the shell,
      the cellular dials, the physics, the prices, IoT, the grid's identity,
      the curve's inputs, a long `__all__`): by concept, the investor's values
      unmoved (R12).
    - The device class a spread of prefixed scalars (`PHONE_CLASS_SE_CENTRAL`
      among them), assembled into `CLASS_USAGE` and `CLASS_SE_CENTRAL`: one
      typed profile per class (R2).
    - Published texts restate other constants as literals
      (`ORBIT_SCENARIO_BASIS`, `ECOSYSTEM_ASSUMPTION_NOTE`,
      `PANEL_RULE_LIMITS_NOTE`), untested: each text interpolates its homes,
      or a test ties each literal (R10).
    - The shell and its floor are loose constants
      (`ORBIT_ALTITUDE_KM_SCENARIO`, `ORBIT_INCLINATION_DEG_SCENARIO`,
      `IRIDIUM_COVERAGE_FLOOR_SATELLITES`, `ELEVATION_MASK_DEG`,
      `ORBIT_SCENARIO_BASIS`), a second floor beside them
      (`SATELLITES_FOR_FULL_COVERAGE_DEFAULT`): a typed shell, so a second
      shell is one more instance (R12).
    - The claim trail as docstring prose in the source-class taxonomy, one
      value typed in the other (`ORBIT_SCENARIO_SOURCE_STATUS`): a typed basis
      (R14), on Q2.
    - Shared facts in one family's file: `MIN_FY` and the base-year and
      horizon defaults (`BASE_YEAR_DEFAULT`, `HORIZON_YEARS_DEFAULT`) match the
      data center's with no shared home, and the unit constants recur in the
      product case; `MAX_FY` and the horizon bounds differ by model, each for
      its reason, so they stay per model: the shared ones to one home (R7),
      the shared names a vocabulary item (R21).
    - Small items: an unused logger, avoided words in docstrings, and the
      Iridium scenario's defaults tied to the code in pieces, through test
      literals: the planned cleanup, and a defaults guard for the Iridium
      scenario that checks its inherited fields against the code and each
      approved override against its ledger value (R12).

**Tests.** `code/tests/communications/`. The end-to-end specifications are
`test_iridium_model.py` (the frozen run at the shipped scenario: fleets,
costs, every class's people, revenue and margins, the readings, IoT's room
and capacities and the intervals;
`test_regenerated_default_artifact_matches_committed`;
and the equality tripwire
`test_iridium_and_cellular_runs_share_the_fleet_and_cost_records`) and
`test_saturation.py` (the curve on synthetic worlds and on the real grid at
a coarse setting, the drift tests on the committed curve, the command's
refusals, numpy's confinement). Around them: `test_engine.py` (the shared
loop and the treadmill), `test_subscribers.py` (the cellular sizing and
served base), `test_config.py`, `test_ground.py`, `test_promotion_cli.py`,
`test_no_venture_cross_import.py` and `test_claim_citations.py` (every
`COMM-*` claim ID the communications code cites has its source-ledger
row). Missed: the suite never runs the
saturation command in full (the drift tests rebuild the committed curve's
check rows); the conclusion's numbers (the conclusions page).

**If this changes, update here.** A family added or retired; the shared
loop or a deployment rule; the curve's inputs, contract or command; the
artifact's blocks or schema, which the product case reads and pins (the
product-case page).

**Drill down.** The `code/src/communications/__init__.py` docstring and
each module's (`iridium.py`, `saturation.py` and `saturation_curve.py`
above all); ADRs 005 to 012; the artifact's `assumptions` and
`saturation.limits` by `jq`; the research note
`research/direct_communication/iridium_saturation_module.md`; the accepted
saturation design, `.agent/lifecycle/design_09_28.md` (local), and its
strategy, `.agent/lifecycle/strategy_09_29.md` (local), which the code
cites by name; the product-case design,
`.agent/lifecycle/design_product_case_code_10_06.md` (local).
