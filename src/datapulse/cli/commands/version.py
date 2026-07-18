"""Version command."""

from __future__ import annotations

import typer

from datapulse.version import __version__


def version() -> None:
    """Print the installed DataPulse version."""

    typer.echo(f"datapulse {__version__}")
