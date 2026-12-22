"""Architecture guard: the engineering model carries no Starship, market-share or demand machinery.

A raw text scan of every communications source file, subpackages included, and of the default
scenario (ADR 012): the tokens must never appear at all, in prose either.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

# Anchored from this file: the scan below reads the list at import, before any fixture exists.
# The default scenario comes from the ``iridium_yaml`` fixture.
_COMMS_SRC = Path(__file__).resolve().parents[2] / "src" / "communications"

_COMMS_SRC_FILES = sorted(_COMMS_SRC.rglob("*.py"))

# The forbidden config-time tokens (case-insensitive), scanned in the comms src and
# the default scenario YAML. The promoted output JSON
# (communications/models/iridium/default.json) is not token-scanned here.
_FORBIDDEN_TOKENS = [
    "starship",
    "capture_share",
    "share_pct",
    "market_share",
    "market_size",
    "market_growth",
    "compute_market_size",
    "adoption",
    "take_rate",
    "uptake",
]


@pytest.mark.parametrize("token", _FORBIDDEN_TOKENS)
def test_no_forbidden_token_in_comms_src(token: str) -> None:
    """No forbidden capture-share / market-size / demand-lever token appears in comms src.

    Prose comments stating demand is assumed are allowed to mention 'demand'
    itself, but the specific machinery tokens above must not appear at all (they
    are field names, function names, or YAML keys when present).
    """
    pattern = re.compile(token, re.IGNORECASE)
    for src_file in _COMMS_SRC_FILES:
        found = pattern.search(src_file.read_text(encoding="utf-8"))
        assert not found, f"{token} found in {src_file.relative_to(_COMMS_SRC)}"


@pytest.mark.parametrize("token", _FORBIDDEN_TOKENS)
def test_no_forbidden_token_in_default_yaml(token: str, iridium_yaml: Path) -> None:
    """No forbidden token appears in the default comms scenario YAML (iridium.yaml)."""
    pattern = re.compile(token, re.IGNORECASE)
    assert not pattern.search(iridium_yaml.read_text()), f"{token} found in iridium.yaml"


def test_comms_src_files_discovered() -> None:
    # Guard against the glob silently matching nothing (which would make the
    # parametrized tests vacuously pass).
    names = {p.name for p in _COMMS_SRC_FILES}
    assert {"__init__.py", "config.py", "constants.py"} <= names
