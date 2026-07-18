"""CSV parser scaffold."""

from __future__ import annotations

from pathlib import Path

from datapulse.tables.models import ParsedTable


class CsvParser:
    """Parse configured CSV records while retaining raw values."""

    def parse(self, source_path: Path) -> ParsedTable:
        """Parse CSV snapshot."""

        del source_path
        raise NotImplementedError("CSV parsing is introduced by M1A.")
