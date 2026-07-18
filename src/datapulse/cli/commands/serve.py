"""Optional dashboard command with lazy imports."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer


def serve(
    state_dir: Annotated[
        Path,
        typer.Option("--state-dir", help="DataPulse filesystem state directory."),
    ] = Path(".datapulse"),
    host: Annotated[str, typer.Option(help="Loopback address.")] = "127.0.0.1",
    port: Annotated[int, typer.Option(min=0, max=65535)] = 8765,
    no_open: Annotated[bool, typer.Option("--no-open", help="Do not open a browser.")] = False,
) -> None:
    """Start the optional local dashboard."""

    try:
        from datapulse.dashboard.command import run_dashboard
    except ImportError as exc:
        typer.echo(
            "Dashboard dependencies are not installed.\n"
            'Install with: pip install "datapulse-vn[dashboard]"',
            err=True,
        )
        raise typer.Exit(code=2) from exc
    run_dashboard(state_dir=state_dir, host=host, port=port, open_browser=not no_open)
