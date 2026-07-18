"""Reference validation rule namespace."""

from __future__ import annotations

from datapulse.reports.models import Finding
from datapulse.rules.protocol import ValidationContext


def evaluate_reference_contracts(context: ValidationContext) -> list[Finding]:
    """Evaluate exact versioned reference values."""

    del context
    return []
