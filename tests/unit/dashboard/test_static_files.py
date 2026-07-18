"""Next.js static export adapter tests."""

# pyright: reportUnknownVariableType=false

from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from datapulse.dashboard.static_files import DashboardStaticFiles


def test_dotted_rsc_page_path_maps_to_export_directory(tmp_path: Path) -> None:
    page = tmp_path / "datasets" / "__next.datasets" / "__PAGE__.txt"
    page.parent.mkdir(parents=True)
    page.write_text("rsc-payload", encoding="utf-8")

    app = FastAPI()
    app.mount("/", DashboardStaticFiles(directory=tmp_path, html=True))
    with TestClient(app) as client:
        response = client.get("/datasets/__next.datasets.__PAGE__.txt")

    assert response.status_code == 200
    assert response.text == "rsc-payload"
