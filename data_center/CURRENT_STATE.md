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
- The assumptions live in `code/scenarios/default.yaml`,
  `code/scenarios/feasibility.yaml` and `code/scenarios/ground_default.yaml`
  (the ground, which both the price and the ground reference read).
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

The base case in 2036 is mass-bound: 78 GPU modules and about 890 kW a node, 90
launches in the year, 268 living nodes, about $6.22B of annual living-fleet
revenue and a 43.7 percent margin, at about 0.82x the ground's five-year cost of
the same GPUs and power. The investor set this posture on 2026-12-24: solar at
$3,000 a kilowatt and the radiator at $1,000, built up from parts in AI-1's
proportions; a Neutron launch at $11.4M; and a price of 1.5 times what the
ground pays, not 1.5 times the node's own cost. On 2026-12-25 the GPU table
followed: a package is weighed as built to fly, and each generation after Feynman
costs 25 percent more and weighs 7.5 percent more. The same day the investor set
the price range, 1.5 to 1.7: at 1.7, the up case, the fleet reads $7.05B at 50.3
percent (`RLDC-PRICE-UP-CASE-1_7X`). On 2026-12-29 the weights followed: solar and
the radiator at 5 kg a kilowatt each, not 11 and 1.65, on two parts lists
(`RLDC-SOLAR-RADIATOR-MASS`). The feasibility (bear) case
keeps the posture before all three: 1.28x, $7.42B, a flat 33.3 percent. Both count
building and launching; with flying the fleet and lost hours counted, on project
estimates, the base case is about level with the ground. Treat these as
traceable model outputs, not a final recommendation.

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
- Say both numbers together: about 0.82x the ground, built and launched, and
  about level with it, 0.97x, once flying the fleet and lost hours are counted
  (`RLDC-ORBIT-UNCOUNTED-2036`). The feasibility case stays beside them, labeled.
- The weights of solar and the radiator, 5 and 5 (the investor, 2026-12-29), set
  how many GPUs ride on each launch; the bus stays July 2026's 2.5 t. AI-1 gives
  the areas and a check, not the weights. Two things would firm them up: a
  maker's weight for either wing, and how hot GPU makers will let the cooling
  water run. At 55 C going in, a launch carries 68 to 76 GPU modules, not 78.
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
