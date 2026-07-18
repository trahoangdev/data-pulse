"""Redacted specification report view."""

from __future__ import annotations

from typing import Any

from datapulse.specs.models import DatasetSpecification


def redacted_view(specification: DatasetSpecification) -> dict[str, Any]:
    """Return a conservative report-safe configuration view."""

    payload = specification.model_dump(mode="json", by_alias=True)
    source = payload.get("source")
    if isinstance(source, dict) and "url" in source:
        source["url"] = "[redacted-url]"
    return payload
