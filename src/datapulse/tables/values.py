"""Raw-value normalization boundaries."""

from __future__ import annotations


def is_default_null(value: str | None) -> bool:
    """Return whether text is null under the default policy."""

    return value is None or value.strip() == ""
