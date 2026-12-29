# The AI-1 Comparison

*Companion to the [conclusion](conclusion.md) (the numbers) and the [structural case](structural_case.md) (the why), source-linked through the [assumptions](assumptions.md). On June 8, 2026, SpaceX revealed AI-1, its orbital AI data-center satellite. AI-1 is an unflown design revealed three days before SpaceX's IPO; the AI-1 figures here are SpaceX's, the press's or our arithmetic on them ([sources](../research/competitors/starship_addendum.md)), and this page takes the design as real. Said once, not repeated.*

**The short version: AI-1 gives us the proportions.** It is the best public look at an orbital data center designed by a company that already builds satellites by the thousand. We use it for proportion, not as a blueprint: how much solar and how much radiator a kilowatt of compute needs. On those proportions, solar and a radiator off a production line come to about $3,000 and $1,000 a kilowatt. By our own parts lists, not SpaceX's, they weigh about 5 kg a kilowatt each. That is most of what took the model from 1.28x the ground to **0.82x**. Scale a Neutron node to AI-1's published 70 kW a tonne, with today's GPUs, and the same model reads **0.78x**. Both count building and launching. With flying the fleet and lost hours counted too, they read about 0.97x and 0.94x (`RLDC-ORBIT-UNCOUNTED-2036`).

## What AI-1 Says About Size

| | AI-1 | Each Kilowatt Of Average Compute | Each Installed Kilowatt In The Model | Cost Of That Off A Line |
|---|---:|---:|---:|---:|
| Solar | about 600 m2 | 5.0 m2 | 4.25 m2 | about $2,800, set at **$3,000** |
| Radiator | up to 110 m2 | 0.92 m2 | 0.78 m2 | about $1,020, set at **$1,000** |

In June SpaceX gave no areas: the 600 m2 is our arithmetic, 150 kW at its 250 W/m2, and the 110 m2 is the press's. AI-1 averages 120 kW of compute. The model counts installed power. For sizing we assume the same 85 percent average load the ground's side uses, not a simulated day in orbit, so each installed kilowatt needs 85 percent of that area. What a square meter [costs](assumptions.md#what-a-square-meter-costs) and [weighs](assumptions.md#what-a-square-meter-weighs), part by part, is in the assumptions ledger.

The design is already moving, and the proportions are holding. [SpaceX's page](https://www.spacex.com/spacexsi/starmind) (read 2026-12-24) now shows a bigger AI-1: 175 kW average and 250 kW peak, a 210 kW array at 250 W/m2 (840 m2), 160 m2 of radiator and 75 kW a ton. That is 4.8 square meters of solar and 0.91 of radiator an average kilowatt, against June's 5.0 and 0.92. The rest of this page uses June's, except where it says December.

The GPUs will change every couple of years and the satellite with them, so nobody will fly this exact design in 2036. The proportions are what carry over.

## What AI-1 Can Say About Weight

SpaceX publishes kilowatts a tonne for the whole satellite and no weight for any part. So the base case's weights, 5 kg a kilowatt for solar and 5 for the radiator, come from [our own parts lists](assumptions.md#what-a-square-meter-weighs), and AI-1 is a check on them, not a proof.

Put a pair of weights on AI-1's own areas, add NVIDIA's rack for space at about 500 kg, and see what SpaceX's figure leaves for the rest of the satellite:

| Kilograms Left For The Rest Of AI-1 | June 2026 (70 kW A Tonne) | December 2026 (75) |
|---|---:|---:|
| Today's 5 and 5 | 231 | 818 |
| The older 11 and 1.65 | -143 | 320 |

The older pair does not fit June's AI-1 at all. The new pair leaves something, and we do not know if it is enough. This reads SpaceX's kilowatts as peak power, and December's "ton" as a metric one. If the kilowatts are average, AI-1 is lighter than either of our parts lists.

## The Numbers

Same model, same 12.5 t, same hardware and launch prices, the ground charged the same way. One thing changes: the node is scaled to AI-1's 70 kW a tonne (B300/GB300 GPUs held at 2026, solar at 3 kg a kilowatt, the radiator at 1.5, a 0.10 t bus). That split of the weight is ours and older than the base case's 5 and 5, and only its sum moves the result. The settings are [`code/scenarios/ai1_equivalent.yaml`](../code/scenarios/ai1_equivalent.yaml), a labeled comparison and never published as a case. The node is not one AI-1: it packs about six to seven AI-1s' worth of hardware into one launch. What each year's launches earn a year (verified runs):

| Launch Year | Launches | Revenue / Yr: Base Case | Revenue / Yr: AI-1 Sizes |
|---|---:|---:|---:|
| 2027 | 2 | $39M | $40M |
| 2029 | 5 | $103M | $101M |
| 2032 | 22 | $488M | $444M |
| 2036 | 90 | $2.13B | $1.82B |

The two start level. The base case then pulls ahead, to 17 percent more in 2036, because its GPUs move on and AI-1's do not.

| FY2036 | Base Case | AI-1 Sizes, Today's GPUs |
|---|---:|---:|
| Compute a launch | 890 kW (78 GPU modules) | 902 kW (440 smaller GPU modules) |
| Cost over the ground | 0.82x | 0.78x |
| 2036 launches: revenue / yr | $2.13B | $1.82B |
| 2036 launches: profit / yr | $0.96B | $0.87B |
| Living fleet (268 nodes): revenue / yr | $6.22B | $5.41B |
| Living fleet: margin | 43.7% | 45.9% |

The AI-1 sizes read lower for one reason: today's GPUs cost less a megawatt than 2036's, so what is saved around them counts for more. Weight no longer separates the two. The base case flies about 72 kW a tonne, and AI-1 70 in June and 75 in December. That is what weight does: the less the satellite weighs, the more GPUs ride on each launch.

How the model got here, each step one it tracks:

| Step (2036) | Orbit Over The Ground |
|---|---:|
| Until July 2026: a heavy radiator, solar and radiator at $40,000 a kilowatt | 1.92x |
| AI-1's light radiator, still $40,000 | 1.69x |
| The feasibility (bear) case: $20,000 a kilowatt | 1.28x |
| The base case until 2026-12-29: $3,000 and $1,000 a kilowatt, an $11.4M launch, its own GPU table | 0.88x |
| **The base case: solar and the radiator at 5 kg a kilowatt each, not 11 and 1.65** | **0.82x** |
| AI-1's sizes and today's GPUs, at the base case's costs | 0.78x |

*A correction. Until 2026-12-24 this page gave the AI-1 sizes 0.91x, at the feasibility case's costs, with the ground paying for racks by the package. By the megawatt it was 1.30x (`RLDC-AI1-EQUIVALENT`).*

## Ten Years Out

AI-1 carries today's silicon (about one GB300 NVL72 rack), so the AI-1-sized node holds it; the base case's GPUs advance. The two designs age in opposite directions (design years below; the tables above start at 2027, the first launch year):

| Launch Year | Base Case Node | AI-1-Sized Node | Compute Ratio |
|---|---:|---:|---:|
| 2026 | 519 kW / 3,795 PF | 902 kW / 6,600 PF | 1.7x |
| 2029 | 842 kW / 15,300 PF | 902 kW / 6,600 PF | 0.4x |
| 2032 | 871 kW / 29,047 PF | 902 kW / 6,600 PF | 0.2x |
| 2036 | 890 kW / 54,389 PF | 902 kW / 6,600 PF | 0.1x |

Today's rack buys a 1.7x head start; advancing silicon takes over within three years.

How much could a Neutron node carry at AI-1's own density? At its published 70 kW a tonne, a 12.5 t node is about **0.9 MW**, which is what the base case now carries (890 kW). With both wings folded, our two counts put that node at about 46 and 57 of the model's 80 cubic meters, so weight runs out before room does, unless the fold is a loose one (`RLDC-FAIRING-VOLUME-80M3`). An earlier version of this page said 2.4 MW by 2036. It counted two thirds of the node's weight as GPUs, which get lighter for each kilowatt every generation, so it grew past anything AI-1 itself claims (`RLDC-AI1-ADVANCING-VOLUME-2036`).

## What AI-1 Is

| Spec | Value | Status |
|---|---|---|
| Compute power | 120 kW average / 150 kW peak | confirmed |
| Specific power | 70 kW of compute per tonne | confirmed |
| Solar | 250 W/m2, about 600 m2, about 70 m span | confirmed (area derived) |
| Whole-satellite mass | about 1.7 to 2.1 t | derived |
| Silicon | about one GB300 NVL72 rack; NVIDIA first, interchangeable bay | NVIDIA + bay confirmed; the one-rack size is the press's |
| Throughput | about 1.1 to 1.44 exaFLOPS dense FP4 | derived (no official FLOPS) |
| Radiator | up to 110 m2, deployable liquid, double-sided knife-edge, redundant pumps | press; orientation pending confirmation |
| Launch | Starship to about 600 km; first deployments as early as 2028, factory targeted end-2027 | press |

Two readings matter. The headline power is compute power, the same basis as our node: solar output sits about equal to peak compute, so cell efficiency sets array area, not delivered watts. And the silicon is our FY2026 model year: 72 packages at 15 PF reproduce the rack's throughput, and our compute mass matches a real NVL72. Their satellite is the first column of our model, not the last.

## The Radiator: The Bet We Now Share

Our original node-mass write-up assumed the radiator co-mounts on the back of the solar array ([node_mass_model.md](../research/node_design/node_mass_model.md) Section 4; the model's `single_face_co_mounted` architecture, kept as an older, heavier setting). AI-1 flies a separate, double-sided, knife-edge radiator run hot instead, and since 2026-07-14 so does the model: a radiator backed by the solar array loses a radiating face and absorbs array heat, so the separated wing is simply the better architecture. The physics is one line: radiated flux scales as temperature to the fourth power, so a hotter loop sheds more heat from less area.

| Radiator | Heat It Sheds | What Buys It |
|---|---:|---|
| The model's before July 2026, on the back of the array | 350 to 417 W/m2 | one face, and the array's own heat |
| Redwire's May 2026 study | 757 W/m2 | a 48 C interface |
| AI-1, and both cases today: 110 m2 at 120 to 150 kW | 1,091 to 1,400 W/m2 | both faces, 74 to 97 C |

None of these has flown at this size. The advantage is temperature, not material, and not a heat pump (mass-negative on our dials). The open engineering is the path from GPU to coolant to panel at that temperature. On our two designs, water has to go into the GPU modules at about 62 C on one and 76 C or more on the other. Today's take 45 C (`THR-018`, `RLDC-SOLAR-RADIATOR-MASS`).

The model still polices the comparison: the AI-1-sized run trips the pinned-silicon validation flag by design, labeling itself. A literal AI-1 does not fit Neutron (a 70 m span built for a 9 m fairing): the mass ratios carry over, the form factor does not. By the same rough count, the array stays comfortable below about 1 MW (`RLDC-FAIRING-VOLUME-80M3`).
