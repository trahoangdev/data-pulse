"""FastAPI dashboard dependencies."""

from __future__ import annotations

from fastapi import Request

from datapulse.dashboard.config import DashboardConfig
from datapulse.dashboard.discovery import DashboardRepository


def repository(request: Request) -> DashboardRepository:
    """Return process repository."""

    value = request.app.state.repository
    if not isinstance(value, DashboardRepository):
        raise RuntimeError("Dashboard repository is not configured.")
    return value


def config(request: Request) -> DashboardConfig:
    """Return process configuration."""

    value = request.app.state.config
    if not isinstance(value, DashboardConfig):
        raise RuntimeError("Dashboard config is not configured.")
    return value
