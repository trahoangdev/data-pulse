"""Shared test fixtures."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def golden_failed_report() -> dict[str, object]:
    """Load the producer-owned failed golden report."""

    path = ROOT / "docs" / "specs" / "001-core-monitor" / "examples" / "report-failed.json"
    value: object = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(value, dict)
    return cast(dict[str, object], value)
