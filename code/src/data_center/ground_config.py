"""The ground's assumptions, typed, with their claims, and the sums over them.

Two readers: the ground reference (:mod:`data_center.ground`) prices the anchor
year's cohort, and the space model's price (:mod:`data_center.price`) takes the
ground's cost of the same GPUs and power in every year. The values' one home is
``code/scenarios/ground_default.yaml``, with the ``DEFAULT_*`` constants here
equal to it.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Final  # typing-acceptable: Any types the YAML boundary

from pydantic import BaseModel, ConfigDict, Field

from common.file_io import load_yaml_mapping
from common.input_manifest import (
    AssumptionRole,
    CellSpec,
    ConfigFieldName,
    InputCell,
    SourceStatus,
)

GROUND_COST_RESEARCH_PATH: Final[str] = (
    "research/economics/ground_infrastructure_electricity_costs_2036.md"
)
"""Research note containing the current ground infrastructure cost basis."""

GROUND_GPU_PACKAGE_COST_BOUNDARY_CLAIM_ID: Final[str] = "RLDC-GROUND-GPU-PACKAGE-COST-BOUNDARY"
"""SOURCE_INDEX claim for the ground GPU package comparison boundary."""

GROUND_FACILITY_FITOUT_CLAIM_ID: Final[str] = "RLDC-GROUND-FACILITY-FITOUT-18M-MW"
"""SOURCE_INDEX claim for facility shell and fit-out cost."""

GROUND_RACKED_POWER_NETWORK_CLAIM_ID: Final[str] = "RLDC-GROUND-RACKED-POWER-NETWORK-80K-PACKAGE"
"""SOURCE_INDEX claim for racked power and networking cost."""

GROUND_ENERGY_PRICE_CLAIM_ID: Final[str] = "RLDC-GROUND-ENERGY-PRICE-85-MWH"
"""SOURCE_INDEX claim for delivered electricity price."""

GROUND_PUE_CLAIM_ID: Final[str] = "RLDC-GROUND-PUE-1_25"
"""SOURCE_INDEX claim for PUE."""

GROUND_UTILIZATION_CLAIM_ID: Final[str] = "RLDC-GROUND-UTILIZATION-0_85"
"""SOURCE_INDEX claim for utilization."""

GROUND_OPERATIONS_MAINTENANCE_CLAIM_ID: Final[str] = "RLDC-GROUND-O_AND_M-1_5M-MW-YR"
"""SOURCE_INDEX claim for operations, maintenance, and labor."""

GROUND_COOLING_CLAIM_ID: Final[str] = "RLDC-GROUND-COOLING-4M-MW"
"""SOURCE_INDEX claim for cooling infrastructure."""

DEFAULT_GPU_PACKAGE_COST_MULTIPLIER: Final[float] = 1.0
"""Ground GPU package cost multiplier; `1.0` means same package cost as space."""

DEFAULT_FACILITY_SHELL_FITOUT_MUSD_PER_MW: Final[float] = 18.0
"""Source-linked facility shell / fit-out allocation per MW."""

DEFAULT_RACKED_POWER_NETWORK_MUSD_PER_GPU_PACKAGE: Final[float] = 0.08
"""Scenario racked-power and networking allocation per GPU package."""

DEFAULT_ENERGY_PRICE_USD_PER_MWH: Final[float] = 85.0
"""Source-linked delivered electricity price in USD per MWh."""

DEFAULT_PUE: Final[float] = 1.25
"""Scenario power-usage-effectiveness assumption for AI data-center load."""

MIN_PUE: Final[float] = 1.0
"""Lower bound on PUE: total facility power cannot be less than the IT load
it serves, so a PUE below one would understate energy cost."""

DEFAULT_UTILIZATION: Final[float] = 0.85
"""Scenario average IT-load utilization over the comparison window."""

MIN_UTILIZATION: Final[float] = 0.0
"""Lower bound on average IT-load utilization: an idle cohort draws no IT
load, and a negative fraction of the comparison period is meaningless."""

MAX_UTILIZATION: Final[float] = 1.0
"""Upper bound on average IT-load utilization: the fraction of the comparison
period the IT load runs at full power cannot exceed one."""

DEFAULT_OPERATIONS_MAINTENANCE_MUSD_PER_MW_YEAR: Final[float] = 1.5
"""Scenario annual operations, maintenance, and labor allocation per MW."""

DEFAULT_COOLING_COST_MUSD_PER_MW: Final[float] = 4.0
"""Scenario liquid-cooling infrastructure allocation per MW."""

GROUND_RESEARCH_NOTE: Final[str] = "Research basis for ground infrastructure and electricity costs."
"""What the ground research note supports, cited on every default ground input."""

GROUND_SOURCE_NOTE: Final[str] = "Per-input source ledger entry for the ground reference."
"""What each ground input's SOURCE_INDEX claim supports."""

ZERO_COST: Final[float] = 0.0
"""Zero-cost component value used for explicit exclusions and safe ratios."""

KW_PER_MW: Final[float] = 1_000.0
"""Unit conversion from kW to MW."""

KWH_PER_MWH: Final[float] = 1_000.0
"""Unit conversion from kWh to MWh."""

MUSD_PER_USD: Final[float] = 1_000_000.0
"""Unit conversion from USD to million USD."""

HOURS_PER_DAY: Final[float] = 24.0
"""Clock hours in one day."""

DAYS_PER_YEAR: Final[float] = 365.0
"""Model year length for order-of-magnitude energy cost."""

HOURS_PER_YEAR: Final[float] = HOURS_PER_DAY * DAYS_PER_YEAR
"""Clock hours in one model year."""


class GroundReferenceConfig(BaseModel):
    """Validated ground-reference assumptions loaded from YAML.

    Every number is strict and finite: a YAML boolean, a quoted number or an
    infinity is refused at load, never priced.
    """

    model_config = ConfigDict(extra="forbid", frozen=True, allow_inf_nan=False)

    scenario_name: str = Field(
        default="Default ground reference scenario",
        description="Human-readable label for the ground reference assumption set.",
    )
    gpu_package_cost_multiplier: float = Field(
        default=DEFAULT_GPU_PACKAGE_COST_MULTIPLIER,
        strict=True,
        gt=ZERO_COST,
        description="Multiplier applied to the space model's anchor-year package cost.",
    )
    facility_shell_fitout_musd_per_mw: float = Field(
        default=DEFAULT_FACILITY_SHELL_FITOUT_MUSD_PER_MW,
        strict=True,
        ge=ZERO_COST,
        description="Facility shell and fit-out allocation per MW, charged to the anchor cohort.",
    )
    racked_power_network_musd_per_gpu_package: float = Field(
        default=DEFAULT_RACKED_POWER_NETWORK_MUSD_PER_GPU_PACKAGE,
        strict=True,
        ge=ZERO_COST,
        description="Racked power and networking allocation per GPU package.",
    )
    energy_price_usd_per_mwh: float = Field(
        default=DEFAULT_ENERGY_PRICE_USD_PER_MWH,
        strict=True,
        ge=ZERO_COST,
        description="Delivered electricity price for the ground cohort.",
    )
    pue: float = Field(
        default=DEFAULT_PUE,
        strict=True,
        ge=MIN_PUE,
        description="Power usage effectiveness applied to IT load.",
    )
    utilization: float = Field(
        default=DEFAULT_UTILIZATION,
        strict=True,
        ge=MIN_UTILIZATION,
        le=MAX_UTILIZATION,
        description=(
            "Average IT-load utilization during the comparison period (the "
            "anchor cohort's service life)."
        ),
    )
    operations_maintenance_musd_per_mw_year: float = Field(
        default=DEFAULT_OPERATIONS_MAINTENANCE_MUSD_PER_MW_YEAR,
        strict=True,
        ge=ZERO_COST,
        description="Annual operations, maintenance, and labor allocation per MW.",
    )
    cooling_cost_musd_per_mw: float = Field(
        default=DEFAULT_COOLING_COST_MUSD_PER_MW,
        strict=True,
        ge=ZERO_COST,
        description="Cooling infrastructure allocation per MW.",
    )


class GroundAssumptionInputTree(BaseModel):
    """Typed ground-reference assumption cells."""

    model_config = ConfigDict(frozen=True)

    gpu_package_cost_multiplier: InputCell = Field(
        ..., description="GPU package cost-basis multiplier."
    )
    facility_shell_fitout_musd_per_mw: InputCell = Field(
        ..., description="Facility shell / fit-out allocation input."
    )
    racked_power_network_musd_per_gpu_package: InputCell = Field(
        ..., description="Racked power and networking allocation input."
    )
    energy_price_usd_per_mwh: InputCell = Field(..., description="Energy-price input.")
    pue: InputCell = Field(..., description="Power-usage-effectiveness input.")
    utilization: InputCell = Field(..., description="Average utilization input.")
    operations_maintenance_musd_per_mw_year: InputCell = Field(
        ..., description="Operations, maintenance, and labor input."
    )
    cooling_cost_musd_per_mw: InputCell = Field(..., description="Cooling cost input.")


@dataclass(frozen=True)
class GroundCostLines:
    """What the ground pays for one cohort over its service life, by line, $M."""

    gpu_packages: float
    facility: float
    racked_power_network: float
    energy: float
    cooling: float
    operations: float

    @property
    def total(self) -> float:
        """The lines' sum, $M over the service life."""
        return (
            self.gpu_packages
            + self.facility
            + self.racked_power_network
            + self.energy
            + self.cooling
            + self.operations
        )


def ground_cost_lines(
    config: GroundReferenceConfig,
    *,
    compute_cost_musd: float,
    gpu_packages: float,
    kw: float,
    service_life_years: float,
) -> GroundCostLines:
    """Price the same GPU packages and power on the ground.

    The one home of the ground's arithmetic: the ground reference prices the
    anchor year's cohort with it, and the space model's price multiplies it.

    Args:
        config: The ground's assumptions.
        compute_cost_musd: What orbit pays for the cohort's GPU packages, $M.
        gpu_packages: The cohort's GPU packages.
        kw: The cohort's installed IT power, kW.
        service_life_years: The years the cohort runs.
    """
    mw = kw / KW_PER_MW
    return GroundCostLines(
        gpu_packages=compute_cost_musd * config.gpu_package_cost_multiplier,
        facility=mw * config.facility_shell_fitout_musd_per_mw,
        racked_power_network=gpu_packages * config.racked_power_network_musd_per_gpu_package,
        energy=(
            kw
            * config.pue
            * config.utilization
            * HOURS_PER_YEAR
            * service_life_years
            / KWH_PER_MWH
            * config.energy_price_usd_per_mwh
            / MUSD_PER_USD
        ),
        cooling=mw * config.cooling_cost_musd_per_mw,
        operations=mw * config.operations_maintenance_musd_per_mw_year * service_life_years,
    )


def _ground_spec(
    *,
    label: str,
    unit: str,
    rationale: str,
    claim_id: str,
    source_status: SourceStatus,
    notes: str | None = None,
) -> CellSpec:
    """Build one ground input's default-value source metadata.

    Every ground input cites its SOURCE_INDEX claim and the ground research
    note (:data:`GROUND_COST_RESEARCH_PATH`).
    """
    return CellSpec(
        label=label,
        unit=unit,
        role=AssumptionRole.DEFAULT,
        source_status=source_status,
        claim_id=claim_id,
        source_note=GROUND_SOURCE_NOTE,
        rationale=rationale,
        notes=notes,
        research_path=GROUND_COST_RESEARCH_PATH,
        research_note=GROUND_RESEARCH_NOTE,
    )


GROUND_INPUT_SPECS: Final[dict[ConfigFieldName, CellSpec]] = {
    "gpu_package_cost_multiplier": _ground_spec(
        label="GPU package cost multiplier",
        unit="ratio",
        rationale="Uses the same GPU package cost basis as the orbital cohort.",
        claim_id=GROUND_GPU_PACKAGE_COST_BOUNDARY_CLAIM_ID,
        source_status=SourceStatus.SCENARIO,
        notes="A value of 1.0 means ground and orbital compute hardware share the same price.",
    ),
    "facility_shell_fitout_musd_per_mw": _ground_spec(
        label="Facility shell and fit-out",
        unit="MUSD/MW",
        rationale="Captures terrestrial building and AI-hall fit-out costs.",
        claim_id=GROUND_FACILITY_FITOUT_CLAIM_ID,
        source_status=SourceStatus.SOURCED_ESTIMATE,
    ),
    "racked_power_network_musd_per_gpu_package": _ground_spec(
        label="Racked power and networking",
        unit="MUSD/package",
        rationale="Captures non-GPU rack-side electrical and network integration.",
        claim_id=GROUND_RACKED_POWER_NETWORK_CLAIM_ID,
        source_status=SourceStatus.SCENARIO,
    ),
    "energy_price_usd_per_mwh": _ground_spec(
        label="Energy price",
        unit="USD/MWh",
        rationale=(
            "Turns IT load, PUE, and utilization into an energy cost over the comparison period."
        ),
        claim_id=GROUND_ENERGY_PRICE_CLAIM_ID,
        source_status=SourceStatus.SOURCED_ESTIMATE,
    ),
    "pue": _ground_spec(
        label="PUE",
        unit="ratio",
        rationale="Converts IT load into total facility electricity consumption.",
        claim_id=GROUND_PUE_CLAIM_ID,
        source_status=SourceStatus.SCENARIO,
    ),
    "utilization": _ground_spec(
        label="Utilization",
        unit="fraction",
        rationale="Energy cost scales with the average utilized IT load.",
        claim_id=GROUND_UTILIZATION_CLAIM_ID,
        source_status=SourceStatus.SCENARIO,
    ),
    "operations_maintenance_musd_per_mw_year": _ground_spec(
        label="Operations, maintenance, and labor",
        unit="MUSD/MW-year",
        rationale="Keeps recurring terrestrial support cost explicit.",
        claim_id=GROUND_OPERATIONS_MAINTENANCE_CLAIM_ID,
        source_status=SourceStatus.SCENARIO,
        notes="Labor is represented in this line rather than as a separate cost component.",
    ),
    "cooling_cost_musd_per_mw": _ground_spec(
        label="Cooling infrastructure",
        unit="MUSD/MW",
        rationale="Represents liquid-cooling and heat-rejection infrastructure.",
        claim_id=GROUND_COOLING_CLAIM_ID,
        source_status=SourceStatus.SCENARIO,
    ),
}
"""Default-value source metadata for each ground input, keyed by config field."""


def ground_config_from_dict(data: dict[str, Any]) -> GroundReferenceConfig:
    """Build a :class:`GroundReferenceConfig` from parsed YAML data.

    Args:
        data: YAML mapping parsed from a ground-reference scenario file.

    Returns:
        A frozen ground-reference config.

    Raises:
        ValueError: If the YAML root is not a mapping.
    """
    if not isinstance(data, dict):
        raise ValueError("ground config root must be a mapping (a YAML object)")
    return GroundReferenceConfig.model_validate(data)


def load_ground_config(path: str | Path) -> GroundReferenceConfig:
    """Load and validate ground-reference assumptions from YAML.

    The file is read through the shared
    :func:`common.file_io.load_yaml_mapping`; an empty file takes every
    default.

    Args:
        path: Filesystem path to the ground-reference YAML scenario.

    Returns:
        A validated :class:`GroundReferenceConfig`.

    Raises:
        common.file_io.ModelFileError: If the file is missing, unreadable,
            malformed, or not a YAML mapping.
        pydantic.ValidationError: If the content is not a valid ground config.
    """
    return ground_config_from_dict(load_yaml_mapping(Path(path)))


def default_ground_config() -> GroundReferenceConfig:
    """Build the fully named default config for mypy-strict Pydantic calls."""
    return GroundReferenceConfig(
        scenario_name="Default ground reference scenario",
        gpu_package_cost_multiplier=DEFAULT_GPU_PACKAGE_COST_MULTIPLIER,
        facility_shell_fitout_musd_per_mw=DEFAULT_FACILITY_SHELL_FITOUT_MUSD_PER_MW,
        racked_power_network_musd_per_gpu_package=(
            DEFAULT_RACKED_POWER_NETWORK_MUSD_PER_GPU_PACKAGE
        ),
        energy_price_usd_per_mwh=DEFAULT_ENERGY_PRICE_USD_PER_MWH,
        pue=DEFAULT_PUE,
        utilization=DEFAULT_UTILIZATION,
        operations_maintenance_musd_per_mw_year=(DEFAULT_OPERATIONS_MAINTENANCE_MUSD_PER_MW_YEAR),
        cooling_cost_musd_per_mw=DEFAULT_COOLING_COST_MUSD_PER_MW,
    )
