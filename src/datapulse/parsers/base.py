"""Parser protocol."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from datapulse.tables.models import ParsedTable


class TableParser(Protocol):
    """Parse immutable source bytes into a ParsedTable."""

    def parse(self, source_path: Path) -> ParsedTable:
        """Parse one source snapshot."""

        ...
