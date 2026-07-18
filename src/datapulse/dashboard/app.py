"""FastAPI application factory for the optional dashboard."""

# pyright: reportUnusedFunction=false

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from datapulse.dashboard.config import DashboardConfig
from datapulse.dashboard.discovery import DashboardRepository
from datapulse.dashboard.errors import DashboardApiError, error_envelope
from datapulse.dashboard.routes import baselines, datasets, health, runs
from datapulse.dashboard.security import SecurityHeadersMiddleware, inline_script_hashes
from datapulse.dashboard.static_files import DashboardStaticFiles
from datapulse.version import __version__


def create_app(config: DashboardConfig) -> FastAPI:
    """Create an isolated local dashboard application."""

    app = FastAPI(
        title="DataPulse Local Dashboard API",
        version="1",
        docs_url=None,
        redoc_url=None,
        openapi_url="/api/v1/openapi.json",
    )
    app.state.config = config
    app.state.repository = DashboardRepository(config.state_directory)
    static_directory = Path(__file__).with_name("static")
    app.add_middleware(
        SecurityHeadersMiddleware,
        script_hashes=inline_script_hashes(static_directory),
    )

    @app.exception_handler(DashboardApiError)
    async def _handle_dashboard_error(
        _request: Request,
        error: DashboardApiError,
    ) -> JSONResponse:
        envelope = error_envelope(error)
        return JSONResponse(status_code=error.status_code, content=envelope.model_dump(mode="json"))

    @app.get("/api/v1/meta", include_in_schema=False)
    def _meta() -> dict[str, str]:
        return {"datapulse_version": __version__, "api_version": "1"}

    app.include_router(health.router, prefix="/api/v1", tags=["system"])
    app.include_router(datasets.router, prefix="/api/v1", tags=["datasets"])
    app.include_router(runs.router, prefix="/api/v1", tags=["runs"])
    app.include_router(baselines.router, prefix="/api/v1", tags=["baselines"])

    if (static_directory / "index.html").is_file():
        app.mount(
            "/",
            DashboardStaticFiles(directory=static_directory, html=True),
            name="dashboard",
        )
    else:

        @app.get("/", include_in_schema=False)
        def _missing_assets() -> JSONResponse:
            return JSONResponse(
                status_code=503,
                content={
                    "error": {
                        "code": "state_unavailable",
                        "message": (
                            "Dashboard assets are not built. Run the frontend build and sync step."
                        ),
                        "correlation_id": "scaffold",
                    }
                },
            )

    return app
