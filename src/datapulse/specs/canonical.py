"""Canonical specification serialization boundary."""

from __future__ import annotations

from datapulse.specs.models import DatasetSpecification


def canonical_bytes(specification: DatasetSpecification) -> bytes:
    """Return deterministic canonical JSON bytes."""

    return specification.model_dump_json(
        by_alias=True,
        exclude_none=False,
    ).encode("utf-8")
