"""Is a published node one machine? Worked back from its own published numbers.

The panel a node was weighed with, paid for, folded into the rocket and fed by
must be one size, and so must its radiator. Each check reads the finished file
and works out the size it implies, so a second panel cannot hide behind a weight
or a price that looks right.
"""

from __future__ import annotations

from typing import Final

from common.provenance import as_float, as_int

from .constants import KG_PER_T, MM_PER_M, PERCENT_PER_FRACTION, USD_PER_MUSD, W_PER_KW
from .output import PhysicalYear, SpaceModelOutput

SAME: Final[float] = 1e-6
"""Two figures for one thing may differ by rounding alone."""


def _apart(a: float, b: float) -> bool:
    return abs(a - b) > SAME * max(abs(a), abs(b), SAME)


def _short_of_power(year: PhysicalYear) -> list[str]:
    """No GPU package may draw more than the panel gives, on any day in service."""
    return [
        f"{when} the panel gives {as_float(given):.0%} of what the node draws"
        for when, given in (
            ("new,", year.power_over_draw_first_day),
            ("on its last day", year.power_over_draw_last_day),
        )
        if as_float(given) < 1.0 - SAME
    ]


def _two_sizes(output: SpaceModelOutput, year: PhysicalYear) -> list[str]:
    """The panel, and the radiator, by every number that implies a size, m2 a kilowatt."""
    craft, volume = output.inputs.config.spacecraft, output.inputs.config.volume
    kw = as_float(year.kw_per_node)
    packages = as_int(year.gpus_per_node)
    if kw <= 0.0:
        return []
    solar_m2 = as_float(year.solar_area_per_pkg_m2) * packages / kw
    radiator_m2 = as_float(year.radiator_area_per_pkg_m2) * packages / kw
    draw = as_float(output.inputs.config.price.ground.utilization) * as_float(craft.pue)
    left = 1.0 - as_float(craft.solar_fade_per_year) * as_float(
        output.inputs.config.fleet.service_life_years
    )
    solar_kg_per_m2 = as_float(craft.solar_kg_per_kw) / as_float(craft.solar_set_at_m2_per_kw)
    solar_usd_per_m2 = as_float(craft.solar_usd_per_kw) / as_float(craft.solar_set_at_m2_per_kw)
    radiator_kg_per_m2 = as_float(craft.radiator_kg_per_kw) / as_float(
        craft.radiator_set_at_m2_per_kw
    )
    radiator_usd_per_m2 = as_float(craft.radiator_usd_per_kw) / as_float(
        craft.radiator_set_at_m2_per_kw
    )
    sizes = {
        "panel": {
            "stated": solar_m2,
            "weighed": as_float(year.mass_breakdown.solar) * KG_PER_T / solar_kg_per_m2 / kw,
            "paid for": as_float(year.cost_breakdown.solar) * USD_PER_MUSD / solar_usd_per_m2 / kw,
            "making power": as_float(year.power_over_draw_last_day)
            * draw
            * W_PER_KW
            / (as_float(craft.solar_w_per_m2) * left),
        },
        "radiator": {
            "stated": radiator_m2,
            "weighed": as_float(year.mass_breakdown.radiator) * KG_PER_T / radiator_kg_per_m2 / kw,
            "paid for": as_float(year.cost_breakdown.radiator)
            * USD_PER_MUSD
            / radiator_usd_per_m2
            / kw,
        },
    }
    found = [
        f"more than one {part}, m2 a kW: " + ", ".join(f"{how} {m2:.2f}" for how, m2 in by.items())
        for part, by in sizes.items()
        if any(_apart(m2, by["stated"]) for m2 in by.values())
    ]
    folded = kw * (
        solar_m2 * as_float(volume.stowed_pitch_mm)
        + radiator_m2 * as_float(volume.radiator_pitch_mm)
    ) / MM_PER_M * (1.0 + as_float(volume.mounting_overhead_pct)) + as_float(
        output.inputs.config.physical.node_volume_fixed_m3
    )
    if _apart(folded, as_float(year.volume_per_node_m3)):
        found.append(
            f"the wings and bus fold to {folded:.1f} m3, the node is given "
            f"{as_float(year.volume_per_node_m3):.1f}"
        )
    return found


def _parts_do_not_add_up(year: PhysicalYear) -> list[str]:
    """The parts must come to what was lifted and what was paid: a light panel shows here."""
    mass, cost = year.mass_breakdown, year.cost_breakdown
    lines = (cost.compute, cost.bus, cost.solar, cost.radiator, cost.launch, cost.flying)
    sums = {
        "t": (
            sum(as_float(c) for c in (mass.compute, mass.bus, mass.solar, mass.radiator)),
            as_float(year.mass_per_node_t),
        ),
        "$M": (
            sum(as_float(c) for c in lines),
            as_float(cost.node_total),
        ),
    }
    return [
        f"the parts come to {parts:.3f} {unit}, the node to {whole:.3f}"
        for unit, (parts, whole) in sums.items()
        if _apart(parts, whole)
    ]


def _hours_are_not_its_own(output: SpaceModelOutput, year: PhysicalYear) -> list[str]:
    """The hours sold are all of them but the shadow's."""
    own = (1.0 - as_float(output.inputs.config.spacecraft.shadow_fraction)) * PERCENT_PER_FRACTION
    sold = as_float(year.hours_worked_pct)
    if not _apart(sold, own):
        return []
    return [f"{sold:.1f}% of the hours are sold, this satellite works {own:.1f}%"]


def problems(output: SpaceModelOutput, year: PhysicalYear) -> list[str]:
    """Everything that makes one launch year's node more than one machine, in words."""
    return [
        *_short_of_power(year),
        *_two_sizes(output, year),
        *_parts_do_not_add_up(year),
        *_hours_are_not_its_own(output, year),
    ]


__all__ = ["problems"]
