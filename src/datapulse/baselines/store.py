"""Baseline store boundary."""

from __future__ import annotations

from pathlib import Path

from datapulse.baselines.models import BaselinePointer


class BaselineStore:
    """Read and update baseline pointers under a dataset lock."""

    def __init__(self, state_directory: Path) -> None:
        self.state_directory = state_directory

    def get(self, dataset_id: str) -> BaselinePointer | None:
        """Return the current pointer."""

        del dataset_id
        return None
