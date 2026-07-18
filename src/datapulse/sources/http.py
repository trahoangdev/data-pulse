"""HTTP streaming source adapter scaffold."""

from __future__ import annotations

from pathlib import Path

from datapulse.sources.models import RetrievedSource


class HttpSourceRetriever:
    """Retrieve HTTP/HTTPS bytes with bounded synchronous streaming."""

    def __init__(self, url: str) -> None:
        self.url = url

    def retrieve(self, temporary_directory: Path) -> RetrievedSource:
        """Retrieve configured HTTP source."""

        del temporary_directory
        raise NotImplementedError("HTTP retrieval is introduced by M2.")
