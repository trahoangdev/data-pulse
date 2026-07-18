"""Immutable inputs shared across pipeline stages."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class RunContext:
    """Resolved runtime inputs for one check."""

    specification_path: Path
    working_directory: Path
    state_directory: Path
    source_override: Path | None = None
