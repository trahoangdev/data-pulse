"""Dashboard API integration smoke tests."""

# pyright: reportUnknownVariableType=false

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

from fastapi.testclient import TestClient
from httpx import Response

from datapulse.dashboard.app import create_app
from datapulse.dashboard.config import DashboardConfig


def test_health_bootstrap_and_empty_datasets(tmp_path: Path) -> None:
    app = create_app(
        DashboardConfig(
            state_directory=tmp_path / ".datapulse",
            csrf_token="test-csrf",
        )
    )
    with TestClient(app) as client:
        health: Response = client.get("/api/v1/health")
        bootstrap: Response = client.get("/api/v1/bootstrap")
        datasets: Response = client.get("/api/v1/datasets")

    assert health.json() == {"status": "ok", "api_version": "1"}
    assert health.headers["x-content-type-options"] == "nosniff"
    assert bootstrap.json()["csrf_token"] == "test-csrf"
    assert datasets.json()["items"] == []


def test_discovers_core_golden_report(
    tmp_path: Path,
    golden_failed_report: dict[str, object],
) -> None:
    state = tmp_path / ".datapulse"
    dataset_id = "vietnam-province-population"
    reports = state / "reports" / dataset_id
    reports.mkdir(parents=True)
    run = golden_failed_report["run"]
    assert isinstance(run, dict)
    run_id = cast(str, run["id"])
    (reports / f"{run_id}.json").write_text(
        json.dumps(golden_failed_report),
        encoding="utf-8",
    )
    app = create_app(DashboardConfig(state_directory=state, csrf_token="test"))

    with TestClient(app) as client:
        response: Response = client.get("/api/v1/datasets")
        run_response: Response = client.get(f"/api/v1/runs/{run_id}")

    assert response.status_code == 200
    assert response.json()["items"][0]["latest_run"]["result"] == "FAILED"
    assert run_response.status_code == 200
    assert run_response.json()["finding_counts"]["error"] == 5
