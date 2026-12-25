"""The year's price: what one node sells for, and what that leaves over its cost.

    ground_annual = what the ground pays a year for the same GPUs and power
    base          = ground_annual, or the node's own annual cost (``price.basis``)
    revenue_R     = base × R(launch year, band)
    profit_R      = revenue_R − the node's own annual cost

On the ground's cost, the default, a cheaper node earns a wider margin. On its
own cost, the feasibility case, R alone sets the margin.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final

from common.provenance import FieldPath, ProvenanceCell, as_float, cell
from data_center.config import PriceBasis, ValuationConfig
from data_center.fleet import SERVICE_LIFE_PATH, r_at_year
from data_center.ground_config import GROUND_INPUT_SPECS, ground_cost_lines

GROUND_SETTINGS_PATH: Final[FieldPath] = "inputs.config.price.ground"
"""Public path of the ground's settings the price reads."""


@dataclass(frozen=True)
class BandCells:
    """One quantity at the central, low and high R."""

    central: ProvenanceCell
    low: ProvenanceCell
    high: ProvenanceCell


@dataclass(frozen=True)
class PriceYear:
    """One year's price for one node, $M a year."""

    ground_cost_annual: ProvenanceCell
    revenue: BandCells
    profit: BandCells


def compute_revenue_annual_per_node(
    base_musd: float,
    r_value: float,
    band: str,
    *,
    basis: PriceBasis,
    base_path: FieldPath,
    r_band_path: FieldPath,
) -> ProvenanceCell:
    """Annual per-node revenue at one R-band trajectory: the price base times R.

    Args:
        base_musd: What R multiplies, $M a year (``basis`` says which cost).
        r_value: The multiple R for this band and year.
        band: The R-band trajectory name (``central`` / ``low`` / ``high``).
        basis: Whose cost ``base_musd`` is.
        base_path: JSON path of the upstream base cell.
        r_band_path: JSON path of the R-band trajectory anchors.
    """
    on_ground = basis is PriceBasis.GROUND_COST
    return cell(
        value=base_musd * r_value,
        unit="MUSD",
        formula_name=(
            "revenue_annual_per_node_from_ground_cost_and_r"
            if on_ground
            else "revenue_annual_per_node_from_cost_and_r"
        ),
        uses=[base_path, r_band_path],
        sources=[
            "research/SOURCE_INDEX.md#REV-008",
            (
                "research/SOURCE_INDEX.md#RLDC-PRICE-GROUND-BASIS"
                if on_ground
                else "research/SOURCE_INDEX.md#RLDC-REVENUE-MULTIPLE-1_5X"
            ),
        ],
        description=(
            f"Annual per-node revenue at {band} R "
            f"({'the ground' if on_ground else 'own'} cost x R)."
        ),
    )


def compute_gross_profit_annual_per_node(
    revenue_annual_musd: float,
    cost_annual_musd: float,
    band: str,
    *,
    revenue_path: FieldPath,
    cost_annual_path: FieldPath,
) -> ProvenanceCell:
    """Annual per-node profit at one R-band trajectory.

    Args:
        revenue_annual_musd: Annual per-node revenue at this band, $M/yr.
        cost_annual_musd: Annualized per-node cost, $M/yr.
        band: The R-band trajectory name (``central`` / ``low`` / ``high``).
        revenue_path: JSON path of the upstream revenue cell.
        cost_annual_path: JSON path of the upstream annual-cost cell.
    """
    return cell(
        value=revenue_annual_musd - cost_annual_musd,
        unit="MUSD",
        formula_name="gross_profit_annual_per_node_from_rev_and_cost",
        uses=[revenue_path, cost_annual_path],
        sources=["research/SOURCE_INDEX.md#REV-008", "cycle-2 R-band formula"],
        description=f"Annual per-node gross profit at {band} R (revenue - cost).",
    )


def compute_price_year(
    config: ValuationConfig,
    *,
    fy: int,
    year_path: FieldPath,
    gpu_packages: int,
    kw: float,
    compute_cost_musd: float,
    cost_annual_musd: float,
) -> PriceYear:
    """Price one launch year's node.

    Args:
        config: The run's config (the basis, the ground's settings, R, the life).
        fy: The launch year.
        year_path: Public path of the year's per-node record.
        gpu_packages: GPU packages on the node.
        kw: The node's installed power, kW.
        compute_cost_musd: What the node's GPU packages cost, $M.
        cost_annual_musd: The node's own cost a year, $M.
    """
    life = config.fleet.service_life_years
    ground = cell(
        value=ground_cost_lines(
            config.price.ground,
            compute_cost_musd=compute_cost_musd,
            gpu_packages=float(gpu_packages),
            kw=kw,
            service_life_years=float(life),
        ).total
        / life,
        unit="MUSD",
        formula_name="ground_cost_annual_per_node",
        uses=[
            f"{year_path}.cost_breakdown.compute",
            f"{year_path}.gpus_per_node",
            f"{year_path}.kw_per_node",
            SERVICE_LIFE_PATH,
            *(f"{GROUND_SETTINGS_PATH}.{name}" for name in GROUND_INPUT_SPECS),
        ],
        sources=["research/SOURCE_INDEX.md#RLDC-GROUND-COST-BASIS"],
        description="What the ground pays a year for the same GPUs and power.",
    )
    cost_path = f"{year_path}.cost_annual_per_node_musd"
    on_ground = config.price.basis is PriceBasis.GROUND_COST
    base = as_float(ground) if on_ground else cost_annual_musd
    base_path = f"{year_path}.ground_cost_annual_per_node_musd" if on_ground else cost_path
    central, low, high = r_at_year(config.r_band, fy)

    def revenue(r_value: float, band: str) -> ProvenanceCell:
        return compute_revenue_annual_per_node(
            base,
            r_value,
            band,
            basis=config.price.basis,
            base_path=base_path,
            r_band_path=f"inputs.config.revenue.{band}[]",
        )

    def profit(sold: ProvenanceCell, band: str) -> ProvenanceCell:
        return compute_gross_profit_annual_per_node(
            as_float(sold),
            cost_annual_musd,
            band,
            revenue_path=f"{year_path}.revenue_annual_per_node_musd_{band}",
            cost_annual_path=cost_path,
        )

    sold = BandCells(revenue(central, "central"), revenue(low, "low"), revenue(high, "high"))
    left = BandCells(
        profit(sold.central, "central"), profit(sold.low, "low"), profit(sold.high, "high")
    )
    return PriceYear(ground_cost_annual=ground, revenue=sold, profit=left)


__all__ = [
    "BandCells",
    "PriceYear",
    "compute_gross_profit_annual_per_node",
    "compute_price_year",
    "compute_revenue_annual_per_node",
]
