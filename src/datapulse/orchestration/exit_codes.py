"""Stable process exit-code semantics."""

from __future__ import annotations

from enum import IntEnum


class ExitCode(IntEnum):
    """DataPulse CLI exit codes."""

    PASSED = 0
    VALIDATION_FAILED = 1
    FATAL = 2
    INTERNAL_ERROR = 3


def highest_exit_code(codes: list[ExitCode]) -> ExitCode:
    """Return the highest-precedence exit code."""

    return max(codes, default=ExitCode.PASSED)
