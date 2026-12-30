# Current State: Data Center

This application asks whether Rocket Lab could build and operate orbital
AI-inference data-center nodes launched on Neutron. The current public surface
is a promoted space model, a promoted initial ground reference, and a static
reviewed conclusion.

## What Is Current

- The static conclusion is `data_center/conclusion.md`.
- The companion public documents are `data_center/structural_case.md` (the
  pitch) and `data_center/ai1_comparison.md` (the AI-1 comparison).
- The promoted space model, the base case, is
  `data_center/models/space/default.json`; the feasibility (bear) case, the
  default until 2026-12-24, is `data_center/models/space/feasibility.json`.
- The promoted ground reference is `data_center/models/ground/default.json`.
- The assumptions live in `code/scenarios/default.yaml` and
  `code/scenarios/feasibility.yaml`, each with a ground bill of its own beside it
  (`ground_default.yaml`, `feasibility_ground.yaml`), which both the price and the
  comparison read.
- Where every figure on the pages comes from is `data_center/page_figures.tsv`.
- The active model code lives in `code/src/data_center/`, with the shared
  pieces in `code/src/common/`: the cadence spine both applications fly, the
  command-line and file I/O conventions, and the contract helpers. The
  provenance cells are the data center's and the product case's; the Iridium
  artifact carries none, and communications imports only `as_float` and
  `as_int` from `common.provenance`.
- The evidence library lives in `research/`.

## Current Read

The application has not found a hard physics wall for a small orbital inference
node at the modeled scale. The current issue is whether the economics close
under realistic launch cadence, customer pricing, service life, and hardware
mass assumptions.

The base case in 2036 is mass-bound: 72 GPU modules and about 821 kW a node, 90
launches in the year, and 268 living nodes at its end, which sell about $5.31B
a year at a 33.3 percent margin ($6.01B and 41.2 percent at the high end of
the investor's price). A 2036 launch costs 1.01x what the ground pays for the same
work over five years. Launches before 2036 cost more (1.16x in 2031), and
launches after it stay about level. Counted: the GPU modules, the satellite, the
launch, flying it, and the hours in Earth's shadow. Not counted: insurance,
financing, taxes, overhead, lost launches, GPU modules that fail in orbit, and what
the ground gets for its old ones.

What the investor has set, and when: solar at $3,000 a kilowatt, the radiator at
$1,000, and a Neutron launch at $11.4M (2026-12-24); the GPU table, and the
price range of 1.5 to 1.7 times (2026-12-25); solar and the radiator at 5 kg a
kilowatt each, enough solar to run every GPU module to its last day, the shadow
taken with no battery for it, and no launch sold under 1.5 times its own cost
(2026-12-29). The same day the ground's bill was put right: its cooling, and the
power to its racks, had each been in it twice.

The feasibility (bear) case keeps the posture before all of these, July's count
and July's ground bill among them: 1.28x, $7.42B, a flat 33.3 percent.
Treat these as traceable model outputs, not a final recommendation.

The ground reference is an order-of-magnitude check for the same 2036
deployed-year cohort. Its conclusion label is `same_order_of_magnitude` after
the ground inputs were linked to per-input research-wiki source statuses.

## How To Read This Application

Start with `conclusion.md`. Use `models/space/default.json` and
`models/ground/default.json` for actual values. The JSON is self-documenting:
model cells carry values, units, formulas, upstream inputs, and source notes;
the space artifact also carries ready `jq` examples in `meta.query_examples`.

Use `research/LIBRARY.md` and `research/RESEARCH_TRACKER.md` to understand
where assumptions came from and what research is still open. Research documents
may contain older vocabulary or superseded numbers; the promoted JSON and
static conclusion are the current data-center output.

## Open Work

- Keep `conclusion.md` tied to the promoted default JSON through deliberate
  review, not automatic promotion output.
- Say one number for the comparison, 1.01x for a 2036 launch, and say with it that
  every launch before 2036 costs more than the ground and sells for more
  (`RLDC-GROUND-ORBIT-RATIO-2036`). The feasibility case stays beside it, labeled.
- The weights of solar and the radiator set how many GPU modules ride on each
  launch; the bus stays July 2026's 2.5 t. AI-1 gives the areas and a check, not
  the weights. Three things would firm the satellite up: a maker's weight for
  either wing, how fast cheap silicon fades in this orbit, and how hot GPU makers
  will let the cooling water run. With the radiator at 55 C a launch carries 66 GPU modules.
- Keep model JSON under `models/` and conclusions at the application level.
- Keep public launch and deployed-node counts as integers. The model may use a
  smooth curve to shape cadence, but raw fractional rates must never appear as
  launched missions.
- Add future scenarios only when they are useful enough to publish; local runs
  should stay out of Git by default.
- Communications has runnable scenarios and commands of its own
  (`code/scenarios/iridium.yaml`, `code/scenarios/product_case.yaml`); a
  project-level scenario runner could run every application's scenarios
  together.
- The orbital communications architecture is only partly defined. Inter-node
  links are optical (laser) and in-house, and that is what "laser-linked orbital
  compute" in these docs refers to: nodes talking to each other. The
  ground-to-orbit link (constellation to Earth) is still TBD, either narrowband
  RF or a ground-to-orbit laser via optical ground stations. Treat it as an open
  research item of the data center's own, to settle once the link
  architecture is chosen. Do not let "laser-linked" be read as the ground
  link.
