"""XLSX parser scaffold."""

from __future__ import annotations

from pathlib import Path

from datapulse.tables.models import ParsedTable


class XlsxParser:
    """Parse XLSX values and cached formula results without evaluation."""

    def parse(self, source_path: Path) -> ParsedTable:
        """Parse XLSX snapshot."""

        del source_path
        raise NotImplementedError("XLSX parsing is introduced by M2.")
