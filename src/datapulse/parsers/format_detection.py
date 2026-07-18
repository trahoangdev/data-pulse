"""Configured-format byte preflight."""

from __future__ import annotations

from pathlib import Path
from typing import Literal


def detect_format(path: Path) -> Literal["csv", "xlsx", "unknown"]:
    """Detect a narrow source format from immutable bytes."""

    with path.open("rb") as stream:
        prefix = stream.read(4)
    if prefix.startswith(b"PK\x03\x04"):
        return "xlsx"
    if b"\x00" not in prefix:
        return "csv"
    return "unknown"
