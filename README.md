# Rocket Lab Research

Rocket Lab Research asks one practical question: what new orbital business could Rocket Lab build with the rockets and spacecraft it already makes? Each candidate application gets its own honest, source-linked feasibility study.

The recurring answer across applications is not sunlight or altitude. **Rocket Lab is an advanced, large-scale manufacturing company that makes rockets**, and space wins where it converts construction into an assembly line. Ground data centers and terrestrial networks are built site by site, constrained by permits, labor, water, grid queues, and geography. An orbital fleet is standardized units rolling off an assembly line, launched on a cadence Rocket Lab sets itself as it moves from a launch provider to its own anchor customer. Economies of scale and repeatability are the product; orbit is where they run.

New to Rocket Lab, Electron, or Neutron? Start with the [primer](rocket_lab_primer.md), a one-page catch-up on the company and its rockets.

## Orbital Applications

Two Neutron-launched orbital businesses are modeled here: **Communications** (Iridium's owned L-band spectrum) and an **Orbital AI-inference data center**. Both share the same 301-launch Neutron ramp through FY2036; each runs as if it had the ramp to itself, so their headlines never add.

| Application | Vehicle | FY2036 Headline (Published Model) | Conclusion |
|---|---|---|---|
| **Communications (Iridium L-band)** | Neutron | $10.10B/yr revenue, $8.55B/yr profit (84.6% margin) | [communications/conclusion.md](communications/conclusion.md) |
| **Orbital AI-inference data center** | Neutron | $5.31B/yr revenue, $1.77B/yr profit (33.3% margin) from the 268 nodes in orbit at the end of 2036; a 2036 launch costs 1.01x what the ground pays for the same work | [data_center/conclusion.md](data_center/conclusion.md) |

![Rocket Lab Research: Two Orbital Applications at FY2036](charts/rklb_applications_fy2036.svg)

*[Open full-size chart](charts/rklb_applications_fy2036.svg)*

## Supporting Launch And Vehicle Scale Studies

Separate from the two orbital markets above, two supporting studies examine how Rocket Lab's launch vehicles scale in cost and how Neutron compares to Starship. Neither is a modeled orbital market; these links point straight to their conclusions and tables:

- **[Neutron at Scale & Starship Comparison](neutron/conclusion.md)** ([tables](neutron/tables.md), [overview](neutron/README.md)): how Neutron's expendable second stage scales with cadence (`$11.48M` to `$5.70M` at 100/yr and `$4.63M` at 300/yr), full internal launch cost (`$9.93M` to `$10.38M` at 100/yr; `$8.06M` to `$8.21M` at 300/yr), and a like-for-like size and reuse comparison against Starship (at `$3M` of Starship ground operations, `4.22x` to `4.41x` as designed and `3.04x` to `3.47x` ideally reusable; roughly 77% to 84% of the gap is vehicle size, orbit and cost basis together).
- **[Electron at Scale](electron/conclusion.md)** ([tables](electron/tables.md), [overview](electron/README.md), [summary below](#electron-at-scale-a-feasibility-study)): how Electron's own launch cost drops from `$4.90M` today (24/yr) to `$1.75M` at 400/yr against SpaceX rideshare. No orbital application in this repository flies on Electron.

## Communications: The Iridium Model

Rocket Lab closed its acquisition of Iridium in December 2026 (FCC consent Dec 15, closed Dec 17), gaining a globally coordinated slice of L-band spectrum near 1.6 GHz that cuts through rain, clouds, and trees (`7.775 MHz` exclusive plus `0.95 MHz` shared in the US, modeled worldwide as `8 MHz`, `COMM-611`). Instead of chasing high-bandwidth video, it is an IoT-first global link for sensors, AI agents, voice, text, maps, and compact terminals.

Today's legacy fleet is 66 satellites moving about 174 Mbps total (`COMM-639`). Rebuilding it on Neutron at 16 flat-panel satellites per launch (with Neutron's assumed block upgrade, `15.4 m^2` antenna panel and laser links) scales the fleet to 4,288 satellites by FY2036:

The answer for FY2036, in the typical market:

| FY2036 (Product Case, Typical Market) | Amount |
|---|---:|
| Revenue a year | $10,102.8M |
| Fleet cost a year (build, launch and replace) | $1,554.4M |
| Profit a year | $8,548.4M |
| Margin | 84.6 percent |

About four fifths of the revenue is IoT. The prices are the investor's, and they stay flat: $10 a month for the small terminal, $50 for the mounted terminal, and $2 and $4 for the two IoT classes.

- **The fleet.** In this case every Neutron launch carries these satellites. Neutron's launch rate ramps up to 90 a year by FY2036. Each satellite lasts five years. Nothing is sold until 375 satellites are flying (the sales-gate coverage floor: 95 percent of a sampled geographic grid within +-55 degrees on a 90-degree proxy for 86.4 degrees, COMM-727, not measured universal service availability). The fleet passes that in FY2031, with 528 satellites. By FY2036 it flies 4,288. The satellites fly a polar orbit, at 86.4 degrees. Each serves a fifth to a quarter fewer people than on the 53 degree orbit of the model's 2026-10-13 artifact.
- **Two cases, never added.** The product case is what the network would sell. The table above is its typical market: each customer response at the middle of its range. It passes every test (at least a 50 percent margin, at least 75 percent of busy-hour terminal beams filled, IoT within its room, revenue rising across each of the four reported years) in 1,698 of the 2,000 markets the model draws. The engineering case is the most the fleet could carry. It gives the whole fleet to one kind of customer at a time. In FY2036 the small terminal alone would serve 19.7 million people for $2,366.8M a year, and the mounted terminal alone 2.7 million for $1,647.1M.
- **IoT's room.** In FY2036 the fleet's IoT capacity alone fits about 9.2 billion minimal-packet devices at 48 messages a day (an access-limited capacity, not a forecast). The product case sells both IoT classes at heavier usage (384 messages a day plus data IoT) and uses 38.9 percent of combined off-peak payload uplink (8.0 percent busy-hour payload, 18.0 percent access, 10.1 percent tone).
- **The devices.** The small terminal gets 2 Mbps while in use (about 10 off-peak). The mounted terminal gets 5 Mbps (about 13.4 off-peak). Rocket Lab can build and sell both, and the IoT modules, without waiting on a phone chipmaker (subject to normal national service authorizations). Phones and voice need a phone chip that speaks this band, so they are a later, separate model.
- **Room to grow.** Through FY2036 the launch rate, not the spectrum, limits the fleet. For the small terminal, adding satellites keeps adding capacity, more slowly: by about 26,171 satellites a 1 percent bigger fleet adds less than 0.1 percent more (its saturation number).
- **Never added.** The two cases never add. Neither do the two applications: both use the same 301 Neutron launches through FY2036, each as if it had them all.

The full communications case, with every number traced:

- [communications/conclusion.md](communications/conclusion.md): the verdict, both cases side by side, IoT's room, and the fleet by year.
- [communications/how_it_works.md](communications/how_it_works.md): the engine behind the verdict: the spectrum, the satellite, the capacity chain, the devices, IoT's room, the orbit, the costs, and the product case's method.
- [communications/README.md](communications/README.md): quick start, layout, and promotion commands for the communications models.
- [communications/assumptions.md](communications/assumptions.md): every dial of both models with its source class, including the all-in deployment posture.
- [communications/design.md](communications/design.md): the model-family structure, the saturation curve, and the promotion flow.
- [`models/iridium/default.json`](communications/models/iridium/default.json) and [`models/product_case/default.json`](communications/models/product_case/default.json): the two cases' promoted artifacts.

## Orbital AI Data Center

The second application turns data-center construction into an assembly line. GPU modules are built straight into Rocket Lab's own satellites, with solar, a deployable radiator, and laser links, and launched on Neutron at Rocket Lab's own cadence. That takes Rocket Lab from a launch provider to a requirer. One launch's worth is a node. Once the hardware comes off a production line, **60.6%** of a 2036 node's bill is the GPU modules, the same compute you buy on Earth, and **17.5%** is the launch. Built, launched, and flown for five years, it costs what the same compute costs on the ground, to within 1 percent. And it never sells for less than `1.5x` what it costs, so it keeps at least a third.

Each year's launches earn for five years, so revenue stacks like enterprise subscriptions. In 2036 the 268 nodes in orbit are only 60% of what a steady 90 launches a year would keep there. Carry the ramp on to 300 launches a year by 2040, an illustration past the ten years modeled, and the fleet reaches **898 nodes (~753 MW)**. At `1.5x` it brings in **$18.8B a year**; at `1.7x`, `$21.3B`.

| FY2036 (Base Case) | Amount | Notes |
|---|---:|---|
| 2036's launches | **90 launches, ~74 MW** | 90 new nodes (6,480 GPU modules), earning for five years |
| Living fleet revenue a year, at the end of 2036 | **$5.31B** | 268 nodes (~219 MW) at `1.5x` cost; `$6.01B` at `1.7x`, the high end of the investor's range |
| Living fleet profit a year, at the end of 2036 | **$1.77B** | **33.3% margin**; `$2.48B` and 41.2% at `1.7x` |
| Orbit against the ground, five years | **1.01x** | `$6.13B` in orbit, `$6.10B` on the ground, for the same GPU modules doing the same work |
| Feasibility (bear) case | **1.28x** | July 2026's case, on July's own count (solar and the radiator at `$20,000/kW` each); `$7.42B/yr` at `33.3%` |

*Counted: the GPU modules, the satellite, the launch, flying it, and the hours in Earth's shadow. Not counted: insurance, financing, taxes, overhead, lost launches, GPU modules that fail in orbit, and what the ground gets for its old ones. Launches before 2036 cost more than the ground, and sell for more; the [conclusion](data_center/conclusion.md#launches-by-year-2027-to-2036) has each year. None of this has flown. From 2026-12-24 to 2026-12-29 this page said orbit was cheaper than the ground. That was wrong: [what changed](data_center/conclusion.md#what-changed-since-july).*

The base case takes solar and the radiator off a production line (`$3,000` and `$1,000` a kilowatt, and 5 kg a kilowatt each at AI-1's sizes, investor-set, built up from parts), flies enough solar to run every GPU module to its last day, and takes a 2036 Neutron launch at `$11.4M`. For the unpriced upside (vertical-integration headroom, a lighter bus, no grid queue or local permit fight, and the 2040 runway), read [the structural case](data_center/structural_case.md).

The full data-center case, with every number traced to a source:

- [data_center/conclusion.md](data_center/conclusion.md): the verdict, why build nodes instead of selling the launches, the three price cases, how revenue stacks year on year, and the headline numbers.
- [data_center/structural_case.md](data_center/structural_case.md): the structural case, the pitch: the engine, what the numbers refuse to count, and the runway.
- [data_center/ai1_comparison.md](data_center/ai1_comparison.md): SpaceX's June 2026 satellite design: where our proportions come from, and the design run through this same model.
- [data_center/README.md](data_center/README.md): how the application works and how to run the model.
- [`models/space/default.json`](data_center/models/space/default.json) and [`models/space/feasibility.json`](data_center/models/space/feasibility.json): both cases, every number with its formula, units, and source.
- [Rocket Lab Primer](rocket_lab_primer.md): a one-page catch-up on Rocket Lab, Electron, and Neutron for readers new to the company.

## Neutron At Scale And Starship Comparison

Separate from the two orbital markets above, this supporting study tests how Neutron's expendable second stage and full launch cost decline at 25 to 300 launches a year (after ten years at each rate, in 2026 dollars), and compares Neutron against Starship at the same launch rate and propellant prices. The main pair is each rocket as designed (Neutron expends Stage 2, Starship reflies its ship), with one booster refurbishment share on both; pairs with equal reuse stand beside it. It is a launch-economics reference: the applications set their own launch costs.

| Held Rate (10 Years) | Stage 2 Alone | Full Internal Launch Cost (Tooling Out To In) | Cost / kg (13 t LEO, `NTR-001`) |
|---|---:|---:|---:|
| 25 launches / year | $8.47M | $17.00M to $18.80M | $1,307 to $1,446 |
| 100 launches / year | $5.70M | $9.93M to $10.38M | $764 to $798 |
| 300 launches / year | $4.63M | $8.06M to $8.21M | $620 to $632 |
| FY2036 ramp state (90/yr, 301 built) | $6.66M | $11.10M to $11.60M | cross-check: $13.0M in Communications (the data center's $11.396M was set from this row) |

- **Why Starship is cheaper per kg:** At 100 launches a year, with no common orbit established, Neutron runs **4.22x to 4.41x** Starship's cost per kg as designed, both boosters charged 6.7% of their build per flight (`$3M` Falcon 9 ground ops; **3.62x to 3.78x** at `$6M`, **3.04x to 3.18x** at `$10M`), or **3.04x to 3.47x** at `$3M` if both were ideally reusable, with no refurbishment (**2.39x to 2.72x** at `$6M`, **1.85x to 2.11x** at `$10M`). So at `$3M`, roughly **77% to 84%** of the gap (in logarithms) would stay with ideal reuse: vehicle size, orbit and cost basis together (**76% to 78%** with size taken first).
- **Read the full study:** [neutron/conclusion.md](neutron/conclusion.md), [neutron/tables.md](neutron/tables.md), and [neutron/README.md](neutron/README.md).

## Electron At Scale: A Feasibility Study

Electron is the rocket Rocket Lab flies today. The investor asked what it becomes taken to its limits: built and launched at 100, then 200 to 400 a year, with demand assumed, does its price per kilogram come down to where SpaceX's rideshare price is now? No application in this repository flies on Electron; this is a supporting study of Electron's own launch business, separate from the orbital markets above.

Electron's small size lends itself to a repeatable production line. Steady volume makes it worthwhile to automate more assembly and test steps, buy parts in larger batches, and add stations or duplicate a line. Amortization spreads the fixed cost of factories, pads, and crews over more flights. Wright's law captures the gains from experience as more rockets are built. [Electron production research](research/rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md#3-the-factory)

Each scenario shows what happens after ten years at that launch rate, beside today's pace of 24 a year. The cost of building a rocket falls 15% each time the total built doubles, down to $1.5M. The model uses $39M a year in fixed costs today and $100M at 200 or 400 flights a year. The prices below assume Rocket Lab passes the savings on and keeps about 44% of the selling price after paying to build and launch the rocket. All figures are in 2026 dollars.

| Launches a year | Rocket Lab's cost per launch | Customer price per kg to LEO | Customer price per kg to SSO |
|---|---|---|---|
| 24 (today) | $4.90M | $31,503 to $32,870 | $43,500 |
| 100 | $2.45M | $15,780 to $16,464 | $21,789 |
| 200 | $2.10M | $13,527 to $14,114 | $18,678 |
| 400 | $1.75M | $11,251 to $11,739 | $15,536 |

- **About $3M for a whole launch.** At 400 flights a year, the model puts the price of a dedicated Electron at about $3.1M. With roughly 270 kg on board, that's about $11,500 per kg to low Earth orbit. The whole flight costs the customer the same with a lighter payload, so the price per kg goes up. Rocket Lab's own cost is $1.75M per flight, or about $6,500 per kg at 270 kg. Scale narrows the price gap with rideshare. The premium buys a dedicated flight to the customer's orbit on their schedule.
- **Scale can turn into margin.** If Rocket Lab keeps charging $8.7M a launch, its margin after $80.5M a year in overhead and R&D rises from 5.1% today to about 78% at 400 flights a year. On launch costs alone, it rises from 43.7% to about 80%. With demand assumed, after ten years at 400 launches a year Electron brings in $3.48B a year at that price, with about $2.7B in profit after overhead and R&D. At about $3M per launch, annual revenue is $1.24B.
- **The dedicated market holds.** Dedicated launch contracts already run past 2028, with the furthest to 2031. The market case assumes SpaceX uses Starship mainly for its own missions, with limited room for small-satellite customers. A regular Starship rideshare service could change prices and availability.

The table compares two orbits at 500 km. Electron carries an estimated 265 to 276 kg to low Earth orbit (LEO) at 45 degrees and 200 kg to sun-synchronous orbit (SSO). SpaceX's 2026 Transporter benchmark is $7,000 per kg to SSO. The $7,000 estimate for Bandwagon to LEO comes from one source. Its 2025 price was $6,000 per kg.

The full Electron case, every number traced to its script or an `ELE` claim ID:

- [electron/conclusion.md](electron/conclusion.md): the verdict, why the cost falls, the market, the limits and the upside.
- [electron/tables.md](electron/tables.md): the tables, each row as its script prints it; [electron/README.md](electron/README.md) says how to re-run them.
- [research/rocket_lab/electron/scale/README.md](research/rocket_lab/electron/scale/README.md): the research behind it; [research/vision/electron_thesis.md](research/vision/electron_thesis.md): the investor's hypothesis and how the evidence revised it.

These are ballpark estimates for the launch rates modeled above.

## Repository Map

```text
rklb_space_data_center/
├── README.md            # this file: the two orbital applications and supporting launch studies
├── charts/              # overview chart for the two orbital applications
├── communications/      # orbital application 1: Communications (Iridium L-band, charts, models)
├── data_center/         # orbital application 2: Orbital AI Data Center (charts, models)
├── neutron/             # supporting launch study: Neutron at scale and Starship comparison
├── electron/            # supporting launch study: Electron at scale (tables, charts, scripts)
├── research/            # shared evidence wiki and source ledger
├── code/                # the model engine (rklb-value)
├── atlas/               # the agent map: pieces, flows, invariants (start at AGENTS.md)
└── docs/                # architecture decision records (ADRs)
```

## Running The Model

```sh
cd code
uv sync 2>&1 | tee /tmp/rklb_uv_sync.txt
uv run rklb-value scenarios/default.yaml --json | tee /tmp/rklb_model_output.json
uv run rklb-value --promote 2>&1 | tee /tmp/rklb_promote.txt
```

Pipe only stdout when saving the JSON; status and errors go to stderr. `--promote` refreshes the JSON under `data_center/models/` and refuses, writing nothing, if any validation check fails; the name `default` belongs to `code/scenarios/default.yaml`, and any other scenario needs its own lowercase `--output-name`. Promotion does not rewrite the [conclusion](data_center/conclusion.md); after a model change, review the artifacts and update the conclusion deliberately.

The communications models promote from `code/` too, the Iridium model first and then the product case, which reads it:

```sh
uv run python -m communications.json_output scenarios/iridium.yaml \
    communications/models/iridium/default.json
uv run python -m product_case.json_output scenarios/product_case.yaml \
    communications/models/product_case/default.json
```

The Iridium command reads the promoted saturation curve; the curve's own command, a long run, is in [communications/README.md](communications/README.md).

## Disclaimer

This is an independent research project with **no affiliation with, sponsorship by, or endorsement from Rocket Lab**. "Rocket Lab", "Neutron" and "Electron" name the real-world company and vehicles the analysis reasons about; all trademarks belong to their respective owners.

Nothing here is a Rocket Lab plan, guidance, or official figure. The numbers are source-linked feasibility estimates and chosen scenario assumptions, not predictions, forecasts, or financial projections. **Do not use this repository as investment advice or as a basis for any investment decision.** It is provided "as is" under the [MIT License](LICENSE), for research and discussion only.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026.
