"""Small output boundary used by CLI commands."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

import typer


@dataclass(frozen=True, slots=True)
class ConsoleOutput:
    """Render stable human and JSON command output."""

    json_mode: bool = False

    def write(self, message: str, *, payload: dict[str, Any] | None = None) -> None:
        if self.json_mode:
            typer.echo(
                json.dumps(
                    payload or {"message": message},
                    ensure_ascii=False,
                    sort_keys=True,
                )
            )
            return
        typer.echo(message)

    def error(self, message: str) -> None:
        typer.echo(message, err=True)
