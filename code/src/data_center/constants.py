"""Module-level Final[T] named constants.

Every constant carries a docstring with:
- Source class: SOURCED_FACT / ESTIMATE / EXTRAPOLATION / SOURCED_DECISION
- Source citation (file path, research, D-decision)
- Sensitivity-band recommendation where applicable

This module is the single source of truth for the calculator's
"no bare numeric literals" rule (CLAUDE.md). Every dial that is a
fixed constant (not a YAML-tunable Pydantic field) lives here, except the
eight cadence and launch-cost defaults, which both ventures share and which
live once in :mod:`common.cadence`. Claim IDs refer to
`research/SOURCE_INDEX.md`.
"""

from __future__ import annotations

import logging
from typing import Final

from common.cadence import YEAR_10_ANCHOR_IDX

logger = logging.getLogger(__name__)

# ============================================================
# Year-bound constants
# ============================================================

MIN_FY: Final[int] = 2020
"""SOURCED_DECISION (cycle-1). Lower bound for any FY field. Below
this is pre-data-center era; calculator inputs cannot reference
years earlier."""

MAX_FY: Final[int] = 2080
"""SOURCED_DECISION (cycle-1). Upper bound for any FY field. Beyond
this the post-Feynman extrapolation slopes (D12) have no defensible
basis."""

MIN_HORIZON_YEARS: Final[int] = 5
"""SOURCED_DECISION (cycle-1). Minimum analysis horizon. Below
service-life (D1, 5y) the cliff dominates the trajectory and the
calculator is not informative."""

MAX_HORIZON_YEARS: Final[int] = 20
"""SOURCED_DECISION (cycle-1). Maximum analysis horizon. Beyond
this generation-extrapolation slopes are pure speculation."""

ANCHOR_MODEL_YEAR: Final[int] = int(YEAR_10_ANCHOR_IDX)
"""SOURCED_DECISION (NTR-010 year-10 cadence anchor; ADR-003). Model-year
index of the run's anchor year: the year the ``launches_at_year_10`` cadence
anchor pins, which is also the deployed-year cohort the ground reference
compares against and the year the headline checks and query examples read.
Taken from :data:`common.cadence.YEAR_10_ANCHOR_IDX` so the anchor year and
the cadence anchor cannot drift apart. With ``base_year`` 2026 it resolves to
FY2036. :func:`data_center.config.anchor_year` falls back to the final
window year when the horizon is shorter than this."""

GENERATION_EXTENSION_LOOKAHEAD_YEARS: Final[int] = 1
"""SOURCED_DECISION (cycle-1 engine rule). Years past the final window year
that the generation list is extended to cover, so the final year's frontier
generation is always resolved from a list that reaches beyond it. The window
end plus this lookahead must stay within :data:`MAX_FY`, the upper bound on
any generation's ``year_available``."""

# ============================================================
# Conversion constants
# ============================================================

KG_PER_T: Final[float] = 1000.0
"""SOURCED_FACT. Mass conversion: 1 metric tonne = 1000 kg."""

USD_PER_MUSD: Final[float] = 1_000_000.0
"""SOURCED_FACT. Cost conversion: $1M = $1,000,000."""

W_PER_KW: Final[float] = 1000.0
"""SOURCED_FACT. Power conversion: 1 kW = 1000 W."""

KW_PER_MW: Final[float] = 1000.0
"""SOURCED_FACT. Power conversion: 1 MW = 1000 kW."""

MM_PER_M: Final[float] = 1000.0
"""SOURCED_FACT. Length conversion: 1 m = 1000 mm."""

# ============================================================
# Numerical tolerances
# ============================================================

ROUNDING: Final[float] = 1e-6
"""SOURCED_DECISION (numerical). Two figures for one thing may differ by this
share of themselves, by rounding alone (:mod:`data_center.bill` and
:mod:`data_center.spacecraft_checks`)."""

PACKAGE_FIT_TOLERANCE: Final[float] = 1e-9
"""SOURCED_DECISION (numerical). Slack, in packages, added before flooring
the package count (:func:`data_center.engine.compute_n_packages`). At an
exact fit the float division lands a few ulps short of the whole number
(``10.5 / 0.07500000000000001`` is ``139.99999999999997``) and a bare floor
would drop a package that fits. The price of the slack: a fit short by less
than a billionth of a package also keeps its last package, so an accepted
node can exceed the mass envelope by up to this fraction of one package's
mass (milligrams for a tonne-class package). V1 derives its upper-bound slack
from this value, so every fit the packer accepts passes V1."""

PERCENT_PER_FRACTION: Final[float] = 100.0
"""SOURCED_FACT (arithmetic). Conversion from a 0-1 fraction to a percent."""

# ============================================================
# Service life + cadence (D-decisions)
# ============================================================

SERVICE_LIFE_YEARS: Final[int] = 5
"""ESTIMATE/SCENARIO (THR-008, D1). Base-case hard cliff for node
lifetime. After 5 years a node contributes zero revenue; this is a design
target, not a certified GPU field-life fact."""

RELEASE_CADENCE_YR: Final[float] = 1.5
"""SOURCED_DECISION (D7). Time between successive GPU generation
releases (frontier-gen rule), 1.5 yr = 18 months. Cycle-1 field
name `release_cadence_yr` kept."""

# ============================================================
# Mass envelope + bus (D-decisions / R1 estimates)
# ============================================================

MASS_ENVELOPE_T: Final[float] = 12.5
"""ESTIMATE/SCENARIO (NTR-007, D3). Block-upgraded reusable Neutron
SSO mass envelope. This is the default model case, not a Rocket Lab
published payload figure."""

NODE_MASS_FIXED_T: Final[float] = 2.5
"""ESTIMATE. Fixed node mass (bus + structure + ADCS). Cycle-1
value 2.5 KEPT verbatim (peer-review blocker 3: an earlier draft
wrongly set this to 2.0, a silent 20% model change). Cycle-1 field
name `node_mass_fixed_t`."""

NODE_VOLUME_FIXED_M3: Final[float] = 5.0
"""ESTIMATE. Fixed node stowed volume (bus + structure). NEW field
for the cycle-2 volume model. Cycle-1 had no volume term.
Sensitivity: +/-2 m3."""

# ============================================================
# Cycle-1 cost dials (kept verbatim: engine cost-breakdown reads
# these; peer-review blocker 3: dropping them breaks the cost math)
# ============================================================

BUS_BASE_MUSD: Final[float] = 8.0
"""ESTIMATE (cycle-1). Bus cost base. Engine `bus_musd` formula:
bus_base_musd x (1 + bus_growth_pre) ** pre_years."""

BUS_GROWTH_PRE: Final[float] = -0.03
"""ESTIMATE (cycle-1). Bus cost growth rate before flatten year."""

BUS_GROWTH_PRE_FLOOR: Final[float] = -1.0
"""SOURCED_FACT (arithmetic). Exclusive lower bound on ``bus_growth_pre``:
the bus cost compounds as ``(1 + bus_growth_pre) ** years``, so a rate of
-100% zeroes the bus and anything below it flips the cost's sign year by
year."""

BUS_FLATTEN_AFTER_YR: Final[int] = 5
"""ESTIMATE (cycle-1). Year after which bus cost flattens."""

HIGH_CADENCE_LAUNCH_COST_MUSD: Final[float] = 10.9
"""INVESTOR_SET (2026-12-24; was 13.5, now the feasibility case). The launch
curve's cost at 100 launches a year, $M. It puts a 2036 launch, at 90 a year,
at $11.4M: $4.7M of Neutron and $6.7M of its second stage
(RLDC-LAUNCH-COST-2036). The data center's own: the shared curve's default,
which communications inherits, does not move."""

# ============================================================
# Slopes (D12)
# ============================================================

USD_GROWTH_PER_GEN_DEFAULT: Final[float] = 0.25
"""INVESTOR_SET (2026-12-25; was 0.30, now the feasibility case). Default
post-Feynman $/package growth per generation (+25%): the package's 20% more
power, and about 3% a year for the more that goes into it
(RLDC-GPU-PACKAGE-PRICE). At +20% the price only keeps pace with the power.
The single source for the :class:`data_center.generations.GenerationSlopes`
field default."""

KW_GROWTH_PER_GEN_DEFAULT: Final[float] = 0.20
"""EXTRAPOLATION (GPU-010). Default post-Feynman per-package power growth
per generation (+20%), corrected from 0.30 by validation V-A: 0.30 was the
assembly-level growth rate, which double-counts when applied per package.
The single source for the :class:`data_center.generations.GenerationSlopes`
field default."""

KG_GROWTH_PER_GEN_DEFAULT: Final[float] = 0.075
"""INVESTOR_SET (2026-12-25; was -0.10, now the feasibility case). Default
post-Feynman per-package mass growth per generation (+7.5%): a package that
draws 20% more power weighs more, as its power to the 0.4, the way racks have
grown (RLDC-GPU-PACKAGE-MASS). The single source for the
:class:`data_center.generations.GenerationSlopes` field default."""

PF_GROWTH_PER_GEN_DEFAULT: Final[float] = 0.625
"""EXTRAPOLATION (GPU-010). Default post-Feynman per-package dense-FP4
PFLOPS growth per generation (+62.5%). The single source for the
:class:`data_center.generations.GenerationSlopes` field default."""

GENERATION_SLOPE_MIN: Final[float] = -0.5
"""SOURCED_DECISION (cycle-1). Lower bound on any per-generation growth
slope: a generation may lose at most half of a quantity; a steeper per-step
collapse has no roadmap basis."""

GENERATION_SLOPE_MAX: Final[float] = 2.0
"""SOURCED_DECISION (cycle-1). Upper bound on any per-generation growth
slope: at most a tripling per generation; beyond it the extrapolation is
pure speculation."""

# ============================================================
# Volume dials (R1 sourced)
# ============================================================

STOWED_PITCH_MM: Final[float] = 6.0
"""ESTIMATE (R1 build-up; not published). How thick a folded panel is."""

RADIATOR_PITCH_MM: Final[float] = 25.0
"""ESTIMATE (project build-up, 2026-12-29). How thick a folded radiator is:
its tubes and their joints set it, not the sheet."""

MOUNTING_OVERHEAD_PCT: Final[float] = 0.30
"""SOURCED/ESTIMATE (THR-006). Mass/volume overhead from hinges,
yokes, motors."""

NEUTRON_FAIRING_USABLE_VOLUME_M3: Final[float] = 80.0
"""ESTIMATE (RLDC-FAIRING-VOLUME-80M3, ledger status scenario). Neutron
fairing usable payload volume for the volume transparency check. NOT
RKLB-published: the low end of the project's about 80 to 95 m3
practical-envelope estimate (research/node_design/node_mass_model.md
Section 7)."""

# ============================================================
# R-band defaults (scenario trajectories of the revenue multiple)
# ============================================================

LOWEST_PRICE_OVER_COST: Final[float] = 1.5
"""INVESTOR_SET (RLDC-PRICE-GROUND-BASIS). No node sells for less than this many
times its own cost, so a launch always keeps at least a third of its price."""

R_BAND_CENTRAL_ANCHORS_DEFAULT: Final[tuple[tuple[int, float], ...]] = (
    (2026, LOWEST_PRICE_OVER_COST),
    (2028, LOWEST_PRICE_OVER_COST),
    (2030, LOWEST_PRICE_OVER_COST),
    (2032, LOWEST_PRICE_OVER_COST),
    (2034, LOWEST_PRICE_OVER_COST),
    (2036, LOWEST_PRICE_OVER_COST),
)
"""INVESTOR_SET (RLDC-REVENUE-MULTIPLE-1_5X). Central R trajectory anchors (6
anchors). Engine linearly interpolates between adjacent anchors. Flat at
R=1.50 with no taper: each cohort launches fresh and keeps its launch year's
price for life. Kept as six anchors so any year can be re-shaped per scenario
(see scenarios/default.yaml)."""

R_BAND_LOW_ANCHORS_DEFAULT: Final[tuple[tuple[int, float], ...]] = (
    (2026, LOWEST_PRICE_OVER_COST),
    (2028, LOWEST_PRICE_OVER_COST),
    (2030, LOWEST_PRICE_OVER_COST),
    (2032, LOWEST_PRICE_OVER_COST),
    (2034, LOWEST_PRICE_OVER_COST),
    (2036, LOWEST_PRICE_OVER_COST),
)
"""INVESTOR_SET (RLDC-PRICE-GROUND-BASIS). Low R trajectory: the central one.
Nothing sells under it."""

R_BAND_HIGH_ANCHORS_DEFAULT: Final[tuple[tuple[int, float], ...]] = (
    (2026, 1.70),
    (2028, 1.70),
    (2030, 1.70),
    (2032, 1.70),
    (2034, 1.70),
    (2036, 1.70),
)
"""INVESTOR_SET (RLDC-PRICE-UP-CASE-1_7X). High R trajectory: the top of the
investor's range, flat."""
