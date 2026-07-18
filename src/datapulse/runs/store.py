"""Filesystem run-store boundary."""

from __future__ import annotations

from pathlib import Path

from datapulse.runs.models import RunRecord


class RunStore:
    """Persist and retrieve run records."""

    def __init__(self, state_directory: Path) -> None:
        self.state_directory = state_directory

    def get(self, dataset_id: str, run_id: str) -> RunRecord | None:
        """Return a run record when present."""

        del dataset_id, run_id
        return None
