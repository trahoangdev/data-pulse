"""Baseline pointer model."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict


class BaselinePointer(BaseModel):
    """Current accepted baseline pointer."""

    model_config = ConfigDict(extra="forbid")

    state_schema_version: Literal["1"]
    dataset_id: str
    run_id: str
    snapshot_id: str
    snapshot_sha256: str
    acceptance_mode: Literal["automatic", "manual"]
    selected_at: datetime
