"""Specification command group."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer

app = typer.Typer(help="Inspect and validate dataset specifications.", no_args_is_help=True)


@app.command("validate")
def validate(
    specification: Annotated[Path, typer.Argument(help="Dataset YAML specification.")],
) -> None:
    """Validate a dataset specification without creating state."""

    if not specification.is_file():
        typer.echo(f"Specification not found: {specification}", err=True)
        raise typer.Exit(code=2)
    typer.echo("Specification validation scaffold is installed; implementation begins at M1A.")
    raise typer.Exit(code=2)
