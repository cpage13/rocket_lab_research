# The AI-1 Comparison

*Companion to the [conclusion](conclusion.md) (the numbers) and the [structural case](structural_case.md) (the why), source-linked through the [assumptions](assumptions.md). On June 8, 2026, SpaceX revealed AI-1, its orbital AI data-center satellite. AI-1 is an unflown design revealed three days before SpaceX's IPO; every AI-1 figure here comes from that reveal ([sources](../research/competitors/starship_addendum.md)), and this page takes it as real. Said once, not repeated.*

**The short version: AI-1 is the yardstick.** It is the best public look at an orbital data center designed by a company that already builds satellites by the thousand. We use it for proportion, not as a blueprint: how much solar and how much radiator a kilowatt of compute needs. On those proportions, solar and a radiator off a production line come to about $3,000 and $1,000 a kilowatt, and that is most of what took the model from 1.28x the ground to **0.87x**. Build a Neutron node to AI-1's own published sizes, with today's GPUs, and the same model reads **0.78x**.

## What AI-1 Says About Size

| | AI-1 | Each Kilowatt Of Average Compute | Each Installed Kilowatt In The Model | Cost Of That Off A Line |
|---|---:|---:|---:|---:|
| Solar | about 600 m2 | 5.0 m2 | 4.25 m2 | about $2,800, set at **$3,000** |
| Radiator | up to 110 m2 | 0.92 m2 | 0.78 m2 | about $1,020, set at **$1,000** |

AI-1 averages 120 kW of compute. The model sizes hardware by installed power and runs it at 85 percent on average, so each installed kilowatt needs 85 percent of that area. What a square meter costs, part by part, is in the [assumptions ledger](assumptions.md#what-a-square-meter-costs).

The GPUs will change every couple of years and the satellite with them, so nobody will fly this exact design in 2036. The proportions are what carry over.

## The Numbers

Same model, same 12.5 t, same costs, same launch price; only AI-1's remaining sizes swapped in (B300/GB300 GPUs held at 2026, solar at 3 kg a kilowatt, a 0.10 t bus; the settings are [`code/scenarios/ai1_equivalent.yaml`](../code/scenarios/ai1_equivalent.yaml), a labeled comparison and never published as a case). The node is not one AI-1: it packs about six to seven AI-1s' worth of hardware into one launch. What each year's launches earn a year (verified runs):

| Launch Year | Launches | Revenue / Yr: Base Case | Revenue / Yr: AI-1 Sizes |
|---|---:|---:|---:|
| 2027 | 2 | $25M | $40M |
| 2029 | 5 | $92M | $101M |
| 2032 | 22 | $440M | $444M |
| 2036 | 90 | $1.97B | $1.82B |

AI-1's sizes earn more early, because they lift more kilowatts a launch. By 2036 the base case earns more, because its GPUs have moved on nine years and AI-1's have not.

| FY2036 | Base Case | AI-1 Sizes, Today's GPUs |
|---|---:|---:|
| Compute a launch | 753 kW (66 GPU packages) | 902 kW (440 smaller GPU packages) |
| Cost over the ground | 0.87x | 0.78x |
| 2036 launches: revenue / yr | $1.97B | $1.82B |
| 2036 launches: profit / yr | $0.82B | $0.87B |
| Living fleet (268 nodes): revenue / yr | $5.70B | $5.41B |
| Living fleet: margin | 40.5% | 45.9% |

The AI-1 sizes read lower for two reasons, about half each. The same launch is spread over 902 kW instead of 753: that is what weight does, since the less the satellite weighs, the more GPUs ride on each launch. And today's GPUs cost less a megawatt than 2036's, so what is saved around them counts for more.

How the model got here, each step one it tracks:

| Step (2036) | Orbit Over The Ground |
|---|---:|
| Until July 2026: a heavy radiator, solar and radiator at $40,000 a kilowatt | 1.92x |
| AI-1's light radiator, still $40,000 | 1.69x |
| The feasibility (bear) case: $20,000 a kilowatt | 1.28x |
| **The base case: $3,000 and $1,000 a kilowatt, an $11.4M launch** | **0.87x** |
| AI-1's sizes and today's GPUs, at the base case's costs | 0.78x |

*A correction. Until 2026-12-24 this page gave the AI-1 sizes 0.91x, at the feasibility case's costs. That figure charged the ground $80,000 of racks and networking for each of 440 small GPU packages. Charged by the megawatt, as the base case's ground is in 2036, it was 1.30x (`RLDC-AI1-EQUIVALENT`).*

## Ten Years Out

AI-1 carries today's silicon (about one GB300 NVL72 rack), so the AI-1-sized node holds it; the base case's GPUs advance. The two designs age in opposite directions (design years below; the tables above start at 2027, the first launch year):

| Launch Year | Base Case Node | AI-1-Sized Node | Compute Ratio |
|---|---:|---:|---:|
| 2026 | 457 kW / 3,345 PF | 902 kW / 6,600 PF | 2.0x |
| 2029 | 688 kW / 12,500 PF | 902 kW / 6,600 PF | 0.5x |
| 2032 | 729 kW / 24,294 PF | 902 kW / 6,600 PF | 0.3x |
| 2036 | 753 kW / 46,021 PF | 902 kW / 6,600 PF | 0.1x |

Today's rack buys a 2x head start; advancing silicon takes over within three years.

How much could a Neutron node carry at AI-1's own density? At its published 70 kW a tonne, a 12.5 t node is about **0.9 MW**, against the base case's 753 kW, and that still fits the fairing (`RLDC-FAIRING-VOLUME-80M3`). An earlier version of this page said 2.4 MW by 2036. It counted two thirds of the node's weight as GPUs, which get lighter for each kilowatt every generation, so it grew past anything AI-1 itself claims (`RLDC-AI1-ADVANCING-VOLUME-2036`).

## What AI-1 Is

| Spec | Value | Status |
|---|---|---|
| Compute power | 120 kW average / 150 kW peak | confirmed |
| Specific power | 70 kW of compute per tonne | confirmed |
| Solar | 250 W/m2, about 600 m2, about 70 m span | confirmed (area derived) |
| Whole-satellite mass | about 1.7 to 2.1 t | derived |
| Silicon | about one GB300 NVL72 rack; NVIDIA first, interchangeable bay | NVIDIA + bay confirmed; one-rack yardstick press |
| Throughput | about 1.1 to 1.44 exaFLOPS dense FP4 | derived (no official FLOPS) |
| Radiator | up to 110 m2, deployable liquid, double-sided knife-edge, redundant pumps | press; orientation pending confirmation |
| Launch | Starship to about 600 km; first deployments as early as 2028, factory targeted end-2027 | press |

Two readings matter. The headline power is compute power, the same basis as our node: solar output sits about equal to peak compute, so cell efficiency sets array area, not delivered watts. And the silicon is our FY2026 model year: 72 packages at 15 PF reproduce the rack's throughput, and our compute mass matches a real NVL72. Their satellite is the first column of our model, not the last.

## The Radiator: The Bet We Now Share

Our original node-mass write-up assumed the radiator co-mounts on the back of the solar array ([node_mass_model.md](../research/node_design/node_mass_model.md) Section 4; the model's `single_face_co_mounted` architecture, kept as an older, heavier setting). AI-1 flies a separate, double-sided, knife-edge radiator run hot instead, and since 2026-07-14 so does the model: a radiator backed by the solar array loses a radiating face and absorbs array heat, so the separated wing is simply the better architecture. The physics is one line: radiated flux scales as temperature to the fourth power, so a hotter loop sheds more heat from less area.

| Radiator | Flux | What buys it |
|---|---:|---|
| ISS heat-rejection system, flown | 147 W/m2 | ammonia near 0 C, crew loop |
| ISS photovoltaic radiator, flown | 330 W/m2 | warmer electronics loop |
| The old co-mounted dial | 350 to 417 W/m2 | just above flown practice |
| AI-1 and both cases today, 110 m2-class at 120 to 150 kW | 1,091 to 1,400 W/m2 | 74 to 97 C double-sided hot loop |

Same panel mass class on both sides (theirs implies 3.6 to 5.5 kg per square meter, ours sat at 4.2 to 5.0): the advantage is temperature, not material, and not a heat pump (studied for decades, never flown as a primary spacecraft thermal system, and mass-negative on our dials). Redwire's May 2026 study independently shows 757 W/m2 at a 48 C interface, so the regime is engineering, not magic. The open engineering is the chip-to-coolant-to-panel path at that temperature (`RLDC-SOLAR-RADIATOR-MASS`).

The model still polices the comparison: the AI-1-sized run trips the pinned-silicon validation flag by design, labeling itself. A literal AI-1 does not fit Neutron (a 70 m span built for a 9 m fairing): the mass ratios carry over, the form factor does not, and volume stays comfortable below about 1 MW (`RLDC-FAIRING-VOLUME-80M3`).
