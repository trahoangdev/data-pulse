"""Specification-to-rule compiler boundary."""

from __future__ import annotations

from datapulse.rules.protocol import Rule
from datapulse.specs.models import DatasetSpecification


def compile_rules(specification: DatasetSpecification) -> list[Rule]:
    """Compile implicit and explicit built-in rules."""

    del specification
    return []
