"""Directory check command scaffold."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer


def check_all(
    directory: Annotated[Path, typer.Argument(help="Directory containing dataset YAML files.")],
) -> None:
    """Check all supported specifications in deterministic order."""

    if not directory.is_dir():
        typer.echo(f"Directory not found: {directory}", err=True)
        raise typer.Exit(code=2)
    typer.echo("The batch runner scaffold is installed; implementation begins at M5.")
    raise typer.Exit(code=2)
