"""Source retrieval models."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True, slots=True)
class RetrievedSource:
    """Completed source retrieval result."""

    temporary_path: Path
    byte_count: int
    sha256: str
    metadata: dict[str, str] = field(default_factory=dict[str, str])
