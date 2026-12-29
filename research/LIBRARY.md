# Library: Research Catalog & Glossary

This is the catalog for the `research/` corpus. It is intentionally
research-only: it catalogs files that live under `research/` and does not
catalog model-run summaries, promoted model JSON, code outputs, archived
model reports, or current-state handoffs. A research measurement (a script
under `research/` that transcribes or computes a document's figures, with its
output and its CSV input, as the Electron study's are) is research, and is
catalogued with the document it serves.

For status, stale/superseded notes, stakeholder input, and open questions, read
[RESEARCH_TRACKER.md](RESEARCH_TRACKER.md). For the evolving belief record, read
[vision/initial_thesis.md](vision/initial_thesis.md). Generated data-center
outputs live outside this catalog under `data_center/`.

---

## How To Read The Research

Start with the versioned thesis, then the latest synthesis, then the source
docs behind any claim you want to inspect:

- [vision/initial_thesis.md](vision/initial_thesis.md): append-only thesis
  through Revision 7.
- [synthesis/wave5_synthesis.md](synthesis/wave5_synthesis.md): latest full
  research synthesis in this folder; launch-cost framing is historical.
- [README.md](README.md): research-wiki front door and navigation rules.
- [SOURCE_INDEX.md](SOURCE_INDEX.md): claim-level source ledger for hard
  numbers and scenario assumptions.
- [RESEARCH_TRACKER.md](RESEARCH_TRACKER.md): file status, audit notes, and
  backlog.
- Topic folders below, source research and historical review artifacts.

For communications (nine research waves, 2026-06-11 to 2026-07-08, and the saturation
build's two notes, 2026-10-05; the saturation note's Section 2, 2026-10-12), start with
[vision/comms_thesis.md](vision/comms_thesis.md), the belief record (its latest
revision, Revision 5a, corrects Revision 5, which covers waves 5 to 9 and the built models), then the syntheses, which cover waves 1, 4, 5 and 6:
[synthesis/comms_baseline_synthesis.md](synthesis/comms_baseline_synthesis.md) (the neutral
market-and-technology base),
[synthesis/comms_framework_synthesis.md](synthesis/comms_framework_synthesis.md),
[synthesis/comms_wave5_coverage_spectrum_synthesis.md](synthesis/comms_wave5_coverage_spectrum_synthesis.md)
and [synthesis/comms_wave6_dtc_architecture_synthesis.md](synthesis/comms_wave6_dtc_architecture_synthesis.md).
Waves 7 to 9 have no synthesis: read their documents, the Iridium batch of wave 9 under
`rocket_lab/` and `direct_communication/` above all, then the two notes behind the Iridium
model's saturation module,
[rocket_lab/flatellite_panel_and_stack.md](rocket_lab/flatellite_panel_and_stack.md) and
[direct_communication/iridium_saturation_module.md](direct_communication/iridium_saturation_module.md).
The other source docs sit under `economics/` (the `comms_*` market and deployment docs),
`direct_communication/` (spectrum, bands and hardware, direct-to-cell), `laser_comms/`
(terrestrial interconnect), and `competitors/` (the Falcon 9 cadence ramp, the Starlink
platforms).

For the Electron study (2026-12-08), Electron's own launch prices at 24 to 400 launches a year against SpaceX's
rideshare price, apart from the two applications, start with its front page,
[rocket_lab/electron/scale/README.md](rocket_lab/electron/scale/README.md), then its thesis,
[vision/electron_thesis.md](vision/electron_thesis.md), then the wave 2 synthesis,
[rocket_lab/electron/scale/synthesis/wave_2_synthesis.md](rocket_lab/electron/scale/synthesis/wave_2_synthesis.md),
then the documents behind a claim (Electron At Scale, below); its conclusion and tables live outside
`research/`, in the repository's `electron/` folder.

---

## Complete Research Catalog

### Framing

| File | What it is | Read it for |
|---|---|---|
| [README.md](README.md) | Research-wiki front door. | How the source base, claim ledger, tracker, and library fit together. |
| [LIBRARY.md](LIBRARY.md) | This catalog. | Research navigation and glossary. |
| [RESEARCH_TRACKER.md](RESEARCH_TRACKER.md) | Research Wiki tracker. | Status, stale notes, stakeholder input, and open questions. |
| [SOURCE_INDEX.md](SOURCE_INDEX.md) | Claim-level hard-number source ledger (`RLDC-*` rows current to the promoted default as of 2026-12-29). | Whether a number is `certified`, `sourced_estimate`, `derived_estimate`, `projection`, `extrapolation`, `scenario`, `placeholder`, or `stale`. |
| [vision/initial_thesis.md](vision/initial_thesis.md) | Versioned thesis. | The belief history and current research/output boundary. |
| [vision/comms_thesis.md](vision/comms_thesis.md) | Communications thesis, Revisions 1 to 5a (Revision 5a, 2026-11-16: the Iridium review's corrections, the belief unchanged; belief records for waves 1 to 4; Revision 5, 2026-10-14, records waves 5 to 9 and the built models). | The starting belief record for the comms track: working hypotheses (diminishing returns past baseline broadband; space as a possible step change gated on economics and new use cases; laser high-bandwidth but weather-limited and possibly fiber-dependent; security as a differentiator) and the open questions that test them. No verdict; built on the comms baseline synthesis. |
| [vision/electron_thesis.md](vision/electron_thesis.md) | The Electron study's thesis, the investor's hypothesis (Revision 0, 2026-12-08) with a revision after each wave and each correction pass: Revisions 1 and 1a (wave 1; lint 1's corrections) and 2 and 2a (wave 2; the validation's corrections). | The belief record of the Electron study, at Revision 2 (after wave 2, 2026-12-08 15:48) and Revision 2a (the validation's corrections, 2026-12-08 18:11): read in 2026 dollars, a full rocket costs about $2.45M to $2.74M a launch at 100 a year and $1.75M to $2.37M at 200 to 400 a year after 5 to 10 years, the floor setting it at 400 a year; per kilogram to SSO at today's margin 2.2 to 3.1 times 2026 rideshare after 10 years (2.2 to 3.5 across 5 to 10 years; corrected 2026-12-08, lint 2 fix a7), never parity, inside the dedicated launchers' range; scale shows up as a full-cost margin (5.1% today on the middle rule; 62.5% at 100 a year and 77.6% at 400 with the price held; corrected 2026-12-08, validation: R3's anchor in 2026 dollars, the LEO at Bandwagon's 45 degrees, the 100-a-year pool stated); the market holds for buyers of their own plane and for HASTE, concentrated in two radar operators; no hard wall. The verdict is the conclusion's (`electron/conclusion.md`). |
| [direct_communication/README.md](direct_communication/README.md) | Communications workstream front door. | The adjacent Rocket Lab communications thesis and its scope. |

### AI Hardware

| File | What it is | Key takeaway |
|---|---|---|
| [ai_hardware/ai_hardware.md](ai_hardware/ai_hardware.md) | NVIDIA rack-scale hardware baseline. | Power and heat dominate the payload problem. |
| [ai_hardware/gpu_generational_roadmap.md](ai_hardware/gpu_generational_roadmap.md) | GPU/package roadmap through 2036. | Package count and kW/GPU are step functions, not fixed rack constants. |

### Competitors

| File | What it is | Key takeaway |
|---|---|---|
| [competitors/starcloud.md](competitors/starcloud.md) | Starcloud and orbital data-center competitors. | Competitors validate demand; heavy lift changes economics and timing. |
| [competitors/starship_addendum.md](competitors/starship_addendum.md) | Starship competitive addendum, with a dated 2026-06-09 update on the SpaceX AI-1 reveal. | The real near-term risk is capital/customer capture by Starship-gated rivals; the June 2026 AI-1 design reveal is the latest such signal. |
| [competitors/falcon9_cadence_ramp.md](competitors/falcon9_cadence_ramp.md) | Falcon 9 cadence ramp 2010-2026 and the Starship orbital-DC timeline read (comms wave 1). | Falcon 9 took ~14 years to reach a 165/yr record; high cadence arrived only once booster reuse was routine and Starlink filled the manifest. Starship must rerun a harder curve (upper-stage reuse), so "at least about 5 years" to significant orbital data centers is better supported than "about 3 years"; communications is the credible near-term Starship payload. |
| [competitors/starlink_v3_specs.md](competitors/starlink_v3_specs.md) | Starlink V3 as the concrete cost-and-capacity benchmark for a modern RF broadband constellation at the frontier: per-satellite specs, the V2-to-V3 jump, the Gen2 broadband and dedicated direct-to-cell fleets, and the Starship/Neutron-fit handoff (comms wave 4). | V3 is a Starship-class satellite (~3.3x V2-mini mass, ~60 m wingspan) delivering ~1 Tbps/sat down and ~60 Tbps per Starship launch, but its capacity story is inseparable from the launch vehicle: the per-bit cost-down is bought with mass only a very large launcher can carry, and the direct-to-cell capacity leap is a spectrum-acquisition story first (~$17B EchoStar buy, ~65 MHz). Owns the V3 spec stack the Neutron-fit doc references. |
| [competitors/starlink_v3_v4_spectrum_incorporation.md](competitors/starlink_v3_v4_spectrum_incorporation.md) | How much spectrum each Starlink generation actually incorporates: the band-by-band MHz/GHz inventory (broadband user link, gateway/backhaul, direct-to-cell) and the bandwidth-to-capacity link in a real platform (comms wave 5). | The user link is fixed and modest (~2 GHz Ku down, ~500 MHz Ku up, identical V1/V2/V3); the per-generation capacity leap is a beams-and-backhaul story (a V3 reuses the SAME 2 GHz across dozens of fully-digital beams at ~4-4.5 bits/Hz, fed by a wide Ka + E-band 10 GHz pipe, to reach ~1 Tbps), not a user-bandwidth story. The system incorporates >20 GHz of licensed RF (Ka+E+V) plus license-free optical ISLs. Direct-to-cell is two thin low-band slices: a 2x5 MHz SCS lease (entrant-realistic) and a ~65 MHz owned block costing ~$17B+ (the ~115 MHz often quoted is the full FCC deal; SpaceX got ~65 MHz, AT&T ~50 MHz). "V4" is not a disclosed spectrum generation. Corrected 2026-11-16 (the Iridium review, A4; a dated note at its top): SpaceX's next phone satellites are V2 Mobile; the EchoStar deal approved, not closed; the E-band grant year unresolved (2023 or March 2024). |
| [competitors/large_array_folding_and_stow.md](competitors/large_array_folding_and_stow.md) | How much a Starlink V3 folds versus a folding direct-to-cell array: the deployed-to-stowed fold ratio, the modular-tile count, and the general RF-array packing rule that decides launch fit (comms wave 5). | "Fold it twice" is roughly right for the V3 broadband aperture (it barely folds: the RF aperture is the flat ~7-8 m x ~3.5 m satellite body, and the ~60 m span is solar-wing-dominated, so the fold ratio is ~1x and it is mass-bound, fairing-agnostic). It badly underestimates a direct-to-cell array: AST's BlueBird Block 2 ~223 m2 aperture is ~220-265 modular ~0.84 m2 "Micron" tiles folding "phone-booth to studio-apartment" (dozens of fold lines), so it is size-bound and the fold geometry is what fills the fairing. General rule: a solar membrane stows to ~0.01% volume but a populated RF phased array packs only to ~34-48%, so a handset-closing aperture cannot fold like a solar wing. Exact fold-line counts and Block 2 folded dimensions are unpublished (flagged). |
| [competitors/starlink_v3_platform_and_starship.md](competitors/starlink_v3_platform_and_starship.md) | Starlink V3 (Gen3) as a physical platform: mass, stowed/deployed dimensions, the phased-array antenna, the direct-to-cell payload vs V2 Mini, and the load-bearing "why Starship, not Falcon 9" answer with the Neutron fairing-fit implication (comms wave 6). | V3 is a ~1,900 kg ~7 m flat slab that unfolds to a ~60 m mostly-solar wingspan; it flies on Starship because it is too LARGE for Falcon 9's 5.2 m fairing first (and ~3x V2 Mini mass second), ~54-100 per Starship (commonly ~60) vs ~21-24 V2 Mini per Falcon 9. A bare V3 slab fits a ~5.5 m Neutron fairing but is mass-bound at ~5/launch (~1/12 of a Starship batch), so the Neutron-rational design is a smaller flat-pack, the Flatellite, not a literal V3. V3 D2C is a dedicated up-to-15,000-sat 4G-equivalent constellation bought with owned ~65 MHz + a large deployable array; the broadband aperture area is undisclosed (the circulating ~25 m2 is the D2C array, not the broadband one). |

### Debate

| File | What it is | Key takeaway |
|---|---|---|
| [debate/README.md](debate/README.md) | Bull/bear debate rules. | Process artifact for adversarial review. |
| [debate/bear_case.md](debate/bear_case.md) | Bear case, three rounds. | Historical economics are superseded; bounded R&D still survives. |
| [debate/bull_case.md](debate/bull_case.md) | Bull case, three rounds. | No physics wall; build-to-learn remains the narrowed case. |

### Economics

| File | What it is | Key takeaway |
|---|---|---|
| [economics/ai_datacenter_tam.md](economics/ai_datacenter_tam.md) | AI data-center market and TAM. | A small share of inference demand can still be a large business. |
| [economics/ambition_case.md](economics/ambition_case.md) | The roughly $5B/yr scenario. | Buildout, cadence, and capital constrain the go-for-it case. |
| [economics/energy_operating_costs.md](economics/energy_operating_costs.md) | Energy, water, and operating costs. | Avoided terrestrial opex is real but second-order to launch/node capex. |
| [economics/ground_infrastructure_electricity_costs_2036.md](economics/ground_infrastructure_electricity_costs_2036.md) | Ground infrastructure and electricity cost basis for the 2036 deployed-year cohort (a dated 2026-05-28 read; its JSON paths follow the ground-v2 names since 2026-09-23). | At its 2026-05-28 read the ground reference was about `$3.68B` over five years with electricity only about `$150M`; the promoted reference now reads about `$6.10B`, energy about 5 percent of it. The input audit and per-input source statuses carry over. |
| [economics/gpu_cost_trajectory.md](economics/gpu_cost_trajectory.md) | GPU/package acquisition-cost trajectory. | Cost growth is lumpy and package-driven, not a simple rack doubling. |
| [economics/gpu_hour_rental_rates.md](economics/gpu_hour_rental_rates.md) | GPU-hour rental rates over time. | Rental rates track acquisition cost more than FLOPS. |
| [economics/hyperscaler_margins.md](economics/hyperscaler_margins.md) | Margin pools and premium logic. | Premium must attach to scarce attributes, not commodity FLOPS. |
| [economics/moonshot_150b.md](economics/moonshot_150b.md) | $150B/yr moonshot stress test. | Neutron is short by roughly an order of magnitude-plus for this tier. |
| [economics/moonshot_50b.md](economics/moonshot_50b.md) | $50B/yr moonshot stress test. | $50B/yr needs a fundamentally larger launch vehicle. |
| [economics/premium_value_case.md](economics/premium_value_case.md) | Why customers might pay for orbital compute. | Sovereignty, scarce capacity, and zero water are the premium legs. |
| [economics/rack_cost_trajectory.md](economics/rack_cost_trajectory.md) | Early rack-cost trajectory. | Historical; superseded by GPU/package cost work. |
| [economics/revenue_economics_2026.md](economics/revenue_economics_2026.md) | 2026 frontier-compute revenue layers. | Market data stands; old calculator critique sections are stale. |
| [economics/operating_margins_and_revenue_multiple_2026.md](economics/operating_margins_and_revenue_multiple_2026.md) | Operating vs gross margin, GPU-cloud operator margins and multiples, depreciation periods, and validation of the 1.5x revenue multiple. | R=1.5 is fair to mildly conservative. The right lens is the OPERATING margin: orbital's near-zero opex makes its 33% over depreciation an operating-equivalent, matching mature hyperscaler cloud operating margins (Google Cloud ~33%, AWS ~35-38%, Azure ~45%) and far above compressed neocloud operating margins (~1% or negative). R is still a markup over amortized cost (gross/operating/net definitions kept). We depreciate over 5 years, shorter and more conservative than operators' 6-year lives (Microsoft, Google, Oracle, Meta extensions; Amazon's 6->5 reversal), so the assumption does not flatter the margin. Replaces the stale Oracle 30-40% figure. |
| [economics/revenue_per_watt.md](economics/revenue_per_watt.md) | Revenue per GW/rack. | Separates IaaS economics from integrated inference-service economics. |
| [economics/comms_us_broadband_market.md](economics/comms_us_broadband_market.md) | US fixed-broadband market size, provider financials, and the diminishing-returns question (comms wave 1). | US fixed broadband is ~$70-95B/yr; the largest broadband subscriber bases (Comcast, Charter) carry the smallest market caps; willingness-to-pay for speed is sharply concave (~$2.34/Mbps at 4-10 Mbps to ~$0.02/Mbps at 100-1,000), so value rewards reach and reliability, not raw bandwidth. |
| [economics/comms_us_cellular_market.md](economics/comms_us_cellular_market.md) | US wireless/cellular market, the big-three carrier financials, and the MVNO/wholesale layer (comms wave 1). | US wireless service revenue is ~$326B/yr (single major source); the cable MVNOs prove a non-carrier can build 20M+ lines on rented capacity, the same wholesale logic behind carrier-hosted direct-to-cell. |
| [economics/comms_global_regional_market.md](economics/comms_global_regional_market.md) | Global and regional comms market (broadband plus cellular) by region, ex-China (comms wave 1). | Global telecom services are ~$2.0-2.1T/yr (mobile ~$1.19T, fixed broadband ~$360-390B); satellite is ~0.5% of fixed broadband; the GSMA $7.6T is GDP contribution, not operator revenue, and must not be summed with market-size lines. |
| [economics/comms_cellular_5g_deployment_economics.md](economics/comms_cellular_5g_deployment_economics.md) | Cost and unit economics of deploying/upgrading cellular (5G) networks (comms wave 1). | Mobile-network capex is ~14-19% of service revenue and declining; a 5G site upgrade is ~$20-50K, a new macro ~$100-300K; the C-band auction alone was ~$81B; payback is ~8-10 years and 5G delivered no ARPU premium. |
| [economics/comms_broadband_deployment_economics.md](economics/comms_broadband_deployment_economics.md) | Fixed-broadband deployment economics (fiber, cable, FWA) and the incremental-value question (comms wave 1). | A cable incumbent defends a passed home for ~$100-300 (vs ~$1,000+ fiber overbuild); the space value is in the unserved/remote tail ($3,000-6,000 rural up to ~$200,000+ extreme remote), not served markets. |
| [economics/comms_space_tam_claims.md](economics/comms_space_tam_claims.md) | The space-comms TAM clarified: cited headline vs bottoms-up served market (comms wave 1). | Cited connectivity TAMs (SpaceX $1.6T, AST ~$1.1T) and the realistically served slice are separated by ~2 orders of magnitude; Morningstar's realistic Starlink market is ~$129B; the default prior is a ~90% haircut (served ~5-10% of cited). |
| [economics/comms_rural_fringe_sizing.md](economics/comms_rural_fringe_sizing.md) | Sizes the satellite-addressable rural/remote fringe in dollars, bottoms-up from household counts and region-specific ARPU (comms wave 2). | The fringe is ~$40-55B/yr conservative to ~$95-130B/yr optimistic (ex-China, ILLUSTRATIVE), ~2.5-8% of the cited $1.6T and bracketing Morningstar's ~$129B; the structural finding is sharper than the number, the dollars are in the developed-world rural fringe and the high-ARPU mobility/enterprise verticals, NOT in the ~3.1B-person usage gap (an income problem satellite supply does not fix). Starlink's blended ARPU fell 33% in two years chasing that emerging-market tail. |
| [economics/comms_premium_sovereign_sizing.md](economics/comms_premium_sovereign_sizing.md) | Sizes the premium/sovereign niche in dollars, separating the gross spend pool from the slice open to a new commercial entrant (comms wave 2). | A ~$60-95B/yr gross premium/sovereign pool (ex-China): ~$60-70B sourced bottom-up from the components, up to ~$95B as an estimated ceiling (ESTIMATE, not a sourced figure at the top). Only ~$8-30B/yr is OPEN to a new commercial-services entrant (ILLUSTRATIVE): the cited flagship programs (IRIS2 EUR 10.6B, SDA tranches, the $2.29B SpaceX SDN award, GOVSATCOM) are closed prime/consortium builds, demand proof not addressable revenue. The niche trades addressable size (small) for margin and durability (high). Rocket Lab uniquely already sits on the closed-prime side (>$1.3B in SDA awards), a different business from the commercial niche sized here. |
| [economics/comms_addressable_sizing.md](economics/comms_addressable_sizing.md) | Consolidation: reconciles the rural/remote fringe and the premium/sovereign pools against the $1.6T and $129B anchors, de-duplicating the shared mobility/enterprise verticals (comms wave 2). | The two pools share the mobility/enterprise verticals, so they are reconciled (five non-overlapping buckets), not summed. The de-duplicated new-entrant-addressable pool is ~$45-60B/yr conservative to ~$110-150B/yr optimistic (ex-China, ILLUSTRATIVE): ~3-9% of the cited $1.6T and in the same band as the ~$129B realistic served estimate. Two independent methods (this bottoms-up consolidation and Morningstar's top-down rebuild) landing in the same band is the load-bearing cross-check; no verdict, no supply-side economics, no single-operator capture rate. |
| [economics/comms_space_supply_cost.md](economics/comms_space_supply_cost.md) | The space supply-side cost stack to DELIVER communications, built from the disclosed Starlink S-1 (comms wave 3). | The mature incumbent delivers for ~$480-680/subscriber/yr all-in (space-specific satellite+launch replacement ~$200-260/sub/yr) at a disclosed ~38.6% segment operating / ~63% segment EBITDA margin on $11.4B of 2025 Starlink revenue; network-average ~$0.05-0.30/GB but RISING with user density (the opposite of fiber, the permanent structural ceiling). The cost is dominated by the satellite fleet on a 5-year replacement treadmill (~$6-8B/yr, single-lineage flag), then launch (20-70% of system capital), then a small but availability-critical optical ground segment. Scale is the whole game: the same fixed stack is cheap per subscriber only at SpaceX scale. No verdict. |
| [economics/comms_incumbent_margins_competitive_floor.md](economics/comms_incumbent_margins_competitive_floor.md) | Ground incumbents' margins and the marginal-cost price floor a space entrant must beat in served markets (comms wave 3). | US carriers/cable run ~36-41% EBITDA margins and ~80-90% broadband gross margins, so in a SERVED market the incumbent defends an existing subscriber not at its list price but at its marginal cash cost: ~10-20% of ARPU (~$7-15/mo, ~$84-180/sub/yr) for fixed broadband and ~$0.50-1.50/GB for mobile (single-source flag), with ~30-40 points of EBITDA headroom to absorb the cut. The asymmetry versus the data-center 1.92x: that ground side is a fresh build paying full freight, while the comms served-market competitor has already sunk its plant. In the unserved fringe there is no such floor, which is exactly where the addressable dollars sit. No verdict. |
| [economics/comms_ground_vs_space_cost_ratio.md](economics/comms_ground_vs_space_cost_ratio.md) | The headline ground-vs-space delivery-cost ratio, the realistic-for-SpaceX cost level, and the competitive verdict (comms wave 3). | Communications has not one ratio but TWO that point in opposite directions, split by whether the ground plant already exists (the two-flavor asymmetry). Flavor (a), space vs a fresh ground build (unserved): space is CHEAPER by ~1.3-3.2x rural and ~65-90x in the extreme tail, the opposite direction to the data-center 1.92x of June 2026 (1.01x on the default since 2026-12-29, everything counted). Flavor (b), space vs the incumbent's marginal cost (served): space is COSTLIER by ~3-8x. The ~$480-680/sub/yr cost level that earns the addressable pool at ~38% op / ~63% EBITDA is not aspirational, it is Starlink's disclosed 2025 actual, already achieved at SpaceX scale but unreachable for a small constellation (denominator-driven). Space wins on cost exactly where the wave-2 demand sits (the fringe and the premium/sovereign layer) and nowhere else; two independent lines (revenue and cost) land on the same map. No business verdict. |
| [economics/comms_4g_5g_transition_cost.md](economics/comms_4g_5g_transition_cost.md) | Isolates what the 4G-to-5G upgrade actually cost ground operators as a discrete cycle, per operator, defining the "X" a space alternative must beat on the next (6G) cycle (comms wave 4). | The cost "X" has three stacked layers, but the load-bearing one is the middle (deployment capex), because spectrum and already-sunk 4G plant are not what a new entrant displaces on the next cycle. The 5G cycle's deployment cost was carried overwhelmingly by new radio hardware on existing sites (US majors' incremental programs single-digit-to-low-double-digit billions: Verizon ~$10B, AT&T ~$6-8B, US Big-3 ~$26-35B), not by new sites, the core, or cash-capex spectrum. The forward 6G cycle repeats that shape, so X-on-the-next-cycle is roughly the next radio refresh per covered POP plus whatever new spectrum that generation demands. |
| [economics/comms_6g_demand_value.md](economics/comms_6g_demand_value.md) | What 6G actually is and whether users will pay a premium for it, testing the thesis that 6G is a forced cost users will not pay extra for (comms wave 4). | 6G is real as a standards program (ITU IMT-2030, specs ~end-2028, commercial ~2030) but its targets are an incremental extension of 5G's, not a step change, and the demand evidence (McKinsey: two-thirds will not pay >5 euros/mo even for 10x speed; PwC: only ~one-third would pay extra for 5G at ~$4.40-5.06/mo) shows users do not pay a premium for "more G." The likely shape is a forced cost, not a demand pull: a build operators must do for capacity and parity against a user base that will not pay extra, the exact margin squeeze the founder's thesis predicts, which widens the cost-down window for a cheaper delivery method competing on reach and reliability. On the $10/mo test, a typical user would almost certainly not pay an extra $10/mo for 6G. |
| [economics/comms_direct_to_cell.md](economics/comms_direct_to_cell.md) | The lead-market base doc on direct-to-cell (satellite-to-phone): market, spectrum, capacity limits, unit economics, and the home-broadband cannibalization question (comms wave 4). | The two pure-play benchmarks have diverged into opposite architectures (AST: few enormous satellites, Block 2 ~223 m2 arrays; Starlink: small payloads on many birds), with the same Shannon-and-beam-geometry ceiling; the spectrum model is shifting from "rent the carrier's spectrum" toward "own dedicated spectrum plus roam on the carrier's." The capacity ceiling is the whole story: satellite NTN delivery costs ~$5-9/GB versus ~$0.30/GB for terrestrial 5G (~20x, single named analyst), so D2C is the served sub-market where space is least disadvantaged but still well above the terrestrial floor, and it cannibalizes the thin rural/edge home connection, not the dense-market home-broadband line. On served revenue D2C is not yet larger than fixed broadband ex-China (~$12-14B by 2030 vs the ~$129B served slice), but on reach and 10-year optionality it is plausibly larger, contingent entirely on whether the per-GB capacity gap closes. |
| [economics/ground_cellular_cost_per_subscriber.md](economics/ground_cellular_cost_per_subscriber.md) | The ground-cellular cost-per-subscriber base doc for the space-vs-ground direct-to-cell comparison: settles the comparison UNIT, the ground cost per subscriber per year in two regimes (dense-served vs sparse fresh-build, spectrum excluded), and the per-Mbps/per-GB translations and the niche where space could undercut (comms wave 7). | Use cost per subscriber per year as the unit (cross-check per GB, reject per Mbps, which flatters ground ~16-34x by pricing peak speed where the satellite has no served competitor). Ground cellular splits by regime: dense-served ~$84-310/sub/yr (the cheap many-subs-per-site regime, cross-checked against GSMA ~EUR35/connection capex and a ~$0.62/GB all-in) versus sparse fresh-build ~$875-44,500/sub/yr; the split is denominator-driven (subscribers-per-site), not a site-cost difference. Space (~$480-680/sub/yr, flat everywhere) sits BETWEEN the two, so it wins only the sparse/remote/unserved fringe; whether a ~$0.5B few-hundred-satellite constellation actually undercuts the niche-ground cost is an unmodeled scale question. No verdict. |

### Direct Communication

| File | What it is | Key takeaway |
|---|---|---|
| [direct_communication/README.md](direct_communication/README.md) | Communications workstream front door. | The adjacent Rocket Lab communications thesis and its scope. |
| [direct_communication/spectrum_fundamentals_economics.md](direct_communication/spectrum_fundamentals_economics.md) | Spectrum fundamentals, the speed-versus-connections tradeoff, and auction cost today (comms wave 1). | Mid-band is the contested sweet spot; US C-band cost ~$0.94/MHz-POP (~$81B) while mmWave is hundreds of times cheaper; terrestrial cellular spectrum is effectively closed to a new entrant, so the spectrum fight belongs in the satellite domain (ITU door, not cash auction). |
| [direct_communication/bands_and_enabling_hardware.md](direct_communication/bands_and_enabling_hardware.md) | The non-traditional band ladder, the enabling silicon band by band, and a consolidated RF-vs-laser comparison (comms wave 1). | The silicon is not the bottleneck up through W-band (off-the-shelf Ka/V/E parts, emerging W-band, research-only sub-THz); the binding constraints are spectrum coordination, rain fade, and pointing; the settled architecture is optical primary plus an upper-microwave RF complement. |
| [direct_communication/spectrum_generations_and_availability.md](direct_communication/spectrum_generations_and_availability.md) | What a cellular "generation" actually is, spectrum refarming/DSS portability, what is left for 5G/6G (FR3, WRC-27), the satellite-beam capacity ceiling, and the buy-vs-partner spectrum-access question (comms wave 4). | A "generation" is a standard and capability set, not a frequency; a satellite beam is Shannon-times-footprint gated and cannot densify (~300x to ~30,000x less area-capacity than a terrestrial macro), so satellite direct-to-cell is a coverage/fill-in layer, not a capacity layer; and the realistic spectrum path for an entrant is the FCC SCS partner/lease model (ride a carrier's band), not buying a cellular band (SpaceX's ~$17B EchoStar buy is the deep-pocketed exception). |
| [direct_communication/leo_constellation_coverage_minimums.md](direct_communication/leo_constellation_coverage_minimums.md) | The minimum LEO satellite count for CONTINUOUS (24/7) coverage of a target area: the coverage FLOOR, before capacity matters (comms wave 5). | A single LEO satellite covers a ~1,300-1,900 km circle and is overhead only ~2-8 min/pass, so continuity needs a string per plane and multiple planes tiled across the target's longitude span (streets-of-coverage). Coverage-floor counts (single 24/7, SOC, slightly conservative vs optimized Walker, validated against Iridium 66): CONUS ~50-150 (low tens optimized), US+Europe ~130-450, near-global mid-latitude band ~290-960. The floor is altitude/elevation-driven (550 to 350 km or 10 to 25 degree mask each ~2-3x's it). Investor-hypothesis verdict: adding satellites buys COVERAGE (geometry) up to a floor, then CAPACITY (Shannon x beams) beyond it, CORRECT as an ordering, with the sharpening that real systems overshoot the floor for capacity and VLEO raises the floor itself, so flown counts are capacity-dominated. A continuity-only US+Europe service is a few-hundred-satellite problem, distinct from the ~1,584-30,000-satellite capacity build. Corrected 2026-11-16 (the Iridium review, B2 and A7; a dated note at its top): the summary's ranges are the 550 km row; the ~84 check's variant is not stated (the textbook rule gives 66); the Iridium model's 340 floor is the project's coverage simulation (COMM-727, `leo_coverage_simulation.md`), a 95 percent measure; the ~934 km cross-check is a radius. Noted 2026-12-13 (the FCC letter review): with the investor's polar shell (86.4 degrees) the Iridium floor is the polar column's 375; the 340, rounded from the 53 degree column, stays the on-hold cellular family's default (COMM-727's note). |
| [direct_communication/leo_coverage_simulation.md](direct_communication/leo_coverage_simulation.md) | The project's coverage simulation and its July phasing probe, the basis of the Iridium model's 340-satellite coverage floor: a time-stepped Walker simulation that finds the fewest satellites covering 95 percent (or all) of a 5 degree grid of a target band at the worst instant; landed from local research after a validation re-run (2026-11-16). | The populated band (within 55 degrees, all longitudes) at 450 km and a 25 degree mask needs 341 satellites at 53 degrees (31 x 11) and 375 polar at 95 percent, and 507 at strict 100 percent; a search of every phasing finds 320, which fails under equal-area weighting where the 341 holds; on Iridium's own shell it needs 78 against the flown 66. Derived estimates on a geographic metric. Owns COMM-727. Noted 2026-12-13 (the FCC letter review): with the investor's polar shell (86.4 degrees) the Iridium floor is the polar column's 375; the 340, rounded from the 53 degree column, stays the on-hold cellular family's default (COMM-727's note). |
| [direct_communication/spectrum_purchase_and_6g.md](direct_communication/spectrum_purchase_and_6g.md) | Spectrum-purchase economics: how much MHz an operator must hold, the secondary-market price per MHz-POP, the total-dollar translation for a US+Europe footprint, and whether 6G/FR3 is decided-versus-open and accessible to a satellite entrant (comms wave 5). | GSMA benchmark is 80-100 MHz mid-band per operator to launch competitive 5G; US carriers actually hold ~280-375 MHz each, so the working quantities are ~100 MHz floor and ~200 MHz to match an incumbent. Mid-band trades at ~$0.65-1.03/MHz-POP on the secondary market (AT&T-UScellular ~$0.65, SpaceX-EchoStar ~$1.03), the same range as primary auctions with no entrant discount, which translates to ~$32-46B for 100 MHz US+Europe and ~$65-90B for 200 MHz, spectrum-only. 6G/FR3 (7.125-8.4 GHz golden band plus 4.4-4.8 and 14.8-15.35 GHz) is terrestrial greenfield, not yet allocated/auctioned/held, auctions ~2028-2032+, and a satellite NTN entrant should not count on accessing it (LEO-to-handset physics hostile; the satellite role is incumbent FSS coexistence). Corrected 2026-11-16 (the Iridium review, A4; a dated note at its top): ~$17B buys 50 MHz (AWS-4 and the H-block), ~$19.6B the ~65 MHz; the $1.03 holds on the $17B and 50 MHz; approved, not closed. |
| [direct_communication/dtc_antenna_aperture_tradeoff.md](direct_communication/dtc_antenna_aperture_tradeoff.md) | The link-budget/gain-physics layer under direct-to-cell: why the satellite must supply all the gain, how the required aperture scales with the target service level, why AST goes giant while Starlink goes smaller-and-many, and whether DTC can flat-stack on Neutron (comms wave 6). | The bare phone (~23 dBm, ~0 dBi) cannot help close the link, so the satellite antenna supplies the ~25 dB the path eats; aperture is the service dial (~1 m2 = SMS, ~25 m2 = a few Mbps/beam, ~60+ m2 = broadband-to-phone). The load-bearing insight is the gain-placement asymmetry: a broadband customer's dish supplies the ground-side gain so the satellite antenna can be small and flat-pack (mass-bound, many/launch); a DTC bare phone supplies nothing so the gain lives on the satellite as a giant folded aperture (size-bound, ~1/launch). DTC flat-stacks many-per-Neutron only at the messaging/thin-data rung; broadband-to-phone is ~1/Neutron. |
| [direct_communication/dtc_per_phone_rate_and_latency.md](direct_communication/dtc_per_phone_rate_and_latency.md) | The PER-SINGLE-PHONE operating point (not the per-cell rate): the aperture that delivers ~25-50 Mbps to ONE phone, whether a flat ~25 m2 Flatellite already clears the ~25 Mbps bar, and the low-orbit latency advantage (comms wave 6). | Published DTC throughputs (AST ~120 Mbps) are PER-CELL, shared; a lightly-loaded cell hands the whole beam to one phone, so per-cell-when-alone = the single-phone peak. A ~50 m2 array at low orbit on ~20-40 MHz owned spectrum lands ~25-50 Mbps to one phone (only ~1.07 dB below the ~64 m2 BlueWalker 3 that already did ~21 Mbps, and low orbit hands back ~3.5-3.9 dB). The decision-critical result: a FLAT ~25 m2 Flatellite at ~350 km clears ~25 Mbps to one phone on its own (near-parity with the BW3 link), so you keep the flat many-per-launch stack and only fold to ~50 m2 for the top of the band; capped by the BW3 device-count unknown. Low orbit also gives ~5-10 ms propagation (inside ITU-T G.114's "good" voice band) that GEO structurally cannot match. Dated pointer (2026-10-12): no flat 25 m2 Flatellite fits Neutron (COMM-711: a flat body in a full-height stack is at most 15.4 m2), so the flat-25 verdict stands as aperture physics, not as a satellite Neutron flies. |
| [direct_communication/dtc_coverage_geography.md](direct_communication/dtc_coverage_geography.md) | Where the people are and what that means for a direct-to-cell satellite count: population by latitude, why an inclined band covers all same-latitude regions at once, which inclination to fly, and what a 95%-of-population (not 100%-of-land) target does to the count (comms wave 6/7 geography). | ~95% of people live within +/-55 deg latitude (reconstructed ~96-97%), the same ~95% the ITU says already sits in a mobile-broadband footprint, so the band IS the demand base. An inclined constellation covers a global latitude BAND, not a region: "cover US + Europe latitudes" is geometrically identical to covering the ~53-deg mid-latitude band, getting Sao Paulo, Johannesburg, Mumbai, Shanghai, Sydney for free. Fly ~53 deg (the validated industry standard); add a 70/97.6-deg shell for the Nordics/Alaska rather than raising the base. A 95%-of-population target is a SINGLE ~53-deg band at the streets-of-coverage floor (a few-hundred satellites); the last few percent and the empty high-latitude edges are what add polar shells and the 2-4x multi-fold multiplier, so they are a separately-priced scope decision. |
| [direct_communication/dtc_system_model.md](direct_communication/dtc_system_model.md) | The single GOVERNING / source-of-truth model for a Neutron direct-to-cell satellite business: it fixes the link-budget relationships once, separates two service tiers (Tier-1 4G-grade data vs Tier-2 broadband), names which lever sets each, and resolves the earlier flip on "does a smaller antenna work if you fly lower" (comms wave 6 governing model, landed wave 7). | APERTURE plus OWNED SPECTRUM set which service tier a DTC satellite reaches; ALTITUDE is only a weak ~3.5-4 dB trim (550 to 350 km) and SATELLITE COUNT sets coverage and total capacity, never per-phone rate. A moderate ~25 m2 (V3-class) aperture reaches Tier-1 4G-grade data (~2-10 Mbps); the grounded single-phone operating point is ~25-50 Mbps to one lightly-loaded phone from a ~50 m2 aperture at low orbit on ~20-40 MHz owned spectrum (~3 sats/Neutron because ~50 m2 must fold); true Tier-2 broadband (~100+ Mbps) needs ~60-223 m2 (AST-class) with no buildable altitude substitute; below ~25 m2 you only text. Low orbit also gives a structural ~5-10 ms latency edge GEO cannot match. Owns COMM-315..335 + COMM-356..365. No verdict. |
| [direct_communication/dtc_capacity_supply.md](direct_communication/dtc_capacity_supply.md) | The supply-side per-satellite-capacity input for the Neutron DTC model: the total throughput of a flat ~20-24 m2 array on ~25 MHz, the spectrum-saturation ceiling (where adding satellites stops raising per-user speed), and the speed-vs-users tradeoff (comms wave 7). | A flat ~20-24 m2 array on ~25 MHz produces ~5-15 Gbps total per-satellite (central ~8-10 Gbps), set by ~200-450 beams x ~50-75 Mbps/cell x spatial reuse, bracketing Starlink V2-mini D2C (~7 Gbps) and far below AST Block 2 (~56 Gbps). The binding cap is OWNED SPECTRUM, not the processor. The saturation ceiling is real: per-user speed is capped at (25 MHz x SE) / users_active regardless of satellite count, and once the ground is tiled by one non-overlapping beam, more same-aperture satellites add interfering co-channel beams rather than capacity. ~20-30 Mbps sustained needs ~2-4 active users per cell (a low-concurrency headline). No verdict. Dated pointer (2026-10-12): its flat ~20-24 m2 array is aperture physics, not a body a full Neutron stack carries (COMM-711); its COMM-408, COMM-410 and COMM-411 are also the live Iridium model's capacity calibration at the 25 m2 reference panel, scaled linearly to the 15.4 m2 panel (ADR 005); see the note's head note. |
| [direct_communication/spectrum_capacity_primer.md](direct_communication/spectrum_capacity_primer.md) | The authoritative, externally-sourced plain-language PRIMER on the radio physics behind satellite DTC, every fact verifiable from textbook/measurement sources independent of any in-house claim; answers seven questions (frequency vs bandwidth vs data rate, Shannon-Hartley, the contested "25 MHz -> 75 Mbps," carrier aggregation, OFDMA, spatial reuse, aperture) each with a one-line verdict (comms wave 7). | Band = reach, bandwidth = capacity ceiling, data rate = bandwidth x a link-dependent efficiency. The contested "25 MHz -> 75 Mbps" is NOT a hard cap; it is 25 MHz x ~3 bps/Hz (AST-claimed), and the honest real-phone per-cell range is ~13-20 Mbps at Starlink-measured ~0.5-0.8 bps/Hz up to ~75 Mbps at AST-claimed ~3. Carrier aggregation sums separate channels (real, raises peak); OFDMA subcarriers only SHARE one channel (no added capacity); system capacity multiplies by spatial reuse (more cells = smaller cells = bigger aperture / lower orbit, not more satellites once tiled); aperture is the master lever. No business verdict. |
| [direct_communication/channels_aggregate_answer.md](direct_communication/channels_aggregate_answer.md) | A short one-page externally-sourced answer to the standalone founder question "do many channels add up, or are you stuck with one channel's worth?"; a plain-language explainer cross-referencing the spectrum-capacity primer for its in-house grounding (comms wave 7 companion). | YES, they add up: total data capacity is the SUM of all separate frequency channels held (each ~bandwidth x efficiency), and modern phones combine multiple channels at once via carrier aggregation so rates add; the only limit is how much spectrum you have acquired (a licensing/business limit, not a per-channel physics cap). One distinction: splitting ONE channel into many subcarriers (OFDMA) does NOT add capacity; separate channels at different frequencies are different pies that add. Carries no COMM ids of its own; cross-refs the primer's COMM-427/428/433/434. |
| [direct_communication/dtc_spectrum_access.md](direct_communication/dtc_spectrum_access.md) | The DTC spectrum-ACCESS doc: can you use ANY spectrum, what is available, and how would you obtain it; takes the aperture-decouples-bandwidth premise as correct, then shows what re-couples an entrant to a narrow band set (the phone's radio, not the antenna), the realistic DTC band inventory with the carrier-owned gate, and three acquisition routes (SCS lease / outright purchase / auction-6G) (comms wave 7, ex-China). | No, you cannot use any spectrum. The antenna decouples bandwidth from aperture in physics, but the unmodified phone re-couples you to existing cellular bands (~600 MHz-2 GHz, per the FCC SCS Report and Order); a phone has no Ku/Ka/mmWave/MSS radio. The binding constraint is the carrier-owned gate, so realistic clean DTC holdings (2x5 MHz leased, ~65 MHz owned at the EchoStar extreme) sit one-to-two orders of magnitude below the ~100-200 MHz competitive benchmark. Two real doors: SCS lease (near-zero spectrum capex, partner-gated, thin) or multi-billion purchase (~$17B/~65 MHz US; ~$32-90B for 100-200 MHz US+Europe; distressed-MSS-only). Auction/6G/FR3 is not a near-term DTC door. No verdict. |
| [direct_communication/dtc_data_rate_vs_spectrum.md](direct_communication/dtc_data_rate_vs_spectrum.md) | The doc that pins the central model output, deliverable data rate to a phone and how it scales as owned bandwidth is swept 25 -> 50 -> 100 -> 200 MHz, and resolves whether BANDWIDTH or POWER binds as the channel widens (comms wave 7). | At 25 MHz a flat ~25 m2 array at ~400 km delivers ~25-50 Mbps single-phone peak and ~20-30 Mbps sustained at 2-4 active users. The bandwidth dial is LINEAR only if power grows with bandwidth (Case A: 25->200 MHz takes one phone to ~400-600 Mbps); at FIXED power (Case B) it SATURATES because a DTC link is power-limited at ~0 dB measured SINR, so 8x the spectrum buys only ~1.36x the rate, hard-capped at ~1.44x = log2(e). POWER becomes binding somewhere in ~50-100 MHz (bandwidth-limited at ~25-50 MHz, power-limited past ~50-100 MHz); the exact knee is the load-bearing UNKNOWN (entrant power budget unpublished). Wide spectrum still adds AGGREGATE (more-users) capacity; the regulatory PFD cap does not bind in-band first. No verdict. |
| [direct_communication/dtc_subscribers_per_satellite.md](direct_communication/dtc_subscribers_per_satellite.md) | The doc that pins SUBSCRIBERS PER SATELLITE for one flat ~25 m2 cellular (not broadband) D2C satellite, separating ATTACHED subscribers from SIMULTANEOUSLY-ACTIVE users (concurrency stated), what binds (antenna vs processor vs spectrum), how many channels/bands one satellite runs at once, and the implied CAPACITY fleet versus the coverage constellation (comms wave 7). | One flat ~25 m2 cellular D2C satellite on ~25 MHz puts ~5-15 Gbps (central ~8-10 Gbps) through ~200-450 beams; that total, not a per-person rate, is what subscribers divide. The 25 MHz binding limit is OWNED SPECTRUM (computation is the LEAST binding); one satellite runs MANY beams and MANY bands at once. Subs-per-sat is two numbers: ~250-2,000 simultaneously-ACTIVE at a usable ~5-30 Mbps, and ~25,000-150,000 ATTACHED (central ~50,000-100,000) at ~1-5% busy-hour concurrency, about an order of magnitude above Starlink's ~1,260 broadband subs/sat and inside Starlink's own V3 D2C math (~70,000 attached/sat). Capacity fleet = subscribers / ~50,000-100,000 (~100-200 sats for 10M, ~500-1,000 for 50M, all above the ~340 coverage floor); the coverage-to-capacity crossover is ~20-30M subscribers. The binding real-world limiter is that subscribers must be SPREAD, not piled into dense cells. No verdict. |
| [direct_communication/spectrum_and_phased_array_fundamentals.md](direct_communication/spectrum_and_phased_array_fundamentals.md) | The first-principles spectrum and phased-array explainer (comms wave 8, reference, no verdict): what radio spectrum is, how a frequency carries data (modulation, the Shannon limit, carrier aggregation vs OFDMA, frequency reuse, allocation), and how phased-array antennas work (gain and aperture, the link budget, electronic beam steering, the three binding limits). The companion the band-designations reference fills the letter-band gap for. | Keeps frequency (band, sets reach), bandwidth (channel width, sets the capacity ceiling), and data rate (bandwidth x efficiency) strictly apart, the root confusion of the whole comms corpus. Separate channels ADD (carrier aggregation) while sub-carriers only SHARE (OFDMA); frequency reuse across non-overlapping beams multiplies total capacity. A satellite reaches a bare phone only because the satellite supplies all the gain (the ~0.2 W handset is ~25 dB short at LEO), which is why direct-to-cell carries a giant aperture; a phased array steers hundreds of spectrum-reusing beams electronically, bound in order by the beamforming chip, DC power, then held spectrum (spectrum binds first on a thin cellular holding). Owns COMM-561..574 (COMM-575..600 reserved-unused). |
| [direct_communication/spectrum_band_designations.md](direct_communication/spectrum_band_designations.md) | The radio-frequency band-designations reference: the IEEE letter bands (L/S/C/X/Ku/K/Ka/V/W), the three parallel naming vocabularies (IEEE letter vs ITU numeric vs cellular), the WWII-secrecy naming origin, and the load-bearing naming confusions; the band-letter companion to the wave-8 fundamentals explainer (comms wave 9). | The same dial position has three names at once (1.9 GHz is "L-band" to a radar engineer, "UHF" to the ITU, "PCS/mid-band/n2" to a cellular engineer), which is the root of band confusion. The one that matters most: L-band MSS (~1.6 GHz, Iridium) is ADJACENT to cellular mid-band (PCS ~1.9 GHz) but a DIFFERENT allocation, and a phone has cellular radios and NO L-band MSS radio, so owning Iridium's L-band is not the cellular band a phone uses. Three lanes stay apart: broadband on high satellite letter-bands (Ku user, Ka feeder, to a dish), direct-to-cell on low terrestrial cellular UHF (to a bare phone), and Iridium on owned L-band MSS ~1.6 GHz (to a sat-phone). Owns COMM-625..634. |
| [direct_communication/lband_device_gate_and_ntn_roadmap.md](direct_communication/lband_device_gate_and_ntn_roadmap.md) | The device gate on Iridium's owned L-band: which device classes can actually receive 1616-1626.5 MHz today and on the 3GPP NTN roadmap, the service-tier ladder, and the structural ceiling on reaching an unmodified phone (comms wave 9). | Iridium's L-band is received only by PURPOSE-BUILT hardware (sat phones, Certus, SBD/IoT modules, embedded-modem messengers), never a standard smartphone, because a bare handset has no L-band MSS radio. On the roadmap, Iridium NTN Direct (Project Stardust) is narrowband NB-IoT NTN (kbps-class messaging/IoT/SOS, no voice) on a purpose-built Nordic nRF9151 module, and Iridium's 1616-1626.5 MHz TDD block is NOT a deployed 3GPP NTN band (the standard bands are n255/n256, which every shipping NTN chipset targets); the Qualcomm-Iridium silicon (2023) got zero phone adoption and was killed November 2023. So the mainstream-phone door on Iridium's native L-band is closed today and stays closed on the roadmap regardless of satellite count; the addressable set is the purpose-built-module base, not billions of handsets. Owns COMM-661..676 (COMM-677..685 reserved-unused). Corrected 2026-12-13 (the FCC letter review; a dated note at its top): Rocket Lab's ex parte letter to the FCC of 2026-12-09 says Iridium's band falls within the spectrum 3GPP Release 19 standardized for the new chipsets, that NTN Direct was activated on it on 2026-11-17 and that Nordic's nRF9151 is the first module certified for it (COMM-728); the phone door stays closed (no phone modem lists the band; the letter names no phone chip). |
| [direct_communication/mss_spectrum_expansion_options.md](direct_communication/mss_spectrum_expansion_options.md) | The complete menu of MSS spectrum-expansion options for RKLB-Iridium: is there more L-band, is there S-band, and the ranked options if RKLB later wants cellular-like reach or video-grade data rates (comms wave 9). | There is no more L-band MSS to BUY or LEASE as of 2026-07-01: every usable slice is held (Iridium owned; Globalstar Apple-committed and Amazon-acquiring; Viasat-Inmarsat incumbent; Ligado leased to AST for 80+ years; Thuraya no Americas rights), and S-band/2 GHz MSS is likewise gone or committed (AWS-4 to SpaceX, Omnispace merging into Lynk-SES, Globalstar-S to Apple/Amazon). The only L-band avenues are regulatory (Iridium's contested FCC 1.6 GHz sharing petition). The ranked menu: (1) Ku/Ka broadband to terminals (abundant, but not phones), (2) cellular SCS lease (thin, per-country, reaches phones), (3) improve throughput within the owned ~8 MHz, (4) cellular outright buy (billions of dollars), (5) more L-band MSS (gone), (6) S-band (gone). Owned-global L-band reaches only terminals; rented-national cellular reaches every phone; they are complements, not substitutes. Owns COMM-686..710. Corrected 2026-11-16 (the Iridium review, A1 to A4; a dated note at its top): Iridium's petition was dismissed on 2026-04-23 (DA 26-398), so the regulatory avenue is closed too; Ligado-AST is court-approved and pending at the FCC; Ligado's ranges are 30 MHz; AWS-4 is approved, not yet SpaceX's; Lynk-Omnispace closed (Elveo); Amazon-Globalstar FCC-approved 2026-10-27; Iridium's US L-band is 8.725 MHz; the Ka holdings give standing, not capacity. |
| [direct_communication/iridium_saturation_module.md](direct_communication/iridium_saturation_module.md) | The research note of the Iridium model's saturation module (ADRs 005 to 010), Section 1 (2026-10-05): the saturation curve's and the engine's inputs whose only source was local research, each given its repo row before the module's code cites it; and Section 2 (2026-10-12): the three records ADRs 008 to 010 cite, local measurements on the saturation design's prototypes. | Eight inputs: NB-IoT's narrowest uplink subcarrier, 3.75 kHz (a 3GPP value, `certified` on two secondary sources that cite TS 36.211); the interference trim's array floors, -0.4 dBi (the conservative edge) and -2 and -8 dBi (the calibrated-array band), from the July physics loop's C-401 and C-409; the realistic-array band's taper, 1.0934 lambda / D (area x 1.52); and four engineering ESTIMATEs with no external source (status `scenario`, not investor-set): the cos^1.3 scan roll-off, the directional terminals' -20 dB pattern floor (optimistic for the small terminal), the IoT airtime of 4 to 7 s a message (conservative against the physics loop's uplink budget) and the band's co-channel spacing, area x 1.5 (x 2.3 with the taper). Section 2's three records, at the design's one usage and on its 53 degree shell then: the downlink share's ignored relaxation of each cell's people cap under-counts the terminals, more as the fleet grows (capacity +0.36 to +6.0 percent at 342 to 34,040 satellites), and the phone class's useful beams by 0.012 percent or less at 342 to 1,482; a 5 percent subscriber share moves the saturation number 7.6 percent; and smallest footprint first reaches 95.6 to 97.8 percent of the exact linear program's optimum from 992 to 10,000 satellites. Owns COMM-714..721. |

> The wave-6 direct-to-cell architecture is governed by `direct_communication/dtc_system_model.md` (the single source-of-truth system model that fixes the link-budget relationships and the two service tiers once). That governing model and the wave-7 supply-side deep-dives above it (capacity supply, the spectrum-capacity primer, spectrum access, data-rate-vs-spectrum, subscribers-per-satellite, and the channels-aggregate companion) are now committed and catalogued; the model self-labels GOVERNING/source-of-truth with one open number (per-satellite total capacity).

### Laser Communications

| File | What it is | Key takeaway |
|---|---|---|
| [laser_comms/comms_business_case.md](laser_comms/comms_business_case.md) | Communications business case. | A focused B2B/B2G private orbital network is plausible; it is not Starlink. |
| [laser_comms/constellation_mesh.md](laser_comms/constellation_mesh.md) | Constellation and mesh design. | Laser range does not bind; service architecture and ground reach do. |
| [laser_comms/laser_terrestrial_interconnect.md](laser_comms/laser_terrestrial_interconnect.md) | Terrestrial laser/free-space-optical links for ground and data-center interconnect (comms wave 1). | A real shipping product class (Taara up to 25 Gbps over 10 km) but a gap-filler, not a fiber replacement; the same fog wall as the space link forces an RF backup for five-nines; strong where fiber does not exist, conditional (security, latency, fast deploy) where it does. |
| [laser_comms/laser_dc_interconnect_viability.md](laser_comms/laser_dc_interconnect_viability.md) | Whether a real direct laser (free-space-optical) data-center-to-data-center market exists, how it works, who pays, and the AI-buildout demand engine; a side track to the RF consumer model (comms wave 4). | A direct laser DC-to-DC market is real but narrow on the ground (a tens-of-Gbps supplement for gap-fill, redundancy, obstacle-hop, secure fast-deploy), explicitly NOT the petabit AI synchronous-training interconnect (FSO is 2-to-5 orders of magnitude short of the ~5 Pbit/s job, which belongs to trenched coherent fiber); the one arena where direct laser DC-to-DC links are the primary winning architecture is in orbit, where no fiber exists, the natural home for Rocket Lab's Mynaric optical terminals. Per-link, not per-subscriber. |
| [laser_comms/optical_comms.md](laser_comms/optical_comms.md) | Optical comms baseline. | Optical is primary; terminal roadmap remains a gating risk. |
| [laser_comms/optical_ground_stations.md](laser_comms/optical_ground_stations.md) | Optical ground stations. | Geographic diversity beats one large telescope. |
| [laser_comms/rf_limited_service.md](laser_comms/rf_limited_service.md) | Limited RF B2B service. | A modest RF sliver can be a backup/complement, not the primary product. |
| [laser_comms/rf_satcom.md](laser_comms/rf_satcom.md) | RF satcom comparison. | RF is unattractive as the main path for a new mass-market entrant. |

### LLM Compute

| File | What it is | Key takeaway |
|---|---|---|
| [llm_compute/inference_scaling.md](llm_compute/inference_scaling.md) | Production inference scaling. | One NVL72-class rack can serve a frontier inference model. |
| [llm_compute/minimum_viable_scale.md](llm_compute/minimum_viable_scale.md) | Minimum viable service scale. | Commercial service starts around a multi-node replica deployment. |
| [llm_compute/multi_rack_inference.md](llm_compute/multi_rack_inference.md) | Multi-rack inference over laser mesh. | Replica/pipeline/expert parallelism can span satellites; tensor parallelism stays local. |

### Node Design

| File | What it is | Key takeaway |
|---|---|---|
| [node_design/hot_chip_thermal_trajectory.md](node_design/hot_chip_thermal_trajectory.md) | Hot-loop thermal trajectory. | Hotter coolant loops shrink radiator mass but trade against reliability. |
| [node_design/node_mass_model.md](node_design/node_mass_model.md) | Node mass and fairing fit. | One-rack nodes are mass-tight but feasible; two-rack Neutron nodes are not baseline. |
| [node_design/rack_internals.md](node_design/rack_internals.md) | Rack component/mass breakdown. | Compute trays dominate mass; cabling is second-order. |
| [node_design/rack_splitting.md](node_design/rack_splitting.md) | Rack splitting and fractional inference nodes. | Smaller inference nodes are plausible later, especially with optical/NVLink evolution. |
| [node_design/reliability_failure_handling.md](node_design/reliability_failure_handling.md) | Reliability and graceful degradation. | GPU attrition and coolant-loop failures drive architecture. |
| [node_design/self_built_rack.md](node_design/self_built_rack.md) | Self-integrated rack strategy. | Rocket Lab should integrate spacecraft/power/thermal around bought compute, not become a server OEM. |
| [node_design/solar_radiator_trajectory.md](node_design/solar_radiator_trajectory.md) | Solar/radiator scaling. | Solar and radiator mass become the wall before cost does. |
| [node_design/space_solar_costdown_2030_2036.md](node_design/space_solar_costdown_2030_2036.md) | Fresh solar cost-down research for 2030-2036. | At its 2026-05-27 read, `$20k/kW` solar is plausible as a 2036 sensitivity, but `$40k/kW` should remain the public default until Rocket Lab publishes integrated array cost/performance or the project builds a bottom-up internal-cost model. |
| [node_design/radiator_costdown_2030_2036.md](node_design/radiator_costdown_2030_2036.md) | Radiator cost-down and hot-loop trajectory. | At its 2026-05-27 read, `$40k/kW` remains a cautious default; `$20k/kW` and `0.006-0.008 t/kW` are useful 2036 upside sensitivities, but cost evidence remains weak and GPU temperature limits require a chip-to-panel thermal model. |
| [node_design/solar_radiator_cost_refresh_2026_07.md](node_design/solar_radiator_cost_refresh_2026_07.md) | July 2026 refresh of both cost dials against live market pricing, the AI-1 reveal, and a bottom-up radiator BOM. | The `$20k/kW` pair (the default until 2026-12-24, now the feasibility case's) reads central-to-conservative: solar implies about `$15/W` at the array (bracketed by live space-silicon prices), the productized radiator BOM lands `$3-9k/kW` booked (`$8-16k/kW` with the area win stripped); evidence class is estimate/BOM, not vendor quotes. |
| [node_design/gpu_temperature_cooling_limits.md](node_design/gpu_temperature_cooling_limits.md) | GPU/package temperature, liquid-cooling, and orbital radiator-temperature research. | Warmer coolant and hotter radiator operation are plausible high-leverage levers, but junction temperature, coolant temperature, and radiator surface temperature must be kept separate. |
| [node_design/gpu_hotter_operation_reliability_2030_2036.md](node_design/gpu_hotter_operation_reliability_2030_2036.md) | GPU/HBM hotter-operation and reliability research for 2030-2036. | Public evidence supports warmer coolant, lower thermal resistance, and hotter radiator surfaces more strongly than it supports a literal `+10-20 deg C` sustained GPU junction lift; `+20 deg C` should remain unsafe for the default five-year orbital model. |
| [node_design/electric_propulsion_stationkeeping_5v7yr.md](node_design/electric_propulsion_stationkeeping_5v7yr.md) | Electric-propulsion station-keeping mass for 5 vs 7 years at low SSO. | About `150 kg` (5 yr) to `184 kg` (7 yr) for an 8 t node, roughly 2 to 3% of mass and inside the existing 250 to 550 kg propulsion line; the marginal 5-to-7-year cost is only ~25 to 35 kg and power is a non-issue. Exploratory (2026-05-29). |

### Orbital

| File | What it is | Key takeaway |
|---|---|---|
| [orbital/orbit_types_primer.md](orbital/orbit_types_primer.md) | Orbit primer. | SSO is a LEO subtype; relay layers change contact time. |
| [orbital/orbits_environment.md](orbital/orbits_environment.md) | SSO, radiation, and debris environment. | Dawn-dusk SSO reduces eclipse; SSO payload remains estimated. |
| [orbital/thermal_analysis.md](orbital/thermal_analysis.md) | Early thermal sizing. | Historical; later mass/lint work supersedes radiator-area numbers. |
| [orbital/leo_lifetime_large_node_5v7yr.md](orbital/leo_lifetime_large_node_5v7yr.md) | LEO natural lifetime vs altitude for a large high-drag node (5 vs 7 yr). | The huge deployed area gives a very low ballistic coefficient (~3.6 to 7.3 vs ~45 kg/m2), so the node decays 6 to 13x faster; 500 to 600 km lasts only ~1.3 to 5 yr (~0.4 to 2 yr through solar max); a 5-yr natural life needs ~700 km and 7 yr needs ~720 to 750 km. Exploratory (2026-05-29). |
| [orbital/higher_orbit_tradeoffs_lifetime.md](orbital/higher_orbit_tradeoffs_lifetime.md) | Higher-orbit tradeoffs for a 7-year natural life. | Delta-v is not binding (~160 m/s to 800 km); the binding side effect is radiation (rising TID and an un-shieldable GPU/HBM single-event-upset rate that climbs with altitude); above ~600 to 650 km a mandatory active deorbit system is required; 7-yr natural life put at ~800 to 900 km. Exploratory (2026-05-29). |

### Peer Review

| File | What it is | Key takeaway |
|---|---|---|
| [peer_review/README.md](peer_review/README.md) | Peer-review folder guide. | Process entry point for the QA passes. |
| [peer_review/consistency_review.md](peer_review/consistency_review.md) | Historical consistency review. | Useful audit of an older data-center analysis shape. |
| [peer_review/peer_review_1.md](peer_review/peer_review_1.md) | Independent audit 1. | Source/consistency review of the research corpus. |
| [peer_review/peer_review_2.md](peer_review/peer_review_2.md) | Independent audit 2. | Source/consistency review of the research corpus. |
| [peer_review/peer_review_3.md](peer_review/peer_review_3.md) | Independent audit 3. | Source/consistency review of the research corpus. |
| [peer_review/peer_review_4.md](peer_review/peer_review_4.md) | Historical end-document review. | Audits the former root conclusion and thesis state. |
| [peer_review/review_economist.md](peer_review/review_economist.md) | Economist review of the superseded M5 model. | Finds depreciation, capital, and double-count risks. |
| [peer_review/review_engineer.md](peer_review/review_engineer.md) | Engineering review of the superseded M5 model. | Flags cadence, service-life, and two-rack assumptions. |
| [peer_review/structural_review.md](peer_review/structural_review.md) | Historical structure review. | Useful for repository-cleanliness history, not current navigation. |
| [peer_review/triage_and_fix_plan.md](peer_review/triage_and_fix_plan.md) | Peer-review triage plan. | Historical fix plan; many targets have moved or been retired. |

### Rocket Lab

| File | What it is | Key takeaway |
|---|---|---|
| [rocket_lab/electron/electron_specs.md](rocket_lab/electron/electron_specs.md) | Electron specs. | Electron is operational context and possible light-relay launcher, not the data-center launcher. |
| [rocket_lab/neutron/launch_cost_economics.md](rocket_lab/neutron/launch_cost_economics.md) | Internal Neutron launch-cost estimate. | Internal marginal cost is estimated and remains a key uncertainty. |
| [rocket_lab/neutron/neutron_specs.md](rocket_lab/neutron/neutron_specs.md) | Neutron specs. | Published LEO/fairing data are known; SSO payload is not published. |
| [rocket_lab/neutron/payload_and_block_upgrade.md](rocket_lab/neutron/payload_and_block_upgrade.md) | SSO payload and block-upgrade estimate. | Working SSO payload and block-upgrade values are estimates, not RL-published facts. |
| [rocket_lab/neutron/neutron_payload_vs_orbit.md](rocket_lab/neutron/neutron_payload_vs_orbit.md) | Neutron payload vs orbit (LEO, SSO, higher SSO). | About 13 t reusable to LEO; the LEO-to-SSO penalty is ~25 to 30% (~9.5 t to SSO, matching the deep docs), not the 10 to 20% headline; higher SSO is cheap (~5% to 700 to 800 km); "halve the payload" is refuted and the 12.5 t figure is expendable/block-upgrade, not baseline reusable. Exploratory (2026-05-29). |
| [rocket_lab/neutron/sso_recovery_cadence_falcon_analogue.md](rocket_lab/neutron/sso_recovery_cadence_falcon_analogue.md) | SSO launch and booster recovery for Neutron, via the Falcon 9 analogue. | SSO does not force expendable: Falcon recovers boosters on SSO/polar missions (RTLS for light-to-moderate, drone ship ~600 to 675 km for heavy), and Neutron's primary mode is RTLS at Wallops, so the ~25 to 30% SSO penalty already assumes recovery (no expendable surcharge); RTLS suits high cadence. Open question: whether Neutron can reach SSO from Wallops (~38 to 60 degree corridor) without a dogleg that adds to the penalty. Exploratory (2026-05-29). |
| [rocket_lab/neutron/sso_from_virginia_feasibility.md](rocket_lab/neutron/sso_from_virginia_feasibility.md) | Can Neutron reach SSO from its Virginia (Wallops LC-3) site? | Probable-yes-with-a-dogleg, not a guarantee. LC-3 (MARS, Wallops, Virginia) confirmed as Neutron's pad (ribbon-cut Aug 2025). SSO (~98 degrees) is outside the standard 38 to 60 degree Wallops corridor, so it needs a southerly-Atlantic dogleg; the PUG and the Virginia Spaceport Authority say it is reachable, and Falcon's SAOCOM 1B flew ~98 degrees from the East Coast. Caveats: no orbital SSO has ever flown from Wallops (stated-but-unflown), and the dogleg adds an estimated ~5 to 15% payload on top of the ~25 to 30% SSO penalty (reusable Virginia-SSO budget ~8 to 9.5 t). Exploratory (2026-05-29). |
| [rocket_lab/neutron/sso_us_launch_site_options.md](rocket_lab/neutron/sso_us_launch_site_options.md) | Best US launch site for a high-cadence Neutron SSO campaign: stay at Wallops or relocate, and where. | Wallops is good enough to START (near-term mandatory: LC-3 is the only built Neutron pad) but not SSO-optimal, since the East-Coast dogleg costs an estimated extra ~5 to 15% payload and biases recovery to a droneship. Vandenberg (West Coast) is the performance-optimal relocation (launches SSO straight south over open Pacific, no dogleg, RTLS re-enabled), though Rocket Lab has no public West Coast Neutron plan yet. Geography correction: "south toward the equator" helps eastward low-inclination launches, not SSO (~98 degrees regardless of latitude); what matters is an unobstructed retrograde azimuth over open ocean. Recovery tiers (15 t expendable / 13 t droneship / 8.5 t RTLS-to-LEO) make recovery mode a first-order payload driver. Exploratory (2026-05-30). |
| [rocket_lab/neutron/neutron_comms_payload_fit.md](rocket_lab/neutron/neutron_comms_payload_fit.md) | Whether Neutron can carry a Starlink-V3-class broadband satellite and an AST-BlueBird-Block-2-class direct-to-cell satellite, how many fit per launch, and the launch-cost-per-satellite implication; Neutron only, no Starship-class vehicle assumed (comms wave 4). | Neutron can carry both classes but only a few of each: ~5 broadband V3-class per launch (mass-limited, ~$10-11M/sat) and ~1 direct-to-cell Block 2-class per launch (antenna-stow-limited at the ~223 m2 array, ~$50-55M/sat); for broadband it is out-scaled ~10x on $/satellite by a Starship-class batch lifter, and for the lead market (D2C) its 5.5 m fairing is the binding limit. Inherits the unresolved Neutron SSO-mass and usable-fairing-volume uncertainties. |
| [rocket_lab/overview.md](rocket_lab/overview.md) | Rocket Lab company overview. | Rocket Lab is unusually vertically integrated for this thesis. |
| [rocket_lab/space_hardware_capabilities.md](rocket_lab/space_hardware_capabilities.md) | Rocket Lab hardware capabilities. | Launch, bus, solar, mechanisms, and comms are strong; node-scale deployable radiators are pending in-house (no large-scale product yet, but thermal control already flies on its satellites). |
| [rocket_lab/vertical_integration_stack_2026.md](rocket_lab/vertical_integration_stack_2026.md) | Which spacecraft subsystems Rocket Lab builds in-house vs buys, with acquisition status (Mynaric, Geost, Motiv, SolAero, Sinclair, ASI, Precision Components) and the in-house electric propulsion (Gauss). | Rocket Lab makes nearly the whole satellite bus in-house, so the supplier margins an outsider would pay are captured internally; node-scale radiators and large-scale power are a question of scale, not capability or intent. |
| [rocket_lab/manufacturing_capability_2026.md](rocket_lab/manufacturing_capability_2026.md) | Rocket Lab's demonstrated manufacturing competency (Rutherford additive production, Rosie automated composites, Neutron AFP, Flatellite mass-manufacture) and how it transfers to building data-center nodes on a line. | Volume production of complex space hardware is already Rocket Lab's core business, so the production-line thesis carries low process-execution risk; no node has been built yet. |
| [rocket_lab/flatellite_platform.md](rocket_lab/flatellite_platform.md) | The Rocket Lab Flatellite as the broadband/direct-to-cell satellite platform: what it is, its (mostly unpublished) specs, whether it is comms/D2C, how many ride a Neutron, and its status; the Rocket-Lab-native counterpart to the V3/Block-2 fit doc, Neutron only (comms wave 6). | Flatellite (unveiled 27 Feb 2025) is Rocket Lab's own flat, stackable, high-power satellite, comms-first and explicitly pitched at 5G-NTN/direct-to-cell as "a large-aperture system without the need for deployable antennas" (the flat body IS the aperture). Its hard specs are unpublished: ~600-800 kg mass and ~16/Neutron are a single render-read (estimate-bound), so the candidate broadband sats-per-Neutron is ~12-16 (SSO-to-LEO), the corpus's most favorable but softest per-launch count. The open question is capacity per flat satellite, not fit. Corrects the corpus bus-naming error: Flatellite is NOT the $816M SDA tracking contract (that is the Lightning bus); the comms SDA award is the $515M Transport Layer-Beta Tranche 2 (Jan 2024). Real production program, 40+ backlog, not yet flown, gated by Neutron's maiden flight. Dated 2026-11-16 (the Iridium review, A7 minor 11): Section 6's mid-2026 deployment and Q4 2026 first-flight targets are June 2026 statements. |
| [rocket_lab/flatellite_panel_and_stack.md](rocket_lab/flatellite_panel_and_stack.md) | How large a Flatellite body Neutron's fairing holds and how many stack per launch, today and with the Neutron block upgrade: a calculation and its independent validation (2026-09-29), landed 2026-10-05 as the repo rows of the Iridium model's panel and satellites per launch; refines `flatellite_platform.md`'s render-read ~16, whose rows stay as history. | The panel is at most 15.4 m^2 (about 4.1 by 4.0 m), the largest body of Rocket Lab's drawn shape in Neutron's 4.79 m usable lower band: an upper bound, 14.0 to 15.4 m^2 with clearance. Today 15 per launch, mass-bound (11 to 20). With the block upgrade 16, the stack kept in the fairing's cylinder at the calculation's 0.3949 m pitch (6.3187 m / 16, the render's 16 layers filling the cylinder) on a rod-held base (a Lightband gives 15, an ESPA ring 14; 17 to 19 only with the stack rising into the nose). Both counts rescale one illustrative render's 16 layers, so their confidence is low. No flat 25 m^2 body fits Neutron at all: it exceeds the 24.45 m^2 full circle of the widest usable band (validation D's verdict, in Section 2 since 2026-10-12). Owns COMM-711..713. Noted 2026-12-13 (the FCC letter review): with the investor's polar shell (86.4 degrees) Neutron's certified lift is 10.1 t to a 500 km polar orbit, downrange landing (NTR-004), so about 12 fit without the block upgrade and the investor's 16 is the top of the upgrade's range (14 to 16); the row's 15 per launch today is the 53 degree count (COMM-712's and COMM-713's notes). |
| [rocket_lab/iridium_acquisition.md](rocket_lab/iridium_acquisition.md) | The Rocket Lab-Iridium acquisition (announced June 29, 2026), verified: the deal terms, Iridium as an asset (constellation, spectrum, business, services), and the factual hooks and non-hooks for the cellular thesis; comms wave 9, no verdict. | Rocket Lab agreed to acquire Iridium for ~$8.0B enterprise value ($54.00/share cash-and-stock, ~24% premium, close ~mid-2027 pending FCC transfer-of-control and other approvals). Iridium is a profitable LEO satcom operator: 66-satellite Iridium NEXT with a Ka cross-link mesh and pole-to-pole coverage, a globally coordinated L-band MSS allocation (1616-1626.5 MHz), FY2025 revenue $871.7M at a 56.8% OEBITDA margin, and 2.537M billable subscribers (mostly IoT). Owning it hands RKLB a constellation, owned spectrum, ground, ~2.5M customers, and an NB-IoT NTN foothold at ~$8.0B (versus the corpus's ~$32-90B spectrum-only cost for an owned cellular position), but NOT cellular low-band, partner-MNO spectrum, or broadband-to-unmodified-phone capability: Iridium's L-band MSS is not the cellular band a phone uses. Owns COMM-601..624. Corrected 2026-11-16 (the Iridium review, A2, A4 and A7; a dated note at its top): 8.725 MHz authorized in the US; the cross-link range unresolved; design life 12.5 to 17.5 years; 14 spares in orbit; EMSS about $105.5M a year on average; Certus 704 kbps; the deal's statuses re-dated (HSR expired 2026-08-12, stockholders approved 2026-09-24, the FCC review under way, close expected by mid-2027); NTN Direct re-dated. Corrected 2026-12-13 (the FCC letter review; a dated note at its top, item 10): NTN Direct activated on 2026-11-17 (COMM-728); Open Question 2 answered in part by Rocket Lab's next-generation plan (COMM-729). Corrected 2026-12-20 (G2): the FCC granted the transfer on 2026-12-15 (DA 26-1346) and the deal closed on 2026-12-17. |
| [rocket_lab/iridium_lband_capacity_and_modernization.md](rocket_lab/iridium_lband_capacity_and_modernization.md) | The capacity-physics layer for the Iridium max-outcome model: Iridium NEXT as built, when it needs replacing, how capacity scales if the same 8-10.5 MHz flies on a modern digital-beamforming satellite, the regulatory constraints on a larger fleet, and the narrowband headroom (comms wave 9, no verdict). | Iridium NEXT is capacity-small by 1990s design (~2.6 Mbps voice payload per satellite, ~174 Mbps fleet, device-full but bit-empty on 2M low-duty IoT), and its ~17.5-year life (a 2024 extension) means replacement is needed by ~2035, the natural Neutron hook. The core result: the SAME ~8 MHz of owned L-band on a modern large-aperture digital-beamforming satellite rises roughly three orders of magnitude to ~1.6-4.8 Gbps/sat (central ~2.9), because more, smaller beams reuse the fixed MHz many more times (spatial reuse is the multiplier, not raw bandwidth). Video-grade subscribers scale linearly with held MHz (~3,000 subs/sat/MHz), giving ~8M subscribers at 340 satellites, ~24M at 1,000, ~48M at 2,000 on 8 MHz; narrowband headroom is effectively unlimited (billions of devices). Regulatory: same-band replacement has direct precedent, but a much larger fleet or a different altitude opens PFD and coordination questions, and the held MHz (~8 vs 10.5 vs expanded) is a live FCC dispute (Iridium vs Globalstar). Owns COMM-635..660. Dated pointer (2026-10-12): the ~1.6-4.8 Gbps a satellite and the subscribers at 340 to 2,000 satellites rest on a flat ~25 m2-class panel, which does not fit Neutron (COMM-711: a flat Flatellite body in a full-height stack is at most 15.4 m2); the Iridium model now reads the saturation curve at a 25 m2 reference panel scaled linearly to the 15.4 m2 panel (ADR 005). Corrected 2026-11-16 (the Iridium review, A1, A2 and A7; a dated note at its top): the 1.6 GHz petition was dismissed on 2026-04-23 (DA 26-398); the held width is 8.725 MHz in the US (10.5 MHz the span tuned); the ceiling is 88.2 Mbps, not ~86; the circuit counts are secondary reads. Corrected 2026-12-13 (the FCC letter review; a dated note at its top, item 6): today's reuse is 12:1 by Rocket Lab's letter to the FCC (COMM-729), so the theoretical ceiling is 50.4 Mbps a satellite (3.3 Gbps fleet-wide) and the modern central figure ~58x it. |

### Electron At Scale (a feasibility study)

Electron's own launch prices, apart from the two applications: with demand assumed, does Electron at about 100, then 200 to 400 launches a year bring its price a kilogram down to SpaceX's rideshare price to the same orbit, and does a market for dedicated Electron launches last? Start at its front page, [rocket_lab/electron/scale/README.md](rocket_lab/electron/scale/README.md), then its thesis, [vision/electron_thesis.md](vision/electron_thesis.md). Its documents cite each other by number (01 to 09, S1 and S2, M1 to M12), given in each row below; its tier arithmetic (M13, `electron/measurements/tier_arithmetic_w2_12_08.py`) and its tables script (M14, `electron/measurements/tables_12_08.py`) live outside this catalog, beside its tables and conclusion in `electron/`.

| File | What it is | Key takeaway |
|---|---|---|
| [rocket_lab/electron/scale/README.md](rocket_lab/electron/scale/README.md) | The Electron study's research front page. | The question, where the answer is (`electron/conclusion.md`), what each folder holds, the order to read, how the research was checked, how to cite it and how to re-run a measurement. |
| [rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md](rocket_lab/electron/scale/economics/01_electron_economics_2020_2026.md) | Document 01: Electron's revenue and cost per launch, FY2020 to Q3 2026, from the 10-Ks and 10-Qs; what the cost line holds; the earlier analysis's figures checked; Neutron; reuse. | Rocket Lab's own cost per launch: $7.5M (2022), $7.0M (2023), $5.7M (2024), $4.8M (2025), $4.9M (9M 2026, flat at a 24-a-year pace, FY2025 leaning on an implied Q4 of about $3.4M); revenue per launch $6.7M to $8.7M; segment 9M 2026 $8.96M and $5.29M a launch. The earlier analysis's $8.7M, $4.9M, $7.8M, $5.0M and $5.5M are these measures, exact; its 44% is their spread (segment 41.0%); its $8.0M is unsourced. One Electron every 8 working days (about 32 a year, November 2026; the same rate as 02's 11 to 13 calendar days in February, S1 § 8 (d); corrected 2026-12-08, lint 1 fix 6); a line's pace at a moment: the filings count about 17 built in 9M 2026, a 22.7-a-year pace (documents 05 § 7 and 08; S2 § 9 (d); corrected 2026-12-08, lint 2 fix a11); 101 flights and 97 successes at 2026-11-27, HASTE included (orbital 92 and 88). Cost of revenues: materials, labor, overhead, freight, depreciation, revenue-related stock pay; R&D and SG&A unallocated. Neutron no earlier than 2027, $70M base price on several contracts; Electron reuse paused since May 2025. Confidence high. |
| [rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md](rocket_lab/electron/scale/economics/05_electron_full_cost_and_record.md) | Document 05: Electron's full-cost margin (its share of R&D and SG&A under each allocation rule), the fixed pool from the quarters Q1 2022 to Q3 2026, and its record (2020 and 2021, builds, the launch log, LC-2). | No filing allocates R&D or SG&A to segments; under five rules Electron's share of operating costs is $51M to $136M a year, $2.1M to $5.7M a launch today. The full-cost margin on the measures: -21% to +19% today (+8% on the middle rule on its anchor in 2020 dollars, +5% in 2026 dollars, document 05 § 1.3, corrected 2026-12-08, validation; -22% to +17% on the segment totals). On M6's nominal central: 46% to 59% at 100 a year and 67% to 72% at 400 with the pools and price held; 27% to 39% and 42% to 47% if SG&A stays 26% of revenue; 19% to 35% and 36% to 41% with the margin held. On S2's deflated central (M13 § 9): 52.9% to 65.9% and 74.8% to 78.4%; 33.3% to 45.8% and 50.4% to 53.9%; 12.5% to 33.1% and 32.7% to 39.8% (corrected 2026-12-08, lint 2 fix a2). The CFO's nut, in full context, is a gross-margin remark (45 to 50 points at 24 launches a year), not a size of operating costs. The quarters give a period-booked pool of about $13M a year (95%: $3.5M to $24M), resting on Q4 2023; learning does not separate from the pool (the yearly frontier stands: 20.5% a doubling at $14M, 10.1% at $30M; 16% to 26% on builds). Rocket Lab's measures for 2020 and 2021: $6.5M and $9.2M a launch; builds 8, 8, 12, 11, 14 and 24 a year (2020 to 2025), 17 in 9M 2026; Launch Services backlog $1,848.3M; the launch log's tables hold 101 flights (its introduction one ahead); LC-2 has flown 4 orbital and 9 HASTE flights; the FY2025 10-K licenses a Wallops pad for 8 missions a year. Confidence medium. |
| [rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md](rocket_lab/electron/scale/cost_curve/02_learning_rate_and_floor.md) | Document 02: How fast Electron's cost falls with rockets built (Wright's law), and where it stops (the floor). | Learning 5 to 15% a cumulative doubling, central 10% (document 06 states its dollars: about 5% to 15% nominal, 10% to 20% in 2026 dollars; S2 § 9 (a)), on three fighter programs (9 to 15% over 135 to 554 units); no measured rocket, engine, missile or satellite slope was fetchable (all PDFs). The floor is open: Electron's hardware at hundreds a year is about $1.0M to $2.0M on missiles and Falcon 9's booster, or $2.3M to $3.3M (to $4.0M only on the unverified $12M) on Falcon 9's upper stage, the one expendable stage built near this cadence (the caveats lean to it); raw materials are tens of thousands of dollars. Rutherfords: 100 built by July 2019, the 1,000th in May 2026; an Electron every 11 to 13 calendar days (February 2026); the 100th flight 2026-11-14. Corrects the earlier analysis: Bessemer's 2014 "$1M to build" was a pre-flight plan for a 100 kg design; the low-cost FAMM missiles weigh about 200 kg; its propellant estimate is high. Confidence medium-low on learning, low on the floor. Corrected 2026-12-08, lint 1: today's cost rules out reading 2's upper half, and the two readings are points at their own volumes (S1 § 8 (a)); the 101st flight is dated 2026-11-27 (UTC). Corrected 2026-12-08, lint 2 fix a8: the learning bracket's dollars. |
| [rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md](rocket_lab/electron/scale/cost_curve/06_build_cost_and_measured_slopes.md) | Document 06: What an Electron costs to build, bottom up, and the learning slopes HTML sources can reach. | Materials are $27k to $176k a rocket, 0.6% to 5.4% of today's $3.23M to $4.32M variable cost; nothing public prices the other 95% to 99%; Rutherford's unit cost [UNKNOWN]. Both hardware readings hold at their own volumes: today Electron runs $2,485 to $3,323/kg at 1,300 kg, inside or above reading 2; at 4,100 built three of S1's four pairs land in $1.0M to $2.3M, so lint 1's range stands. Slopes a cumulative doubling: Falcon 9's upper stage 3 to 12% nominal, 11 to 20% real (mixed cost bases, the rate rising in step); the V-2 12 to 15% over about 150 to 6,000; JASSM's budget per missile flat nominal, 15 to 18% real (a budget trend, not learning); Hellfire II 2% from learning and 15% a doubling of the annual rate (mostly the fixed pool). For the synthesis, the dollar basis: M4 fits nominal costs while M2 and M6 project in 2026 dollars; in 2026 dollars Electron's record reads 20.8% a doubling at S1's $30M pool (9.9% nominal), its best pool $40M at 14.3%, and the variable at 4,100 built $1.04M to $1.41M against S1's central $2.08M (the New Zealand dollar's moves not taken out). Also: a launch provider's fixed share 25 to 44% at low rates (Electron's 12 to 34% inside it); burn times 145 to 157 s and 300 to 388 s; Wikipedia's "369 flown" a typo for 469. Confidence high on materials, counts and burn times, medium on the readings test, medium-low on the slopes. |
| [rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md](rocket_lab/electron/scale/pads_and_orbits/03_pads_fixed_pool_and_payload_by_orbit.md) | Document 03: What Electron's pads, the fixed pool and a new pad cost and carry; Electron's payload by orbit from the best pad; whether a pad in Alaska is coming. | Alaska yes: LC-4 at Kodiak, two pads, the first due January 2027, a HASTE first flight in 2027, orbital use possible but unannounced. Licences, not pads, bind: LC-1 120 a year, LC-2 12, Kodiak 9 (36 asked): at most about 132 today and about 141 once LC-4 flies (shared allowances) (corrected 2026-12-08, lint 2 fix a3: the FY2025 10-K licenses LC-2 for 8, so 128 today, 137 once LC-4 flies and 164 with Kodiak's 36; document 08, § 1.6; S2 § 9 (c)), so 200 to 400 a year needs more licensed sites (about 50 to 60 a year a pad: 4 to 8 pads; corrected 2026-12-08, lint 1 fix 6). A site costs about $20M (LC-2). Fixed pool tens of $M a year: $0.15M to $0.75M a launch at 200 to 400 (the earlier analysis: $0.1M to $0.2M). Best-pad SSO about 200 kg to 500 km, Mahia already direct; the 300 to 200 kg drop is the orbit (70 to 82% the Earth's spin, 18 to 30% altitude), the site's share about nil; the 300 kg is likely a 180 km perigee maximum, not a working orbit. Confidence high on Alaska, licences and physics, low to medium on the pool. |
| [rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md](rocket_lab/electron/scale/cadence/08_licences_sites_and_supply_at_scale.md) | Document 08: What 200 to 400 Electron launches a year take: the licences, the sites and what each adds to the fixed pool, the factory, the Rutherford supply chain. | No hard limit holds Electron far below 200 a year, and no rule caps launches a year: each site's consent or environmental review sets the number, raised in 7 days at Mahia and pending more than 7 years at Kodiak. The licensed ceiling is 128 a year today, 137 once LC-4 flies and 164 if Kodiak's 36 is approved (the FY2025 10-K licenses LC-2 for 8 a year, not 12), Mahia 94% of it. Two window-scoped limits: New Zealand's permitted debris total of 1,000 launches (reached during 2034 at 120 a year) and Mahia's lease (ends 2036-11-30 at the latest). 200 a year takes about 4 pads, 1 to 2 new licensed sites, 4 lines and 2,000 Rutherfords a year; 400 a year, 7 to 8 pads, 3 to 8 sites, 8 lines and 4,000 (the shortest same-pad interval flown, 6.9 days, is about 53 a pad a year). A site costs about $10M to $20M to build and $3M to $10M a year to run, range fees, upkeep and insurance unpublished. The factory built about 17 Electrons in 9M 2026 (22.7 a year) on a line built for 52; the chief executive: more volume is "just duplicating an additional factory lines". No named wall in the supply chain. Confidence high on licences and filings, medium on what scale needs, low on running costs (corrected 2026-12-08, lint 2: the debris total reached during 2034 at 120 a year, M7 now counting the years from 2027) |
| [rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md](rocket_lab/electron/scale/market/04_rideshare_competition_and_demand.md) | Document 04: What Electron is measured against (rideshare by orbit, Falcon 9, rideshare plus a tug, other launchers, Starship) and whether its market lasts (captive capacity, demand). | Red flag, toward the thesis: SpaceX reportedly stopped taking Transporter and Bandwagon bookings past late 2028 (Satnews, Bloomberg Law, Fortune; no SpaceX statement) and is winding Falcon 9 down for commercial customers; Starship has no rideshare service or price. Transporter: $350k for 50 kg plus $7,000/kg (2026), up 40% from $5,000 in 2019, $7,500 reported for 2027; Bandwagon unpublished. Falcon 9 $74M list (about $4,230/kg LEO, $5,690 SSO). Rideshare plus a tug 1.7 to 22 times cheaper than an $8.7M Electron (01's measure) for 50 to 200 kg where a tug reaches, but 500 m/s buys 3.8 degrees and an hour of SSO local time takes 140 to 289 days. Starlink: 89 of 132 Falcon 9 launches (2024), 123 of 165 (2025), 76 of 99 (2026 to Aug 22). Kuiper 111 to 123 launches plus 120 from Blue Origin. launch backlog 117 missions (101 Electron and HASTE); Synspective and iQPS flew 58% of 2026's orbital launches. On one orbit, the earlier analysis's 1.28x of rideshare is 1.78x (1.66x on 2027's price). Later, document 07: 2027's $7,500 on two publishers [FACT]; the freeze on five reports, three fetched, still no SpaceX statement; Bandwagon $6,000 in 2025; the tug list behind "1.7 to 22 times" (Launcher's Orbiter) no longer on sale (S2 § 10 items 2, 3 and 5). Confidence high on 2026 prices and the 2025 share, medium on tugs, 2027 and the freeze (corrected 2026-12-08, lint 1 fixes 6 and 7: the $8.7M basis, the backlog's Electron share; lint 2 fix a12: document 07's later findings) |
| [rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md](rocket_lab/electron/scale/market/07_launch_prices_2029_2035.md) | Document 07: What a small satellite will pay a kilogram to reach SSO and a mid-inclination LEO in 2029 to 2035, by kind of ride; what replaces Transporter and Bandwagon. | No price past 2027 is published anywhere. SpaceX's rideshare to SSO ran $6,000 (2024), $6,500 (2025), $7,000 (2026) and $7,500 (2027, now two publishers); the freeze past 2028 rests on five reports (three fetched) and no SpaceX statement, while one site found its storefront still selling and its user's guide v11 (2026-08-15) with no cutoff. Replacing it: aggregators' chartered rockets (Exolaunch's two Falcon 9s, late 2027 and 2028; SEOPS's Waymaker-1 to SSO and a mid-inclination flight in 2028, Stoke's Nova Block 2 from 2029, five Isar Spectrums 2028 to 2030), prices unpublished, SEOPS saying they will cost more than SpaceX's; no Starship rideshare offer; no Neutron rideshare announced, its manifest near full to the decade's end. The benchmark to SSO: SpaceX $7,000 to $7,500/kg, 2029 to 2035 [UNKNOWN]; a chartered rocket filled, $5,692 (Falcon 9) to $8,235 (Neutron) a kilogram before the aggregator's margin; dedicated launchers flying, $14,286 to $43,500 (Western), Ceres-1 $15,000, SSLV $14,000; rideshare with a tug, $8,000 to $25,000 (a list no longer on sale). To a mid-inclination LEO: Bandwagon $6,000 (2025) to $7,000 (2026, one source); a filled Falcon 9 $4,229/kg, a filled Neutron $5,385/kg. SpaceX's S-1 and prospectus (2026) mention Starship and rideshare but exceed the fetch tool's 10 MB limit: unread. Confidence medium on the anchors, high on the arithmetic. |
| [rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md](rocket_lab/electron/scale/market/09_dedicated_market_after_2028.md) | Document 09: Whether a market for dedicated Electron launches lasts past 2028 (A6), as evidence, not a forecast: the backlog and prices over time, who buys one plane at a time and why, defense responsive launch, the big rockets' captive capacity, the market studies. | No red flag; two sharpenings: commercial dedicated demand is concentrated (Synspective and iQPS flew 58% of 2026's orbital launches and hold about 43 of the backlog's 101 Electron and HASTE launches; Synspective's 20 more run 2028 to 2031), and HASTE, sold whole, becomes about a quarter of 2027's launches, which no price per kilogram measures. The buyers' stated reasons (a plane, a launch period, precise insertion, replenishment) survive a cheap rideshare: Starship flew only Starlink in 2026, and a tug reaches about 3.8 degrees. They pay about 12 times a 2026 rideshare at their 100 kg satellites (about 8 to 15), not document 04 § 7's and S1's "at least about 6" (a floor at 200 kg). The launch backlog rose from $248.3M (2023) to $1,848.3M (2026-09-30, 51.7% of the whole). No new Electron price is published (the CFO: increases "across Electron and HASTE"); HASTE's as signed rose from $9.5M to $14.8M (corrected 2026-12-08: the $266M covers all 18 launches). Falcon 9 flew Starlink on 67.4% (2024), 74.5% (2025) and at least 63.3% (2026) of its launches; half of Neutron for Rocket Lab (Beck, an aim). TacRS: $86M requested for FY2027; the NRO's last Electron mission in 2024. BIS's $471.5M (2025) to $7,053.1M (2035) counts rockets up to 2,200 kg; GMI's 42.2% share fits BIS's base. Confidence medium (corrected 2026-12-08, lint 2 fixes a14 and d6: the multiple's spread, the 6's source) |
| [rocket_lab/electron/scale/synthesis/wave_1_synthesis.md](rocket_lab/electron/scale/synthesis/wave_1_synthesis.md) | S1, the wave 1 synthesis: Wave 1 (documents 01 to 04, M1 to M5): bottom line, enablers, walls A1 to A7, the six conflicts reconciled, the tier arithmetic (M6), the next wave, Revision 1 proposed. | The cost leg holds in order of magnitude (central $3.1M to $3.3M at 100 a year, $2.3M to $3.0M at 200 to 400, after 5 to 10 years); per-kilogram parity with rideshare to SSO does not (about 3 to 4 times at today's margin; parity needs $1.4M); price held, scale turns into margin (61 to 80%); the market leg strengthens (rideshare rising and reported closed past 2028); no hard wall; A5 a soft wall for parity, A1, A6, A7 soft risks, A2 unresolved (superseded by S2, 2026-12-08, lint 2 fix a5: the figures above are the nominal central's, now the conservative reading; the market leg holds rather than strengthens; licences 128, 137 and 164; S2 § 9) |
| [rocket_lab/electron/scale/synthesis/wave_2_synthesis.md](rocket_lab/electron/scale/synthesis/wave_2_synthesis.md) | S2, the wave 2 synthesis: Wave 2 (documents 05 to 09, M7 to M12) read with wave 1 and lint 1: bottom line, enablers, walls A1 to A7, unresolved numbers, the strawman, a converge verdict per assumption, the inputs the investor sets with their ranges, Revision 2 proposed, ten conflicts reconciled ((a) to (j)), the tier arithmetic (M13), 33 items for lint 2. | No red flag. Read in 2026 dollars (the deflated record: about 15% a doubling on a $39M pool, where its two fits meet), a full rocket costs $2.45M to $2.74M a launch at 100 a year and $1.75M to $2.37M at 200 to 400 after 5 to 10 years, 17% to 27% below S1's central; at 400 a year the floor sets the cost ($1.62M to $2.55M across a $1.0M to $2.3M floor). Per kilogram to SSO at today's 43.7% margin: 3.11, 2.67 and 2.22 times 2026 rideshare at 100, 200 and 400 a year after 10 years, never parity (1.46 at the limit), inside the dedicated launchers' range. Full-cost margin on the middle rule: 5.1% today; with the price held 62.5% (100 a year) and 77.6% (400), 43.0% and 53.2% if SG&A grows with revenue; with the margin held 25.2% and 37.2% (corrected 2026-12-08, validation: R3's anchor in 2026 dollars; S2's note at its top lists every moved number, the LEO at 400 a year among them). A6 holds on contracts past 2028, concentrated in two radar operators; no hard wall; no wave 3: the research is ready for the investor's inputs (corrected 2026-12-08, lint 2 fix a13: the confidence line dropped; S2 states none). Its author's confidence, given outside S2: high on the arithmetic, medium on the dollar basis and the market, medium-low on the floor and the pool at scale. |
| [rocket_lab/electron/scale/measurements/electron_launch_series_12_08.py](rocket_lab/electron/scale/measurements/electron_launch_series_12_08.py), its output [electron_launch_series_12_08.txt](rocket_lab/electron/scale/measurements/electron_launch_series_12_08.txt) and its input [electron_launch_series_12_08.csv](rocket_lab/electron/scale/measurements/electron_launch_series_12_08.csv) | M1: Launch Services revenue, cost and launches by period, FY2020 to 9M 2026, per launch and cumulative (document 01). | the per-launch series above, 46 checks, 0 failed; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/wright_law_sensitivity_12_08.py](rocket_lab/electron/scale/measurements/wright_law_sensitivity_12_08.py), its output [wright_law_sensitivity_12_08.txt](rocket_lab/electron/scale/measurements/wright_law_sensitivity_12_08.txt) | M2: The variable-cost factor under Wright's law from about 100 Electrons built, at 100, 200 and 400 a year for 5 and 10 years, learning 5 to 25% a doubling (document 02). | 2.58 to 5.36 doublings; on the earlier analysis's unverified $3.2M, 400 a year for 10 years gives $1.82M at 10%, $1.34M at 15%, $0.97M at 20%; its $0.9M low end follows from none of its own rates; re-run byte-identical (its date line reads 27 Nov 2026, UTC: lint 1 fix 9) |
| [rocket_lab/electron/scale/measurements/earth_rotation_by_latitude_12_08.py](rocket_lab/electron/scale/measurements/earth_rotation_by_latitude_12_08.py), its output [earth_rotation_by_latitude_12_08.txt](rocket_lab/electron/scale/measurements/earth_rotation_by_latitude_12_08.txt) | M3: The Earth's surface speed by latitude, its component along a due-east launch and against a 97.4 degree SSO (document 03). | equator 465.1, Mahia 360.6, Wallops 367.8, Kodiak 250.9, Andøya 166.3 m/s; an SSO launch gives up about 60 m/s from any latitude (465.1 x cos 97.4 degrees), so a pad's latitude barely moves SSO payload; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/electron_learning_fit_12_08.py](rocket_lab/electron/scale/measurements/electron_learning_fit_12_08.py), its output [electron_learning_fit_12_08.txt](rocket_lab/electron/scale/measurements/electron_learning_fit_12_08.txt) | M4: Electron's own learning rate: Rocket Lab's cost per launch fitted as a fixed pool over the year's launches plus a variable cost on Wright's law, at fixed pools of $0M to $40M a year. Reads M1's CSV. | at the $14M to $24M pool document 03 found, 19 to 25% a doubling on FY2022 to FY2025 (R squared 0.96 to 0.97) and 15 to 20% with 9M 2026's flat point; the pool and the rate trade against each other (a $30M pool gives 10 to 14%, $40M about none), so the series alone cannot fix both; the grid's least-squares best is $30M on the full years and the $40M edge, with no learning, with 9M 2026; the segment-cost series from FY2020 is too noisy to read (R squared 0.00 to 0.69 across the pools, the learning negative past $20M; corrected 2026-12-08, lint 1 fix 6). Cumulative counts match M1's checks (58, 79, 97) |
| [rocket_lab/electron/scale/measurements/rideshare_and_alternatives_12_08.py](rocket_lab/electron/scale/measurements/rideshare_and_alternatives_12_08.py), its output [rideshare_and_alternatives_12_08.txt](rocket_lab/electron/scale/measurements/rideshare_and_alternatives_12_08.txt) | M5: Rideshare, Falcon 9 and tug prices per kilogram, shares and the orbit-matched comparison (document 04). | the figures in document 04's row; re-run at $8.7M, document 01's measure (corrected 2026-12-08, lint 1 fix 7: 1.7 to 22 times); its tug list, Launcher's Orbiter, no longer on sale (document 07, "Against the wiki", item 5; corrected 2026-12-08, lint 2 fix a12) |
| [rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.py](rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.py), its output [tier_arithmetic_w1_12_08.txt](rocket_lab/electron/scale/measurements/tier_arithmetic_w1_12_08.txt) | M6: Cost, both prices and price per kilogram (LEO and SSO, beside rideshare) at 24, 100, 200 and 400 a year, after 5 and 10 years at each rate, over four readings of the pool and the learning rate and two floors. | central at 400 a year after 10 years: cost $2.33M, price $4.13M at today's margin, $20,646/kg to SSO (2.95 times $7,000; corrected 2026-12-08, lint 1 fix 6), margin 73% at today's price; best corner $1.46M; 29 checks, 0 failed; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/cadence_requirements_12_08.py](rocket_lab/electron/scale/measurements/cadence_requirements_12_08.py), its output [cadence_requirements_12_08.txt](rocket_lab/electron/scale/measurements/cadence_requirements_12_08.txt) | M7: What 200 and 400 a year need: the licensed ceiling, pad intervals, sites, the debris total, Mahia's fees, lines, engines, composites and a site's cost (document 08). | the ceiling at 128, 137 and 164 a year; about 4 pads, 4 lines and 2,000 Rutherfords a year at 200, 7 to 8 pads, 8 lines and 4,000 at 400; 7 checks, 0 failed; re-run byte-identical (corrected 2026-12-08, lint 2 fix a18 (a): the debris years counted from 2027; output lines 26 to 28 moved; re-run byte-identical) |
| [rocket_lab/electron/scale/measurements/launch_price_benchmark_12_08.py](rocket_lab/electron/scale/measurements/launch_price_benchmark_12_08.py), its output [launch_price_benchmark_12_08.txt](rocket_lab/electron/scale/measurements/launch_price_benchmark_12_08.txt) | M8: The price a kilogram by kind of ride, to SSO and to a mid-inclination LEO, with Electron set against it (document 07). | the ranges in document 07's row; 15 checks, 0 failed; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/learning_slopes_html_12_08.py](rocket_lab/electron/scale/measurements/learning_slopes_html_12_08.py), its output [learning_slopes_html_12_08.txt](rocket_lab/electron/scale/measurements/learning_slopes_html_12_08.txt) | M9: Learning slopes from HTML series (Falcon 9's upper stage, the V-2, JASSM, Hellfire II), nominal and real, and M4's model in 2026 dollars (document 06). Reads M1's CSV. | the slopes in document 06's row; M4's model in 2026 dollars, 20.8% a doubling at a $30M pool and its best pool $40M at 14.3%; 6 checks, 0 failed; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/electron_bottom_up_12_08.py](rocket_lab/electron/scale/measurements/electron_bottom_up_12_08.py), its output [electron_bottom_up_12_08.txt](rocket_lab/electron/scale/measurements/electron_bottom_up_12_08.txt) | M10: Electron's stage masses, its battery (33 to 56 kWh), its materials and the floor readings test (document 06). | materials $27k to $176k a rocket; the readings test as in document 06's row; 4 checks, 0 failed; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/electron_learning_fit_w2_12_08.py](rocket_lab/electron/scale/measurements/electron_learning_fit_w2_12_08.py), its output [electron_learning_fit_w2_12_08.txt](rocket_lab/electron/scale/measurements/electron_learning_fit_w2_12_08.txt) and its input [electron_record_w2_12_08.csv](rocket_lab/electron/scale/measurements/electron_record_w2_12_08.csv) | M11: The fixed pool against the learning rate on every filing point (the quarters Q1 2022 to Q3 2026, the years from 2020, builds as a base), M4 reproduced, and the full-cost margin under each allocation rule (document 05). | the quarters' period-booked pool about $13M a year (95%: $3.5M to $24M); learning does not separate from it (20.5% a doubling at $14M, 10.1% at $30M; 16% to 26% on builds); the full-cost margins in document 05's row; 83 checks, 0 failed; re-run byte-identical. |
| [rocket_lab/electron/scale/measurements/dedicated_market_evidence_12_08.py](rocket_lab/electron/scale/measurements/dedicated_market_evidence_12_08.py), its output [dedicated_market_evidence_12_08.txt](rocket_lab/electron/scale/measurements/dedicated_market_evidence_12_08.txt) | M12: The launch backlog by period and its share, revenue per launch as flown beside prices as signed, the Q3 2026 bookings, dedicated Electron against rideshare at the buyers' stated masses, the big rockets' captive shares, two repeat customers' remaining launches, TacRS's budget and the market studies' scopes (document 09). | the figures in document 09's row; 17 checks, 0 failed; re-run byte-identical. |

### Strategy

| File | What it is | Key takeaway |
|---|---|---|
| [strategy/README.md](strategy/README.md) | Engineer/CFO strategy-loop rules. | Process artifact for the cooperative strategy debate. |
| [strategy/optimized_strategy.md](strategy/optimized_strategy.md) | Historical optimized build strategy. | Converges on a gated, demand-pulled ramp; old conclusion references are historical. |
| [strategy/self_launch_cadence_and_manufacturing_advantage_2026.md](strategy/self_launch_cadence_and_manufacturing_advantage_2026.md) | Self-launch as a supply guarantee (own the rocket, own the cadence), launch fixed-cost amortization, the manufacturing learning curve, and the production-line-vs-ground-megaproject contrast. | Owning the rocket converts cadence from a customer-driven output into a planned input, which enables a production line and amortizes fixed cost; ground data centers are bespoke megaprojects. |

### Synthesis

| File | What it is | Key takeaway |
|---|---|---|
| [synthesis/lint_report.md](synthesis/lint_report.md) | First wiki lint pass. | Historical health snapshot; later work superseded several fixes. |
| [synthesis/lint_report_2.md](synthesis/lint_report_2.md) | Second wiki lint pass. | Historical post-wave-5 health snapshot. |
| [synthesis/preliminary_findings.md](synthesis/preliminary_findings.md) | Wave-1 synthesis. | No physics wall found, but many numbers later changed. |
| [synthesis/wave4_synthesis.md](synthesis/wave4_synthesis.md) | Wave-4 synthesis. | Establishes payback/GPU-obsolescence as the crux; launch-cost framing is historical. |
| [synthesis/wave5_synthesis.md](synthesis/wave5_synthesis.md) | Wave-5 synthesis. | Latest full synthesis: flyability crossover resolves at the favorable generation, conditionally. |
| [synthesis/orbital_lifetime_5v7yr_synthesis.md](synthesis/orbital_lifetime_5v7yr_synthesis.md) | Synthesis of the 5-vs-7-year orbital-lifetime study (4 docs). | The mass/payload cost of longevity is single-digit percent on every lever; 5 years is not free at low SSO (needs ~700 km or propulsion) but 7 years is cheap either way; the real trade is radiation plus mandatory deorbit (fly high) vs continuous station-keeping (stay low); design life is likely revenue-limited (aging silicon), not orbit-limited; the 7-yr natural-life altitude is a band ~720 to 900 km pending a numerical propagation. Exploratory (2026-05-29). |
| [synthesis/comms_baseline_synthesis.md](synthesis/comms_baseline_synthesis.md) | Communications baseline synthesis: markets and the current state of the technologies (comms wave 1). | The neutral base for the comms track: the market is enormous, mobile-dominated, mature, and barely growing; diminishing returns past baseline broadband is the most robust finding; the served space-comms market is ~5-10% of the cited TAM; optical-primary-plus-RF is the settled architecture. No verdict; the founder's DC-vs-comms comparison falls out of the diminishing-returns and TAM findings. |
| [synthesis/comms_framework_synthesis.md](synthesis/comms_framework_synthesis.md) | Communications framework synthesis: lays out the shape of the comms model in the same form as the data-center conclusion, with the wave-4 numbers in their slots; isolated to comms, renders no verdict (comms wave 4). | The comms model is space cost per subscriber (density-aware, rising with user density, the inverse of terrestrial) times 1.5 for ~30% regular margin, compared FORWARD against ground's NEXT-upgrade (6G) cost; the output is not a single ratio (the data-center 1.92x mirror does not exist for comms) but a map: space wins on the forward comparison in the unserved/fringe and premium/sovereign layers and loses in dense served markets. Direct-to-cell is the lead market (by optionality, not current revenue); the forced 6G upgrade users will not pay extra for is the catalyst. A structure, not a populated model; the entrant-specific cost per subscriber stays the open gate. |
| [synthesis/comms_wave1_lint_report.md](synthesis/comms_wave1_lint_report.md) | Communications wave-1 lint pass: read-only QA over the wave-1 ingest docs, baseline synthesis, and thesis Rev 1. | Health snapshot for the comms wave-1 corpus (carrier-financial harmonization, post-Frontier subscriber reconciliation, the GSMA $7.6T GDP-vs-revenue guard); 0 blockers. |
| [synthesis/comms_wave2_lint_report.md](synthesis/comms_wave2_lint_report.md) | Communications wave-2 lint pass: read-only QA over the wave-2 sizing docs and thesis Rev 2. | Health snapshot for the wave-2 dollar sizing (rural/remote fringe, premium/sovereign, consolidated addressable); flags the colliding internal COMM namespaces for lead reconciliation; 0 blockers. |
| [synthesis/comms_wave3_lint_report.md](synthesis/comms_wave3_lint_report.md) | Communications wave-3 lint pass: read-only QA over the wave-3 cost docs and thesis Rev 3. | Health snapshot for the supply-side cost stack, the incumbent marginal-cost floor, and the ground-vs-space ratio; flags the single-lineage replacement-capex and single-source per-GB figures; resolves the $700-850 summary outlier and the gross-pool reconciliation to ~$60-95B. |
| [synthesis/comms_wave4_lint_report.md](synthesis/comms_wave4_lint_report.md) | Communications wave-4 lint pass: read-only QA over the seven wave-4 source docs, the framework synthesis, and thesis Rev 4. | The wave-4 set is strong and well-disciplined (0 blockers, 192 internal links resolved); one material issue, a numeric contradiction on the AST BlueBird Block 2 antenna-array area (corrected to ~223 m2), plus single-source FACT flags to carry into the ledger (D2C ~$5-9/GB single-analyst, AST beam/cell figures, Starlink per-beam throughput). |
| [synthesis/comms_wave5_coverage_spectrum_synthesis.md](synthesis/comms_wave5_coverage_spectrum_synthesis.md) | Communications wave-5 synthesis: the coverage-floor satellite count, the V3 spectrum-incorporation and fold ratio, and the spectrum dollars, assembled for the COVERAGE-FIRST broadband model (comms wave 5). | Coverage is cheap and the cost is in the spectrum, not the count. The US+Europe continuous-coverage FLOOR is ~130-450 satellites (CONUS ~50-150, near-global mid-lat ~290-960), so full coverage is a few-hundred-satellite problem distinct from the ~1,584-30,000 capacity build. A V3 incorporates a fixed ~2 GHz Ku user link and folds ~1x (mass-bound), so spectrum and beams, not user bandwidth or stow, are the differentiators. The spectrum-to-buy line is now sourced: secondary-market mid-band is ~$0.65-1.03/MHz-POP, so ~$32-46B (100 MHz) to ~$65-90B (200 MHz) US+Europe if the model chooses OWNED spectrum, the alternative to the near-zero-capex SCS lease. Sources the coverage-floor count and the spectrum dollars that the .agent comms-model briefs previously asserted chat-only. |
| [synthesis/comms_wave6_dtc_architecture_synthesis.md](synthesis/comms_wave6_dtc_architecture_synthesis.md) | Communications wave-6 synthesis: ties together the direct-to-cell antenna architecture, the gain-placement asymmetry, the Flatellite flat-body aperture, the settled Tier-1 operating point, and the coverage result, around the WIP governing DTC system model (comms wave 6). | The big antenna is on the GROUND for broadband (the customer's dish) and in ORBIT for direct-to-cell (the bare phone supplies nothing), which is the cause underneath the corpus's mass-vs-size launch asymmetry. Aperture is the service ladder, splitting into two tiers (Tier 1 ~4G-grade ~2-50 Mbps at a moderate ~25-50 m2 aperture; Tier 2 ~100+ Mbps broadband-to-phone at ~60+ m2). The Flatellite's flat body is its own ~20-25 m2 aperture (no fold, ~16/Neutron). The settled Tier-1 operating point: low orbit ~450 km, ~30 Mbps to one phone, ~25 MHz owned spectrum, and a flat ~25 m2 array clears the ~25 Mbps single-phone bar on its own. Coverage: one ~53-deg shell at ~450 km, ~100-340 satellites at 95% covers ~95% of global mobile demand (validated vs Iridium 66->78). Biggest open numbers: per-satellite capacity, spectrum lease-vs-own, per-satellite cost. No verdict. Dated pointer (2026-10-12): a flat Flatellite body in a full-height stack is at most 15.4 m2 and no flat 25 m2 body fits Neutron (COMM-711), at 15 a launch today and 16 with the Neutron block upgrade assumed, low confidence (COMM-712, COMM-713); the ~16/Neutron is the layer count of Rocket Lab's illustrative render (COMM-255). |

### Valuation

| File | What it is | Key takeaway |
|---|---|---|
| [valuation/ai_compute_trajectory.md](valuation/ai_compute_trajectory.md) | Compute trajectory research. | FLOPS gains mostly accrue to buyers unless revenue tracks cost. |
| [valuation/projection_2026_2036.md](valuation/projection_2026_2036.md) | Historical fleet projection narrative (cycle 2, 2026-05-20). | Retained as research history with a 2026-09-23 contract note (16 V-rules, a flat 1.5x R band, rebased dials); current generator/output paths are outside `research/`. |
| [valuation/rklb_baseline_financials.md](valuation/rklb_baseline_financials.md) | Reported Rocket Lab financial baseline. | Grounds company revenue, margins, backlog, cash, and profitability in filings. |
| [valuation/rklb_forward_trajectory.md](valuation/rklb_forward_trajectory.md) | Forward Rocket Lab trajectory. | Neutron cadence/cost and market sizing are central uncertainties. |
| [valuation/trajectory_notes.md](valuation/trajectory_notes.md) | Trajectory scratchpad. | Working notes, not a finished sourced memo. |

---

## Glossary

**Research corpus**: the evidence base under `research/`: source research,
synthesis, lint passes, debate, strategy, peer review, and thesis history.

**Source index**: the claim-level ledger that records whether hard numbers are
certified facts, sourced estimates, derived estimates, external projections,
project extrapolations, scenarios, placeholders, or stale history.

**Static conclusion**: the reviewed human-readable conclusion for the promoted
defaults. It does not live in `research/`; the default data-center conclusion
lives under `data_center/`.

**Model JSON**: machine-readable model output. It is generated/promoted outside
`research/`, with the default data-center model under `data_center/models/`.

**Node**: the project product unit: one orbital spacecraft carrying GPU
packages plus bus, power, thermal, and comms. Older research sometimes says
"rack" when it means the product unit; that is historical terminology.

**Rack**: NVIDIA hardware terminology: a cabinet-scale compute product such as
NVL72. Use "rack" for NVIDIA hardware, not for the project product.

**Package**: the NVIDIA GPU package as sold and modelled, even when it carries
multiple compute dies.

**R band**: the model's price band: revenue is R times a yearly cost, the
ground's in the default and the node's own in the feasibility case, with low,
central, and high trajectories.

**Neutron**: Rocket Lab's reusable medium-lift rocket; the assumed launcher for
the data-center node.

**Electron**: Rocket Lab's operational small-lift rocket; context only for the
data-center thesis, and the subject of the Electron study
([rocket_lab/electron/scale/README.md](rocket_lab/electron/scale/README.md)).

**SSO**: Sun-synchronous orbit. Dawn-dusk SSO is the enabling orbit because it
reduces eclipse and battery burden.

**Ballistic coefficient (BC):** mass per unit drag area (kg/m2) of a spacecraft.
A low BC means high drag relative to mass, so the node decays faster; the large
deployed area of a data-center node gives an unusually low BC and a short natural
orbital lifetime at low altitude.

**Single-event upset (SEU):** a transient bit-level error caused by an energetic
particle striking electronics (GPU/HBM logic or memory). The SEU rate rises with
altitude and is largely un-shieldable, which makes it a binding cost of flying
higher rather than a mass problem.

**Hot-loop radiator**: a thermal architecture that runs coolant/radiator
surfaces hotter so the radiator can reject more heat per square meter.

**Optical comms / laser comms**: free-space optical links used for high-rate
space-to-space or space-to-ground communication.

**RF sliver**: a limited radio-frequency service path kept as backup or a
focused B2B channel, not the main data-center product.

**Inference**: serving a trained model. This is the compute workload the
project targets.

**Training**: building a model. It is far more communication-intensive and is
not the initial workload.

**Build-to-learn**: the staged approach where early nodes prove the hard
subsystems and market premium before a scaled buildout.

**MVNO (Mobile Virtual Network Operator):** a brand that sells mobile service
to end users on rented wholesale capacity from a facilities-based carrier rather
than owning a radio network. The cable MVNOs (Xfinity Mobile, Spectrum Mobile)
prove a non-carrier can build tens of millions of lines on rented capacity, the
same wholesale logic behind carrier-hosted satellite direct-to-cell.

**ARPU (average revenue per user):** monthly revenue per subscriber line. The
comms base treats it as a falling benchmark (cable broadband ARPU ~$74 and
declining), not a static one. Distinct from ARPA (average revenue per account),
which spans multiple lines and runs roughly 3x ARPU.

**FWA (fixed wireless access):** home broadband delivered over a 5G radio link
from a cell site to a rooftop/window receiver, no per-home trenching. The
capex-light terrestrial option (~$300-800/subscriber) that is taking the majority
of US broadband net adds at "good-enough" speed.

**Direct-to-cell (D2D, direct-to-device):** letting an ordinary unmodified
smartphone connect to a satellite when no terrestrial tower is in range, via a
carrier wholesale/hosting arrangement (AST with AT&T/Verizon; Starlink with
T-Mobile). Large user counts but thin per-user revenue so far.

**Mid-band:** the 1-6 GHz spectrum tier (including C-band) that balances speed
and reach and penetrates walls, making it the contested "sweet spot" and the most
expensive cellular spectrum. Low-band (<1 GHz) buys reach and connection count;
mmWave (24 GHz+) buys peak speed but little coverage.

**Free-space optical (FSO):** a modulated laser beam (typically 1550 nm) sent
through open air between line-of-sight terminals, the same physics as a fiber link
with the glass removed. Used both space-to-ground and ground-to-ground; broken
(not degraded) by cloud/fog, so it needs site diversity or an RF backup path.

**Cited TAM vs served-addressable market:** the two non-comparable space-comms
market figures. A cited (total-market) TAM is population times spend (hundreds of
billions to trillions); the served-addressable (bottoms-up) market is the slice an
operator can realistically win after physics and competition (single-digit to
low-hundreds of billions). The comms base default prior is a ~90% haircut: the
served market is roughly 5-10% of the cited total.

**Diminishing returns past baseline broadband:** the comms base's most robust
finding. Willingness-to-pay for speed is sharply concave (about $2.34/Mbps at 4-10
Mbps collapsing to about $0.02/Mbps from 100 to 1,000 Mbps), so the value curve
rewards reach and reliability, not raw bandwidth past a low-hundreds-of-Mbps
threshold. It is the founder's contrast to data centers, where demand outruns
supply and capacity expansion is rewarded.

**Capex intensity:** network capex as a percent of service revenue, the most
portable metric for comparing a terrestrial network to an alternative. Mobile runs
~14-19% of service revenue and is declining; AI data-center capex is a multiple of
current revenue, which is why the ratio is the axis the comms-vs-DC comparison uses.

**Coverage gap vs usage gap:** the comms wave-2 distinction that decides what is
space-addressable revenue. The coverage gap (~300M people, ~4%) is the genuinely
unserved population with no terrestrial network in range; a satellite uniquely
serves it, so it is space-addressable supply. The usage gap (~3.1B people) is
people a network already covers but who do not buy service, an affordability and
device problem a satellite does not fix; it is NOT space-addressable revenue, only
headcount. The cited "billions of unconnected" TAMs are mostly the usage gap, which
is why the honest addressable number lands two orders of magnitude below the
headline.

**Premium/sovereign niche:** the scoped, higher-margin space-comms opportunity
(government/defense satcom, maritime and aero, critical-infrastructure, finance/
low-latency, orbital-DC backhaul) that sells on sovereignty, security posture,
dedicated capacity, resilience, and latency rather than bandwidth or price. Comms
wave 2 sizes it at a ~$60-95B/yr gross pool (lead-reconciled down from ~$75-95B as
the components roll up nearer the low end), of which only ~$8-30B/yr is OPEN to a
new commercial-services entrant; the rest is closed prime/consortium programs (IRIS2,
SDA/SDN, GOVSATCOM) that are demand proof, not contestable revenue. It trades
addressable size (far smaller than the mass market) for margin and durability.

**Marginal cost / defend floor:** the cash cost an entrenched incumbent actually
avoids by losing one already-connected subscriber, and therefore the lowest price it
will rationally cut to in order to defend that customer. Because the plant is sunk,
this floor is far below both the incumbent's all-in cost and its list price: comms
wave 3 puts it at ~10-20% of ARPU (~$7-15/sub/month, ~$84-180/sub/yr) for fixed
broadband and ~$0.50-1.50/GB for mobile. The distinction that matters: a space
entrant cheaper than the incumbent's all-in or list price has won nothing in a served
market, because the incumbent will price down to this defend floor (soaking the cut
out of ~30-40 points of EBITDA headroom) and the entrant must beat the floor, not the
sticker. In the unserved fringe there is no sunk plant, so there is no defend floor,
which is why the space-addressable dollars concentrate there.

**Two-flavor cost ratio:** the comms-track finding that the ground-vs-space cost to
deliver has not one ratio but two, pointing in opposite directions, split entirely by
whether the ground plant already exists at that location. Flavor (a), space vs a
fresh ground build (the unserved comparison, the true mirror of the data-center
track's 1.92x), has space CHEAPER by ~1.3-3.2x in ordinary rural areas and tens-fold
in the remote tail. Flavor (b), space vs the incumbent's marginal/defend cost (the
served comparison the data-center track never faces), has space COSTLIER by ~3-8x.
The asymmetry is the headline: space wins on cost where there is no sunk-plant floor
(the unserved/remote fringe and the premium/sovereign layer) and loses where there is
one (dense served markets), which is exactly the map the demand-side addressable
sizing independently found.

**Coverage floor (continuous-coverage floor):** the comms wave-5 term for the
MINIMUM LEO satellite count that gives a target area continuous (24/7) single
coverage, BEFORE capacity matters. A single LEO satellite covers a ~1,300-1,900 km
circle and is overhead only ~2-8 minutes per pass, so continuity is bought with a
string of satellites per orbital plane and enough planes to tile the target's
longitude span (the streets-of-coverage construction). The floor is a few hundred
satellites for the US-plus-Europe target (~130-450, with CONUS ~50-150 and a
near-global mid-latitude band ~290-960), validated against Iridium's real 66. It is
altitude- and elevation-driven: dropping 550 to 350 km or raising the mask 10 to 25
degrees each roughly doubles-to-triples it. The load-bearing point for the model: full
coverage is CHEAP (a few-hundred-satellite problem), distinct from the
~1,584-to-30,000-satellite CAPACITY build, so what a satellite buys past the floor is
capacity (Shannon times beams), not coverage.

**Bandwidth-to-capacity link (user spectrum is not the differentiator):** the comms
wave-5 finding that a Starlink generation's capacity leap is NOT a user-bandwidth
story. The broadband user link is fixed and modest (~2 GHz Ku down, ~500 MHz Ku up,
identical V1/V2/V3); a V3 reaches ~1 Tbps by reusing that SAME ~2 GHz across dozens of
fully-digital beams at ~4-4.5 bits/Hz with high spatial reuse, fed by a wide Ka plus
E-band (10 GHz) backhaul pipe. So capacity equals user-pool times spectral efficiency
times spatial reuse times satellite count, and the differentiators are beams,
backhaul, and sat-count, not the user band. The whole system incorporates >20 GHz of
licensed RF (Ka+E+V) plus license-free optical inter-satellite links.

**Fold ratio (deployed-to-stowed):** the comms wave-5 mechanical measure of how much
a satellite's aperture collapses to fit a fairing. A Starlink V3 broadband aperture
barely folds (fold ratio ~1x: the RF aperture is the flat satellite body and the
~60 m span is solar-wing-dominated), so V3 is MASS-bound and fairing-agnostic. A
direct-to-cell array folds many times (AST BlueBird Block 2 ~223 m2 is ~220-265
modular ~0.84 m2 tiles folding phone-booth-to-studio-apartment), so it is SIZE-bound
and the fold geometry is what fills the fairing. The general rule: a solar membrane
stows to ~0.01% of deployed volume but a populated RF phased array packs only to
~34-48%, so a handset-closing aperture cannot fold like a solar wing. This is the
mechanical root of the V3-versus-direct-to-cell launch-fit asymmetry.

**Spectrum-to-buy (the owned-spectrum dollar line):** the comms wave-5 term for the
secondary-market cost of acquiring cellular spectrum OUTRIGHT, the priced alternative
to the near-zero-capex SCS lease. Mid-band trades at ~$0.65-1.03/MHz-POP (no entrant
discount versus primary auctions), so a US-plus-Europe footprint costs ~$32-46B for a
~100 MHz competitive floor and ~$65-90B for a ~200 MHz incumbent-match, spectrum-only.
Whether this line enters the model depends on the access mechanism: under the SCS
lease it is a near-zero wash, but if the model chooses owned spectrum (the SpaceX-
EchoStar ~$17B/~65 MHz path) it becomes a real, sourced capital line on the order of
tens of billions.

**Interference trim:** the saturation curve's reduction of the phone class's capacity
for the aggregate co-channel interference from every satellite in view, priced on
sampled served cells at each fleet and reported at three far-sidelobe floors of the
satellite's array: -0.4 dBi, the conservative edge (COMM-715), and -2 and -8 dBi, the
calibrated-array band (COMM-716), with each beam weighted by the scan roll-off
(COMM-717; `direct_communication/iridium_saturation_module.md`, 1.2 to 1.4). The
directional classes get none: each terminal's own pattern suppresses the far-sidelobe
leak (the curve's stated limits, `limits` in
[`communications/models/iridium/saturation_curve.json`](../communications/models/iridium/saturation_curve.json)).

**Realistic-array band:** the saturation curve's three points for the ground area each
beam takes, the design's F9: the uniform beam with footprints touching (central, the
upper bound on the beams in use); the taper point, a tapered illumination's wider beam
(1.0934 lambda / D, the footprint x 1.52; COMM-720); and the taper with wider
co-channel spacing (area x 1.5, x 2.3 in all; COMM-721). The promoted curve carries the
two non-central points as band points (`taper` and `taper_and_spacing`).

**Reference panel and panel factor:** the reference panel is the 25 m^2 panel the
saturation curve is computed at (and the per-satellite capacity chain's calibration
anchor); the panel factor scales the curve linearly to the scenario's panel, its area
over the reference: 15.4 / 25 = 0.616 at the validated Flatellite body (COMM-711; ADR
005). The reference is a computation basis, not a satellite: no flat 25 m^2 body fits
Neutron (`rocket_lab/flatellite_panel_and_stack.md`, Section 2).

**Stack pitch:** the stowed thickness one flat satellite takes in a stack along the
rocket's axis, so a stack holds its usable height over the pitch. Unpublished for
Flatellite: 0.3949 m if the 16 layers of Rocket Lab's fairing render fill the 6.3187 m
cylinder (calculation C's convention), 0.243 m if the 26 layers of the 2023 stack
artwork fill it, and 0.43 to 0.49 m if the render is scaled to its own drawn fairing width
(COMM-712, COMM-713).

**Rod-held base:** a flat stack that starts at the fairing's interface plane on a base
plate held by rods, as Starlink's stacks are held by tension rods on Falcon 9, so no
adapter height is spent (0 m, an ESTIMATE by analogy; Rocket Lab has published no
Neutron flat-stack dispenser). It is the base behind COMM-713's 16 a launch; a
Lightband adapter (0.0533 m) gives 15 and an ESPA ring (0.61 m) 14.

The Electron study's words (Electron At Scale, above). Its documents cite each
other by number: 01 to 09, the syntheses S1 and S2 and the measurements M1 to
M12, all under `rocket_lab/electron/scale/`, and the tier arithmetic M13 and the
tables script M14, in the repository's `electron/measurements/`; "the earlier
analysis" is the investor's own, before the study.

**Amortization**: a fixed cost spread over the units that use it; here, the
year's fixed pool divided by the year's launches.

**Fixed pool**: the costs that do not grow with each launch (pads, range,
factory, standing crews), paid by the year.

**Wright's law**: unit cost falls by a constant share each time the cumulative
number of units built doubles.

**Progress ratio, learning rate**: the cost after a doubling over the cost
before (0.85), and its complement, the share saved per doubling (15%).

**The floor (Electron's cost)**: the cost below which a launch cannot go:
materials, testing, and the reliability an orbital rocket must carry. Three
layers (document 02): the raw-commodity floor (materials alone; $27,000 to
$176,000 a rocket, document 06), the hardware floor (the rocket as built at
volume: materials, bought parts, labor, acceptance test) and the all-in floor
(hardware plus per-launch operations and the fixed pool's share; the thesis's
A2).

**Fixed-cost absorption**: Rocket Lab's own term for spreading the launch
program's fixed costs over more launches: amortization.

**Unit curve, cumulative-average curve**: a learning curve as the cost of the
Nth unit, or as the average over all N; a cost per launch follows the unit
curve.

**Total unit cost, labor hours**: what a learning rate measures: the whole unit,
or touch labor alone, which learns faster.

**Rate effect, organizational forgetting**: cost falling with the yearly
production rate, apart from Wright's cumulative learning; experience that fades
with time or a production gap.

**Unit flyaway cost**: one aircraft as delivered, without support or
development; the fighter study's measure.

**Acceptance test**: the firing every flight Rutherford passes (200 seconds with
restarts). **Rosie the Robot**: Rocket Lab's robotic cell that machines an
Electron's composite parts in about 12 hours.

**BVP**: Bessemer Venture Partners, whose 2014 memo made the case for investing
in Rocket Lab.

**JASSM-ER, FAMM, Barracuda-500, ETV**: Lockheed Martin's cruise missile (about
1,200 kg, hundreds a year); the Air Force's Family of Affordable Mass Munitions
(low-cost cruise missiles by the thousand from FY2027); Anduril's entry (about
200 kg); the Enterprise Test Vehicle effort ($150,000 a round as its bulk
target).

**Tier 1, 2, 3 (the earlier Electron analysis)**: the earlier analysis's launch
rates (about 24, 100, and 200 to 400 launches a year).

**The measures' margin**: (revenue per launch less cost per launch) over revenue
per launch on Rocket Lab's measures, 43.7% in 9M 2026; it leaves out R&D and
SG&A, so it is not the charter's margin (Rocket Lab's reported segment gross
profit, 41.0%, is quoted under that name).

**Full-cost margin**: the charter's margin: revenue less the full cost, R&D and
SG&A included; for Electron it needs a share of operating costs no filing
allocates (the investor's to set).

**The frontier**: the learning rate Electron's record reads at each fixed pool,
the pool and the rate trading against each other (M4's method; M13 § 2.2).

**The four readings (pairs)**: the splits of today's $4.9M on M4's frontier,
each a fixed pool inside cost of revenue and a learning rate: $14M and 20%, $24M
and 15%, $30M and 10% (S1's central, now the nominal central), $40M and 5%.

**The analogue pairs, the deflated central, the nominal central**: on the record
deflated to 2026 dollars, the frontier's pools at the analogues' rates: $45M and
10%, $39M and 15% (the deflated central, S2's) and $32M and 20%, beside the
record's fast end, $14M and 27.2%; the nominal central is S1's $30M and 10%, the
conservative reading (M13 § 2.5; S2 § 9 (a)).

**The reference floor, the at-scale pool, the knee**: the tier arithmetic's
middle settings: a $1.5M floor under the variable cost (reading 1's middle), a
$100M a year pool at 200 to 400 a year ($60M to $150M), and 52 a year, where
today's factory and pads stop and the pool starts to grow.

**The best corner (S1's, on the nominal pairs)**: every input at its favorable
end at once ($14M and 20%, a $1.0M floor, a $60M pool): $1.46M a launch at 400 a
year after 10 years.

**The best-case route**: S2's: 400 a year from 2027 for ten years at the
analogues' top (20% on $32M), a $1.0M floor and a $60M pool: $1.23M a launch
(M13 § 8).

**Reading 1, reading 2**: the floor's two analogue readings of Electron's
hardware at hundreds a year, $1.0M to $2.0M (missiles, Falcon 9's booster) and
$2.3M to $3.3M (Falcon 9's upper stage; to $4.0M only on the unverified $12M);
points at their own volumes (S1 § 8 (a)).

**Parity (Electron against rideshare)**: Electron's price per kilogram equal to
rideshare's to the same orbit (200 kg to a 500 km SSO against Transporter): a
$1.40M price at 2026's $7,000/kg.

**The price Electron is set against**: SpaceX's rideshare to SSO at its last
published price (the thesis's "where Falcon is right now"), or, past 2028, an
aggregator's seat, a dedicated small launcher or what dedicated buyers pay;
which one is the investor's (S2 § 7, input 7).

**Allocation rule (R1 to R5), pre-Neutron R&D anchor**: how a share of Rocket
Lab's operating costs is charged to Electron: by revenue or by cost of revenue,
with R&D in, out, or at the pre-Neutron level (Rocket Lab's whole R&D in FY2020,
$19.1M in 2020 dollars, $24.6M in 2026 dollars) (document 05).

**The middle rule (R3)**: the allocation rule charging Electron its revenue
share of SG&A plus the pre-Neutron R&D, $24.6M a year in 2026 dollars; the
middle of the five rules today (5.1% on the measures; 7.7% on its anchor in 2020
dollars, document 05's tables' basis; corrected 2026-12-08, validation).

**No-leverage variant**: SG&A charged at its current share of revenue at every
cadence, in place of held dollars.

**Margin held, price held**: the two pricing settings at scale: today's 43.7%
margin on the measures kept (the price falls with cost), or today's $8.7M price
kept (the margin rises).

**Period-booked pool, absorbed overhead, build basis**: the part of the fixed
pool booked to a quarter whatever its launches; fixed factory overhead loaded
into each vehicle at the build rate and costed when it launches; absorption
spread over vehicles built in place of launches.

**Profile interval, within-year estimate**: the pools whose fit lies within a
chi-squared margin of the best (about a 95% range); the pool from launches'
swings inside each year.

**Target margins (Rocket Lab's), the nut**: 45 to 50 points of gross margin,
which Rocket Lab ties to about 24 launches a year; the CFO's "covers the nut"
names that volume, not a business's fixed costs a year (document 05, § 1.2; S2 §
9 (b)).

**ASC 280, ASU 2023-07, BOM**: the US segment reporting rules and their 2023
update (Rocket Lab's segment notes give revenue, cost of revenue and gross
profit only); a bill of materials.

**Form 425, 424B3, Vector Acquisition Corporation**: the SEC forms for merger
communications and a final prospectus (here, the 2021 merger's); the
special-purpose company that merged with Rocket Lab in August 2021.

**Nominal, real (2026 dollars), CPI-U**: dollars of their own year, or deflated
to 2026 by the US consumer price index for all urban consumers.

**Rate slope, rate doubling**: the cost change when the annual production rate
doubles, apart from cumulative learning.

**Gross weapon system unit cost, production lot**: a budget line's total over
its quantity, support and production engineering included (above flyaway cost);
one year's contracted batch of a missile.

**MYP, EOQ, CAPE**: multiyear procurement; economic order quantity (buying parts
in batches); the Pentagon's Cost Assessment and Program Evaluation office.

**EELV, ELC, ELS**: the Evolved Expendable Launch Vehicle program; its Launch
Capability contract (the fixed costs); its Launch Services contract (the
hardware).

**TRANSCOST-type model**: a launch-vehicle cost model from mass, learning
factors and man-years; its learning factor is a convention, not a measurement.

**Hellfire II; V-2, Mittelwerk**: a US Army air-to-ground missile built by the
thousand; Germany's liquid-fuelled ballistic missile of 1944 to 1945, and the
underground factory that built most of them.

**HVB, battery hot swap**: Electron's lithium polymer pump battery packs (the
second stage flies three and drops two when spent); the switch to the last pack,
near T+6:24 to 6:35.

**MECO, SES, SECO**: main engine cut-off (the first stage), second engine start,
second engine cut-off.

**C-rate**: a battery's discharge power over its energy (1C empties it in an
hour); Electron's first stage runs about 15C to 37C.

**Rutherford**: Electron's 3D-printed engine, driven by electric pumps; nine on
the first stage, one on the second.

**Kick stage, Curie**: Electron's optional third stage and its engine, for
precise orbit placement.

**HASTE**: Electron flown suborbitally, for hypersonic tests.

**LC-1, LC-2, LC-3, LC-4**: Rocket Lab's launch complexes: Mahia (New Zealand;
Electron, pads A and B), Wallops (Virginia; Electron), Wallops (Neutron), Kodiak
(Alaska; Electron and HASTE, two pads, being built).

**PSCA**: the Pacific Spaceport Complex - Alaska on Kodiak Island, owned by the
Alaska Aerospace Corporation (AAC).

**GHOST**: Global Hypersonic and Orbital Spaceport Technology, Rocket Lab's
launch site packed in shipping containers.

**Wallops, MARS, Virginia Space**: NASA's Wallops Flight Facility; the
Mid-Atlantic Regional Spaceport on it; the state body that runs it. WISE EA:
NASA's Wallops Island Southern Expansion assessment (18 to 52 launches a year
proposed; not issued as of December 2026, document 08).

**Launch allowance**: the most launches a year a site's licence, consent or
environmental approval permits.

**Andøya, SaxaVord, Esrange**: high-latitude small-launch sites in Norway,
Shetland and Sweden.

**Pad recycle time, notice to launch**: the shortest time a pad allows between
two launches (unpublished); a customer's order to fly (VICTUS HAZE's record was
measured from it).

**Standing crew, campaign crew**: staff kept at a site all year; staff added for
one launch.

**Range control**: the safety and tracking a launch range provides; Rocket Lab
runs its own at LC-1.

**Resource consent, RMA**: a New Zealand council's permission for a land use,
under the Resource Management Act; Mahia's (2015) carries the 120 launches a
year.

**OSHAA**: New Zealand's Outer Space and High-altitude Activities Act 2017, with
its launch licence (a vehicle), facility licence (a site) and payload permit
(each payload).

**The EEZ debris rule, marine consent**: New Zealand's permitted-activity rule
letting launches drop debris in its exclusive economic zone, now 1,000 launches
in all (the debris total); past it, a fully notified marine consent for each
launch.

**The pads setting, window-scoped**: the investor's "We will put the pads where
they need to be": the setting that carries each limit found (licences, the
debris total, Mahia's lease, lines) as a limit for a window, never a property of
the system (S2 § 7, input 8).

**The bilateral treaty**: the US and New Zealand technology safeguards agreement
that lets US launch technology fly from LC-1.

**Part 450, vehicle operator licence**: the FAA's launch and reentry licensing
rule (14 CFR Part 450) and the licence it grants.

**NEPA; EA, EIS, PEIS, FONSI**: the US environmental law the FAA and NASA follow
before licensing or expanding, and its documents: an environmental assessment,
an environmental impact statement (a programmatic one covers a whole site), a
finding of no significant impact; smaller actions take a written re-evaluation
or a categorical exclusion.

**Maximum probable loss (MPL)**: the FAA's estimate of the third-party loss a
licensee must insure against, set licence by licence.

**VCSFA, Launch Support Fee**: the Virginia Commercial Space Flight Authority
(Virginia Space) and its per-mission fee for LC-2's range and support.

**Tawapata South, Onenui Station, launch fee, option land**: the Māori
incorporation that leases Mahia's site to Rocket Lab, and its station; the
lease's per-lift-off fee; land the lease lets Rocket Lab take later.

**Same-pad interval**: the time between two launches from one pad (the shortest
flown, 6 d 21 h 17 min).

**A line (factory)**: one Electron production line, built for 52 a year (an
Electron a week).

**DMLS, laser powder bed fusion; EOS, Nikon SLM Solutions, Renishaw; Carpenter
Technology**: the metal printing that makes Rutherford's chamber, injectors,
pumps and valves; the printers' makers; the powder supplier.

**Maramarua (Kopako Industrial Reserve)**: Rocket Lab's engine and stage test
site in New Zealand.

**RFA, RFA One**: Rocket Factory Augsburg and its small rocket, to fly from
SaxaVord.

**Waymaker, Darkstar**: SEOPS's rideshare programs on rockets it charters (to
LEO and SSO; to GTO). **Exo-1, Exo-2**: Exolaunch's two chartered Falcon 9
rideshare missions. **Starfall**: a return-to-Earth microgravity service, whose
whole-bay Starship mission with Exolaunch is set for 2029.

**Nova Block 2**: Stoke Space's fully reusable medium rocket, designed for 15 t
to LEO, expected from 2029.

**Portal Space Systems, Maverick Space Systems, RIDE**: a US spacecraft maker
that bought a whole Falcon 9 for 2028; the integrator reselling its spare
volume; a French mission-management firm holding 1,000 kg on Waymaker-1.

**Rideshare Payload User's Guide**: SpaceX's technical guide for rideshare
payloads (v11, 2026-08-15).

**S-1, 424B4, EDGAR full-text search**: an SEC registration statement; a final
prospectus; the SEC's search over filings' text.

**VADR**: NASA's Venture-class Acquisition of Dedicated and Rideshare launch
contract. **NewSpace Index**: Erik Kulu's online database of small launchers and
constellations.

**Kinetica-1 (Lijian-1), Zhuque-2E, Vega E, SSMS**: CAS Space's small rocket;
LandSpace's enhanced Zhuque-2; Avio's next Vega; Vega's Small Spacecraft Mission
Service, its rideshare dispenser.

**Full rocket, lone satellite, the rocket alone; break-even mass**: a rocket's
price over its full payload; one satellite paying the whole price; a chartered
rocket's price over the mass sold, before an aggregator's margin; the mass an
aggregator must sell to match a price a kilogram.

**LEO**: low Earth orbit; a sun-synchronous orbit (SSO) is a near-polar LEO
(about 97 to 98 degrees) whose plane keeps the same angle to the Sun.

**Dogleg, direct launch, launch azimuth**: a turn in a rocket's climb, so it
avoids flying over land, which costs payload; a launch straight into the target
plane; the compass heading a rocket flies at launch.

**The swing, insertion gap, exchange ratio**: the Earth's spin a due-east launch
gains less what an SSO launch gives up; the extra speed SSO needs at insertion;
kilograms of payload per metre a second.

**Hohmann transfer**: the two-burn move between two circular orbits.

**Transporter, Bandwagon, Twilight**: SpaceX's rideshare series on Falcon 9: to
SSO; to a mid-inclination LEO (about 45 degrees); to dawn-dusk orbits (from
January 2026). **The block**: rideshare's minimum purchase, the first 50 kg
($350,000 in 2026). **Rideshare Plate**: SpaceX's flat dispenser (2022).

**Aggregator, integrator, wholesale rideshare**: firms that buy rideshare slots
or whole rockets and resell them (Exolaunch, SEOPS); SpaceX selling rideshare
capacity to them instead of running the missions (reported November 2026).
**Capabilities and Services**: SpaceX's price sheet.

**The freeze**: SpaceX's reported stop to Transporter and Bandwagon bookings
past late 2028: five reports, no SpaceX statement (document 07, § 1.2).

**ION, Mira, Helios, Orbiter, Spacevan, Vigoride**: orbital transfer vehicles of
D-Orbit, Impulse Space (and its high-energy kick stage), Launcher (part of Vast
since 2023), Exotrail and Momentus.

**Delta-v, RAAN, LTAN, J2 drift**: the change in velocity a manoeuvre needs; an
orbit plane's right ascension of the ascending node; for an SSO, the local time
it crosses the equator northbound (one hour is 15 degrees of RAAN); the slow
turning of a plane by Earth's oblateness, which a tug uses to shift a plane in
months instead of by a burn.

**Starlink V3, Starshield, Amazon Leo**: SpaceX's third-generation Starlink,
flat-packed for Starship; SpaceX's government satellite platform; the new name
of Amazon's Project Kuiper.

**New Glenn, Vulcan, Ariane 6, Atlas V**: the heavy and medium rockets of Blue
Origin, ULA, Arianespace and ULA.

**Victus Haze, Victus SALO, TacRS**: US Space Force tactically responsive space
missions and the program behind them.

**Space tug, orbital transfer vehicle**: a carrier that takes satellites from a
rideshare's drop-off to their own orbits.

**Launch Services, cost of revenue**: Rocket Lab's launch segment, and what it
reports as the cost of the launches it sold: materials, labor, overhead,
freight, depreciation and revenue-related stock pay; R&D and SG&A sit outside.

**Revenue per launch, cost per launch (Rocket Lab's measures)**: the average
contract price of the period's launches, however booked; the actual cost of the
vehicles flown plus all the period's costs, however booked (the MD&A's).

**Launch missions completed**: Rocket Lab's count, HASTE included; the one that
ties to Launch Services revenue.

**Point-in-time, over-time recognition**: revenue booked at the launch (orbital
Electron) or as the work is done (HASTE).

**Other launch revenue**: Launch Services revenue that is not a launch (studies,
contract terminations).

**Segment note, MD&A, R page, CODM**: the filing note with each segment's
revenue, cost and gross profit; Management's Discussion and Analysis, which
carries the per-launch measures; the SEC's rendering of one table of a filing;
the chief operating decision maker, whose review defines the segments.

**Non-GAAP gross profit (Rocket Lab's)**: gross profit with stock pay,
acquired-intangible amortization and one-off items added back.

**Launch site assets**: Rocket Lab's balance-sheet class for its launch sites,
$26.9M gross at 2026-09-30.

**Backlog (Rocket Lab's)**: the contracted value of work not yet done,
unexercised options excluded.

**Synspective**: a Japanese radar-satellite operator, a repeat Electron
customer: 20 more launches signed 2026-09-30 for 2028 to 2031, 47 in all.

**Launch backlog**: the launch services part of Rocket Lab's backlog, in dollars
(Electron, HASTE and Neutron), and in missions as the call counts it.

**Revenue per launch as flown, price as signed**: Rocket Lab's measure,
averaging the launches flown in a period at prices signed earlier; a price a
launch from a contract's value over its launches, at signing.

**iQPS, BlackSky**: a Japanese radar-satellite operator (36 satellites, three in
each of 12 orbits), on Electron alone since 2025; an imaging-satellite operator,
17 Electron launches since 2019.

**StriX, QPS-SAR, Gen-3**: Synspective's and iQPS's radar satellites (about 100
kg); BlackSky's third-generation imaging satellite.

**Victus Nox, Sol, Surgo, Diem**: the Space Force's other TacRS demonstrations,
beside Victus Haze and SALO (above).

**Reconciliation funding**: money added by a budget reconciliation law, here
most of TacRS's FY2026 total.

**RSLP**: Space Systems Command's Rocket Systems Launch Program, which awarded
the $266M suborbital contract.

**MACH-TB**: the Multi-Service Advanced Capability Hypersonic Test Bed, the
defense program behind most HASTE flights (Leidos, Kratos).

**RASR**: the NRO's Rapid Acquisition of a Small Rocket, its model for buying
Electron launches.

**NROL, USSF missions**: the NRO's and the Space Force's numbered launches;
Starshield satellites fly on them.

**DIU, Hypersonix, DART AE, Dynetics, Leidos, Kratos**: the Defense Innovation
Unit; an Australian hypersonics firm and its scramjet vehicle; three defense
contractors flying or buying HASTE.

**Drifting orbit**: a mid-inclination plane (35 to 45 degrees here) whose
orientation turns over time, unlike an SSO's.

**Pioneer, Puma, Jackal**: Rocket Lab's spacecraft and True Anomaly's, the two
Victus Haze vehicles.

**RAISE-4, Epsilon-S**: JAXA's technology demonstration satellite; JAXA's small
solid rocket, whose second-stage motor problems moved RAISE-4 to Electron.

**Celeste, NeonSat, Aspera, LOXSAT**: ESA's navigation pathfinders; KAIST's
Earth observation satellites; a NASA astrophysics smallsat; Eta Space's
cryogenic fluid demonstration.

**BIS Research, GMI, Market Intelo, GII**: market research firms; GII resells
BIS's report and lists its summary.

**Project Suncatcher, EnduroSat, Superbird-9, FLEX**: Google's planned orbital
computing mission on New Glenn; a small-satellite maker with New Glenn launches;
SKY Perfect JSAT's satellite on Starship; a lunar rover with customer payloads.
