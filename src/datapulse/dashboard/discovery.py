"""Read-only dashboard projections over canonical core reports."""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, cast

from datapulse.dashboard.errors import DashboardApiError
from datapulse.dashboard.view_models import (
    BaselineEligibility,
    BaselineView,
    DashboardResult,
    DatasetDetail,
    DatasetList,
    DatasetSummary,
    Diagnostic,
    FindingCounts,
    LatestRun,
    RunDetail,
    RunList,
    RunSummary,
)

MAX_REPORT_BYTES = 16 * 1024 * 1024


class DashboardRepository:
    """Discover validated report projections without exposing filesystem paths."""

    def __init__(self, state_directory: Path) -> None:
        self._state_directory = state_directory.resolve()
        self._reports_directory = self._state_directory / "reports"
        self._baselines_directory = self._state_directory / "baselines"

    def list_datasets(self, *, query: str | None = None, limit: int = 25) -> DatasetList:
        """Return deterministic latest-run summaries."""

        reports, diagnostics = self._load_reports()
        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for report in reports:
            dataset = self._mapping(report, "dataset")
            dataset_id = dataset.get("id")
            if isinstance(dataset_id, str):
                grouped[dataset_id].append(report)

        items: list[DatasetSummary] = []
        normalized_query = (query or "").casefold()
        for dataset_id, candidates in grouped.items():
            latest = max(candidates, key=self._report_order)
            item = self._dataset_summary(dataset_id, latest)
            if normalized_query and normalized_query not in (
                f"{item.dataset_id} {item.name} {' '.join(item.tags)}".casefold()
            ):
                continue
            items.append(item)
        items.sort(
            key=lambda item: (item.latest_run.completed_at, item.latest_run.run_id),
            reverse=True,
        )
        return DatasetList(
            items=items[:limit],
            total=len(items),
            diagnostics=diagnostics[:20],
        )

    def get_dataset(self, dataset_id: str) -> DatasetDetail:
        """Return a dataset detail projection."""

        items = self.list_datasets(limit=100).items
        for item in items:
            if item.dataset_id == dataset_id:
                baseline = self.get_baseline(dataset_id, required=False)
                return DatasetDetail(**item.model_dump(), baseline=baseline)
        raise DashboardApiError(404, "dataset_not_found", "Dataset was not found.")

    def list_runs(self, dataset_id: str, *, limit: int = 25) -> RunList:
        """Return newest terminal runs for one dataset."""

        reports, _ = self._load_reports()
        baseline = self.get_baseline(dataset_id, required=False)
        matching = [
            report for report in reports if self._mapping(report, "dataset").get("id") == dataset_id
        ]
        matching.sort(key=self._report_order, reverse=True)
        if not matching:
            raise DashboardApiError(404, "dataset_not_found", "Dataset was not found.")
        items = [
            self._run_summary(report, baseline.run_id if baseline is not None else None)
            for report in matching[:limit]
        ]
        return RunList(items=items, total=len(matching))

    def get_run(self, run_id: str) -> RunDetail:
        """Return a bounded run projection."""

        report = self.get_report(run_id)
        dataset = self._mapping(report, "dataset")
        run = self._mapping(report, "run")
        dataset_id = self._required_string(dataset, "id")
        baseline = self.get_baseline(dataset_id, required=False)
        profile_mapping = self._optional_mapping(report.get("profile"))
        summary = self._mapping(report, "summary")
        counts = self._finding_counts(summary)
        exit_code = run.get("exit_code")
        if not isinstance(exit_code, int):
            exit_code = 2
        eligible = run.get("status") == "completed" and exit_code in {0, 1}
        return RunDetail(
            run_id=self._required_string(run, "id"),
            dataset_id=dataset_id,
            dataset_name=self._required_string(dataset, "name"),
            started_at=self._required_datetime(run, "started_at"),
            completed_at=self._required_datetime(run, "completed_at"),
            result=self._result(summary),
            exit_code=exit_code,
            finding_counts=counts,
            row_count=self._optional_int(profile_mapping.get("row_count")),
            column_count=self._column_count(profile_mapping),
            baseline_run_id=baseline.run_id if baseline is not None else None,
            is_baseline=baseline is not None and baseline.run_id == run_id,
            baseline_eligibility=BaselineEligibility(
                eligible=eligible,
                reason_code=None if eligible else "unsupported_status",
            ),
            report_available=True,
        )

    def get_report(self, run_id: str) -> dict[str, Any]:
        """Return one parsed canonical report."""

        reports, _ = self._load_reports()
        for report in reports:
            if self._mapping(report, "run").get("id") == run_id:
                return report
        raise DashboardApiError(404, "run_not_found", "Run was not found.")

    def get_baseline(self, dataset_id: str, *, required: bool = True) -> BaselineView | None:
        """Return a validated safe baseline view."""

        path = self._baselines_directory / f"{dataset_id}.json"
        if not self._is_contained_regular_file(path):
            if required:
                raise DashboardApiError(404, "baseline_not_found", "Dataset has no baseline.")
            return None
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
            return BaselineView.model_validate(value)
        except (OSError, ValueError):
            if required:
                raise DashboardApiError(
                    503,
                    "state_unavailable",
                    "Baseline state is unavailable.",
                ) from None
            return None

    def _load_reports(self) -> tuple[list[dict[str, Any]], list[Diagnostic]]:
        reports: list[dict[str, Any]] = []
        diagnostics: list[Diagnostic] = []
        if not self._reports_directory.is_dir():
            return reports, diagnostics
        for path in sorted(self._reports_directory.glob("*/*.json")):
            if path.parent.name == "_invalid":
                continue
            if not self._is_contained_regular_file(path):
                continue
            try:
                if path.stat().st_size > MAX_REPORT_BYTES:
                    raise ValueError("Report exceeds dashboard size limit.")
                parsed: object = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(parsed, dict):
                    raise ValueError("Unsupported report.")
                value = cast(dict[str, Any], parsed)
                if value.get("report_schema_version") != "1":
                    raise ValueError("Unsupported report.")
                self._required_string(self._mapping(value, "run"), "id")
                self._required_string(self._mapping(value, "dataset"), "id")
                reports.append(value)
            except (OSError, ValueError, TypeError):
                if len(diagnostics) < 20:
                    diagnostics.append(
                        Diagnostic(
                            code="malformed_report_skipped",
                            message="One report was skipped because it is invalid.",
                        )
                    )
        return reports, diagnostics

    def _dataset_summary(self, dataset_id: str, report: dict[str, Any]) -> DatasetSummary:
        dataset = self._mapping(report, "dataset")
        baseline = self.get_baseline(dataset_id, required=False)
        tags_value = dataset.get("tags")
        tags = cast(list[object], tags_value) if isinstance(tags_value, list) else []
        return DatasetSummary(
            dataset_id=dataset_id,
            name=self._required_string(dataset, "name"),
            description=self._optional_string(dataset.get("description")),
            owner=self._optional_string(dataset.get("owner")),
            tags=[tag for tag in tags if isinstance(tag, str)],
            latest_run=self._latest_run(report),
            baseline_run_id=baseline.run_id if baseline is not None else None,
        )

    def _latest_run(self, report: dict[str, Any]) -> LatestRun:
        run = self._mapping(report, "run")
        summary = self._mapping(report, "summary")
        profile_mapping = self._optional_mapping(report.get("profile"))
        exit_code = run.get("exit_code")
        return LatestRun(
            run_id=self._required_string(run, "id"),
            completed_at=self._required_datetime(run, "completed_at"),
            result=self._result(summary),
            exit_code=exit_code if isinstance(exit_code, int) else 2,
            row_count=self._optional_int(profile_mapping.get("row_count")),
            finding_counts=self._finding_counts(summary),
        )

    def _run_summary(self, report: dict[str, Any], baseline_run_id: str | None) -> RunSummary:
        run = self._mapping(report, "run")
        profile_mapping = self._optional_mapping(report.get("profile"))
        summary = self._mapping(report, "summary")
        run_id = self._required_string(run, "id")
        exit_code = run.get("exit_code")
        return RunSummary(
            run_id=run_id,
            completed_at=self._required_datetime(run, "completed_at"),
            result=self._result(summary),
            exit_code=exit_code if isinstance(exit_code, int) else 2,
            row_count=self._optional_int(profile_mapping.get("row_count")),
            column_count=self._column_count(profile_mapping),
            finding_counts=self._finding_counts(summary),
            is_baseline=run_id == baseline_run_id,
        )

    @staticmethod
    def _mapping(value: dict[str, Any], key: str) -> dict[str, Any]:
        item = value.get(key)
        if not isinstance(item, dict):
            raise ValueError(f"Missing object: {key}")
        return cast(dict[str, Any], item)

    @staticmethod
    def _optional_mapping(value: object) -> dict[str, Any]:
        if not isinstance(value, dict):
            return {}
        return cast(dict[str, Any], value)

    @staticmethod
    def _required_string(value: dict[str, Any], key: str) -> str:
        item = value.get(key)
        if not isinstance(item, str) or not item:
            raise ValueError(f"Missing string: {key}")
        return item

    @staticmethod
    def _required_datetime(value: dict[str, Any], key: str) -> datetime:
        return datetime.fromisoformat(
            DashboardRepository._required_string(value, key).replace("Z", "+00:00")
        )

    @staticmethod
    def _optional_string(value: object) -> str | None:
        return value if isinstance(value, str) else None

    @staticmethod
    def _optional_int(value: object) -> int | None:
        return value if isinstance(value, int) else None

    @staticmethod
    def _column_count(profile: dict[str, Any]) -> int | None:
        columns = profile.get("columns")
        return len(cast(list[object], columns)) if isinstance(columns, list) else None

    @staticmethod
    def _result(summary: dict[str, Any]) -> DashboardResult:
        result = summary.get("result")
        if result not in {"PASSED", "FAILED", "FATAL", "INTERNAL_ERROR"}:
            raise ValueError("Invalid result.")
        return cast(DashboardResult, result)

    @staticmethod
    def _finding_counts(summary: dict[str, Any]) -> FindingCounts:
        counts = summary.get("by_severity")
        values = cast(dict[str, object], counts) if isinstance(counts, dict) else {}
        return FindingCounts(
            info=DashboardRepository._optional_int(values.get("info")) or 0,
            warning=DashboardRepository._optional_int(values.get("warning")) or 0,
            error=DashboardRepository._optional_int(values.get("error")) or 0,
            fatal=DashboardRepository._optional_int(values.get("fatal")) or 0,
        )

    @staticmethod
    def _report_order(report: dict[str, Any]) -> tuple[datetime, str]:
        run = DashboardRepository._mapping(report, "run")
        return (
            DashboardRepository._required_datetime(run, "completed_at"),
            DashboardRepository._required_string(run, "id"),
        )

    def _is_contained_regular_file(self, path: Path) -> bool:
        try:
            return (
                path.is_file()
                and not path.is_symlink()
                and path.resolve().is_relative_to(self._state_directory)
            )
        except OSError:
            return False
