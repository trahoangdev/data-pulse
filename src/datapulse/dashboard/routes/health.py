"""Health and frontend bootstrap routes."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict

from datapulse.dashboard.config import DashboardConfig
from datapulse.dashboard.routes.dependencies import config

router = APIRouter()


class HealthResponse(BaseModel):
    """Readiness payload."""

    model_config = ConfigDict(extra="forbid")

    status: Literal["ok"] = "ok"
    api_version: Literal["1"] = "1"


class Capabilities(BaseModel):
    """Dashboard capability flags."""

    baseline_accept: bool = False
    raw_report_download: bool = True


class BootstrapResponse(BaseModel):
    """Same-origin frontend bootstrap payload."""

    api_version: Literal["1"] = "1"
    csrf_token: str
    default_locale: Literal["vi"] = "vi"
    supported_locales: tuple[Literal["vi"], Literal["en"]] = ("vi", "en")
    capabilities: Capabilities


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Report API readiness."""

    return HealthResponse()


@router.get("/bootstrap", response_model=BootstrapResponse)
def bootstrap(settings: DashboardConfig = Depends(config)) -> BootstrapResponse:
    """Return same-origin runtime capabilities."""

    return BootstrapResponse(
        csrf_token=settings.csrf_token,
        capabilities=Capabilities(),
    )
