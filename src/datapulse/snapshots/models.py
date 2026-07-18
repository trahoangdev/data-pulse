"""Snapshot metadata model."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SnapshotMetadata(BaseModel):
    """Immutable source snapshot metadata."""

    model_config = ConfigDict(extra="forbid")

    snapshot_id: str
    dataset_id: str
    sha256: str
    byte_count: int
    created_at: datetime
    source_kind: str
