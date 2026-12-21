# Current State: Communications

This application asks what a Neutron-launched fleet could deliver on Iridium's
owned L-band, and what that network would sell. Its public surface is two
models side by side, the engineering case (the Iridium model) and the product
case, with their promoted artifacts and a static reviewed conclusion.

## What Is Current

- The static conclusion is `communications/conclusion.md`, with the engine's
  detail in its companion, `communications/how_it_works.md`.
- The Iridium model's artifact is `communications/models/iridium/default.json`
  (schema `iridium-v7`, stamp 2026-12-13). It reads the saturation curve,
  `communications/models/iridium/saturation_curve.json` (schema
  `saturation-v2`, stamp 2026-12-13).
- The product case's artifact is `communications/models/product_case/default.json`
  (schema `product-case-v1`, stamp 2026-12-13). It reads the Iridium artifact.
- The scenarios are `code/scenarios/iridium.yaml` and
  `code/scenarios/product_case.yaml`.
- The code: `code/src/communications/`, eight modules (config, constants,
  engine, iridium, saturation, saturation_curve, ground, json_output) carrying
  the Iridium model, the saturation curve's computation, the shared engine and
  the cellular family; and `code/src/product_case/`, the product case.
- The full test suite passes from the repository root, with mypy strict and
  ruff clean.
- The evidence library lives in `research/` under the `COMM-*` source ledger.

## Current Read

The answer for FY2036, in the product case's typical market:

| FY2036 | Amount |
|---|---:|
| Revenue a year | $10,102.8M |
| What the fleet costs a year (build, launch and replace) | $1,554.4M |
| Profit a year | $8,548.4M |
| Margin | 84.6 percent |

In this case every Neutron launch carries 16 of these satellites. The fleet
passes the 375-satellite coverage floor in FY2031, with 528 satellites flying,
and reaches 4,288 in FY2036. Building, launching and replacing them costs
$191.4M a year in FY2031 and $1,554.4M a year in FY2036. The cost model is
investor-flat (2026-07-09): $1.0M to build a satellite and $13.0M a launch at
any cadence.

The engineering case is the most the fleet could carry. It gives the whole
fleet to one kind of customer at a time. In FY2036 the small terminal alone
would serve 19,723,324 people for $2,366.8M a year, at a 34.3 percent margin of
its own. The mounted terminal alone would serve 2,745,142 for $1,647.1M, at
5.6 percent. On the investor's polar shell (86.4 degrees, 2026-12-13), with
the prices unchanged, each satellite serves a fifth to a quarter fewer people
at the reported fleets than on the 53 degree shell of the 2026-10-13 artifact
(25 to 26 percent fewer in FY2031, 20 to 22 in FY2036). In FY2036 each
class's break-even price is 24 to 28 percent higher: $6.57 for the small
terminal, $47.19 for the mounted terminal and
$7.73 for the phone class a month. The mounted terminal's own margin falls
to -5.5 percent at the steady state (7,200 satellites), and its first
interval below cost, 3,025 to 3,969 satellites, is inside the window. IoT is
a capacity there, not a forecast. In FY2036 the fleet's IoT room fits
9,248,069,754 minimal-packet devices, or 802,504,535 data IoT devices, each
class alone.

The product case is what the network would sell: four classes at the
investor's prices, held flat. The table above is its typical market, and 78.3
percent of its revenue is IoT. The case passes every test in 1,698 of the
2,000 markets the model draws. The typical market sits a little below the
median of those markets. The two cases are never added.

Treat these as traceable model outputs from the artifacts, not a final
recommendation.

## What Is Not Current

- Operations cost is explicitly zero, a stated assumption and a line to
  research and add later.
- The phone class is sized in the engineering case, but a phone needs a chip
  for the band: the phone is a later, separate model.
- The terminals' upload speeds and their share of IoT's room are not stated
  until the uplink research is validated.
- The product case reports four years (FY2031, FY2033, FY2035, FY2036), not
  every year.
- The High-Bandwidth Cellular Pure Play model is kept as the second family and
  is on hold, with its own pending items: its ground-versus-space conclusions
  material, its revenue cases, and the 50-million and 100-million subscriber
  projections.

## How To Read This Application

Start with `conclusion.md`, then `how_it_works.md`. Use the three artifacts under `models/` for actual
values. Use `assumptions.md` for where every dial comes from and `design.md`
for how the models, folders, and derivations fit together.

Use `research/LIBRARY.md` and `research/RESEARCH_TRACKER.md` to understand
where assumptions came from and what research is still open. Research
documents may contain older vocabulary or superseded numbers; the promoted
JSON and the static conclusion are the current communications output.

## Open Work

- Keep `conclusion.md` tied to the promoted JSON through deliberate review,
  not automatic promotion output. Promote the product case again whenever the
  Iridium artifact changes.
- The phone as its own model, once a phone chip speaks the band.
- The terminals' upload, once the uplink research is validated.
- The product case's other years (FY2032 and FY2034), which need usage values.
- Operations cost: research the line and replace the explicit zero.
- Keep the three lanes exact in all prose: cellular phones, broadband dish,
  MSS on Iridium L-band. Subscribers are people; IoT are devices.
- Track the external clocks: the Rocket Lab-Iridium close (done 2026-12-17), the
  Amazon-Globalstar close (2027), whether a new FCC rulemaking ever reopens Iridium's 1.6 GHz
  request (refused by the FCC on 2026-04-23, DA 26-398; no review of that part
  found as of 2026-11-16), and the Iridium replacement window (about 2035).
