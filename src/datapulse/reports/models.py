"""Report-facing domain primitives."""

from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class Severity(StrEnum):
    """Finding severity."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    FATAL = "fatal"


class Result(StrEnum):
    """Canonical run result."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    FATAL = "FATAL"
    INTERNAL_ERROR = "INTERNAL_ERROR"


class Finding(BaseModel):
    """Stable machine-readable finding skeleton."""

    model_config = ConfigDict(extra="forbid")

    code: str
    stage: str
    severity: Severity
    message: str
    rule_id: str | None = None
    column: str | None = None
    columns: list[str] | None = None
    count: int = Field(default=0, ge=0)
    samples: list[dict[str, Any]] = Field(default_factory=list[dict[str, Any]])
