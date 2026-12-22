# Data Center

Can Rocket Lab build an orbital AI-inference data center around Neutron, manufacturing the bus, solar, radiators, thermal stack, integration, and launch under one roof? This folder models that business end to end, setting a bottom-up space model beside an equivalent ground data center.

- **2036 deployed scale (the baseline headline):** **90 Neutron launches and 90 new orbital nodes a year** (about **68 MW** of newly deployed compute), earning a **33% margin** across each cohort's five-year life, at about **1.28x** the five-year cost of an equivalent ground build (read more in **[conclusion.md](conclusion.md)**).
- **2036 living fleet (separate from the cohort above):** **268 living nodes** (~200 MW) generating **$7.42B a year of revenue** and **$2.47B of annual profit** at the same flat 33% margin.
- **Why Rocket Lab specifically:** Read **[structural_case.md](structural_case.md)** for the pitch (the engine, the vertical-integration margin Rocket Lab pays itself, what the numbers refuse to count, and the runway) and **[ai1_comparison.md](ai1_comparison.md)** for SpaceX's June 2026 design run through this same model (reading about **0.91x**, ground cost or better).

### Quick Links

- **The verdict and charts:** [conclusion.md](conclusion.md)
- **The structural pitch:** [structural_case.md](structural_case.md)
- **SpaceX AI-1 comparison:** [ai1_comparison.md](ai1_comparison.md)
- **Assumptions and promoted JSON:** [assumptions.md](assumptions.md), [space promoted JSON](models/space/default.json), and [ground promoted JSON](models/ground/default.json)
- **Running and querying the model:** [commands below](#running-the-model) and [../code/README.md](../code/README.md)

## How The Pieces Fit Together

One scenario file drives both models in a single promotion, and a person reviews the promoted JSON into the static prose you read here:

![Data Center Model Flow: One Scenario to Space and Ground Outputs](charts/dc_pipeline.svg)

*[Open full-size chart](charts/dc_pipeline.svg)*

## Operating Picture

The unit is a **node**, sized in GPU packages. GPUs and networking are integrated and tested on the ground, packaged into an orbital node, attached to a Rocket Lab bus with solar, radiators, thermal, and laser communications, launched on Neutron, and operated as laser-linked orbital compute for AI inference.

Each fiscal year, the model picks a frontier GPU generation, fits as many GPU packages as Neutron's mass envelope allows, computes per-node economics, and rolls the fleet up year by year. Rocket Lab is its own customer for the bus, solar, radiator and thermal, integration, launch, operations, and possibly communications, while GPUs and some networking are the main outside purchases.

## Why Neutron (And Why Launch Is Not The Bottleneck)

Neutron is the enabler: the Rocket Lab vehicle that can carry this node to orbit at the modeled ramp. Launch is also **not** the bottleneck.

| 2036 node subsystem | Approx. share | What it means |
|---|---:|---|
| **Compute** | ~45% | Dominates system cost, which is what you want |
| **Solar** | ~16% | Assembly-line vertical integration lever |
| **Radiator** | ~16% | AI-1-class run-hot design lever |
| **Launch** | ~15% | Halving launch price moves ratio only ~1.28x to ~1.18x |
| **Bus** | ~7% | Smallest hardware slice |

Any operator, on any rocket, still has to lift the same mass, so a launch-price war is not where orbital compute is won or lost. The real leverage sits in how much compute each launch carries and in the unpriced levers [the structural case](structural_case.md) inventories.

## Worth Knowing

None of this stack has been designed or iterated for space yet. The model translates ground hardware assumptions into orbit with two stated investor-set bets (the run-hot radiator and manufacturing-scale prices), while keeping the historical pre-2026-07-14 conservative posture (co-mounted 12 kg/kW radiator plus $40k/kW solar and radiator dials, reading 1.92x; separate from `code/scenarios/conservative.yaml`) explicitly documented in the conclusion's hedge section.

The [conclusion](conclusion.md) holds the numbers, charts, and single hedge section. [The structural case](structural_case.md) holds the counted-versus-uncounted inventory (the margin Rocket Lab pays itself on buy-priced lines, the learning curve, the premium lanes) and the runway.

## Reading Path

| Path | What it is |
|---|---|
| [conclusion.md](conclusion.md) | Verdict, charts, and headline numbers. Start here. |
| [structural_case.md](structural_case.md) | Structural pitch: engine, uncounted levers, runway. |
| [ai1_comparison.md](ai1_comparison.md) | SpaceX June 2026 AI-1 design run through this model (ground cost or better). |
| [assumptions.md](assumptions.md) | Default-assumption ledger and source-status taxonomy. |
| [models/space/default.json](models/space/default.json) | Promoted space model: formula, units, and source per cell. |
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
```

Pipe only stdout when saving the JSON, because status and errors go to stderr. `--promote` refreshes `models/space/default.json` and `models/ground/default.json`, and refuses, writing nothing, if any validation check fails. The name `default` belongs to `scenarios/default.yaml`: any other scenario is promoted only under its own lowercase `--output-name`. Promotion does not rewrite [conclusion.md](conclusion.md). After a scenario change, review the JSON and update the conclusion deliberately.

## Querying The JSON

Use `meta.query_examples` in the space JSON before writing a custom query. Every modeled metric leaf under `physical.years` and `business.years` (apart from the bare `year` index field itself) is a provenance cell with `value`, `unit`, `formula`, `uses`, `sources`, and `description`, and `inputs.assumption_index` traces each model dial back to its source. Agents should also read [../AGENTS.md](../AGENTS.md) and [../atlas/map.md](../atlas/map.md).

Communications is the sibling application (the Iridium model and, beside it, the product case): see [../communications/README.md](../communications/README.md). It makes no data-center claims, and the two applications' headlines never add, because each runs as if it had the shared launch ramp to itself.
