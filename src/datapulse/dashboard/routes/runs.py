"""Run summary and canonical report routes."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from datapulse.dashboard.discovery import DashboardRepository
from datapulse.dashboard.routes.dependencies import repository
from datapulse.dashboard.view_models import RunDetail

router = APIRouter()


@router.get("/runs/{run_id}", response_model=RunDetail)
def get_run(
    run_id: str,
    store: DashboardRepository = Depends(repository),
) -> RunDetail:
    """Return a bounded run summary."""

    return store.get_run(run_id)


@router.get("/runs/{run_id}/report")
def get_report(
    run_id: str,
    store: DashboardRepository = Depends(repository),
) -> JSONResponse:
    """Return canonical redacted report JSON."""

    report: dict[str, Any] = store.get_report(run_id)
    return JSONResponse(content=report)
