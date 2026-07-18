"""Snapshot transaction boundary."""

from __future__ import annotations

from pathlib import Path

from datapulse.snapshots.models import SnapshotMetadata
from datapulse.sources.models import RetrievedSource


class SnapshotStore:
    """Commit immutable retrieved bytes and metadata."""

    def __init__(self, state_directory: Path) -> None:
        self.state_directory = state_directory

    def commit(self, dataset_id: str, retrieved: RetrievedSource) -> SnapshotMetadata:
        """Atomically commit one snapshot."""

        del dataset_id, retrieved
        raise NotImplementedError("Snapshot transactions are introduced by M1A.")
