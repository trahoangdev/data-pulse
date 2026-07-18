"""Deterministic finding ordering."""

from __future__ import annotations

from datapulse.reports.models import Finding

_SEVERITY_ORDER = {"fatal": 0, "error": 1, "warning": 2, "info": 3}


def order_findings(findings: list[Finding]) -> list[Finding]:
    """Return a stable report order without mutating input."""

    return sorted(
        findings,
        key=lambda item: (
            _SEVERITY_ORDER[item.severity.value],
            item.stage,
            item.rule_id or "",
            item.code,
            item.column or "",
        ),
    )
