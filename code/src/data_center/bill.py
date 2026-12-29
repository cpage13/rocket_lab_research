"""Who pays for what: each job on a side's bill is paid for once, and no cost is left off it.

Each cost line of the ground reference names the jobs it pays for
(``CostComponent.pays_for``), and a line worth nothing pays for nothing. The
check reads those names, so it cannot know that a number covers more than its
line says: a reviewer holds the names against the sources, and the default may
not move a ground cost without moving the code's own
(``default_inputs_are_the_code_defaults``).
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from enum import StrEnum
from typing import Final

from .constants import ROUNDING


class Job(StrEnum):
    """What a side has to pay for, to run the same GPU packages for the same years."""

    GPU_PACKAGES = "the GPU packages"
    LAUNCH = "the launch"
    SATELLITE_BODY = "the satellite's body"
    SOLAR = "its solar panel"
    RADIATOR = "its radiator"
    FLYING = "flying it"
    LOST_HOURS = "its hours in shadow"
    BUILDING = "the building"
    COOLING = "its cooling"
    RACK_POWER = "power to the racks"
    NETWORK = "the network"
    ELECTRICITY = "electricity"
    UPKEEP = "upkeep, repairs in it"


ORBIT_NEEDS: Final[tuple[Job, ...]] = (
    Job.GPU_PACKAGES,
    Job.LAUNCH,
    Job.SATELLITE_BODY,
    Job.SOLAR,
    Job.RADIATOR,
    Job.FLYING,
    Job.LOST_HOURS,
)
GROUND_NEEDS: Final[tuple[Job, ...]] = (
    Job.GPU_PACKAGES,
    Job.BUILDING,
    Job.COOLING,
    Job.RACK_POWER,
    Job.NETWORK,
    Job.ELECTRICITY,
    Job.UPKEEP,
)


def not_paid_once(side: str, needs: Sequence[Job], lines: Mapping[str, Sequence[Job]]) -> list[str]:
    """Every job this side pays for twice, not at all, or without needing it, in words.

    Args:
        side: The side's name in the message.
        needs: The jobs it has to pay for.
        lines: Each cost line's name and the jobs it pays for.
    """
    found = []
    for job in needs:
        by = [name for name, covers in lines.items() if job in covers]
        if len(by) != 1:
            paid = f"{len(by)} times, in {' and in '.join(by)}" if by else "nowhere"
            found.append(f"{job}: {side} pays for it {paid}")
    strangers = sorted({job for covers in lines.values() for job in covers} - set(needs))
    return [*found, *(f"{job}: not one of {side}'s to pay for" for job in strangers)]


def not_all_there(side: str, lines_musd: float, spent_musd: float) -> list[str]:
    """What the model spends on this side and no line shows, in words."""
    if abs(lines_musd - spent_musd) <= ROUNDING * spent_musd:
        return []
    return [f"{side}: the lines come to ${lines_musd:.2f}M, the model spends ${spent_musd:.2f}M"]


__all__ = ["GROUND_NEEDS", "ORBIT_NEEDS", "Job", "not_all_there", "not_paid_once"]
