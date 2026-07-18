"""Rule protocol and immutable validation context."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from datapulse.reports.models import Finding
from datapulse.tables.models import ParsedTable


@dataclass(frozen=True, slots=True)
class ValidationContext:
    """Inputs shared by built-in rules."""

    dataset_id: str
    table: ParsedTable
    sample_limit: int


class Rule(Protocol):
    """Built-in validation rule contract."""

    @property
    def rule_id(self) -> str:
        """Stable configured/generated rule ID."""

        ...

    def evaluate(self, context: ValidationContext) -> list[Finding]:
        """Evaluate without mutating shared table state."""

        ...
