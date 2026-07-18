"""Optional local dashboard package."""

from __future__ import annotations

from typing import Any


def create_app(*args: Any, **kwargs: Any) -> Any:
    """Lazily import the optional FastAPI application factory."""

    from datapulse.dashboard.app import create_app as factory

    return factory(*args, **kwargs)


__all__ = ["create_app"]
