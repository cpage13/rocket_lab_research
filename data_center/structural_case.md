# The Structural Case

*A companion to the [conclusion](conclusion.md), which carries the numbers, and the [assumptions](assumptions.md), which carry the sources. A "node" is one Neutron launch's worth of orbital compute: dense silicon-and-memory GPU modules built directly into custom, assembly-line flight buses (with solar, power, thermal, and optical links), rather than off-the-shelf Earth data-center racks. The model flies one node a launch; Rocket Lab could divide it into smaller satellites, at the price of a bus for each. This document is the pitch: why Rocket Lab, almost alone, is positioned to build the fleet, and what the conclusion's numbers still leave out.*

## The Case In Five Points

1. **Rocket Lab is an advanced, large-scale manufacturing company that makes rockets, and space turns construction into manufacturing.** A ground data center is a construction project: land, permits, water, grid hookups, local politics, and skilled labor, coordinated site by site, often for years. An orbital fleet is an assembly-line product: standardized units rolling off a factory floor, launched on a repeating schedule. Repeatability is the product. Orbit is just where it runs.
2. **Rocket Lab builds the parts instead of buying them.** It already makes almost the entire spacecraft in-house, and the model still prices the bus and the compute integration at outsider buy-rates, so the supplier margin Rocket Lab pays to itself on those lines is cost headroom the numbers never count.
3. **It owns the rocket, so it goes from a provider to a requirer.** Launch cadence stops being a queue of other people's payloads and becomes a dial you set to feed your own factory. You set your own cadence, and that is what lets every other cost fall.
4. **Advanced assembly-line manufacturing is already its day job.** Rutherford engines, automated composite layup, the Flatellite line: the manufacturing muscle exists. The orbital compute node is a new application of it, not a new capability.
5. **The advantages compound.** Captured margin funds the production line, guaranteed cadence keeps the line fed, the learning curve makes everything around the GPU modules cheaper, and premium revenue lanes (sovereign, secure, laser-linked) open on the other side.

Where the model stands against this case: the base case prices solar and the radiator as production-line hardware, flies a launch at full cadence, and runs the thermal design SpaceX showed with AI-1. Together they carry it to about **0.88x** a ground build, built and launched, and about level with it (**1.03x**) once flying the fleet and lost hours are counted. It sells at the ground's own price, `1.5x` what the ground pays: the low end of the investor's range, whose high end is `1.7x` ([the conclusion](conclusion.md)). The rest of this list the model still refuses to count: the margin on the lines it prices at buy-rates, learning on the bus, and every premium revenue lane. The feasibility (bear) case, with solar and the radiator at `$20,000` a kilowatt each, stays beside it at **1.28x**.

The sections below take the five points one at a time, with the receipts. Then come the two sections the numbers leave out: what the model refuses to count, and the runway.

## It Builds, It Does Not Buy

A node is a custom flight bus built around dense silicon-and-memory GPU modules, and Rocket Lab already makes almost all of that bus: solar cells through finished arrays, reaction wheels, star trackers, sun sensors, separation systems, radios, flight and guidance software, avionics, batteries, composites, precision machining, payload electronics, laser inter-satellite links, and robotic arms and actuators. Where it lacked a capability it bought the company that had it. Where it could buy or build, it has chosen to build: its electric propulsion was designed and produced in-house rather than acquired.

The clearest case is the power-and-thermal stack. Solar, power management, and thermal control are one coupled system, and Rocket Lab already builds and flies its own. Two pieces are not products yet at node scale: power electronics for hundreds of kilowatts, which it already builds at spacecraft size, and a large deployable radiator. The radiator is stamped or welded sheet metal, tubes, pumps, and coolant, folded up for launch. It is squarely in its wheelhouse, it is not hard next to building a rocket, and integrating it is exactly how it would optimize the coupled stack. We expect it to build that, not buy it: outsourcing the radiator long-term would be unreasonable for a company that builds everything around it.

This is where the model's pricing comes back, with the bookkeeping stated exactly. The bus line, and the networking and integration inside the compute line, are priced the way an outsider would buy them, and Rocket Lab builds those, so the supplier margin there is real headroom the numbers never count. Solar and the radiator are priced at what a production line would spend on them, about `$3,000` and `$1,000` a kilowatt, built up from [materials, parts and hours](assumptions.md#what-a-square-meter-costs), so the model claims no second margin there. As Beck puts it, vertical integration is "not a religion ... not even a strategy. It's just a necessity." The full sourced inventory: [vertical_integration_stack_2026.md](../research/rocket_lab/vertical_integration_stack_2026.md).

## It Launches Itself: From Provider To Requirer

Owning the parts is half of it. Owning the rocket is the other half, and it changes the physics of the business. Electron, Rocket Lab's operational rocket, flies when its customers are ready, not when Rocket Lab is. Beck has said it plainly: the constraint is "really when customers are available to fly," and "payloads are ready until they are not." For a launch provider, cadence is something customers hand you.

An in-house data center flips Rocket Lab from a provider to a requirer. Rocket Lab becomes its own payload, so cadence stops being a number it waits for and becomes a number it plans. A dedicated customer placing a large, repeatable order is a fundamentally different thing from a queue of intermittent ones: you can build a factory to it, spread the heavy fixed costs of launch across a known and rising rate, and watch the cost per flight fall as the rate climbs. That consistency is what unlocks scale.

The high-cadence regime is reachable, not wishful, because Rocket Lab is not a one-product company. It flies rockets, builds satellites, and sells components. A data center adds a large, steady, in-house customer for Neutron that helps pull the whole fleet up the cadence curve, while the fixed base (pads, factories, crews) is shared across every other launch and contract. The data center does not just benefit from the cadence. It helps create it.

**What about Starship?** It will probably carry most of what goes to orbit, and more cheaply per kilogram. That matters far less for high-value compute than for bulk cargo. In 2036 the launch is 20 percent of what a node costs and the GPU modules are 62 percent, and every rival buys the same compute. Hand a rival its launch completely free: at the same price, its built-and-launched margin is 54 percent against Rocket Lab's 42 percent. If the rival hands over only its `$11.4M` launch saving in a lower price, Rocket Lab matches it and keeps 34 percent. Even if the rival cuts price all the way down until its own margin returns to 42 percent, Rocket Lab matches it and still keeps 27 percent. Neutron only has to be competitive, and once its booster lands, only the second stage is thrown away.

See [self_launch_cadence_and_manufacturing_advantage_2026.md](../research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md).

## The Data Center Comes Off A Line

Put those together and the node stops being a building and becomes a product. The parts arrive at the factory, run down a production line, and a finished node comes off the end. You test it, it goes on the rocket, and then you do it again. Like anything off a line, each one is cheaper and more consistent than the last.

On the ground, that same compute is not a unit off a line. It is a construction project: a parcel of land, a power substation, a grid hookup that takes years, water and cooling, a workforce to hire and house, and a permit fight. The AI data centers entering service in 2025 took more than seven years on average to come online, and the industry is now reaching for modular, factory-built designs, a quiet admission that the repeatable unit wins.

The reason to believe Rocket Lab can do this is that it already does, for harder things than a satellite. Rutherford is one of the most-produced rocket engines on Earth, its parts printed in about a day. An automated cell nicknamed "Rosie" lays up an Electron composite airframe in roughly twelve hours, work that once took four hundred hours by hand. The Flatellite was designed from the start to be mass-manufactured. Beck's description of the Neutron engine program is the whole thesis in six words: "We didn't do that. We built a production line."

The work that remains is real: no node has been built, the Neutron-class line is installed but not yet flight-proven, and node costs are unproven. But it is the application that is new, not the muscle. A node is a composite-structured, high-power satellite bus with a thermal system and a compute payload, and every step that line would need is one Rocket Lab runs today. See [manufacturing_capability_2026.md](../research/rocket_lab/manufacturing_capability_2026.md).

## The Flywheel

None of these advantages stands alone. Each one turns the next. Building instead of buying captures the margin that funds the line. Launching itself guarantees the cadence that keeps the line fed and thins the fixed cost of every flight. The line earns a learning curve, so everything around the GPU modules keeps getting cheaper, until the compute itself is most of what is left to pay for (the flat point).

The wheel turns on the revenue side too. A laser-meshed constellation can sell connectivity as well as compute, and the things a customer will pay a premium for (sovereignty, security, and a site that needs no land, water, grid, or local permits) are revenue the model never charged for. Lower cost on one side, higher-value revenue on the other, each turn paying for the next.

## What The Numbers Refuse To Count

The 0.88x already pays for three things: solar and radiators off a production line, a launch at full cadence, and the hot-running radiator design. Everything else in this document it refuses to count. Each item below is a stated, unpriced lever, and every one of them moves cost down or revenue up:

- **The margin Rocket Lab pays itself.** The bus, and the networking and integration inside the compute line, are priced at outsider buy-rates. Rocket Lab builds those, so the supplier margin on them is uncounted headroom. (Solar and the radiator already sit at a line's own cost, so no margin is claimed twice; the NVIDIA silicon is genuinely bought and carries no such claim.)
- **Learning on the bus.** The bus is now the biggest piece of hardware after the GPU modules and the launch: `$6.9M` a node, more than twice solar and the radiator together. Its price stops falling in 2031, as if the line stops learning, while the number built doubles about 2.5 times from 2032 to 2036 alone (55 nodes to 301). Other industries have seen 10 to 25 percent off for each doubling (`RLDC-WRIGHTS-LAW-BAND`). Those are analogues: no node has flown, and learning rates are not reliably constant.
- **Launch has further to fall.** The launch line prices the cadence of 2036, `$11.4M` a flight at 90 a year. The [Neutron study](../neutron/conclusion.md) reads `$8.06M` to `$8.21M` at 300 a year.
- **Weight.** A lighter satellite carries more GPU modules on the same launch, and the GPU modules are what earn. The model still flies July 2026's weights for solar, the radiator, and the bus.
- **Seven-year life.** The model retires nodes at five years. Build them for seven and the cost against the ground falls from 0.88x to about 0.83x, before the extra shielding and station-keeping are weighed (a single-digit percent of mass). The ground spreads its cost over seven years too, so the yearly price drops about 26 percent (a longer contract sells at 1.47 times the ground's cost, not 1.5), and a node earns about 7 percent more profit over its life.
- **Premium revenue lanes.** Compute is sold at the ground's price, commodity-style: `1.5x` what the ground pays (`1.7x` in the Up case). Sovereign capacity, physically separated secure compute, and laser-mesh connectivity are worth more than commodity inference, and the model charges nothing extra for any of them.

One honest exclusion from this list: operational learning. The build-and-launch count books zero operating cost in orbit (no power bill, no water, no site staff), so there is no ops line for learning to shrink, and pricing real operations pushes the other way: [the conclusion's hedge](conclusion.md#the-one-hedge-the-feasibility-bear-case) says how far. Repetition still buys operational maturity, but it shows up as execution risk falling with every flight, not as another cost cut.

## The Runway

Carry the plan forward and revenue stacks like a subscription business. The ten years modeled end in 2036 with Neutron's cadence still climbing, and the five-year pipe is only 60 percent full (`268` living nodes out of `450` at a steady `90/yr`). Run the same model on to 2040, with launches climbing to **300 a year** (`122`, `164`, and `222` on the way), and the living fleet more than triples, to **898 nodes** and about **651 MW**.

| The 2040 Fleet, A Year | Built And Launched | Flying And Lost Hours Counted Too |
|---|---:|---:|
| At `1.5x` what the ground pays | **$18.11B** at 41.9% | **$16.21B** at 31.4% |
| At `1.7x` | **$20.53B** at 48.7% | **$18.37B** at 39.5% |

Nothing in physics stops launches at 90, or at the 150 a year the ten-year window's pads and rockets support (`RLDC-CADENCE-CEILING-150`): 300 takes more of both. The 2036 node already flies a GPU generation nobody has announced, and 2040 leans on more of them. So read these four years as a direction, not a result (`RLDC-FORWARD-WINDOW-2040`; the flying and lost-hours estimates are 2036's, carried on, `RLDC-ORBIT-UNCOUNTED-2036`).

Now place that against the market. The 2036 living fleet, about `191 MW`, is two tenths of one percent of the roughly `100 GW` mid-2030s AI-capacity reference, and even the 2040 illustration is under one percent. The venture never needs meaningful market share to matter: at 0.2 percent of the reference it is already a `$5.0B` a year business built and launched (`$4.5B` everything counted), about 8.3 times Rocket Lab's entire certified FY2025 revenue of `$602 million` (the 2040 illustration is about 30 times). Demand for AI compute is measured in gigawatts and the plan is measured in launches, so at this size the constraint that binds is Rocket Lab's production rate, not the market's appetite.

That is the case. The conclusion's 0.88x puts the hardware on a production line, flies it at Rocket Lab's own cadence, sells it at the ground's price, and switches the rest off: no margin on the buy-priced lines, no learning on the bus, no premium revenue, and a window that ends while cadence is still climbing. It is an optimistic read, not a promise, and the bear case stands beside it. It is the shape of an advanced assembly-line manufacturing company that, almost alone, already owns nearly every piece of the thing it would be building.
