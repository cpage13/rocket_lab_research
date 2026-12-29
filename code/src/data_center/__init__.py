"""rklb-value: the YAML-driven data-center model of Rocket Lab's orbital
AI-inference data center, the space model and its ground reference, modeled
**standalone** (the data-center application on its own, NOT Rocket Lab the
whole company).

The GPU-first model drops the rack abstraction entirely and is built
around the GPU PACKAGE (NVIDIA's "as sold" unit):
each fiscal year picks a frontier generation, derives N packages that fit
under the selected Neutron SSO mass-envelope scenario, and computes per-node
economics from the package's all-in kW/kg/$/PF figures. The model rolls the
living fleet up by cohort (service-life cliff) and prices revenue as an R band.

The GPU-first per-node formulas (the heart of the model):

    mass_per_pkg = kg/1000 + kW × (solar_t/kW + radiator_t/kW), each sized once (spacecraft.py)
            N    = floor((mass_envelope − node_mass_fixed) / mass_per_pkg)
       node_kW   = N × kW/pkg
   compute_cost  = N × $/pkg
    node_total   = compute + bus + solar + radiator + launch_cost(cadence) + flying
   cost_annual   = node_total / service_life
    price base   = the higher of the ground's annual cost of the same work and cost_annual
                   (or cost_annual alone, the feasibility case's rule)
    revenue_R    = price base × R(launch_year, band)

The public surface:

* :mod:`data_center.config`: the Pydantic config (the locked anchors, the generation
  slopes, the run metadata, and the cadence, fleet, volume, revenue-band, price and launch-cost
  dial blocks).
* :mod:`data_center.generations`: `KNOWN_GENS`, `extend_generations`, `frontier_at`.
* :mod:`data_center.engine`: the GPU-first engine + `run_valuation`.
* :mod:`data_center.spacecraft`: the one satellite, its panel and its radiator.
* :mod:`data_center.price`: the year's price of a node, and its revenue and profit at each R.
* :mod:`data_center.ground_config`: the ground's settings and the sums over them.
* :mod:`data_center.ground`: the ground reference.
* :mod:`data_center.bill`, :mod:`data_center.spacecraft_checks`: what stops a file whose
  bill pays for a thing twice, or whose node is not one machine.
* :mod:`data_center.page_figures`: where every figure on the public pages comes from.
* :mod:`data_center.output`: the typed Pydantic models of the space artifact.
* :mod:`data_center.json_output`: output assembly (serialized by
  :func:`common.file_io.render_artifact_json`), its data dictionary built by the shared
  walker, :func:`common.meta.build_data_dictionary`.
* :mod:`data_center.text_report`: human-readable text rendering.
* :mod:`data_center.cli`: the `rklb-value <config.yaml>` entry point.

Units: money in $M; time in project years. Year 0 = FY2026 (the base
year).
"""

from __future__ import annotations

import logging

from .config import ValuationConfig, load_config
from .engine import run_valuation
from .output import SpaceModelOutput

logger = logging.getLogger(__name__)

__all__ = [
    "SpaceModelOutput",
    "ValuationConfig",
    "load_config",
    "run_valuation",
]
