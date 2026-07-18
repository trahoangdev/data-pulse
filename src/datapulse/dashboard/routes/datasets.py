"""Dataset overview and history routes."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from datapulse.dashboard.discovery import DashboardRepository
from datapulse.dashboard.routes.dependencies import repository
from datapulse.dashboard.view_models import DatasetDetail, DatasetList, RunList

router = APIRouter()


@router.get("/datasets", response_model=DatasetList)
def list_datasets(
    q: Annotated[str | None, Query(max_length=200)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
    store: DashboardRepository = Depends(repository),
) -> DatasetList:
    """List deterministic dataset summaries."""

    return store.list_datasets(query=q, limit=limit)


@router.get("/datasets/{dataset_id}", response_model=DatasetDetail)
def get_dataset(
    dataset_id: str,
    store: DashboardRepository = Depends(repository),
) -> DatasetDetail:
    """Return one dataset detail."""

    return store.get_dataset(dataset_id)


@router.get("/datasets/{dataset_id}/runs", response_model=RunList)
def list_runs(
    dataset_id: str,
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
    store: DashboardRepository = Depends(repository),
) -> RunList:
    """List one dataset's terminal runs."""

    return store.list_runs(dataset_id, limit=limit)
