"""The year's price: what one node sells for, and what that leaves over its cost.

    ground_annual = what the ground pays a year for the same GPUs and power
    base          = the higher of ground_annual × the hours the node works and the
                    node's own annual cost, or always its own (``price.basis``)
    revenue_R     = base × R(launch year, band)
    profit_R      = revenue_R − the node's own annual cost

On the higher cost, the default, a node cheaper than the ground earns a wider
margin and a dearer one still keeps the investor's multiple of its own cost. On
its own cost, the feasibility case, R alone sets the margin.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final

from common.provenance import FieldPath, ProvenanceCell, as_float, cell
from data_center.config import PriceBasis, ValuationConfig
from data_center.constants import PERCENT_PER_FRACTION
from data_center.fleet import SERVICE_LIFE_PATH, r_at_year
from data_center.ground_config import GROUND_INPUT_SPECS, ground_cost_lines
from data_center.spacecraft import SPACECRAFT_PATH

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
    cost_over_ground: ProvenanceCell
    revenue: BandCells
    profit: BandCells
    margin: BandCells


def compute_revenue_annual_per_node(
    base_musd: float,
    r_value: float,
    band: str,
    *,
    basis: PriceBasis,
    base_uses: list[FieldPath],
    r_band_path: FieldPath,
) -> ProvenanceCell:
    """Annual per-node revenue at one R-band trajectory: the price base times R.

    Args:
        base_musd: What R multiplies, $M a year (``basis`` says which cost).
        r_value: The multiple R for this band and year.
        band: The R-band trajectory name (``central`` / ``low`` / ``high``).
        basis: Which cost ``base_musd`` is.
        base_uses: JSON paths the base is worked out from.
        r_band_path: JSON path of the R-band trajectory anchors.
    """
    on_higher = basis is PriceBasis.HIGHER_COST
    return cell(
        value=base_musd * r_value,
        unit="MUSD",
        formula_name=(
            "revenue_annual_per_node_from_higher_cost_and_r"
            if on_higher
            else "revenue_annual_per_node_from_cost_and_r"
        ),
        uses=[*base_uses, r_band_path],
        sources=[
            "research/SOURCE_INDEX.md#REV-008",
            (
                "research/SOURCE_INDEX.md#RLDC-PRICE-GROUND-BASIS"
                if on_higher
                else "research/SOURCE_INDEX.md#RLDC-REVENUE-MULTIPLE-1_5X"
            ),
        ],
        description=(
            f"What one node launched this year sells a year, {band} R times "
            f"{'the higher of the two costs' if on_higher else 'its own cost'}."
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
        description=f"What one node launched this year keeps a year after its costs, {band} R.",
    )


def compute_margin_per_node(
    revenue_annual_musd: float,
    cost_annual_musd: float,
    band: str,
    *,
    revenue_path: FieldPath,
    cost_annual_path: FieldPath,
) -> ProvenanceCell:
    """One node's margin at one R-band trajectory, percent (0.0 if it sells nothing)."""
    kept = revenue_annual_musd - cost_annual_musd
    share = kept / revenue_annual_musd if revenue_annual_musd > 0 else 0.0
    return cell(
        value=share * PERCENT_PER_FRACTION,
        unit="percent",
        formula_name="margin_pct_from_rev_and_cost",
        uses=[revenue_path, cost_annual_path],
        sources=["research/SOURCE_INDEX.md#REV-008"],
        description=f"The share of its price one node launched this year keeps, {band} R.",
    )


def compute_price_year(
    config: ValuationConfig,
    *,
    fy: int,
    year_path: FieldPath,
    kw: float,
    compute_cost_musd: float,
    cost_annual_musd: float,
    hours_worked: float,
) -> PriceYear:
    """Price one launch year's node.

    Args:
        config: The run's config (the basis, the ground's settings, R, the life).
        fy: The launch year.
        year_path: Public path of the year's per-node record.
        kw: The node's installed power, kW.
        compute_cost_musd: What the node's GPU packages cost, $M.
        cost_annual_musd: The node's own cost a year, $M.
        hours_worked: Share of the ground's hours the node works.
    """
    life = config.fleet.service_life_years
    ground = cell(
        value=ground_cost_lines(
            config.price.ground,
            compute_cost_musd=compute_cost_musd,
            kw=kw,
            service_life_years=float(life),
        ).total
        / life,
        unit="MUSD",
        formula_name="ground_cost_annual_per_node",
        uses=[
            f"{year_path}.cost_breakdown.compute",
            f"{year_path}.kw_per_node",
            SERVICE_LIFE_PATH,
            *(f"{GROUND_SETTINGS_PATH}.{name}" for name in GROUND_INPUT_SPECS),
        ],
        sources=["research/SOURCE_INDEX.md#RLDC-GROUND-COST-BASIS"],
        description="What the ground pays a year for the same GPUs and power.",
    )
    cost_path = f"{year_path}.cost_annual_per_node_musd"
    ground_path = f"{year_path}.ground_cost_annual_per_node_musd"
    shadow_path = f"{SPACECRAFT_PATH}.shadow_fraction"
    ground_for_the_hours = as_float(ground) * hours_worked
    cost_over_ground = cell(
        value=cost_annual_musd / ground_for_the_hours if ground_for_the_hours > 0 else None,
        unit="ratio",
        formula_name="cost_over_ground_for_the_same_work",
        uses=[cost_path, ground_path, shadow_path],
        sources=["research/SOURCE_INDEX.md#RLDC-GROUND-ORBIT-RATIO-2036"],
        description="One node launched this year: its cost over the ground's for the same work.",
    )
    on_higher = config.price.basis is PriceBasis.HIGHER_COST
    base = max(ground_for_the_hours, cost_annual_musd) if on_higher else cost_annual_musd
    base_uses = [cost_path, ground_path, shadow_path] if on_higher else [cost_path]
    central, low, high = r_at_year(config.r_band, fy)

    def revenue(r_value: float, band: str) -> ProvenanceCell:
        return compute_revenue_annual_per_node(
            base,
            r_value,
            band,
            basis=config.price.basis,
            base_uses=base_uses,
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

    def margin(sold: ProvenanceCell, band: str) -> ProvenanceCell:
        return compute_margin_per_node(
            as_float(sold),
            cost_annual_musd,
            band,
            revenue_path=f"{year_path}.revenue_annual_per_node_musd_{band}",
            cost_annual_path=cost_path,
        )

    sold = BandCells(revenue(central, "central"), revenue(low, "low"), revenue(high, "high"))
    return PriceYear(
        ground_cost_annual=ground,
        cost_over_ground=cost_over_ground,
        revenue=sold,
        profit=BandCells(
            profit(sold.central, "central"), profit(sold.low, "low"), profit(sold.high, "high")
        ),
        margin=BandCells(
            margin(sold.central, "central"), margin(sold.low, "low"), margin(sold.high, "high")
        ),
    )


__all__ = [
    "BandCells",
    "PriceYear",
    "compute_gross_profit_annual_per_node",
    "compute_margin_per_node",
    "compute_price_year",
    "compute_revenue_annual_per_node",
]
