"""Baseline command group."""

from __future__ import annotations

from typing import Annotated

import typer

app = typer.Typer(help="Inspect and accept dataset baselines.", no_args_is_help=True)


@app.command("show")
def show(dataset_id: Annotated[str, typer.Argument(help="Dataset identifier.")]) -> None:
    """Show the current accepted baseline."""

    typer.echo(f"Baseline command scaffold for dataset {dataset_id}; implementation begins at M3.")
    raise typer.Exit(code=2)


@app.command("accept")
def accept(
    dataset_id: Annotated[str, typer.Argument(help="Dataset identifier.")],
    run_id: Annotated[str, typer.Argument(help="Completed run identifier.")],
) -> None:
    """Manually accept an eligible run as baseline."""

    typer.echo(
        f"Baseline acceptance scaffold for dataset {dataset_id}, run {run_id}; "
        "implementation begins at M3."
    )
    raise typer.Exit(code=2)
