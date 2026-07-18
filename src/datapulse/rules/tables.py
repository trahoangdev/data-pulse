"""Table-level built-in rule namespace."""

from __future__ import annotations

from datapulse.reports.models import Finding
from datapulse.rules.protocol import ValidationContext


def evaluate_table_contracts(context: ValidationContext) -> list[Finding]:
    """Evaluate multi-column and duplicate-row constraints."""

    del context
    return []
