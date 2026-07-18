"""Temporary-state cleanup boundary."""

from __future__ import annotations

from pathlib import Path


def remove_stale_temporary_files(directory: Path) -> int:
    """Return the number of safely removed stale files."""

    del directory
    return 0
