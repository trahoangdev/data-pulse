"""Expected domain errors shared by CLI and orchestration."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class DataPulseError(Exception):
    """Base class for expected, user-facing failures."""

    code: str
    message: str
    exit_code: int = 2

    def __str__(self) -> str:
        return self.message


class SpecificationError(DataPulseError):
    """Specification loading or validation failed."""


class SourceError(DataPulseError):
    """Source retrieval failed."""


class SnapshotError(DataPulseError):
    """Snapshot persistence failed."""


class ParseError(DataPulseError):
    """Source bytes could not be parsed."""


class ProfileError(DataPulseError):
    """Profile generation failed."""


class ValidationError(DataPulseError):
    """Validation completed with contract findings."""


class ComparisonError(DataPulseError):
    """Baseline comparison failed."""


class ReportingError(DataPulseError):
    """Required report persistence failed."""


class StateError(DataPulseError):
    """Filesystem state operation failed."""
