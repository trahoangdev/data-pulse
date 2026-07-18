"""Top-level Typer application."""

from __future__ import annotations

import typer

from datapulse.cli.commands.baseline import app as baseline_app
from datapulse.cli.commands.check import check
from datapulse.cli.commands.check_all import check_all
from datapulse.cli.commands.serve import serve
from datapulse.cli.commands.spec import app as spec_app
from datapulse.cli.commands.version import version

app = typer.Typer(
    name="datapulse",
    help="Local-first monitoring for public CSV and XLSX datasets.",
    no_args_is_help=True,
    pretty_exceptions_enable=False,
)
app.command("check")(check)
app.command("check-all")(check_all)
app.command("serve")(serve)
app.command("version")(version)
app.add_typer(spec_app, name="spec")
app.add_typer(baseline_app, name="baseline")


def main() -> None:
    """Run the DataPulse CLI."""

    app()


if __name__ == "__main__":
    main()
