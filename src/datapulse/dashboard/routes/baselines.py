"""Baseline read and mutation route skeleton."""

from __future__ import annotations

from fastapi import APIRouter, Depends

from datapulse.dashboard.discovery import DashboardRepository
from datapulse.dashboard.errors import DashboardApiError
from datapulse.dashboard.routes.dependencies import repository
from datapulse.dashboard.view_models import BaselineAcceptRequest, BaselineView

router = APIRouter()


@router.get("/datasets/{dataset_id}/baseline", response_model=BaselineView)
def get_baseline(
    dataset_id: str,
    store: DashboardRepository = Depends(repository),
) -> BaselineView:
    """Return the current baseline pointer."""

    baseline = store.get_baseline(dataset_id)
    if baseline is None:
        raise DashboardApiError(404, "baseline_not_found", "Dataset has no baseline.")
    return baseline


@router.post("/datasets/{dataset_id}/baseline", response_model=BaselineView)
def accept_baseline(dataset_id: str, request: BaselineAcceptRequest) -> BaselineView:
    """Reserve the guarded mutation route for D4 implementation."""

    del dataset_id, request
    raise DashboardApiError(
        422,
        "baseline_ineligible",
        "Baseline acceptance is not available in the implementation scaffold.",
    )
