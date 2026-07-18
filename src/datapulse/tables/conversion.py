"""Declared-type conversion boundary."""

from __future__ import annotations

from datapulse.tables.models import ParsedTable


def convert_declared_columns(table: ParsedTable) -> ParsedTable:
    """Return table with declared typed/error vectors."""

    raise NotImplementedError("Declared conversions are introduced by M1A/M1B.")
