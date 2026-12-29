"""The satellite around the GPU packages: one solar panel and one radiator, each sized once.

The panel still meets the node's draw on its last day in service. The radiator
sheds all of that power as heat. Every weight, cost and folded room in the model
is read off those two areas, so a part cannot have two sizes. The bus keeps its
own settings (``gospel``). The GPU packages draw the same share of their rating
as on the ground (``price.ground.utilization``), so the two sides are compared at
one load.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final

from pydantic import BaseModel, ConfigDict, Field

from common.input_manifest import (
    AssumptionRole,
    CellSpec,
    ConfigFieldName,
    InputCell,
    SourceStatus,
    SupportingClaim,
)
from common.provenance import FieldPath
from data_center.constants import KG_PER_T, KW_PER_MW, USD_PER_MUSD, W_PER_KW

DEFAULT_PUE: Final[float] = 1.068
"""What the whole node draws for each kilowatt its GPU packages draw: the wiring,
pumps, steering and radios are the rest."""

DEFAULT_SOLAR_W_PER_M2: Final[float] = 250.0
"""What a new panel gives (THR-021, AI-1's own figure)."""

DEFAULT_SOLAR_FADE_PER_YEAR: Final[float] = 0.054
"""The share of a new panel's power silicon loses each year in orbit, in a
straight line: 27% over five."""

DEFAULT_SOLAR_KG_PER_KW: Final[float] = 5.0
DEFAULT_SOLAR_USD_PER_KW: Final[float] = 3000.0
DEFAULT_SOLAR_SET_AT_M2_PER_KW: Final[float] = 4.25
"""AI-1's panel, which the two values above were set on: 600 m2 for 120 kW of
compute at 85% load."""

DEFAULT_RADIATOR_SURFACE_C: Final[float] = 70.0
"""How hot the radiator runs. It decides how big the radiator is."""

DEFAULT_RADIATOR_KG_PER_KW: Final[float] = 5.0
DEFAULT_RADIATOR_USD_PER_KW: Final[float] = 1000.0
DEFAULT_RADIATOR_SET_AT_M2_PER_KW: Final[float] = 0.77917
"""AI-1's radiator, which the two values above were set on: 110 m2 for 120 kW of
compute at 85% load."""

DEFAULT_SHADOW_FRACTION: Final[float] = 0.0432
"""The share of a year the node spends in Earth's shadow. The GPU packages stop:
the bus's battery is not for them."""

DEFAULT_FLYING_MUSD_PER_MW_YEAR: Final[float] = 0.9
"""Ground stations, crews and links."""

RADIATOR_FACES: Final[int] = 2
RADIATOR_EMISSIVITY: Final[float] = 0.90
RADIATOR_ABSORBED_W_PER_M2: Final[float] = 250.0
"""What the Sun and Earth put into a square meter of radiator flown edge-on to the Sun, both
faces. A project estimate, the one at which AI-1's radiator comes out at 70 C: it is a sky at
222 K, the cold end of the project's range (RLDC-RADIATOR-SIZE says what a warmer one asks for)."""

STEFAN_BOLTZMANN_W_PER_M2_K4: Final[float] = 5.670374419e-8
CELSIUS_TO_KELVIN: Final[float] = 273.15


def radiator_sheds_w_per_m2(surface_c: float) -> float:
    """What a square meter of radiator sheds at this temperature, less what it takes in."""
    kelvin = surface_c + CELSIUS_TO_KELVIN
    given_off = RADIATOR_FACES * RADIATOR_EMISSIVITY * STEFAN_BOLTZMANN_W_PER_M2_K4 * kelvin**4
    return given_off - RADIATOR_ABSORBED_W_PER_M2


class SpacecraftConfig(BaseModel):
    """What is set about the satellite. Everything else about it is worked out."""

    model_config = ConfigDict(extra="forbid", frozen=True, allow_inf_nan=False)

    pue: float = Field(
        default=DEFAULT_PUE,
        ge=1.0,
        description="What the whole node draws for each kilowatt its GPU packages draw.",
    )
    solar_w_per_m2: float = Field(
        default=DEFAULT_SOLAR_W_PER_M2,
        gt=0.0,
        description="Power a square meter of new solar panel gives, W.",
    )
    solar_fade_per_year: float = Field(
        default=DEFAULT_SOLAR_FADE_PER_YEAR,
        ge=0.0,
        lt=1.0,
        description="Share of a new panel's power lost each year in orbit, in a straight line.",
    )
    solar_kg_per_kw: float = Field(
        default=DEFAULT_SOLAR_KG_PER_KW,
        gt=0.0,
        description="Solar weight per kilowatt of node power, kg, on the area it was set at.",
    )
    solar_usd_per_kw: float = Field(
        default=DEFAULT_SOLAR_USD_PER_KW,
        gt=0.0,
        description="Solar cost per kilowatt of node power, $, on the area it was set at.",
    )
    solar_set_at_m2_per_kw: float = Field(
        default=DEFAULT_SOLAR_SET_AT_M2_PER_KW,
        gt=0.0,
        description="The panel area a kilowatt had when its weight and cost were set, m2.",
    )
    radiator_surface_c: float = Field(
        default=DEFAULT_RADIATOR_SURFACE_C,
        gt=0.0,
        lt=150.0,
        description="Radiator surface temperature, C. It decides how big the radiator is.",
    )
    radiator_kg_per_kw: float = Field(
        default=DEFAULT_RADIATOR_KG_PER_KW,
        gt=0.0,
        description="Radiator weight per kilowatt of node power, kg, on the area it was set at.",
    )
    radiator_usd_per_kw: float = Field(
        default=DEFAULT_RADIATOR_USD_PER_KW,
        gt=0.0,
        description="Radiator cost per kilowatt of node power, $, on the area it was set at.",
    )
    radiator_set_at_m2_per_kw: float = Field(
        default=DEFAULT_RADIATOR_SET_AT_M2_PER_KW,
        gt=0.0,
        description="The radiator area a kilowatt had when its weight and cost were set, m2.",
    )
    shadow_fraction: float = Field(
        default=DEFAULT_SHADOW_FRACTION,
        ge=0.0,
        lt=1.0,
        description="Share of the year the node is in Earth's shadow, when its GPU packages stop.",
    )
    flying_musd_per_mw_year: float = Field(
        default=DEFAULT_FLYING_MUSD_PER_MW_YEAR,
        ge=0.0,
        description="Flying the fleet: ground stations, crews and links, $M a megawatt-year.",
    )


class SpacecraftInputTree(BaseModel):
    """Typed satellite input cells."""

    model_config = ConfigDict(frozen=True)

    pue: InputCell = Field(..., description="Node draw over GPU package draw input.")
    solar_w_per_m2: InputCell = Field(..., description="New-panel power input.")
    solar_fade_per_year: InputCell = Field(..., description="Panel fade input.")
    solar_kg_per_kw: InputCell = Field(..., description="Solar weight input.")
    solar_usd_per_kw: InputCell = Field(..., description="Solar cost input.")
    solar_set_at_m2_per_kw: InputCell = Field(..., description="Solar reference-area input.")
    radiator_surface_c: InputCell = Field(..., description="Radiator temperature input.")
    radiator_kg_per_kw: InputCell = Field(..., description="Radiator weight input.")
    radiator_usd_per_kw: InputCell = Field(..., description="Radiator cost input.")
    radiator_set_at_m2_per_kw: InputCell = Field(..., description="Radiator reference-area input.")
    shadow_fraction: InputCell = Field(..., description="Shadow input.")
    flying_musd_per_mw_year: InputCell = Field(..., description="Flying-cost input.")


@dataclass(frozen=True)
class Spacecraft:
    """One node's panel and radiator, per kilowatt of GPU packages.

    Raises:
        ValueError: If the panel fades to nothing before the service life is up.
    """

    config: SpacecraftConfig
    utilization: float
    service_life_years: int

    def __post_init__(self) -> None:
        if self.solar_left(self.service_life_years) <= 0.0:
            raise ValueError(
                f"a panel that loses {self.config.solar_fade_per_year:.1%} a year is dead before "
                f"its {self.service_life_years} years in service are up"
            )

    def solar_left(self, age_years: float) -> float:
        """Share of a new panel's power left at this age."""
        return 1.0 - self.config.solar_fade_per_year * age_years

    @property
    def draw_kw_per_kw(self) -> float:
        """What the node draws for each installed kilowatt of GPU packages."""
        return self.utilization * self.config.pue

    @property
    def solar_m2_per_kw(self) -> float:
        """The panel that still meets the draw on the last day in service."""
        last_day_w_per_m2 = self.config.solar_w_per_m2 * self.solar_left(self.service_life_years)
        return self.draw_kw_per_kw * W_PER_KW / last_day_w_per_m2

    @property
    def radiator_m2_per_kw(self) -> float:
        """The radiator that sheds everything the panel feeds in: all of it ends as heat."""
        sheds = radiator_sheds_w_per_m2(self.config.radiator_surface_c)
        return self.draw_kw_per_kw * W_PER_KW / sheds

    @property
    def _solar_scale(self) -> float:
        return self.solar_m2_per_kw / self.config.solar_set_at_m2_per_kw

    @property
    def _radiator_scale(self) -> float:
        return self.radiator_m2_per_kw / self.config.radiator_set_at_m2_per_kw

    @property
    def solar_t_per_kw(self) -> float:
        """Solar weight on the panel this node flies, tonnes a kilowatt."""
        return self.config.solar_kg_per_kw / KG_PER_T * self._solar_scale

    @property
    def radiator_t_per_kw(self) -> float:
        """Radiator weight on the radiator this node flies, tonnes a kilowatt."""
        return self.config.radiator_kg_per_kw / KG_PER_T * self._radiator_scale

    @property
    def solar_musd_per_kw(self) -> float:
        """Solar cost on the panel this node flies, $M a kilowatt."""
        return self.config.solar_usd_per_kw / USD_PER_MUSD * self._solar_scale

    @property
    def radiator_musd_per_kw(self) -> float:
        """Radiator cost on the radiator this node flies, $M a kilowatt."""
        return self.config.radiator_usd_per_kw / USD_PER_MUSD * self._radiator_scale

    @property
    def hours_worked(self) -> float:
        """Share of the ground's hours the node works. Earth's shadow is the only loss."""
        return 1.0 - self.config.shadow_fraction

    def power_over_draw(self, age_years: float) -> float:
        """What the panel gives at this age over what the node draws."""
        given = self.solar_m2_per_kw * self.config.solar_w_per_m2 * self.solar_left(age_years)
        return given / W_PER_KW / self.draw_kw_per_kw

    def flying_musd(self, kw: float) -> float:
        """Flying a node of this power for its whole service life, $M."""
        return self.config.flying_musd_per_mw_year * kw / KW_PER_MW * self.service_life_years


SPACECRAFT_PATH: Final[FieldPath] = "inputs.config.spacecraft"
"""Public path of the satellite's settings."""

_LOAD_USES: Final[tuple[FieldPath, ...]] = (
    f"{SPACECRAFT_PATH}.pue",
    "inputs.config.price.ground.utilization",
)
SOLAR_AREA_USES: Final[tuple[FieldPath, ...]] = (
    *_LOAD_USES,
    f"{SPACECRAFT_PATH}.solar_w_per_m2",
    f"{SPACECRAFT_PATH}.solar_fade_per_year",
    "inputs.config.fleet.service_life_years",
)
"""What the panel's area is worked out from."""

RADIATOR_AREA_USES: Final[tuple[FieldPath, ...]] = (
    *_LOAD_USES,
    f"{SPACECRAFT_PATH}.radiator_surface_c",
)
"""What the radiator's area is worked out from."""

SOLAR_MASS_USES: Final[tuple[FieldPath, ...]] = (
    f"{SPACECRAFT_PATH}.solar_kg_per_kw",
    f"{SPACECRAFT_PATH}.solar_set_at_m2_per_kw",
    *SOLAR_AREA_USES,
)
SOLAR_COST_USES: Final[tuple[FieldPath, ...]] = (
    f"{SPACECRAFT_PATH}.solar_usd_per_kw",
    f"{SPACECRAFT_PATH}.solar_set_at_m2_per_kw",
    *SOLAR_AREA_USES,
)
RADIATOR_MASS_USES: Final[tuple[FieldPath, ...]] = (
    f"{SPACECRAFT_PATH}.radiator_kg_per_kw",
    f"{SPACECRAFT_PATH}.radiator_set_at_m2_per_kw",
    *RADIATOR_AREA_USES,
)
RADIATOR_COST_USES: Final[tuple[FieldPath, ...]] = (
    f"{SPACECRAFT_PATH}.radiator_usd_per_kw",
    f"{SPACECRAFT_PATH}.radiator_set_at_m2_per_kw",
    *RADIATOR_AREA_USES,
)


def _spec(
    *,
    label: str,
    unit: str,
    status: SourceStatus,
    claim_id: str,
    source_note: str,
    rationale: str,
    supporting: tuple[SupportingClaim, ...] = (),
) -> CellSpec:
    """Build one satellite input's default-value source metadata."""
    return CellSpec(
        label=label,
        unit=unit,
        role=AssumptionRole.DEFAULT,
        source_status=status,
        claim_id=claim_id,
        source_note=source_note,
        rationale=rationale,
        supporting_claims=supporting,
    )


_AI1_AREA: Final[tuple[SupportingClaim, ...]] = (
    SupportingClaim(claim_id="THR-021", note="Supports the area, AI-1's proportion; no weight."),
)

SPACECRAFT_INPUT_SPECS: Final[dict[ConfigFieldName, CellSpec]] = {
    "pue": _spec(
        label="Node draw over GPU package draw",
        unit="ratio",
        status=SourceStatus.DERIVED_ESTIMATE,
        claim_id="RLDC-SOLAR-PANEL-SIZE",
        source_note="Project estimate of what the satellite draws for itself.",
        rationale="The panel feeds the wiring, pumps, steering and radios too.",
    ),
    "solar_w_per_m2": _spec(
        label="New solar panel power",
        unit="W/m2",
        status=SourceStatus.DERIVED_ESTIMATE,
        claim_id="RLDC-SOLAR-PANEL-SIZE",
        source_note="AI-1's stated 250 W a square meter.",
        rationale="Sets how much panel a kilowatt needs.",
        supporting=_AI1_AREA,
    ),
    "solar_fade_per_year": _spec(
        label="Solar panel fade",
        unit="fraction/year",
        status=SourceStatus.DERIVED_ESTIMATE,
        claim_id="RLDC-SOLAR-PANEL-SIZE",
        source_note="Project estimate for silicon at 600 km: 27 percent over five years.",
        rationale="The panel is sized to meet the draw after its fade, so no hour is lost to it.",
    ),
    "solar_kg_per_kw": _spec(
        label="Solar weight per kW",
        unit="kg/kW",
        status=SourceStatus.SCENARIO,
        claim_id="RLDC-SOLAR-RADIATOR-MASS",
        source_note="Investor-set (2026-12-29), on AI-1's panel.",
        rationale="The whole wing off a production line, silicon built for five years.",
        supporting=_AI1_AREA,
    ),
    "solar_usd_per_kw": _spec(
        label="Solar cost per kW",
        unit="USD/kW",
        status=SourceStatus.SCENARIO,
        claim_id="RLDC-SOLAR-RADIATOR-COST",
        source_note="Investor-set (2026-12-24), on AI-1's panel.",
        rationale="Ordinary silicon on a folding sheet off a production line.",
    ),
    "solar_set_at_m2_per_kw": _spec(
        label="Panel area the solar values were set at",
        unit="m2/kW",
        status=SourceStatus.SOURCED_ESTIMATE,
        claim_id="THR-021",
        source_note="AI-1's 600 m2 for 120 kW of compute, at 85 percent load.",
        rationale="A bigger panel weighs and costs more, by the square meter.",
    ),
    "radiator_surface_c": _spec(
        label="Radiator surface temperature",
        unit="C",
        status=SourceStatus.DERIVED_ESTIMATE,
        claim_id="RLDC-RADIATOR-SIZE",
        source_note="Project estimate; AI-1's own radiator comes out at it.",
        rationale="A hotter radiator sheds more from each square meter, so it is smaller.",
    ),
    "radiator_kg_per_kw": _spec(
        label="Radiator weight per kW",
        unit="kg/kW",
        status=SourceStatus.SCENARIO,
        claim_id="RLDC-SOLAR-RADIATOR-MASS",
        source_note="Investor-set (2026-12-29), on AI-1's radiator.",
        rationale="The panel, its coolant, pumps, pipes, valves, shields and boom.",
        supporting=_AI1_AREA,
    ),
    "radiator_usd_per_kw": _spec(
        label="Radiator cost per kW",
        unit="USD/kW",
        status=SourceStatus.SCENARIO,
        claim_id="RLDC-SOLAR-RADIATOR-COST",
        source_note="Investor-set (2026-12-24), on AI-1's radiator.",
        rationale="Aluminum, tubes, coolant and pumps off a production line.",
    ),
    "radiator_set_at_m2_per_kw": _spec(
        label="Radiator area the radiator values were set at",
        unit="m2/kW",
        status=SourceStatus.SOURCED_ESTIMATE,
        claim_id="THR-021",
        source_note="AI-1's 110 m2 for 120 kW of compute, at 85 percent load.",
        rationale="A bigger radiator weighs and costs more, by the square meter.",
    ),
    "shadow_fraction": _spec(
        label="Share of the year in shadow",
        unit="fraction",
        status=SourceStatus.DERIVED_ESTIMATE,
        claim_id="RLDC-ORBIT-SHADOW",
        source_note="Project calculation for a dawn-dusk orbit at 600 km.",
        rationale="Investor's ruling (2026-12-29): the shadow is taken, with no battery for it.",
    ),
    "flying_musd_per_mw_year": _spec(
        label="Flying the fleet",
        unit="MUSD/MW-year",
        status=SourceStatus.DERIVED_ESTIMATE,
        claim_id="RLDC-ORBIT-FLYING",
        source_note="Project estimate, in a range of 0.5 to 1.5.",
        rationale="Ground stations, crews and links are part of what a node costs.",
    ),
}
"""Default-value source metadata for each satellite input, keyed by config field."""


__all__ = [
    "RADIATOR_AREA_USES",
    "RADIATOR_COST_USES",
    "RADIATOR_MASS_USES",
    "SOLAR_AREA_USES",
    "SOLAR_COST_USES",
    "SOLAR_MASS_USES",
    "SPACECRAFT_INPUT_SPECS",
    "SPACECRAFT_PATH",
    "Spacecraft",
    "SpacecraftConfig",
    "SpacecraftInputTree",
]
