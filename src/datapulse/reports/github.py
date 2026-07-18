"""GitHub Step Summary writer boundary."""

from __future__ import annotations

from pathlib import Path


def append_step_summary(path: Path, markdown: str) -> None:
    """Append a derived report to a GitHub Step Summary file."""

    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(markdown)
