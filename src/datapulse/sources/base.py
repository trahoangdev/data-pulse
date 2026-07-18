"""Source retriever protocol."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from datapulse.sources.models import RetrievedSource


class SourceRetriever(Protocol):
    """Retrieve source bytes into a controlled temporary directory."""

    def retrieve(self, temporary_directory: Path) -> RetrievedSource:
        """Retrieve and hash source bytes."""

        ...
