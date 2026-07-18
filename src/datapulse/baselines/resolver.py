"""Baseline selection boundary."""

from __future__ import annotations

from datapulse.baselines.models import BaselinePointer


def resolve_baseline(dataset_id: str) -> BaselinePointer | None:
    """Resolve the baseline fixed for a run."""

    del dataset_id
    return None
