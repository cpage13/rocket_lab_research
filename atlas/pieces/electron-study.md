# Electron study

**Maturity.** Validated research, tables and conclusion (the research page's
rule 8: a separate seat re-checked the sources and re-ran the scripts); the
scripts re-run to their committed outputs under test. Checked against its
files on `main` at e19bb39 (the study's files then uncommitted), 2026-12-08.

**Health.** Open until its first assessment.

**Role.** A feasibility study apart from the two applications: Electron's own
launch economics taken to 100, 200 and 400 launches a year, with demand
assumed, against SpaceX's rideshare price on both orbits (SSO against
Transporter, a 500 km LEO at 45 degrees against Bandwagon). It answers the
investor's hypothesis (`research/vision/electron_thesis.md`): amortization of
the fixed costs and Wright's law on the rockets built bring the price a
kilogram down toward the rideshare price, and a market for dedicated launches
lasts. Its research (documents, syntheses and measurements) is in
`research/rocket_lab/electron/scale/`; its arithmetic, the tier arithmetic
(M13) and the tables script (M14) in `electron/measurements/`, makes the
tables (`electron/tables.md`) its conclusion (`electron/conclusion.md`)
picks from. It reads two pricing settings side by side, never added: the
margin held (the price falls with the cost) and the price held (the margin
rises). No application flies on Electron: the applications' models stay on
Neutron.

**Serves.** Objective 2 (each number from a script's committed output or an
`ELE-*` claim ID), objective 3 (one cost formula and two pricing settings, no
knobs), objective 4 (its research in the wiki, findable from the catalog) and
objective 5 (its conclusion, a story a reader can audit).

**Edges.**
- In: Rocket Lab's reported launch record, the CSV the tier arithmetic reads
  across folders
  (`research/rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv`);
  the investor's settings, held in the tier arithmetic's constants and
  recorded as `ELE-*` rows of the source ledger (status `scenario`).
- Out: the tables page and the conclusion, static prose reviewed against the
  scripts' outputs, never generated (the conclusions page); the `ELE-*`
  claim family.
- Nothing crosses to or from the applications' models, the shared core or
  promotion: the study has no promoted JSON.

**Terms.** feasibility study, margin, investor-set, claim ID (see
`CONTEXT.md`); the study's own words (the fixed pool, the floor, the
learning rate, the allocation rules of the full-cost margin) are defined in
the research catalog's glossary (`research/LIBRARY.md`).

**State.** The investor's settings are set in the tier arithmetic's
constants and recorded in their `ELE-*` rows; the tables page's settings
line and the conclusion's settings section state them. Every launch rate is
read after ten years at that rate, in no calendar year. Wave 1's tier
arithmetic (M6,
`research/rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.py`)
stays in the research as the evidence of the wave 1 synthesis; M13
supersedes it, and only M13 feeds the tables.

**Open.**
- The charter's Only what exists line names Neutron as the only vehicle
  modeled; the study models Electron's own prices, not an application on
  Electron, and the line's wording waits for the investor's word.
- The glossary defines a feasibility study as an application's case; this
  study is one apart from the applications, which waits for his word too.
- The study's working records (its ledger, charges, lint and validation
  reports) stay local:
  `.agent/other/feasibility_electron_scale/` (local); so does the investor's
  earlier analysis, which the conclusion compares with the study:
  `.agent/other/electron_scale_12_08/sources/` (local).
- Thinly sourced inputs (2027's rideshare price, on two publishers, the
  second seen only as a search excerpt; Bandwagon's 2026 price, one source
  and disputed) and the payloads derived on an estimate are marked in their
  `ELE-*` rows.

**Tests.** `test_every_electron_measurement_reruns_to_its_committed_output`
(each script re-runs to its committed output, a script whose check fails
stops with an error, and no output is left without its script),
`test_the_electron_tables_page_prints_the_tables_scripts_rows` (the tables
page's table lines are the tables script's rows, in its order) and
`test_the_public_pages_launch_rate_rows_are_the_tables_scripts_rows` (every
launch-rate row of the conclusion's tables and of the README's Electron
section is one of those rows) (`code/tests/test_electron_measurements.py`);
the em-dash guard covers both folders and the thesis
(`code/tests/test_no_em_dashes.py`). Missed: no test reads the numbers or
claim IDs in the conclusion's prose, or the links inside the research.

**If this changes, update here.** A script or its inputs (re-run, commit the
outputs, review the tables page and the conclusion); a setting the investor
moves (its `ELE-*` row and the constant together, then the re-run and the
review of every page that quotes it); research added to the study.

**Drill down.** `electron/README.md` (how to re-run the scripts),
`electron/conclusion.md`, `electron/tables.md`,
`research/rocket_lab/electron/scale/README.md` (the research's front page),
`research/vision/electron_thesis.md`, the forge-research-feasibility skill.
