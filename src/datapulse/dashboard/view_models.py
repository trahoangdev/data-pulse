"""Bounded dashboard API view models."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

DashboardResult = Literal["PASSED", "FAILED", "FATAL", "INTERNAL_ERROR"]


class ApiModel(BaseModel):
    """Strict API model base."""

    model_config = ConfigDict(extra="forbid")


class FindingCounts(ApiModel):
    """Finding totals by canonical severity."""

    info: int = Field(ge=0)
    warning: int = Field(ge=0)
    error: int = Field(ge=0)
    fatal: int = Field(ge=0)


class LatestRun(ApiModel):
    """Bounded latest-run projection."""

    run_id: str
    completed_at: datetime
    result: DashboardResult
    exit_code: int
    row_count: int | None
    finding_counts: FindingCounts


class DatasetSummary(ApiModel):
    """Overview row for one dataset."""

    dataset_id: str
    name: str
    description: str | None
    owner: str | None
    tags: list[str]
    latest_run: LatestRun
    baseline_run_id: str | None


class Diagnostic(ApiModel):
    """Bounded sanitized discovery diagnostic."""

    code: str
    message: str


class DatasetList(ApiModel):
    """Paginated dataset response."""

    items: list[DatasetSummary]
    next_cursor: str | None = None
    total: int
    diagnostics: list[Diagnostic] = Field(default_factory=list[Diagnostic], max_length=20)


class BaselineView(ApiModel):
    """Safe baseline pointer view."""

    state_schema_version: Literal["1"]
    dataset_id: str
    run_id: str
    snapshot_id: str
    snapshot_sha256: str
    acceptance_mode: Literal["automatic", "manual"]
    selected_at: datetime


class DatasetDetail(DatasetSummary):
    """Dataset summary plus current baseline."""

    baseline: BaselineView | None


class RunSummary(ApiModel):
    """Dataset history row."""

    run_id: str
    completed_at: datetime
    result: DashboardResult
    exit_code: int
    row_count: int | None
    column_count: int | None
    finding_counts: FindingCounts
    is_baseline: bool


class RunList(ApiModel):
    """Paginated run history."""

    items: list[RunSummary]
    next_cursor: str | None = None
    total: int


class BaselineEligibility(ApiModel):
    """Manual baseline eligibility projection."""

    eligible: bool
    reason_code: str | None


class RunDetail(ApiModel):
    """Bounded run view before the full report."""

    run_id: str
    dataset_id: str
    dataset_name: str
    started_at: datetime
    completed_at: datetime
    result: DashboardResult
    exit_code: int
    finding_counts: FindingCounts
    row_count: int | None
    column_count: int | None
    baseline_run_id: str | None
    is_baseline: bool
    baseline_eligibility: BaselineEligibility
    report_available: bool


class BaselineAcceptRequest(ApiModel):
    """Guarded manual baseline mutation body."""

    target_run_id: str
    expected_baseline_run_id: str | None
