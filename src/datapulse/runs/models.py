"""Run state primitives."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class RunStatus(StrEnum):
    """Persistent run lifecycle state."""

    RUNNING = "running"
    COMPLETED = "completed"
    FATAL = "fatal"
    INTERNAL_ERROR = "internal_error"


class RunRecord(BaseModel):
    """Minimal persistent run record."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    dataset_id: str | None
    status: RunStatus
    started_at: datetime
    completed_at: datetime | None = None
    report_path: str | None = None
