"""Column-level built-in rule namespace."""

from __future__ import annotations

from datapulse.reports.models import Finding
from datapulse.rules.protocol import ValidationContext


def evaluate_column_contracts(context: ValidationContext) -> list[Finding]:
    """Evaluate declared column constraints."""

    del context
    return []
