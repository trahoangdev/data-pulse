"""Typed dashboard API errors."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from pydantic import BaseModel, ConfigDict


@dataclass(slots=True)
class DashboardApiError(Exception):
    """Expected API error translated to a stable envelope."""

    status_code: int
    code: str
    message: str


class ErrorDetail(BaseModel):
    """Safe error details."""

    model_config = ConfigDict(extra="forbid")

    code: str
    message: str
    correlation_id: str


class ErrorEnvelope(BaseModel):
    """Versioned expected-error envelope."""

    model_config = ConfigDict(extra="forbid")

    error: ErrorDetail


def error_envelope(error: DashboardApiError) -> ErrorEnvelope:
    """Create a safe response payload with a local correlation ID."""

    return ErrorEnvelope(
        error=ErrorDetail(
            code=error.code,
            message=error.message,
            correlation_id=uuid4().hex,
        )
    )
