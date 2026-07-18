"""Derived Markdown renderer boundary."""

from __future__ import annotations

from typing import Any


def render_markdown(report: dict[str, Any]) -> str:
    """Render a minimal safe scaffold summary."""

    summary = report.get("summary")
    return f"# DataPulse report\n\nSummary: `{summary!r}`\n"
