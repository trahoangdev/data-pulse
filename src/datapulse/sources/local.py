"""Local source adapter scaffold."""

from __future__ import annotations

from pathlib import Path

from datapulse.sources.models import RetrievedSource


class LocalSourceRetriever:
    """Copy and hash a regular local file."""

    def __init__(self, source_path: Path) -> None:
        self.source_path = source_path

    def retrieve(self, temporary_directory: Path) -> RetrievedSource:
        """Copy configured local source."""

        del temporary_directory
        raise NotImplementedError("Local retrieval is introduced by M1A.")
