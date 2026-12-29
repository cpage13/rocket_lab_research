# Atlas map: Rocket Lab Research

The pieces of this repository as built, how they connect, what must stay
true, and where to start for each task. The charter (`AGENTS.md`) holds the
mission, rules and goals; each piece has its own page in `atlas/pieces/`.

## Rules of this atlas

- A page may be a sketch, but it states nothing untrue; what cannot be
  verified is marked open.
- A change to a piece updates its page in the same change (in a planned
  cycle, the part that changes it carries the page); the map and the
  charter are updated at acceptance.
- Pages hold what changes slowly; values, counts and schema versions live in
  the code, the scenarios and the promoted JSON. No history: changelogs and
  dated progress belong in git, `code/CHANGELOG.md` and `.agent/` (local).
- Every `.agent/` path (local) exists only in the investor's checkout; its
  mark sits on the path's own line.
- One home per fact. The charter owns the rules and goals; this map the
  edges, flows, invariants with their guards, and the open concerns no
  single piece owns; each piece page its piece's state, rules, procedures,
  open items and test gaps; the glossary words only (an ambiguity is a word
  conflict, never the state of work). A fact stated twice becomes a pointer.

## The pieces

| Piece | Holds | Page | Last assessed |
|---|---|---|---|
| Research wiki | `research/`: evidence, theses, catalogs, the source ledger | [research-wiki](pieces/research-wiki.md) | no code |
| Assumptions | the scenario files, the two assumptions ledgers, the stated assumptions | [assumptions](pieces/assumptions.md) | no code |
| Data-center model | `code/src/data_center/` | [data-center-model](pieces/data-center-model.md) | 2026-12-21, c2d42f2: its modules past the line check's second line; the rest never |
| Communications model | `code/src/communications/`: the Iridium model, its saturation curve, the on-hold cellular family | [communications-model](pieces/communications-model.md) | 2026-12-21, c2d42f2: its modules past the second line; the rest never |
| Product case | `code/src/product_case/`: the communications market view on the Iridium artifact | [product-case](pieces/product-case.md) | 2026-12-21, c2d42f2: its modules past the second line; the rest never |
| Shared core | `code/src/common/` | [shared-core](pieces/shared-core.md) | never |
| Promotion | the publishing commands, the gate, the writer, the promoted JSON | [promotion](pieces/promotion.md) | never as a piece |
| Conclusions | each application's verdict and its public documents | [conclusions](pieces/conclusions.md) | no code |
| Electron study | `electron/` and `research/rocket_lab/electron/scale/`: Electron's own launch prices at 24 to 400 launches a year, apart from the applications | [electron-study](pieces/electron-study.md) | never |

The line check: past 800 lines (its first line) a module's design is
questioned; past 1,200 (its second) the module is decomposed, never extended
as it is. Each assessed module's Health, Size and findings are on its piece's
page. The assessment's report ranks the findings as work items (R1 to R24),
gives the order they land in and holds the investor's decisions (the Qs, each
with its default until the investor decides):
`.agent/lifecycle/preanalysis_large_modules_12_21.md` (local).

## Reading trails by task

Before any task on a piece with active work in `.agent/INDEX.md` (local),
read the resume point it names: it holds what is decided but not built.

- **Get oriented:** `AGENTS.md`, this map, `CONTEXT.md`; then where the
  models stand: the promotion page's headline reads and, for communications,
  its page's State and Open and the product-case page's State.
- **Resume active work:** `.agent/INDEX.md` (local), then the resume point
  it names, through forge-recover, then that file's read list.
- **Answer a question about results, or draft a public piece:** the
  charter's Presentation, Public documents and Facts lines; for
  communications, the communications page's State and Open first; the
  conclusions page's public-document rules and guardrails; the value from
  the promoted JSON (query recipes on the promotion page); the claim's
  status in `research/SOURCE_INDEX.md`. A haircut of an engineering case is
  a linear division in the conclusion (the charter), never a model change;
  the market view is the product case's artifact (ADR 012; the product-case
  page).
- **Start new research, a new feasibility study or a new document:** the
  research-wiki page and its rules, then a search of `research/LIBRARY.md`
  and `research/SOURCE_INDEX.md`; only gaps get new research.
- **Change a dial:** the application's checklist on the assumptions page,
  then the model's page.
- **Work on the data center:** the data-center page, then
  `data_center/CURRENT_STATE.md`, `data_center/README.md`,
  `data_center/assumptions.md`, `data_center/conclusion.md`.
- **Work on communications, saturation or the product case:** the
  communications page (State and Open first), the product-case page and ADRs
  005 to 012; for active work, the resume point named in
  `.agent/INDEX.md` (local), through forge-recover. Then the folder's
  documents (`communications/CURRENT_STATE.md`, `communications/README.md`,
  `communications/assumptions.md`, `communications/conclusion.md`, its
  companion `communications/how_it_works.md`, `communications/design.md`),
  which tell both built models, the engineering case and the product case.
- **Work on the Electron study:** the electron-study page, then
  `electron/README.md`, `electron/conclusion.md` and `electron/tables.md`;
  its research starts at `research/rocket_lab/electron/scale/README.md`, and
  its claims are the `ELE-*` rows of `research/SOURCE_INDEX.md`.
- **Touch shared code:** the shared-core page; the frozen baselines of the
  data center, the Iridium model and the product case (its regeneration
  test) must hold.
- **Design new model code** under `code/src/` (a study's own script, beside its
  tables, waits for none of this). By what the code is, start at the page whose
  Open says what it needs reshaped or decided first:
  - A model on the promoted Iridium artifact (a market view, a phone sold as its
    own product, what positioning receivers pay): a new package beside
    `product_case`, never demand code in `communications`: the product-case
    page, then the shared-core page.
  - A people class or tier, a service on IoT's beams, a second fleet or a
    hosted payload: the communications page.
  - A backup phone: either of the two above, by what sets its billed units, the
    investor's decision (Q13): no model code for it until then.
  - A launch price of another shape: the shared-core page, its one home, then
    the communications and data-center pages, whose engines read it.

  The import guards already hold a new package or a split (Invariants, below).
  The order of work and where each study's code goes: the assessment's report
  (its path is above).
- **Review or test:** the invariants and their guards below, the suite view
  under Open, each page's Tests heading, and the charter's Quality bar.
- **Local research wikis**, each a folder directly in `.agent/other/` (local)
  that holds a catalog file named LIBRARY.md, at its top or in a wiki folder:
  - `.agent/other/flatellite_dimensions_09_29/` (local): how large a Flatellite (Rocket Lab's flat, stackable satellite, the body the Iridium model's panel stands for) can be, and how many stack per Neutron launch. Answer (validated; the counts derive from estimates, low confidence): a panel of at most 15.4 m^2 (about 4.1 by 4.0 m), which the investor approved as the panel; 15 per launch today, read at 53 degrees (11 to 20; about 12 on the polar shell's lift, `NTR-004`); on a block-upgraded Neutron (11 to 26), 16 with the stack kept in the fairing's cylinder (the investor's approved default; on the polar lift the top of the upgrade's range), 17 to 19 only if it rises into the nose. The published Iridium model flies the approved panel and 16 per launch (the communications page). Start at its LIBRARY.md.
  - `.agent/other/ground_infrastructure_2036/` (local): what a 2036 ground AI data center costs, line by line. Answer so far (its second wave, 2026-12-23): the model charges a whole building to five years; charged for five years of fifteen, the 2036 ground cohort costs about $5.2B, not $6.10B (`RLDC-GROUND-COST-BASIS`). Its front page's Status line is stale. Start at its LIBRARY.md.
  - `.agent/other/feasibility_dc_scale/` (local): whether the orbital data center comes near the ground's cost once solar, the radiator, Neutron and its second stage come off a production line. Answer so far (its conclusion, version 3a): everything counted, a 2036 launch costs about what the ground pays for the same work, 1.01 times it, and from 2037 a little less (2026-12-29). Its values are the data center's default since 2026-12-24, its weights for solar and the radiator since 2026-12-29. Its catalog is in its wiki folder; start at its README.md.
  - `.agent/other/starlink_ai1/` (local): do SpaceX's AI-1 specs match the model's mass and thermal ratios? Answer, on SpaceX's revealed specs: AI-1 matched on silicon and solar and beat the model on the radiator, whose deployed double-sided design the default now flies; published as `data_center/ai1_comparison.md`. Start at its LIBRARY.md.
  - `.agent/other/wiki_rklb_runway/` (local): how many years Rocket Lab could fund itself at its current burn if Neutron slips, with and without Iridium, beside Astra's burn. Answer (closed 2026-10-14, on filings to 2026-06-30): not like Astra; Rocket Lab burns about half its revenue where Astra burned 24 to 29 times its revenue, and its cash covers about 6.4 years of today's burn with Neutron earning nothing (7.0 to 8.5 after the Iridium close). Start at its LIBRARY.md.
  - `.agent/other/wiki_terminal_uplink/` (local): what upload speed the small and mounted terminals get on the modeled network, and whether the upload side carries every seat the download sizes. Answer: see its front page's Status (open). Start at its LIBRARY.md.
  - `.agent/other/wiki_spectrum_market/` (local): who holds the spectrum a satellite communications business can use beyond Iridium's L-band (the MSS, cellular and broadband lanes, in the US and abroad), how each holder uses it and what it is worth, what is planned, and what could become available to Rocket Lab. Answer: see its front page's Status (open). Start at its LIBRARY.md.
  - `.agent/other/wiki_iridium_services/` (local): what services Iridium sells and how each works (what it carries, to which devices, on what frequency, with what bandwidth and data rate), above all Iridium NTN Direct, which Iridium activated on 2026-11-17. Answer: see its front page's Status (open). Start at its LIBRARY.md.
  - `.agent/other/feasibility_electron_scale/` (local): the working records (its ledger, charges, lint and validation reports) of the Electron study, which asks whether Electron at 100 to 400 launches a year brings its price a kilogram down to SpaceX's rideshare price; the study itself is in the repository, its research in `research/rocket_lab/electron/scale/` and its tables and conclusion in `electron/`. Answer: see `electron/conclusion.md`. Start at the electron-study page.
  - `.agent/other/feasibility_neutron_scale/` (local): what Neutron's expendable second stage costs taken to scale, at 25 to 300 launches a year, and where Starship's cost-a-kilogram edge comes from, Starship an outside benchmark only. Answer so far (its conclusion, version 2; every setting a stand-in until the investor sets it): a leaning yes, with no floor deciding it. Stage 2 is cheap in the parts that can be priced and costly to build; learning on the work of making it and spreading the factory's fixed cost, each counted once, take it in ten years from about $11.5M to about $8.5M at 25 launches a year and $4.6M at 300, still above its parts. A launch falls to about $17.0M to $18.8M at 25 a year, $9.9M to $10.4M at 100 and $8.1M to $8.2M at 300, the salaried ground crew inside a launch organization that the rate spreads (about $11.1M to $11.6M on the applications' ramp at FY2036: the data center's default, $11.4M, was set from it (`RLDC-LAUNCH-COST-2036`), and communications keeps its settled $13.0M, where it would lift margins by about 1 to 6 points). Beside Starship at 100 a year, no common orbit established and every Starship a design, a kilogram costs 4.2 to 4.4 times as much on Neutron with one refurbishment share on both boosters and $3M of Starship ground operations, 3.0 to 3.2 times at $10M, most of it size. Start at its README.md.
  - `.agent/other/research_fcc_beams_orbits/` (local): what Rocket Lab's and Iridium's FCC filings (GN Docket 26-257) say about the next-generation fleet (beams, reuse, orbits, fleet size, bands, PNT), beside the settled communications inputs. Answer so far (its thesis at Revision 1c, after its validation and review): the filings settle the deal (the FCC's consent of 2026-12-15, closed 2026-12-17), not the fleet; the band is E-UTRA band 249, NB-IoT only, by the 3GPP standard (TS 36.102), where the letter says 251; the beam plan is the only next-generation figure on record, no orbit, fleet size, antenna or mass was found in the filings reviewed, and every settled input holds. Start at its README.md.
  - `.agent/other/feasibility_backup_phone/` (local): whether a light, packet-only phone on the 450 km shell, beside IoT and with no live streaming, adds meaningful recurring revenue in two cases: a backup sold through carriers at the investor's $3 to $4 a month net, and Rocket Lab Direct, a low-usage phone at about $5. Answer so far (its conclusion, version 4a): a best-case path for both with no hard wall found, on two stated assumptions, a phone radio for Iridium's band and a phone interface past NB-IoT (on today's band 249 it stays a messaging backup). A million backup people bring $36M to $48M a year and a million Direct lines $60M; the counts are the investor's to set, and no count of paying users was found. On an even spread the network carries far more than the placeholder counts (47.8M backup people in FY2031 and 361M in FY2036, filled by calls going up; 150M and 942M Direct lines, filled by background downloads), and a packed city fills first. No margin advantage is shown for Direct's $5, and no record shows a phone reaching the satellite indoors, the one door to a hard wall. Start at its README.md.
  - `.agent/other/feasibility_leo_pnt/` (local): what high-resolution positioning, navigation and timing (PNT) from low orbit could earn on Iridium's network, what fleet scale buys there, and whether a commercial device service at a dollar a month, government out, need not lose money. Answer so far (its conclusion, version 5d), two lines read side by side and never added. On today's signal, a leaning go as assured PNT, timing first with defense beside it, on the fleet Iridium already flies: scale buys availability, geometry and robustness, not revenue, and nothing read shows it buys precision beyond GPS. The device service, a leaning yes on paper, only on a new wideband signal, best in RNSS spectrum, which takes none of the communications band. A payload hosted on the communications satellites is the way to study first, and it has two tests, the smaller limit ruling: on 702 of them it beats a fleet of its own while it costs under about $0.66M (equal operations) to $1.28M (only that fleet carrying its own), and it pays for itself only under $0.85M at 10M paying devices or $1.28M at 15M, before what it adds to operations. No standalone quote for such a payload was found, and the two nearest contracts do not price one on its own: a small positioning system at $1.0M a satellite with everything in, and the aircraft-signal receivers contracted in 2012, $1.03M to $1.48M each if carried to 702 units, a sensitivity and not an estimate. They would need about 12M, and 12M to 17M, paying devices, so the cost waits on a quote. Bundled with the $2 IoT plan at $3 a month, that is 6% to 9% of the product case's FY2036 minimal-packet devices. A dedicated fleet of about 256 satellites from 800 km up, in 16 launches, needs, in the middle of its cost draws, about 8.1M paying devices if running it adds almost nothing to Iridium's own operations (the low end, not an expectation) and about 15.4M if it needs a whole network's ($81M to $94M a year, a study scenario); no source counts the payers. Start at its README.md.

## How the pieces connect

```text
sources (filings, papers, the web)
      |
      v
research wiki (research/): topic documents, theses, source ledger
      |  claim IDs, source statuses, research paths
      v
assumptions: the scenario dials (code/scenarios/; defaults in code/src/)
  and the ledgers (data_center/assumptions.md, communications/assumptions.md),
  whose stated rows set no dial
      |  typed configs
      v
data-center model | communications model | product case  (on the shared core)
      |  promotion: four commands, one rollback writer
      v
promoted JSON (data_center/models/, communications/models/)
      |  deliberate review, never generated
      v
conclusions and public documents (README.md summarizes both)

inside communications, in order: the curve, the artifact that reads it,
then the product case, which reads that artifact:
  the held spectrum, the named constants and the shipped population grid
      --saturation command-->  communications/models/iridium/saturation_curve.json
  the Iridium scenario and that curve, identity-checked
      --Iridium command-->     communications/models/iridium/default.json
  the product-case scenario and that artifact, its bytes hashed
      --product-case command-->  communications/models/product_case/default.json

.agent/other/ research (local) --validated, investor's go--> research/

the Electron study, apart from the applications:
  research/rocket_lab/electron/scale/ (its evidence and the launch record)
      --the tier arithmetic, then the tables script (electron/measurements/)-->
  electron/tables.md (the script's rows), then electron/conclusion.md,
  reviewed by hand against them
```

| Edge | What crosses |
|---|---|
| sources to research wiki | topic documents; a `research/SOURCE_INDEX.md` row (claim ID, source status, sources) for every hard number a public document or model input uses |
| research wiki to assumptions | claim IDs, statuses and research paths, cited by the ledgers; in the data center the input spec tables (`code/src/data_center/input_manifest.py`; the ground's in `code/src/data_center/ground_config.py`) give every input its claim, status and rationale; a docstring may cite a claim too |
| within assumptions | the scenario dials and the two ledgers (what each ledger covers is on the assumptions page), plus stated rows that set no dial; investor-set values enter here, labeled investor-set |
| assumptions to models | YAML read by `common.file_io.load_yaml_mapping` into frozen Pydantic configs (`data_center.config.load_config`, which also reads the ground file its `price.ground` names, `data_center.ground_config.load_ground_config`, `communications.config.load_comms_config`, `product_case.config.load_product_case_config`) |
| shipped data to the saturation command | the population grid `communications/data/ghs_pop_e2030_0p25deg.npz` (ADR 009), read by `communications.saturation.load_population_grid` and refused unless its digest is `POPULATION_GRID_SHA256` |
| shared core to models | the cadence spine, the cohort cliff, cell and source-status types, the meta-block types and the one data-dictionary walker (`common.meta.build_data_dictionary`, which builds the dictionary of every artifact that meets ADR 002), the file boundary, the command conventions; the product case takes `round_half_up`, the input cells, `ProvenanceCell`, the meta-block types and the walker, the file boundary and the command conventions (the shared-core page) |
| models to promoted JSON | promotion, from `code/`, four commands through the rollback writer: `uv run rklb-value --promote` (space and ground; the feasibility case by its scenario and name, its space file alone), the saturation command `uv run python -m communications.saturation` (the curve; a heavy run), the Iridium command `uv run python -m communications.json_output` (the Iridium artifact) and the product case's command `uv run python -m product_case.json_output` (the product case's artifact, after the Iridium artifact); their arguments, stamps and order on the promotion page |
| promoted curve to the Iridium model | the Iridium command reads the curve its scenario names through `communications.saturation_curve.load_saturation_curve`, and the identity check, `communications.saturation_curve.check_curve_matches`, refuses a curve computed for other inputs: one of the two promoted files a model reads back |
| promoted Iridium artifact to the product case | the product case's command reads the Iridium artifact its scenario names once, records the SHA-256 of its bytes and parses only the fields it sells on through `product_case.engineering.engineering_view_from_bytes`, which refuses any schema but `iridium-v7`; nothing goes back to the engineering model (ADR 012): the other promoted file a model reads |
| promoted JSON to conclusions | a person reviews the JSON and edits the prose; a promotion writes none of it (ADR 001). On the data center's pages every figure has a named home (`data_center/page_figures.tsv`), and a command run by hand after the review of a promotion, `uv run python -m data_center.page_figures`, writes the figures again, never a sentence |
| research wiki to conclusions | public prose cites claim IDs and human labels (the Source rules on the conclusions page) |
| local research to research wiki | validated findings (a separate seat re-checked the sources and recomputed the numbers), read by the investor, moved on their go (the research page's rule 8) |
| research wiki to the Electron study | the launch record the tier arithmetic reads (`research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv`) and the `ELE-*` claim IDs its conclusion cites; nothing crosses to or from the applications' models |

## The flows

**The feasibility arc.** Each application is a feasibility study. The
investor's hypothesis is an append-only thesis, revised after each research
wave (`research/vision/initial_thesis.md` for the data center,
`research/vision/comms_thesis.md` for communications); the waves hunt the
hard barriers first; the model answers the all-in question; the conclusion
is the feasibility verdict, reviewed against the promoted JSON.

**From research to a published number.** A source lands in a topic
document, the catalog (`research/LIBRARY.md`) and the tracker
(`research/RESEARCH_TRACKER.md`); the hard number gets a source-ledger row
(claim ID, status); the input that carries it cites the claim (where each
model keeps that citation: the assumptions page, Source classes); the model
computes with it; the promoted JSON carries the value (data center: a provenance
cell and an `inputs.assumption_index` entry with its claim; the product case:
an input cell under `inputs` with its claim and status, and each number
under `headline.years` a provenance cell; Iridium: the
value, its claim trail staying in `code/src/communications/constants.py`
and the ledger, and the saturation curve's inputs in its `parameters`,
which the Iridium artifact names by `saturation.input_hash`); the
conclusion quotes it with its claim ID or human label.

**Changing a dial**, in the ledgers' own order (their maintenance rule):
the dial's ledger row where it has one (and the source ledger if the claim
trail changes); every home of the default, changed together with its
mirrors; the default guards; the frozen records and the tests that pin the
old value; re-promotion (for communications, the saturation curve first
when the change moves one of its inputs, then the Iridium artifact, then the
product case); then a review of every document that quotes a moved number.
Each application's checklist is on the assumptions page.

**A new application or model family.** Thesis first: a new study runs
locally under the research page's rule 8, and on the investor's go its
thesis moves into `research/vision/` as an append-only belief record;
research waves with claim IDs and labeled estimates (for a communications
family, its lane named); the investor sets every assumption value; then a
ledger, a config block, named constants, a family module whose deployment
rule runs on the shared fleet loop and whose record sits beside the shared
one, a scenario file and a frozen suite, promotion, and a conclusion
written deliberately. A market view of an engineering model is a separate
model on its promoted artifact (ADR 012). `communications/design.md` gives
a communications family's steps.

## Final objects

- `data_center/models/space/default.json` and, of the feasibility (bear) case,
  `data_center/models/space/feasibility.json`: the space artifacts (`metadata`,
  `inputs`, `physical`, `business`, `meta`); every numeric leaf under
  `physical.years` and `business.years` is a provenance cell, except each
  year's `year` index.
- `data_center/models/ground/default.json`: the ground reference
  (`metadata`, `anchor`, `inputs`, `ground`, `orbital_reference`,
  `comparison`, `meta`), built from the space output in the same promotion.
- `communications/models/iridium/saturation_curve.json`: the saturation
  curve (`schema_version`, `version_stamp`, `parameters`, `input_hash`,
  `provenance`, `classes`, `bands`, `limits`), each people class's rows and
  markers and the phone class's band points, computed by the saturation
  command and read back by the Iridium command.
- `communications/models/iridium/default.json`: the Iridium artifact
  (`provenance`, `trajectory_summary`, `orbit_scenario`, `iridium_physics`,
  `classes`, `iot_classes`, `years`, `saturation`, `assumptions`; schema
  `iridium-v7`); IoT is capacity (ADR 011): each year and each reading
  carries IoT's room and each IoT class's capacity alone (`years[].iot`,
  `saturation.readings[].iot`), never a count sold or revenue.
- `communications/models/product_case/default.json`: the product case's
  artifact (`metadata`, `inputs`, `network`, `choices`, `fronts`, `pick`,
  `headline`, `spreads`, `meta`, `assumptions`; schema `product-case-v1`);
  every numeric leaf under `headline.years` is a provenance cell, except each
  year's `year` index; its four classes side by side, their people and
  devices never added (their revenue sums to the headline).
- `electron/tables.md` and `electron/conclusion.md`: the Electron study's
  tables, each row as its tables script prints it (`electron/measurements/`),
  and its verdict, reviewed against them; the study has no promoted JSON.
- The conclusions and public documents, reviewed against these.

Each artifact states its schema version (`metadata.schema_version`; the
Iridium artifact's `provenance.schema_version`; the curve's top-level
`schema_version`); `code/CHANGELOG.md` records them.

## Patterns across packages

Kept, each on the pieces it shapes (each page's Patterns names its own):
- Frozen typed records inside, Pydantic at the edges, and refusals that name
  their field: the three models.
- Side effects at the commands' edges but for the clock and the machine (R18,
  below), every promotion through `common.file_io`'s rollback writer: the
  four commands.
- One model reads another only through a promoted file, across a typed,
  checked boundary: the curve's strict loader and identity check; the product
  case's reader, its bytes hashed and its schema pinned.
- One cadence spine and one cohort cliff, from `common`: the data center and
  communications.
- Determinism by seed (the saturation sweep, the Monte Carlo) and class order
  by enum (`DeviceClass`, `ProductClass`): communications and the product
  case.

Broken across packages, each a finding on the pages it touches, under its
work item: one model's catalog and a private working contract in `common`
(R4); generic jobs copied (R7); published prose restating numbers owned
elsewhere (R10); states decided in more than one module (R1, R2, R3, R8,
R13); a value's basis kept as prose, with no investor-set status (R14); the
clock and the machine read in the core (R18); every `ValueError` an expected
failure at the commands (R19); history and local document codes in code and
published text (R20); tests that reach privates or repeat an end-to-end check
(R22).

## Vocabulary across pieces

The glossary, `CONTEXT.md`, holds the words; across pieces:
- A device class (`DeviceClass`, communications) and a product class
  (`ProductClass`, the product case) meet at the product case's reader,
  `product_case.engineering`, the one mapper between them; some of the
  source's keys travel past it (the product-case page, R11).
- The data center's locked dials are `gospel` in the config and scenarios and
  `physical` in the artifact, mapped by hand (the data-center page, R21).
- One word for several things across packages (R21): "band", "floor" and
  "ceiling"; `MAX_FY` and the horizon bounds, one name each for different
  values in two packages; "gross" for a full-cost profit or margin, in the
  data center's published fields and the cellular record (the rename's reach,
  Q7).
- Open: the pages or the code use "band point", "directional class",
  "interference trim", "marker", "people cap", "product class" and `gospel`,
  and `CONTEXT.md` has no entry for any of them.

## Invariants, binding ADRs, and the guards that enforce them

- Promotion writes JSON only; the conclusions are static reviewed prose
  (`docs/adr/001-static-conclusion-dynamic-models.md`). Guard:
  `test_promote_does_not_overwrite_static_conclusion`
  (`code/tests/data_center/test_cli_promote.py`).
- The promoted JSON is the canonical machine-readable surface: inputs,
  provenance, source statuses, validation, data dictionary, formulas, query
  examples (`docs/adr/002-agent-first-json-contract.md`). Guards, for the
  data center: `test_output.py` (the schema), `test_query_examples.py`
  (every worked query runs), `test_validation_results.py`,
  `test_committed_meta.py` (the committed dictionaries, formula definitions
  and both space files' numbers equal a fresh build's); for the product
  case: `test_every_block_holds_the_foundations_keys_in_order`,
  `test_every_number_is_linked_to_its_formula` and
  `test_the_query_examples_run`. The Iridium artifact and the saturation
  curve do not carry it all (Open, below).
- The ground reference anchors to the anchor year's deployed-year cohort
  over its service life, never to the living fleet or a market share, and is
  an order-of-magnitude cost comparison, never proof or market validation
  (`docs/adr/003-ground-reference-anchored-to-deployed-year-cohort.md` and
  its amendment). Guards: `test_ground_reference.py`, `test_run_window.py`.
- Git is the archive; the old flat model alias is not restored
  (`docs/adr/004-remove-archive-and-old-model-alias.md`). No test guards
  it; git tracks only the two default files and the feasibility case under
  `data_center/models/` (the `.gitignore` rules).
- Inputs and outputs are typed (frozen Pydantic models, `extra="forbid"`
  configs), never loose dictionaries for known shapes. Guard: `mypy --strict`
  over `code/src/`.
- Every release-critical input has a source status and a rationale; in the
  data-center artifacts and the product case's, a value a scenario changes
  is a scenario override (status `scenario`), never under the default's
  claim. Guards: `test_input_manifest.py` (cited `RLDC-*` statuses match the
  ledger; the default publishes no override; an override drops the
  default's claim), `test_provenance_uses.py` (every `uses` path resolves)
  and, for the product case,
  `test_scenario_inputs_keep_the_shipped_values_defaults`.
- The data-center code defaults, the ground's among them, equal
  `code/scenarios/default.yaml` and the ground file it names
  (`test_code_defaults_equal_the_default_scenario_file`); the two rebased
  sensitivity scenarios and the AI-1 comparison carry every default dial but
  their stated changes (`test_scenario_drift.py`). The product case's code defaults equal
  `code/scenarios/product_case.yaml`
  (`test_the_code_defaults_equal_the_shipped_scenario_file`).
- Launch and node counts are whole numbers, and deployed-year capacity and
  the living fleet stay separate: rules V14 and V16 and the model invariants
  in `code/src/data_center/validation.py`, tested in `test_validation.py`
  and `test_validation_results.py`.
- The data center sells at R times whichever costs more a year, the ground for
  the same work or the node itself (the investor's rule,
  `RLDC-PRICE-GROUND-BASIS`): a cheaper node earns a wider margin, a dearer one
  still keeps a third, and no independent revenue dial exists. The feasibility
  case sells at R times its own cost. Guards: the rule `a_node_keeps_a_third`,
  `test_naming.py` (revenue and profit stay apart),
  `test_compute_year_revenue_is_r_times_the_basis_cost` and
  `test_a_scenario_sells_at_its_multiple_of_whichever_costs_more`.
- A node is one satellite: its panel feeds every GPU package to the last day, and
  no part has two sizes. Each side of the ground comparison pays for each thing
  once. Guards: the rule `one_satellite` and the ground reference's
  `each_thing_paid_for_once`, tested in `test_spacecraft.py` and `test_bill.py`.
- Data-center promotion writes nothing when any check fails
  (`test_cli_promote.py`); a warning refuses nothing. The two communications commands and the product
  case's have no gate of results, and their refusals are listed once, on
  the promotion page: the saturation command writes only a curve that
  passes its completeness check (`check_curve_complete`), the Iridium
  command runs only on a curve computed for its own inputs (the identity
  check, below), and the product case's command only on an `iridium-v7`
  artifact, refusing a run with no usable choice, a broken invariant or a
  number that is not finite. The regeneration test guards the Iridium
  artifact (`test_regenerated_default_artifact_matches_committed`) and the
  drift tests the curve (the frozen baselines, below); the product case's
  regeneration test guards its artifact and names both SHA-256s when the
  Iridium artifact moved
  (`test_the_committed_product_case_equals_a_fresh_promotion`).
- A people class's saturation number, where its rows reach one, is a
  spectrum bound reported beside the launch cadence, never a build target
  or a cap on the build, and a fleet past a class's last computed row is
  refused, never extrapolated or clamped. A class whose rows never reach
  one has no saturation number: the curve names the last midpoint at which
  its rows measure the elasticity as the fleet it is not reached by, and a
  run whose final year's living fleet passes that fleet is refused, since
  the curve does not measure the elasticity there and which limit binds is
  not known (`docs/adr/005-iridium-spectrum-bound-from-saturation.md`).
  Guards: `test_a_saturation_number_is_reported_beside_the_cadence_never_a_cap`,
  `test_a_fleet_past_a_class_last_row_fails_naming_the_year_the_class_and_the_last_row`,
  `test_a_final_fleet_past_the_not_reached_by_fleet_is_refused` and, at the
  command, `test_a_final_fleet_past_a_no_number_classs_label_is_one_error_line`.
- A run reads only a curve computed for its own inputs: the identity check
  refuses any other, naming the first field that differs
  (`test_the_iridium_entry_runs_only_on_a_curve_computed_for_its_inputs`,
  `test_the_identity_check_names_the_first_field_that_differs`).
- The people of the small terminal, the mounted terminal and the phone
  class come from the curve in one run, times the downlink share and the
  panel factor; every seat is sold at each class's flat price on the fleet
  the cadence builds, with no target and no cap; nothing is sold below the
  coverage floor. Each class's column is the whole fleet sold to that class
  alone, so the columns are never summed: a business view weights them by
  shares of the fleet's beams the investor names, in the conclusions. Each
  class's own margin is its own revenue against the year's whole-fleet
  annualized cost, re-derived after a haircut or a mix, never divided or
  averaged (`docs/adr/006-people-from-the-curve-every-seat-sold.md`,
  `docs/adr/008-downlink-time-share-scales-people.md`). Guards:
  `test_the_headline_every_class_alone_side_by_side`,
  `test_every_class_revenue_rises_every_year_from_the_floor_year`,
  `test_below_the_floor_nothing_is_sold_and_the_cost_accrues`,
  `test_halving_the_downlink_share_halves_people_capacity_and_the_pool_only`,
  `test_the_panel_setting_scales_people_beams_capacity_and_maximum_use_linearly`;
  no test reads the conclusions, so the columns' never-summed rule is held
  by review.
- Every list of the Iridium model's classes runs small terminal, mounted
  terminal, phone class, the order of `DeviceClass`
  (`test_every_class_in_one_run_in_class_order`), and every list of the
  product case's runs small terminal, mounted terminal, minimal-packet IoT,
  data IoT, the order of `ProductClass`
  (`test_the_classes_run_small_mounted_minimal_packet_data`); the charter's
  Presentation line gives each case's order.
- Demand is every resident of an inhabited cell of the shipped grid, which
  is refused unless its digest matches
  (`docs/adr/009-demand-every-resident-on-a-shipped-grid.md`;
  `test_load_population_grid_refuses_a_file_it_cannot_trust`).
- IoT: ADR 011 (`docs/adr/011-iot-is-capacity-in-the-engineering-model.md`)
  supersedes ADR 007: the Iridium artifact publishes IoT as capacity, each
  IoT class's capacity alone at its engineering usage and null below the
  coverage floor, never a count sold, a price or revenue
  (`test_the_worked_iot_capacity_case_at_fy2031_and_fy2036`,
  `test_each_class_useful_beams_and_the_iot_room_in_every_year`,
  `test_promoted_json_export_writes_frozen_baseline`,
  `test_a_retired_iridium_setting_fails_at_load_naming_it`); government
  stays out of revenue (`test_the_three_class_prices_and_no_government_key`).
  In the product case (`docs/adr/012-product-case-is-its-own-model.md`),
  IoT's customers come from the demand curve in every market and year,
  never a set count
  (`test_an_iot_count_in_the_scenario_is_refused_naming_the_field`,
  `test_iot_customers_move_with_the_draw_and_the_year`).
- The product case's headline is the pick at the central market, each
  market response at the middle of its range, which neither the seed nor the
  draw count moves; the investor's prices are held flat, so the pick holds
  every start price and chooses only each IoT class's usage, by the rule the
  charter's One model, one maximum line states, and lower prices appear only
  as context (`docs/adr/012-product-case-is-its-own-model.md`). Guards:
  `test_the_central_market_is_each_range_middle`, `test_the_pick_rules`,
  `test_the_pick_invariants_refuse` (a pick off its start prices or off the
  candidates' front is refused) and
  `test_every_choice_reads_in_one_market_and_the_headline_is_the_pick_there`.
- The models stay apart: of the packages under `code/src/`, `common` imports
  no other and every other imports `common` and itself alone
  (`test_a_package_imports_the_shared_core_and_itself_alone`), and no imports run in a circle (`test_no_imports_run_in_a_circle`). So no
  other package there imports the product case, and the demand curve and the market draws live only there
  (`docs/adr/012-product-case-is-its-own-model.md`); `communications` carries
  no Starship, market-share, market-size, adoption, take-rate or uptake
  machinery (`test_no_forbidden_token_in_comms_src`). numpy is imported only by
  `communications.saturation` and `product_case.monte_carlo` (ADR 010 as
  ADR 012 widens it, `docs/adr/010-numpy-runtime-dependency.md`;
  `test_numpy_enters_through_its_two_homes_alone`), and no other
  communications module loads it even through another
  (`test_numpy_stays_inside_the_saturation_module`). The guard,
  `code/tests/test_package_boundaries.py`, reads the import statements of every file of every package there, so a
  subpackage or a new package is held to these rules the day it lands.
  The shared fleet loop, `communications.engine`, imports neither the Iridium
  family nor the curve's contract (`test_engine_imports_no_family_module`).
- The data-center and communications models run on one cadence spine, each at
  its own launch cost (`test_cadence_move.py`), and the product case reads its
  fleet and cost from the Iridium artifact; how the applications' all-in cases
  relate is the charter's Objective 1.
- Frozen baselines lock the published numbers: the data center's two recorded
  runs (`test_parity.py`) and their ground ratios, the Iridium suite and
  the committed saturation curve (the drift tests
  `test_committed_curve_has_not_drifted`,
  `test_committed_curve_has_not_drifted_in_its_band_rows` and
  `test_committed_curve_has_not_drifted_in_its_derived_fields`). Beside
  them, `test_a_second_promotion_at_the_coarse_setting_is_byte_identical`
  guards the saturation command's determinism (two coarse promotions write
  the same bytes but for the run's own measurement), not the committed
  curve. The equality tripwire
  (`test_iridium_and_cellular_runs_share_the_fleet_and_cost_records`; HB
  is the on-hold High-Bandwidth Cellular family) locks the shared fleet
  loop: on config defaults, with the cellular subscriber target raised so
  that fleet never reaches it, an Iridium run and a cellular run produce one
  fleet-and-cost record, whose own values it freezes (the living fleets,
  the total cost and the FY2036 replacement cost), so a change that moves
  both families alike fails too. The product case's method is locked by
  round 3 of its scratch exploration, reproduced on its own fixtures
  (`test_round_3s_four_and_eight_grid_is_reproduced`,
  `test_round_3s_three_and_six_grid_is_reproduced`), and its published
  numbers by its regeneration test.
- The Electron study's tables come from its scripts: each of its
  measurements re-runs on its committed inputs to its committed output, the
  tables page prints the tables script's rows as the script prints them, and
  every launch-rate row of the conclusion's and the README's tables is one of
  them (`test_every_electron_measurement_reruns_to_its_committed_output`,
  `test_the_electron_tables_page_prints_the_tables_scripts_rows`,
  `test_the_public_pages_launch_rate_rows_are_the_tables_scripts_rows`).
- No em-dashes in the files `code/tests/test_no_em_dashes.py` covers: the
  code, tests and scenarios, the promoted JSON, the root documents
  (`CLAUDE.md` among them), every document under `atlas/`, `docs/`,
  `data_center/` and `communications/`, the research front door and
  ledgers, and every file of the Electron study (`electron/`,
  `research/rocket_lab/electron/scale/` and its thesis); not the other
  research write-ups.
- Every link, path, module, entry point, `jq` field, test, claim ID and
  code name the charter, the glossary, the atlas and the ADRs spell
  resolves on the tree (a code name is a word of the code, never of a
  comment or docstring alone; a superseded ADR is history, so its code
  names are not checked, its links and paths are), and every line that
  names a `.agent/` path, in any form, is marked (local)
  (`code/tests/test_agent_docs_resolve.py`, which also lists the spans an
  accepted ADR names before its code exists).

## Open, cross-cutting

- **The documents guard's reach.** It resolves names in backticks (in a
  span that is not a command, the names its shape holds: an import line's
  module and names, a call's callee, a key before a colon, a dotted
  pattern's parts) and every path among them, looked up without a line
  suffix, a key's colon or a call's punctuation; not numbers, counts,
  claims, a command's flags, or a call's arguments and a key's value as
  names; and a name it finds may still sit in the wrong place (its
  docstring says what it misses). The
  human documents (the root `README.md`, `code/README.md` and the folders'
  documents) are outside it: no test resolves their links, paths or
  numbers.
- **The suite as a whole** should keep covering config parsing, the
  generation and physical math, integer cadence, deployed-year versus
  living capacity, the source-status and input-manifest contract, the JSON
  schemas and query examples, promotion and conclusion stability, the
  ground anchor and its warnings, the saturation curve and its drift,
  the Iridium run on it, the product case's run on the Iridium artifact,
  the Electron study's scripts and tables page, and the test command's four
  gates (charter, Project rules). The guards
  check their own file lists, so they cannot pass vacuously (the em-dash
  guard and the documents guard fail on a missing path;
  `test_comms_src_files_discovered`; the package guard requires the four
  packages). Tests anchor every path
  to their own file and write only to temporary folders, so the suite runs
  from `code/` and from the root. No test checks that every module has a
  test file; each page's Tests heading names its own gaps. Fixtures sit in
  `conftest.py` at the test root and in the three model test packages (the
  data center's, communications' and the product case's); pytest runs in
  importlib mode, set in `code/pyproject.toml`, because the model test
  packages share module names.
- **What a new package still brings by hand.** The import, circle and numpy
  guards find it (Invariants). The claim-citation scan does not: each names
  its own package's folder (`test_claim_citations.py`, in the communications
  and product-case tests), so a new package adds its own.
- **Artifact contracts.** The data-center artifacts meet ADR 002, and so
  does the product case's (its command builds every block ADR 002 names);
  the Iridium artifact and the saturation curve carry no
  per-value provenance cells, data dictionary, query examples or validation
  results, so they fall short of it (the curve has its own Pydantic contract
  and completeness check instead).
- **Unrecorded decisions.** Modeling the maximum in the engineering models
  (haircuts as a division; ADR 006 records the communications rule) and the
  data center's price rule have no ADR; recording them waits for the investor.
