# Data Center

Rocket Lab is an advanced, large-scale manufacturing company that makes rockets. Can it build an orbital AI-inference data center around Neutron, with the bus, solar, radiators, thermal stack, integration, and launch under one roof? This folder models that business end to end, setting a bottom-up space model beside an equivalent ground data center.

- **2036 deployed scale (the baseline headline):** **90 Neutron launches and 90 new orbital nodes a year** (about **80 MW** of newly deployed compute), at about **0.82x** the five-year cost of the same GPU modules and power on the ground, built and launched, and about level with it (**0.97x**) once flying the fleet and lost hours are counted (read more in **[conclusion.md](conclusion.md)**).
- **2036 living fleet (separate from the cohort above):** **268 living nodes** (~237 MW) generating **$6.22B a year** of revenue and **$2.72B** of profit (**43.7% margin**) built and launched at `1.5x` ground cost (the low end of the investor's range), or **$7.05B** and **$3.55B** (**50.3%**) at `1.7x` (the high end). Counting flying and lost hours too (`RLDC-ORBIT-UNCOUNTED-2036`), that same fleet earns **$5.57B** (**33.3%**) at `1.5x` and **$6.31B** (**41.1%**) at `1.7x`. The more cautious July 2026 feasibility (bear) case stays beside it at **1.28x** the ground.
- **Why Rocket Lab specifically:** Read **[structural_case.md](structural_case.md)** for the pitch (turning construction into an assembly line, moving from provider to requirer, what the numbers refuse to count, and the 2040 runway) and **[ai1_comparison.md](ai1_comparison.md)** for SpaceX's June 2026 design run through this same model.

### Quick Links

- **The verdict and charts:** [conclusion.md](conclusion.md) (and the [chart of how revenue stacks, 2031 to 2040](charts/dc_recurring_cohort_stack.svg))
- **The structural pitch:** [structural_case.md](structural_case.md)
- **SpaceX AI-1 comparison:** [ai1_comparison.md](ai1_comparison.md)
- **Assumptions and promoted JSON:** [assumptions.md](assumptions.md), [space promoted JSON](models/space/default.json), [feasibility case JSON](models/space/feasibility.json), and [ground promoted JSON](models/ground/default.json)
- **Running and querying the model:** [commands below](#running-the-model) and [../code/README.md](../code/README.md)

## How The Pieces Fit Together

One scenario file and one file of ground costs drive both models in a single promotion. The feasibility case is a second scenario file, published beside them. A person reviews the promoted JSON into the static prose you read here:

![Data Center Model Flow: Scenarios to Space and Ground Outputs](charts/dc_pipeline.svg)

*[Open full-size chart](charts/dc_pipeline.svg)*

## Operating Picture

The unit is a **node**, one Neutron launch's worth of compute sized in GPU modules (the model's files call one a GPU package). GPU modules and networking are integrated and tested on the ground and built directly into Rocket Lab's own flight bus, with solar, radiators, thermal, and laser communications. The node is launched on Neutron and operated as laser-linked orbital compute for AI inference. The model flies one node a launch.

Each fiscal year, the model picks a frontier GPU generation, fits as many GPU modules as Neutron's mass envelope allows, computes per-node economics, and rolls the fleet up year by year. Rocket Lab is its own customer for the bus, solar, radiator and thermal, integration, launch, operations, and possibly communications, while GPU modules and some networking are the main outside purchases.

## Why Neutron (And Why Launch Is Not The Bottleneck)

Neutron is the enabler: the Rocket Lab vehicle that can carry this node to orbit at the modeled ramp. Launch is also **not** the bottleneck.

| 2036 node subsystem | Approx. share | What it means |
|---|---:|---|
| **Compute (GPU modules)** | ~66% | The same silicon-and-memory compute the ground buys |
| **Launch** | ~18% | Halving it moves the cost against the ground from ~0.82x to ~0.75x |
| **Flight bus** | ~11% | The biggest hardware line left, at our estimate of an outsider's rate |
| **Solar** | ~4% | Off a production line, `$3,000` a kilowatt |
| **Radiator** | ~1% | Off a production line, `$1,000` a kilowatt |

Launch is 18 percent of a 2036 node's cost, while GPU modules are 66 percent. Hand a rival a free launch and, on a 2036 launch built and launched, its margin at the same price is 55 percent against Rocket Lab's 45. If it passes its `$11.4M` launch saving on to customers, Rocket Lab matches the price and keeps about **39 percent**. If it cuts further, until its own margin is back at 45 percent, Rocket Lab matches and still keeps about **34 percent**. The bigger leverage sits in how much compute each launch carries and in the unpriced levers [the structural case](structural_case.md) inventories.

## Worth Knowing

None of this stack has flown. The model translates ground hardware assumptions into orbit, weighs each GPU module as built to fly (`RLDC-GPU-PACKAGE-MASS`), and makes two stated investor-set bets (a radiator run hot, and solar, the radiator, and the launch off a production line, the wings in price and in weight). The case before that second bet, 1.28x the ground, stays published as the feasibility (bear) case, in the conclusion's hedge section.

The [conclusion](conclusion.md) holds the numbers, charts, and single hedge section. [The structural case](structural_case.md) holds the counted-versus-uncounted inventory (the margin Rocket Lab pays itself on buy-priced lines, learning on the bus, weight, the premium lanes) and the runway.

## Reading Path

| Path | What it is |
|---|---|
| [conclusion.md](conclusion.md) | Verdict, charts, how revenue stacks year on year, and headline numbers. Start here. |
| [structural_case.md](structural_case.md) | Structural pitch: engine, uncounted levers, runway. |
| [ai1_comparison.md](ai1_comparison.md) | SpaceX's June 2026 AI-1 design: where our proportions come from, and the design run through this model. |
| [assumptions.md](assumptions.md) | Default-assumption ledger and source-status taxonomy. |
| [models/space/default.json](models/space/default.json) | Promoted space model, the base case: formula, units, and source per cell. |
| [models/space/feasibility.json](models/space/feasibility.json) | The feasibility (bear) case, in the same form. |
| [models/ground/default.json](models/ground/default.json) | Ground reference for the same 2036 cohort. |
| [CURRENT_STATE.md](CURRENT_STATE.md) | Short handoff. |
| [../research/README.md](../research/README.md) | Evidence wiki and source ledger. |
| [../code/README.md](../code/README.md) | How to run, promote, test, and query the model. |

## Running The Model

Run or promote both JSON artifacts from the repository root:

```sh
cd code
uv run rklb-value scenarios/default.yaml --json | tee /tmp/rklb_model_output.json
uv run rklb-value --promote 2>&1 | tee /tmp/rklb_promote.txt
uv run rklb-value scenarios/feasibility.yaml --promote --output-name feasibility
```

Pipe only stdout when saving the JSON, because status and errors go to stderr. `--promote` refreshes `models/space/default.json` and `models/ground/default.json`, and the last line refreshes the feasibility case. Either refuses, writing nothing, if any validation check fails. The name `default` belongs to `scenarios/default.yaml`: any other scenario is promoted only under its own lowercase `--output-name`. Promotion does not rewrite [conclusion.md](conclusion.md). After a scenario change, review the JSON and update the conclusion deliberately.

## Querying The JSON

Use `meta.query_examples` in the space JSON before writing a custom query. Every modeled metric leaf under `physical.years` and `business.years` (apart from the bare `year` index field itself) is a provenance cell with `value`, `unit`, `formula`, `uses`, `sources`, and `description`, and `inputs.assumption_index` traces each model dial back to its source. Agents should also read [../AGENTS.md](../AGENTS.md) and [../atlas/map.md](../atlas/map.md).

Communications is the sibling application (the Iridium model and, beside it, the product case): see [../communications/README.md](../communications/README.md). It makes no data-center claims, and the two applications' headlines never add, because each runs as if it had the shared launch ramp to itself.
