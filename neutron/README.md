# Neutron At Scale And Starship Comparison

This is a supporting launch-economics study, separate from the two orbital markets ([Communications](../communications/conclusion.md) and [Orbital AI Data Center](../data_center/conclusion.md)). It asks two practical questions:

1. **How cheap does Neutron get at scale?** Focusing first on the expendable second stage (Wright's law learning plus spreading fixed factory costs) and then adding Stage 1 reuse and the launch organization at 25 to 300 launches a year.
2. **Why is Starship cheaper per kilogram?** Comparing Neutron and Starship at 100 launches a year, like for like in launch rate, propellant prices and booster refurbishment share: each as designed (Neutron expends Stage 2, Starship reflies its ship), beside pairs with equal reuse and with explicit orbit caveats, to see how much of the gap is vehicle size and how much is upper-stage reuse.

## Headline Numbers (Lead Case, 2026 Dollars, Ten Years at Each Rate)

- **Stage 2 alone:** falls from about **$11.5M** (`$11.48M`) at the start to **$8.47M** at 25/yr, **$5.70M** at 100/yr, and **$4.63M** at 300/yr, remaining above its estimated `$1.50M` volume parts bill (`$0.5M` to `$2.5M` range).
- **Full Neutron launch cost (internal):** falls from **$17.00M to $18.80M** at 25/yr to **$9.93M to $10.38M** at 100/yr and **$8.06M to $8.21M** at 300/yr (tooling line out to in).
- **FY2036 application cross-check (90/yr, 301 cumulative launches):** **$11.10M to $11.60M** a launch (`$6.66M` Stage 2), compared with the settled internal launch costs in the promoted models (`$13.0M` in Communications, `$13.904M` in Data Center). This is a cross-check only; no settled model input moves without an explicit update.
- **Starship like-for-like (100/yr, no common orbit established):** Neutron costs **4.22x to 4.41x** as much per kg as Starship when each flies as designed (Neutron Stage 2 expended, Starship ship flown 10 times, Starship ground ops at Falcon 9's `$3M`/flight), falling to **3.62x to 3.78x** at `$6M` Starship ops and **3.04x to 3.18x** at `$10M`. If both rockets were ideally reusable, the gap is **3.04x to 3.47x** (`$3M` ops) down to **1.85x to 2.11x** (`$10M` ops). At `$3M`, roughly **77% to 84%** of the realistic gap (in logarithms) is vehicle size (spreading fixed launch ops over roughly 8x to 10x the payload) together with what the comparison does not equalize, the orbit and the cost basis.

## What This Folder Holds

- **[conclusion.md](conclusion.md):** the full verdict, Stage 2 learning vs. factory-scale split, full launch build-up, like-for-like Starship comparison, service-margin impact, investor settings, and one hedge.
- **[tables.md](tables.md):** the reference tables behind the conclusion (Stage 2 by year, full launch corners and their inputs, `$/kg` by orbit, Starship pairs and logarithmic size split, FY2036 service cross-checks, and cross-rocket `$/kg` reference). They come from a script and research not yet in this repository.
- **Underlying Neutron research in the repository:** [research/rocket_lab/neutron/launch_cost_economics.md](../research/rocket_lab/neutron/launch_cost_economics.md), [research/rocket_lab/neutron/neutron_specs.md](../research/rocket_lab/neutron/neutron_specs.md), and [research/SOURCE_INDEX.md](../research/SOURCE_INDEX.md) (`NTR-*` claims).

Starship is an outside benchmark only: Neutron remains the sole orbital vehicle modeled across Rocket Lab Research.
