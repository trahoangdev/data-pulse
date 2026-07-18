"""Canonical JSON report persistence boundary."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from datapulse.state.atomic import write_json_atomic


def write_report(path: Path, report: dict[str, Any]) -> None:
    """Persist a canonical report atomically."""

    write_json_atomic(path, report)
