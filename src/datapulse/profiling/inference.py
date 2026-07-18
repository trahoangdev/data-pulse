"""Inference policy boundary."""

from __future__ import annotations

from datapulse.profiling.models import TableProfile
from datapulse.tables.models import ParsedTable


def profile_table(table: ParsedTable) -> TableProfile:
    """Apply inference policy v1 and build a deterministic profile."""

    raise NotImplementedError("Inference/profile behavior is introduced by M1B.")
