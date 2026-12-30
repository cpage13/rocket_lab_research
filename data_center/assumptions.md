# Data-Center Default Assumptions

This is the human-readable ledger for the default data-center assumptions. The
machine-readable default scenario (the base case) is
`code/scenarios/default.yaml`; the promoted space model is
`data_center/models/space/default.json`; the promoted ground reference is
`data_center/models/ground/default.json`; the claim ledger is
`research/SOURCE_INDEX.md`. The feasibility (bear) case, the default until
2026-12-24, is kept whole in `code/scenarios/feasibility.yaml` and
`data_center/models/space/feasibility.json`.

The project is not a DCF. It asks whether Rocket Lab should attack the
opportunity and whether Neutron-scale deployment could plausibly produce
revenue and margin under visible assumptions. The default scenario is
investor-selected, reviewable, and expected to improve.

The canonical default outputs are dynamic JSON. The conclusion is static
editorial prose tied to the promoted defaults. If defaults change, update this
ledger and the promoted JSON, then review `data_center/conclusion.md` before
treating it as current.

## Source-Status Taxonomy

| Source status | Meaning |
|---|---|
| `certified` | Directly supported by a primary or official source. |
| `sourced_estimate` | Estimated from credible external sources, but not an official exact value. |
| `derived_estimate` | Computed from sourced or scenario inputs using a stated formula. |
| `projection` | A forward-looking market or technical projection from an external source. |
| `extrapolation` | A project extrapolation from known or sourced behavior. |
| `scenario` | A chosen modeling assumption for feasibility analysis. |
| `placeholder` | A known open slot that should not support settled public claims. |
| `stale` | Known old material retained only for historical context. |

Public documentation must not present `placeholder` or `stale` items as settled
evidence.

## Default-Assumption Ledger

| Claim ID | Assumption | Source status | Role | Source or path | Notes |
|---|---|---|---|---|---|
| `RLDC-LAUNCH-COST-2036` | A Neutron launch costs about $11.4M at the 2036 cadence of 90 launches: about $4.7M for the booster, crews and propellant and $6.7M for the second stage. The curve's high-cadence anchor is $10.9M at 100 launches a year. | `scenario` | Model input, investor-set 2026-12-24, public doc claim | `inputs.config.launch.high_cadence_cost_musd`; `business.years."2036".launch_cost_this_year_musd`; `neutron/conclusion.md`; `research/SOURCE_INDEX.md` `NTR-009` | Cadence-indexed scenario, not official Rocket Lab cost guidance. Set from the Neutron study, which reads $11.10M to $11.60M at the same cadence: one source, not two. Communications keeps its settled $13.0M, at which a 2036 launch here would read 1.03x the ground. The feasibility case keeps $13.9M. |
| `RLDC-PAYLOAD-SSO-UPGRADE` | Payload capacity is 12.5 t to sun-synchronous orbit in the block-upgrade scenario. | `scenario` | Model input, public doc claim | `inputs.config.physical.mass_envelope_t`; `research/SOURCE_INDEX.md` `NTR-007` | Not a current published Neutron SSO guarantee. Anchored 2026-06-09 against the Neutron Payload User's Guide v1.0 (Jan 2025): its table publishes 13.0 t DRL at 500 km mid-inclination, and its performance charts read off to roughly 9.0-9.7 t DRL and 10.5-11.4 t expendable to SSO (chart read-offs, derived). The 12.5 t dial therefore sits roughly 10-19 percent above the published expendable read-offs and 29-39 percent above DRL: a block-upgrade scenario by design. Misses of a few percent are expected here; tracking them is what this ledger is for. Without the upgrade, at 9.7 t (the top of the read-offs with the booster recovered), a 2036 launch would carry 52 GPU packages and not 72, orbit would read about 1.11 times the ground, and the fleet about $4.28B at the same third. |
| `RLDC-FAIRING-VOLUME-80M3` | The model carries 80 m3 of usable Neutron fairing volume as a transparency check; volume does not gate node sizing (mass binds). | `scenario` | Model input, transparency only | `code/scenarios/default.yaml` volume block; `code/src/data_center/constants.py` `NEUTRON_FAIRING_USABLE_VOLUME_M3`; `research/rocket_lab/neutron/neutron_specs.md` | Previously unsourced. Anchored 2026-06-09 against the Neutron Payload User's Guide v1.0 (Jan 2025), Figure 13: its dimensioned payload envelope integrates to roughly 185-190 m3 (read-off, derived), so the 80 m3 dial is roughly 2.3x conservative against the published envelope. The default reads about 72 percent of the dial in 2036, so weight still runs out first. It counts both wings folded at the size the node flies: 6 mm of stack for each square meter of panel, 25 mm for the radiator, 30 percent more for gaps and hinges, and 5 m3 of bus. The folds are project estimates. They could be about 1.4 times as thick before room ran out first; the loosest this project has counted puts the node right at the dial. |
| `RLDC-LAUNCH-SITE` | Launch is from Wallops (LC-3, MARS, Virginia) to start, the only built Neutron pad; the performance-optimal site for a sustained sun-synchronous campaign is a West Coast pad (Vandenberg-style), which the operator would relocate to. | `scenario` | Contextual assumption, not a model input | `research/rocket_lab/neutron/sso_us_launch_site_options.md`; `research/rocket_lab/neutron/sso_from_virginia_feasibility.md` | SSO from Wallops needs a southerly dogleg (~5 to 15% payload) and biases recovery to a droneship; a West Coast pad launches SSO straight south with no dogleg and re-enables RTLS. The model does not price launch site beyond launch cost; this is a forward assumption, not a current Rocket Lab plan. |
| `RLDC-LAUNCH-SALE-MARGIN` | A Neutron launch sold to an outside customer in 2036 keeps 45 to 50 percent of its price over its own $11.4M cost: about $21M to $23M a launch. | `scenario` | Public doc claim: the conclusion's comparison of selling the launches with filling them; not a model input | `research/SOURCE_INDEX.md` `RLDC-LAUNCH-SALE-MARGIN`; `RLDC-LAUNCH-COST-2036`; `ELE-064` | An assumption, not a value the investor set. The low end is the investor's read of what Rocket Lab aims for (40 to 50 percent, about 45); the high end is Rocket Lab's own aim, about 50 percent or better. Sold, the 90 launches make $0.84B to $1.03B at once; filled with nodes, $2.93B over five years. Today's prices run the other way: a $70M base and 16 launches booked. At $70M all 90 would make $5.27B. The two are level at about $44M a launch, a 74 percent margin. That takes a dollar in year five to be worth a dollar today; counting the wait lowers it. Reuse has not lowered a launch's price so far: Falcon 9's list price was $67M in 2022 and $74M in 2026 (`research/rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md`, Section 2), so the lower price of 2036 is an assumption about competition. At 1.5 times their cost there, the same GPU packages would make $3.05B on the ground. And the nodes make no more than the sold launches if compute sells for only about 1.15 to 1.18 times what the ground pays. |
| `RLDC-LAUNCH-OWNER-SHARE` | The busiest rocket mostly flies for its owner: Starlink flew on more than 6 in 10 of Falcon 9's launches in 2026, so fewer than 50 flew for anyone else, and Rocket Lab means to keep about half of Neutron for its own payloads in the long run. | `sourced_estimate` | Public doc claim: why a launch provider cannot count on 90 outside customers a year | `research/SOURCE_INDEX.md` `RLDC-LAUNCH-OWNER-SHARE` | A lower bound to 2026-12-07. Rocket Lab's half is its CEO's long-term expectation; customer launches come first for quite some time, and it names no data center. |
| `RLDC-GPU-LENDING` | Banks typically lend 70 to 80 percent of what GPUs are worth, once a strong customer has signed or a strong backer stands behind the deal, and SpaceX announced $40B of debt for GPUs in October 2026. | `sourced_estimate` | Public doc claim: who could help pay for a node's GPU packages; not a model input | `research/SOURCE_INDEX.md` `RLDC-GPU-LENDING` | GPUs on Earth. Nobody has lent against GPUs in orbit, which a lender could not take back. The model leaves financing out, so no interest is in any number here. |
| `RLDC-CADENCE-90` | The target case uses 90 launches per year in 2036. | `scenario` | Model input, public doc claim | `inputs.config.cadence.launches_at_year_10`; `business.years."2036".launches` | Venture-model target, not Rocket Lab guidance. |
| `RLDC-CADENCE-CEILING-150` | The logistic launch ramp carries a 150 launches-per-year carrying-capacity parameter, scoped to the ten-year modeled window (investor clarification 2026-07-15): it stands for the launch pads and rocket production plausibly built within the window, not a cap on the system. Pads and rockets can both be built, so no cap applies beyond the window, and any longer-horizon projection must re-set this dial. | `scenario` | Model input (curve shape), public doc claim | `inputs.config.cadence.cadence_ceiling`; `research/SOURCE_INDEX.md` `NTR-010` | Within the promoted window the dial is nearly inert: the curve is pinned by the 14-at-2031 and 90-at-2036 anchors, and it shapes only the post-2036 slope. The 2040 row (`RLDC-FORWARD-WINDOW-2040`) does not use it: there the launches climb past it, to 300 a year. Real-world context: Falcon 9 has flown 165 launches in a year, with a roughly 209-per-year three-pad theoretical ceiling and per-pad turnaround as the binding factor (`research/peer_review/review_engineer.md`), so 150 per year on Neutron implies a comparable multi-pad operation. |
| `RLDC-NODE-POWER-400KW` | The current simplification is one roughly 821 kW node per launch (the claim id's 400 kW is the pre-rebase figure, kept for reference stability). | `derived_estimate` | Model output, public doc claim | `physical.years."2036".kw_per_node` | The promoted output reports about 821 kW per node in 2036. Node is not the spacecraft bus. A single node per launch is a modeling simplification: splitting one node into smaller satellites duplicates the fixed roughly 2.5 t bus, so the single node is the mass-efficient choice; the architecture can move to smaller satellites over time without changing the modeling. |
| `RLDC-SERVICE-LIFE-5Y` | Service life is five years in the default model. | `scenario` | Model input, public doc claim | `inputs.config.fleet.service_life_years`; `research/SOURCE_INDEX.md` `THR-008` | Design target and base-case assumption, not field-proven GPU service life. |
| `RLDC-GPU-PACKAGE-PRICE` | A Rubin GPU package costs $108,000, its rack's $7.8M over 72, and every generation past Feynman costs 25 percent more than the last: about $549,000 in 2036. | `scenario` | Model input, investor-set 2026-12-25, public doc claim | `inputs.config.generations[2].usd_per_pkg`; `inputs.config.generation_slopes.usd_growth_per_gen`; [What A GPU Package Costs And Weighs](#what-a-gpu-package-costs-and-weighs); `research/SOURCE_INDEX.md` `GPU-012` | A judgment inside a counted range, $425,000 to $644,000. At 20 percent a generation, which only keeps pace with the power, the 2036 fleet brings in $4.91B; at 30, the feasibility case's, $5.75B; a third is kept either way. Both sides pay the same price, so it moves the ground's cost and the revenue too. |
| `RLDC-GPU-PACKAGE-MASS` | A GPU package is weighed as built to fly: 7.0 kg for Rubin, 8.5 kg for Rubin Ultra and 10 kg for Feynman, then 7.5 percent more a generation, 13.4 kg in 2036. | `scenario` | Model input, investor-set 2026-12-25, binding sensitivity | `inputs.config.generations[2].kg_per_pkg`; `inputs.config.generation_slopes.kg_growth_per_gen`; [What A GPU Package Costs And Weighs](#what-a-gpu-package-costs-and-weighs) | More power, more to carry. The feasibility case keeps the older table, where a package gets 10 percent lighter each generation while its power climbs; those weights would lift 76 packages a launch in 2036, not 72. |
| `RLDC-REVENUE-MULTIPLE-1_5X` | The central price is flat at 1.5 times an annual cost, with no taper, and nothing sells under it: a node keeps at least 33.3 percent. In the default the cost is whichever is higher, the ground's or the node's own (`RLDC-PRICE-GROUND-BASIS`); in the feasibility case, the node's own. | `scenario` | Model input, public doc claim | `inputs.config.revenue.central`; `business.years."2036".margin_central_pct` | Investor-set. The high end of the investor's range, 1.7, stands beside it (`RLDC-PRICE-UP-CASE-1_7X`). July's 1.2 to 1.8 stays in the feasibility case's file. Consistent with comparable cloud and GPU-operator margins (`research/economics/operating_margins_and_revenue_multiple_2026.md`), not market-validated: no observed orbital-compute price exists yet. |
| `RLDC-PRICE-GROUND-BASIS` | The default sells a node's compute at 1.5 times whichever costs more a year, the ground for the same work or the node itself (investor-set 2026-12-24 and 2026-12-29): a cheaper node earns a wider margin, a dearer one still keeps a third. | `scenario` | Model input, investor-set 2026-12-24, public doc claim | `inputs.config.price.basis`; `inputs.config.price.ground` (`code/scenarios/ground_default.yaml`); `physical.years."2036".ground_cost_annual_per_node_musd` | The same work: the ground's cost is counted for the 95.7 percent of the year's hours a node works. In 2036 the node is the dearer side by 0.6 percent; from 2037 the ground is. Before 2036 the gap is wide, so keeping a third means charging more than a ground operator would: 16 percent more for a 2031 launch. Until 2026-12-24 the price was 1.5 times the node's own cost, a rule the feasibility case keeps; from then until 2026-12-29 it was 1.5 times the ground's alone. |
| `RLDC-PRICE-UP-CASE-1_7X` | The up case sells the base case's fleet at 1.7 times the cost the base case takes 1.5 times (investor-set 2026-12-25): about $6.01B and a 41.2 percent margin in 2036. | `scenario` | Investor-set 2026-12-25, public doc claim | `inputs.config.revenue.high`; `business.years."2036".revenue_annual_fleet_musd_high` | The investor's price range is 1.5 to 1.7. The launches and the costs are the base case's: only the price moves. The published file carries it as its high band. In 2040, at 300 launches a year, the fleet reads about $21.26B at 41.5 percent (`RLDC-FORWARD-WINDOW-2040`). |
| `RLDC-MARKET-100GW-2036` | The rough mid-2030s AI data-center market reference is order-of-100 GW. | `projection` | Public scale sanity check | `research/economics/ai_datacenter_tam.md`; McKinsey 2030 AI-related capacity projection | This is context for scale, not a market-share thesis. |
| `RLDC-GROUND-COST-BASIS` | The ground comparison asks whether a five-year equivalent ground data-center cohort is in the same order of magnitude as the orbital cohort. | `derived_estimate` | Ground reference boundary, public doc claim | `data_center/models/ground/default.json`; `research/SOURCE_INDEX.md`; `research/economics/ground_infrastructure_electricity_costs_2036.md` | Current ground output labels the comparison `same_order_of_magnitude`. It supports a cost comparison, not proof or market validation. The site, $18M a megawatt with its cooling in it, is charged whole to the five years compared (the investor's ruling, 2026-12-29). What leans orbit's way, and what is not counted, is in [Ground Reference Boundary](#ground-reference-boundary). |
| `RLDC-SOLAR-RADIATOR-COST` | Solar costs $3,000 a kilowatt of node power and the radiator $1,000: hardware off a production line that fills 90 launches a year, on the areas AI-1 gives. | `scenario` | Model input, investor-set 2026-12-24, project build-up | `inputs.config.spacecraft.solar_usd_per_kw`; `inputs.config.spacecraft.radiator_usd_per_kw`; [What A Square Meter Costs](#what-a-square-meter-costs); `research/SOURCE_INDEX.md` `THR-013`, `THR-016` and `THR-021` | An estimate from materials, parts and hours, not a quote. Ranges: $1,500 to $7,500 and $500 to $3,000. The July 2026 research reads higher: $15,000 to $25,000 for solar and $3,000 to $9,000 for the radiator (`research/node_design/solar_radiator_cost_refresh_2026_07.md`). In the middle of those, $20,000 and $5,400, orbit reads about 1.31x the ground. The node's panel is bigger than the one the price was set on (`RLDC-SOLAR-PANEL-SIZE`), so it costs about $3,511 a kilowatt. The same price holds in every year, so the first few nodes are flattered. The feasibility case keeps $20,000 each. |
| `RLDC-SOLAR-RADIATOR-MASS` | Solar weighs 5 kg a kilowatt of node power and the radiator 5 kg, flat across years: each whole wing, every part counted, on the areas AI-1 gives, with a separate double-sided radiator run hot. | `scenario` | Model input, investor-set 2026-12-29, project build-up, binding sensitivity | `inputs.config.spacecraft.solar_kg_per_kw`; `inputs.config.spacecraft.radiator_kg_per_kw`; [What A Square Meter Weighs](#what-a-square-meter-weighs); `research/SOURCE_INDEX.md` `THR-018` and `THR-021` | The node's panel is bigger than the one the weight was set on (`RLDC-SOLAR-PANEL-SIZE`), so solar weighs 5.85 kg a kilowatt. Weight binds, so it sets the compute a launch carries: 72 GPU packages, 66 at 5.5 kg each, 49 with solar twice as heavy (1.14x the ground) and 51 with the radiator (1.12x). Two project parts lists read 4.6 and 4.7 kg a kilowatt, and 7.0 and 3.0: 77 and 70 packages. None is a quote, and nothing like either wing has flown. The radiator needs hot water: it runs at 70 C, against 45 C going into GPUs today (`THR-018`) and the project's low-confidence estimate of about 55 C for 2036. Run at 55 C it is bigger, and a launch carries 66 packages. Until 2026-12-29 the pair was 11 and 1.65, which the feasibility case keeps; the co-mounted 12 to 13 is an older, heavier setting. |
| `RLDC-SOLAR-PANEL-SIZE` | A node flies 4.97 m2 of solar panel for each installed kilowatt of GPU packages, enough to meet their average draw, 85 percent of their rating, to the last day in service. | `derived_estimate` | Model output and the inputs behind it; public doc claim | `inputs.config.spacecraft.pue`, `.solar_w_per_m2` and `.solar_fade_per_year`; `physical.years."2036".solar_area_per_pkg_m2` and `.power_over_draw_last_day`; `research/SOURCE_INDEX.md` `RLDC-SOLAR-PANEL-SIZE` | `0.85 x 1.068 / (0.250 x 0.73)`. The 85 percent is the ground's load too (`RLDC-GROUND-UTILIZATION-0_85`). A panel for the full rating to the last day would be 5.85 m2: 62 GPU packages a launch, and orbit at 1.06x the ground. The node draws 6.8 percent more than they do, for wiring, pumps, steering and radios: a project estimate. A new panel gives 250 W a square meter, AI-1's own figure. It loses 27 percent over five years, a straight line of 5.4 percent a year: a project estimate in a range of 15 percent to 35 percent. So the panel gives 1.37 times what the node draws when new, and exactly what it draws on its last day. On AI-1's 4.25 m2 GPU packages would run short in the third year. |
| `RLDC-RADIATOR-SIZE` | A node flies 0.78 m2 of radiator for each installed kilowatt of GPU packages: what sheds all of its power as heat at 70 C, from both faces. It folds to 25 mm. | `derived_estimate` | Model output and the inputs behind it; public doc claim | `inputs.config.spacecraft.radiator_surface_c`; `physical.years."2036".radiator_area_per_pkg_m2`; `research/SOURCE_INDEX.md` `RLDC-RADIATOR-SIZE` | 0.85 x 1.068 kW over 1,165 W a square meter: two faces at an emissivity of 0.90, less 250 W taken in from the Sun and Earth. At 70 C it comes out at AI-1's own proportion, 110 m2 for 120 kW. The temperature and the fold are project estimates. A cooler radiator is a bigger and heavier one. |
| `RLDC-ORBIT-SHADOW` | A node spends 4.3 percent of the year in Earth's shadow, and its GPU packages stop for it. | `derived_estimate` | Model input; public doc claim | `inputs.config.spacecraft.shadow_fraction`; `physical.years."2036".hours_worked_pct`; `research/SOURCE_INDEX.md` `RLDC-ORBIT-SHADOW` | A project calculation for a dawn-dusk orbit at 600 km: shadow on 93 days a year, 20.7 minutes an orbit at the longest. The investor's ruling (2026-12-29): the shadow is taken, and the bus's own battery is not for the GPU packages. |
| `RLDC-ORBIT-FLYING` | Flying the fleet costs $0.9M a megawatt-year: ground stations, crews and links. | `derived_estimate` | Model input; public doc claim | `inputs.config.spacecraft.flying_musd_per_mw_year`; `physical.years."2036".cost_breakdown.flying`; `research/SOURCE_INDEX.md` `RLDC-ORBIT-FLYING` | A project estimate, in a range of $0.5M to $1.5M; the top is what the ground pays for its upkeep. |
| `RLDC-BUS-COST` | The bus cost dial is $8M per node in the base year (vehicle, avionics, and propulsion), declining 3 percent a year through model year 5 and flat after: about $6.87M per node from 2031. | `scenario` | Model input (cost dial) | `inputs.config.physical.bus_base_musd`; `inputs.config.physical.bus_growth_pre`; `inputs.config.physical.bus_flatten_after_yr`; `physical.years."2036".cost_breakdown.bus` | A cycle-1 estimate with no quote behind it, the weakest-sourced cost line: the research holds only historical whole-spacecraft estimates, such as the stale wave-4 synthesis's $8M low to $35M high and the scale cases' labeled assumption of $10M falling to $7M at serial-production volume. It is about 11 percent of the 2036 node total, and nearly twice solar and the radiator together. Open research question, not a Rocket Lab figure. |
| `RLDC-ORBITAL-TOKEN-PREMIUM-2036` | At equal output and equal margins, a 2036 launch in the default would sell a token for about what a comparable ground token sells for, 0.6 percent more; the feasibility case would need roughly 28 percent more. | `derived_estimate` | Model output interpretation, public doc claim | `comparison.orbit_to_ground_ratio`; `comparison.ground_total_service_life_cost`; `comparison.orbital_total_service_life_cost`; `research/SOURCE_INDEX.md` `RLDC-GROUND-ORBIT-RATIO-2036` | Everything is counted: building, launching, flying, and the hours in shadow. No token count is modeled. Earlier launches need more (`RLDC-GROUND-ORBIT-RATIO-2036`). This is not a separate secure-compute markup. |
| `RLDC-SOLAR-RADIATOR-COSTDOWN-SENSITIVITY` | Around the default (1.01x), halving both hardware costs reads about 0.98x and the dear end of both ranges ($7,500 and $3,000 a kilowatt) about 1.10x. Around the feasibility case (1.28x), both at `$40k/kW` read about 1.69x, and that with the old heavy co-mounted radiator about 1.92x. | `scenario` | Sensitivity interpretation, public doc claim | `inputs.config.spacecraft.solar_usd_per_kw`; `inputs.config.spacecraft.radiator_usd_per_kw`; `research/SOURCE_INDEX.md` `THR-013` and `THR-016` | The first pair is the flat point: past the base case, cheaper hardware hardly moves the answer. |
| `RLDC-AI1-EQUIVALENT` | A Neutron node scaled to AI-1's published 70 kW a tonne, with today's GPUs, reads about 0.98x the ground in 2036 at the default's costs, and about 1.30x at the feasibility case's, on July's count. | `scenario` | Labeled comparison, public doc claim | `code/scenarios/ai1_equivalent.yaml`; `data_center/ai1_comparison.md`; `research/competitors/starship_addendum.md` | AI-1 is an unflown June 2026 design reveal. SpaceX publishes no weight by part: the scenario's split (0.10 t bus, 0.003 t/kW solar, 0.0015 t/kW radiator, GPUs at a ground rack's weight) is the project's, older than the base case's own weights, and only its sum moves the result. It flies the default's panel, big enough for its GPU packages' last day. The run trips the pinned-silicon validation flag by design. |
| `RLDC-THERMAL-PACKAGE-DENSITY-SENSITIVITY` | Superseded 2026-07-14: the thermal package-density upside this row tracked (a few extra packages per node from hot-loop mass savings) is now booked in the default via the AI-1-class radiator (72 packages per node in 2036, 6,480 in the cohort). | `stale` | Historical sensitivity, retained for context | `physical.years."2036".gpus_per_node`; `anchor.gpu_packages`; `research/SOURCE_INDEX.md` `THR-014`, `THR-015`, and `THR-020` | Kept so old references resolve; the live lever discussion is the mass row above. |
| `RLDC-DEPLOYED-CAPACITY-2036-40MW` | The default 2036 newly deployed capacity is about 74 MW (the claim id's 40 MW is the pre-rebase figure, kept for reference stability). | `derived_estimate` | Model output, public doc claim | `business.years."2036".kw_deployed_this_year` | This is the 2036 deployed-year cohort, not the living fleet and not market share. |
| `RLDC-FORWARD-WINDOW-2040` | Carrying the default's launches on past 2036, to 300 a year in 2040 (122, 164 and 222 on the way), reads 898 living nodes, about 753 MW, about $18.8B annual fleet revenue and $6.3B annual profit at a 33.7 percent margin. | `extrapolation` | Labeled illustration, launches investor-set 2026-12-25, public doc claim | `code/scenarios/default.yaml` (`metadata.horizon_years`); the five-year retirement | Not promoted output. Each launch year's node comes from the default run to 2040, times that year's launches, over the five live launch years 2036 to 2040. The model's own curve bends toward the ten-year window's 150 a year (`RLDC-CADENCE-CEILING-150`) and would stop at 139 launches, 591 nodes and $12.2B; pads and rockets can both be built, so the launches do not stop there. 2037-2040 lean further on silicon generations extrapolated past the last sourced one (the promoted 2036 node already flies one), and per-node density climbs to about 152 PF/kW by 2040, above the 20-80 PF/kW validation band; since 2026-09-23 the `pf_per_kw_in_band` check reads the FY2036 anchor year (61 PF/kW), so the extended run fails no check. The 2036 row of the extended run matches the promoted default exactly. Recipe: copy the default scenario inside `code/scenarios/` (it names the ground's file beside it), set `horizon_years: 14`, run `rklb-value <copy> --json`, and add up 90, 122, 164, 222 and 300 of that run's 2036 to 2040 nodes. Run 2026-12-29. |
| `RLDC-WRIGHTS-LAW-BAND` | The solar and radiator costs are a production line's in every year, so their learning is already in them. The bus cost is flat from 2031, so its later learning is unpriced. The corpus's analogue band (10 to 25 percent cost decline per doubling of cumulative units, weighted toward the shallow end; aerospace near 15 percent) is a labeled sensitivity on the bus, never a booked saving. Cumulative nodes double about 2.5 times across 2032 to 2036 (55 built to 301). | `sourced_estimate` | Labeled sensitivity, public doc claim | `research/strategy/self_launch_cadence_and_manufacturing_advantage_2026.md` Section 2 | External-industry analogues (Wright 1936 aircraft 20 percent, aerospace about 15, solar PV about 20, Li-ion about 18, BCG cross-industry 10-25), never a measured Neutron or node figure. Learning rates are not reliably constant (Construction Physics 2024, in the same doc). NVIDIA silicon is bought, and launch already prices its own cadence learning. |

## What A Square Meter Costs

Where the solar and radiator prices come from: materials, parts and hours for
hardware built at the volume of 90 launches a year. A project estimate
(2026-12-24, `derived_estimate`) with no quote behind any line. The work is a
judgment: about 2 hours a square meter of solar and 6.2 of radiator, at $100 an
hour and 35 percent of overhead. Rows are rounded.

| Solar, A Square Meter | $ | Radiator, A Square Meter | $ |
|---|---:|---|---:|
| Silicon cells, at $0.50 a watt | 127 | Aluminum sheet, tubes, strips, frame, braze | 32 |
| Thin cover glass | 48 | White coating, valves, hinges, hoses | 59 |
| Glue, ribbons, film, fold hinges | 15 | Boom, motor, clamps, an opening test | 200 |
| Booms, arms, drums, motors | 63 | Pumps for two loops, exchanger, tank, pipes | 182 |
| Stack plates, clamps, hinges, wires | 133 | Coolant | 4 |
| Work | 270 | Work | 833 |
| **In all** | **about 657** | **In all** | **1,310** |

SpaceX's AI-1 gives the size: about 600 m2 of solar and 110 m2 of radiator for
120 kW of average compute (`THR-021`). At the model's 85 percent average load
that is 4.25 and 0.78 square meters an installed kilowatt, so about $2,790 and
$1,020 a kilowatt. The model carries $3,000 and $1,000 on those areas. Its node
flies a bigger panel, 4.97 square meters, so that every GPU package has power to
its last day (`RLDC-SOLAR-PANEL-SIZE`), and pays for it: $3,511 a kilowatt.

## What A Square Meter Weighs

Where the two weights come from: the same square meters, weighed part by part as
a production line of 2036 would build them for a five-year life. Two project
lists (2026-12-29, `derived_estimate`), the second closed before it saw the
first, though both authors had read an earlier list. Nobody has weighed either
wing. Rows are rounded.

| Solar, Kilograms A Square Meter | First List | Second List |
|---|---:|---:|
| Silicon cells | 0.16 | 0.27 |
| Cover glass | 0.13 | 0.25 |
| Glue and back film | 0.15 | 0.27 |
| Wires | 0.08 | 0.14 |
| Rails, booms, drums, stack plates | 0.52 | 0.78 |
| What a list misses | 0.05 | none added |
| **In all** | **1.09** | **1.72** |
| Square meters a kilowatt | 4.25 | 4.08 |
| **Kilograms a kilowatt** | **4.6** | **7.0** |

| Radiator, Kilograms A Square Meter | First List | Second List |
|---|---:|---:|
| Metal panel and its tubes | 2.39 | 1.31 |
| Frame and shields | 0.60 | 0.32 |
| White coating | 0.15 | 0.20 |
| Coolant | 0.75 | 0.75 |
| Pumps, exchanger, tank, pipes | 0.90 | 0.40 |
| Valves, hoses, boom, motor | 0.95 | 0.57 |
| What a list misses | 0.29 | none added |
| **In all** | **6.03** | **3.55** |
| Square meters a kilowatt | 0.78 | 0.83 |
| **Kilograms a kilowatt** | **4.7** | **3.0** |

The lists come to 9.3 and 10.0 kg a kilowatt. The model carries 5 and 5, a round
10, on AI-1's areas (`RLDC-SOLAR-RADIATOR-MASS`). The node's bigger panel brings
solar to 5.85 kg.

**Solar.** The first list takes 70-micron cells, the kind
[Risen reports for space](https://taiyangnews.info/technology/risen-advances-p-hjt-solar-cells-for-space-applications),
under 50 microns of glass; the second, ordinary 130-micron cells under 100. For
scale, [a silicon module for low orbit](https://www.ise.fraunhofer.de/en/press-media/press-releases/2026/silicon-photovoltaics-make-power-generation-in-space-more-cost-effective.html)
that Fraunhofer ISE showed in August 2026 weighs 64 g over 629 cm2, about 1.0 kg
a square meter before any frame or boom. The first list's cells, glass, film and
wires come to 0.5, the second's to 0.9.

**The radiator.** The panel and its tubes are about 40 percent of either list. The
older 1.65 kg a kilowatt equals a bare aluminum sheet 0.8 mm thick.

**Hot water.** The radiator is sized to run at 70 C (`RLDC-RADIATOR-SIZE`), so the
water that carries the heat has to be about that hot. The second list's design
puts it into the GPU packages at about 62 C, the first's at 76 C or more. NVIDIA
gives [45 C](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/) for
today's rack. About 55 C by 2036 is this project's own estimate, with low
confidence. A cooler radiator is a bigger and heavier one: at 55 C a launch carries
66 GPU packages and costs 1.03x the ground.

**AI-1** gives the areas, not the weights. With a 500 kg NVIDIA rack assumed and
SpaceX's kilowatts a tonne read as peak power, 5 and 5 leaves about 230 kg for the
rest of June's AI-1 and about 820 kg for December's; 11 and 1.65 left June's
nothing. If the ratio counts average power, AI-1 is lighter than both lists.

## What A GPU Package Costs And Weighs

A GPU package (a GPU module on the pages) is the whole unit as sold: its silicon, its memory and its share
of the rack around it. Nobody has announced a 2036 one, so this one is counted
up from today's Rubin rack, piece by piece. A project estimate (2026-12-25,
`derived_estimate`). Rows are rounded.

| A GPU Package, $K | Rubin, Today | 2036, Low To High |
|---|---:|---:|
| GPU silicon and its stacked memory | 55 | 242 to 366 |
| Other memory and storage | 28 | 71 to 122 |
| CPU, switches, network | 19 | 86 to 130 |
| Boards, cooling, power, assembly | 6 | 27 |
| **In all** | **108** | **425 to 644** |

Today's column is [Morgan Stanley's bill of a rack](https://wccftech.com/nvidia-vera-rubin-rack-hit-with-memory-price-surge-pushing-hbm4-lpddr5x-bill-to-2m-of-7-8m-total/), $7.8M for 72. The 2036
package draws 11.4 kW, as much as 4.4 Rubins, so its pieces are counted up by
power. At the low end the silicon and the network stay at today's price and
memory at its price before 2026's jump; at the high end the first two climb 5
percent a year and memory stays where it is. The model carries $549,000: 25
percent more each generation. Both rates are judgments: 20 percent a generation
($467,000) fits the same range, and 30 percent ($643,000) sits at its top edge.

By weight, [NVIDIA's rack for space](https://rcrtech.com/semiconductor-news/nvidia-kyber-galaxy-space-qualified-ai/) holds 72 Rubins in roughly half a metric
ton, about 7 kg each. That is one spoken figure, and the rack has not flown. The
older table's 23 kg is what one weighs in a ground rack. From GB200 to Rubin weight has grown slower than power, so a 2036 package
with 4.4 times the power weighs about twice as much: the model carries 13.4 kg.
Two project counts of its parts run from about 5.5 to 17 kg.

## Public Output Anchors

These values are derived from the promoted default JSON, not external facts.

| Claim ID | Output | Source status | Model path |
|---|---|---|---|
| `RLDC-SPACE-2036-GPU-PACKAGES-PER-NODE` | 72 GPU packages per node in 2036 | `derived_estimate` | `physical.years."2036".gpus_per_node` |
| `RLDC-SPACE-2036-LIVING-FLEET` | 268 living nodes in 2036 | `derived_estimate` | `business.years."2036".living_fleet` |
| `RLDC-SPACE-2036-ON-ORBIT-POWER` | About 219 MW active on-orbit node power in 2036 | `derived_estimate` | `business.years."2036".kw_living_fleet` |
| `RLDC-SPACE-2036-REVENUE-CENTRAL` | About $5.31B annual living-fleet revenue in 2036 at the base price ($6.01B at 1.7) | `derived_estimate` | `business.years."2036".revenue_annual_fleet_musd_central` |
| `RLDC-SPACE-2036-MARGIN-CENTRAL` | A 33.3 percent full-cost profit margin in 2036 at the base price (41.2 percent at 1.7) | `derived_estimate` | `business.years."2036".margin_central_pct` |

## Ground Reference Boundary

The ground comparison is an order-of-magnitude screen for the same 2036
deployed-year GPU cohort, doing the same work. It reports about $6.10B of
five-year ground cost, about $6.13B in orbit, and orbit at about 1.01 times
the ground (`comparison.ground_total_service_life_cost`;
`comparison.orbital_total_service_life_cost`;
`comparison.orbit_to_ground_ratio`). The output conclusion is
`same_order_of_magnitude`, and the input cells trace to per-input ground claims
in `research/SOURCE_INDEX.md`.

There is one count. Orbit's side is the GPU packages, the bus, solar, the
radiator, the launch, flying it, and the hours in Earth's shadow made up. The
ground's is the same GPU packages, the site with its cooling and its power to
the racks, the network, energy, and upkeep. Each thing is paid for once on each
side, and the model refuses to publish if one is not (`each_thing_paid_for_once`).

Three things are said here once, and are no dial:

- The ground's site is charged whole to these five years. Over ten, orbit would
  read about 1.13x.
- Three things lean orbit's way: the ground's bill has repairs to its GPUs, a
  whole campus's network, and a site sized for full power. Orbit pays for none
  of them. With all three taken out, orbit would read about 1.19x.
- Not counted: insurance, financing, taxes, company overhead, lost launches, GPU
  packages that fail in orbit, and what the ground gets for its old GPU packages.
  The failures are not small. On the project's planning rate, 7 to 9 percent a
  year (`THR-009`), with none of them repaired, they would take 16 to 20 percent
  of the hours over five years.

It is a cost comparison, not proof and not market validation.

## Price And Sensitivity Boundary

For public wording: the base case charges 1.5 times whichever costs more, the
ground for the same work or the node itself, so a node never keeps less than a
third. In 2036 the two cost the same to within 1 percent. Before that the node
costs more, so its price is higher than a ground operator's: 16 percent higher for a
2031 launch, 31 percent for the first ones, in 2027. No secure or sovereign premium
is in it. The up case, 1.7 times, the high end of the investor's range, is shown
beside it (`RLDC-PRICE-UP-CASE-1_7X`).

The feasibility (bear) case reads 1.28x at $20,000 a kilowatt for solar and the
radiator each and prices on its own cost, on July's count and July's ground
bill. It stays published, labeled, and never leads. Two older settings read
worse: about 1.69x with both at `$40k/kW`, and about 1.92x with the heavy
co-mounted radiator as well. The mass and cost channels stay separate by design:
what each wing weighs is booked in mass and architecture, what it costs in the
cost dials, never the same gain twice.

## Maintenance Rule

When a default assumption changes, update this ledger, update
`research/SOURCE_INDEX.md` if the claim/source trail changes, re-promote the
dynamic JSON, and then review `data_center/conclusion.md`. Promotion does not
rewrite the static conclusion for you: `uv run python -m data_center.page_figures`
writes each figure on the pages again from its home in
`data_center/page_figures.tsv`, and a person reads the sentences around it.
