"""Filesystem-safe run and snapshot IDs."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4


def new_state_id(now: datetime | None = None) -> str:
    """Create a UTC time-sortable collision-resistant ID."""

    instant = (now or datetime.now(UTC)).astimezone(UTC)
    prefix = instant.strftime("%Y%m%dT%H%M%S%fZ")
    return f"{prefix}-{uuid4().hex}"
