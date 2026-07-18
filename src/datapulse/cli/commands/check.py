"""Single-dataset check command scaffold."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer


def check(
    specification: Annotated[Path, typer.Argument(help="Dataset YAML specification.")],
    source_file: Annotated[
        Path | None,
        typer.Option("--source-file", help="Override source bytes for this run."),
    ] = None,
    fail_on: Annotated[
        str,
        typer.Option("--fail-on", help="Minimum severity that fails the run."),
    ] = "error",
) -> None:
    """Run the core pipeline once."""

    del source_file, fail_on
    if not specification.is_file():
        typer.echo(f"Specification not found: {specification}", err=True)
        raise typer.Exit(code=2)
    typer.echo("The check pipeline scaffold is installed; implementation begins at M1A.")
    raise typer.Exit(code=2)
